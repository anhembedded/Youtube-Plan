"""What this machine has for vidkit: Python, Pillow with raqm, ffmpeg, Node.js and Remotion, an encoder, the fonts of a pack (D-191 3.6, VK-111)."""
from __future__ import annotations

import importlib
import sys
from collections.abc import Callable
from pathlib import Path

from PIL import features

from vidkit.assets import FileFontSource
from vidkit.core import FONT_ROLES, VidkitError
from vidkit.media import EncoderChooser
from vidkit.qa import CheckRow

from ..contracts.environment import EnvironmentProbe, ToolRunner
from ..contracts.niche_packs import NichePackLoader
from ..models.video_project import VideoProject

__all__ = ["SystemEnvironmentProbe", "module_version"]

NPM_FIX = "run `npm install` in tools/vidkit/remotion"
MIN_PYTHON = (3, 12)      # `requires-python` of tools/vidkit/pyproject.toml


def module_version(name: str) -> str | None:
    """The version of an importable module, or `None` when it cannot be imported.

    >>> module_version("a_module_that_is_not_there_vidkit") is None
    True
    """
    try:
        return str(getattr(importlib.import_module(name), "__version__", "installed"))
    except ImportError:
        return None


class SystemEnvironmentProbe(EnvironmentProbe):
    """Reads the machine through what it is given, so a test can put a fake in each place: `runner` for tools, `chooser` for the encoder, `pillow` (an object with `check` and `version`, as `PIL.features`),
    `modules` for optional Python packages, `python` for the interpreter version, `pack_loader` for the fonts of a project's niche. A missing thing that vidkit cannot run without is a `FLAG` with the fix in the row; a
    missing optional one is `INFO`: OpenCV, and Node.js with the `node_modules` of Remotion, which only a project with `motions` needs (`video-check` reports `CHECK-MOTION-DEPS` for it, owner D-193).

    >>> SystemEnvironmentProbe(Path("."), None, None).motion_ready.__name__
    'motion_ready'
    """

    def __init__(self, repo: Path | None, runner: ToolRunner, chooser: EncoderChooser, pack_loader: NichePackLoader | None = None,
                 pillow=features, modules: Callable[[str], str | None] = module_version, python: tuple[int, ...] = tuple(sys.version_info[:3])) -> None:
        self._remotion = None if repo is None else Path(repo) / "tools" / "vidkit" / "remotion"
        self._runner, self._chooser, self._packs, self._pillow, self._modules, self._python = runner, chooser, pack_loader, pillow, modules, python

    @staticmethod
    def _row(n: int, check: str, value: str | None, fix: str, required: bool = True) -> CheckRow:
        """`PASS` with `value` when there is one; otherwise `FLAG` (required) or `INFO` (optional) with the fix."""
        if value is not None:
            return CheckRow(f"ENV-{n}", check, value, "PASS")
        return CheckRow(f"ENV-{n}", check, f"missing: {fix}", "FLAG" if required else "INFO")

    def _tool(self, command: list[str]) -> str | None:
        done = self._runner.run(command)
        return None if done is None or done[0] != 0 else (done[1] or "installed")

    def _core(self) -> list[CheckRow]:
        python = ".".join(str(v) for v in self._python)
        raqm = self._pillow.check("raqm")
        return [
            self._row(1, "Python", python if tuple(self._python[:2]) >= MIN_PYTHON else None, f"install Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer (this is {python})"),
            self._row(2, "Pillow", self._pillow.version("pil") or "installed", "run `pip install Pillow`"),
            self._row(3, "Pillow raqm (text shaping)", f"libraqm {self._pillow.version('raqm')}" if raqm else None,
                      "install libraqm with fribidi and harfbuzz for Pillow (on Windows Pillow's wheel has none: copy the DLLs from an MSYS2 mingw64 install and load them before Pillow); without it Vietnamese text is shaped differently and the golden frames fail"),
            self._row(4, "ffmpeg", self._tool(["ffmpeg", "-version"]), "install ffmpeg and put it on the PATH"),
            self._row(5, "ffprobe", self._tool(["ffprobe", "-version"]), "install ffmpeg (it brings ffprobe) and put it on the PATH"),
            self._row(6, "OpenCV (faster frames, optional)", (lambda v: None if v is None else f"cv2 {v}")(self._modules("cv2")), "`pip install opencv-python` makes frames faster; vidkit works without it", required=False),
        ]

    def _remotion_rows(self) -> list[CheckRow]:
        root = self._remotion
        node = self._row(7, "Node.js (Remotion, only for a project with `motions`)", self._tool(["node", "--version"]), "install Node.js (nodejs.org) and put it on the PATH", required=False)
        if root is None:                                   # no repository here: the Remotion files cannot be looked for (TASK-024)
            unknown = "unknown: no repository found from this folder; run from the repository or pass --repo"
            return [node, *(CheckRow(f"ENV-{n}", check, unknown, "INFO") for n, check in ((8, "Remotion node_modules (only for a project with `motions`)"),
                                                                                         (9, "Remotion components.json"), (10, "Remotion render_bridge.mjs")))]
        return [
            node,
            self._row(8, "Remotion node_modules (only for a project with `motions`)", "present" if (root / "node_modules").is_dir() else None, NPM_FIX, required=False),
            self._row(9, "Remotion components.json", "present" if (root / "components.json").is_file() else None, "restore tools/vidkit/remotion/components.json from Git"),
            self._row(10, "Remotion render_bridge.mjs", "present" if (root / "scripts" / "render_bridge.mjs").is_file() else None, "restore tools/vidkit/remotion/scripts/render_bridge.mjs from Git"),
        ]

    def _encoder(self) -> CheckRow:
        try:
            return CheckRow("ENV-11", "H.264 encoder", self._chooser.choose("auto"), "PASS")
        except (VidkitError, ValueError) as e:
            return CheckRow("ENV-11", "H.264 encoder", f"missing: {e}", "FLAG")

    def _fonts(self, project: VideoProject) -> CheckRow:
        """The font file of every role the niche pack names (the roles it leaves out use the default family, found the same way)."""
        pack = self._packs.load(project.niche)
        source = FileFontSource(pack.font_family, fonts=pack.fonts, niche_dir=pack.niche_dir)
        lost = []
        for role in FONT_ROLES:
            try:
                source.load_role(role, 20)
            except VidkitError as e:
                lost.append(f"{role} ({getattr(e, 'file', None) or e})")
        if lost:
            return CheckRow("ENV-12", f"Fonts of the niche pack {project.niche}", "missing: " + ", ".join(lost) + "; put the files in Docs/Resources/Fonts or the niche folder, or fix `fonts` in pack.json", "FLAG")
        return CheckRow("ENV-12", f"Fonts of the niche pack {project.niche}", f"{len(FONT_ROLES)} roles found", "PASS")

    def rows(self, project: VideoProject | None = None) -> list[CheckRow]:
        out = [*self._core(), *self._remotion_rows(), self._encoder()]
        if project is not None and self._packs is not None:
            out.append(self._fonts(project))
        return out

    def motion_ready(self) -> list[str]:
        return [f"{row.check}: {row.value}" for row in self._remotion_rows() if row.verdict != "PASS"]
