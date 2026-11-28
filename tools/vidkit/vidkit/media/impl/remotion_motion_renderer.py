"""Headless Remotion CLI adapter implementing MotionRenderer via PNG sequences (VK-91, VK-92)."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from vidkit.core import MotionRenderer, Reporter, validate_bridge_manifest

from ..models.errors import MediaError, ToolNotFound

__all__ = ["GL_BACKENDS", "RemotionMotionRenderer"]

GL_BACKENDS = ("angle", "angle-egl", "egl", "swangle", "swiftshader", "vulkan", "null")


class RemotionMotionRenderer(MotionRenderer):
    """Runs `tools/vidkit/remotion/scripts/render_bridge.mjs` with Node.js to produce deterministic PNG sequences or single-frame stills (VK-91).

    `gl` is the Chromium GL backend (one of `GL_BACKENDS`; `null` is Remotion's own default). A render that fails with another backend is tried once more with
    `null` and reported (VK-96).

    >>> RemotionMotionRenderer(Path("remotion")).node_executable
    'node'
    >>> RemotionMotionRenderer(Path("remotion"), gl="angle").render_settings()
    {'gl': 'angle'}
    """

    def __init__(self, remotion_root: Path, node_executable: str = "node", gl: str = "null", reporter: Reporter | None = None) -> None:
        if gl not in GL_BACKENDS:
            raise MediaError(f"unknown GL backend {gl!r}", fix=f"use one of: {', '.join(GL_BACKENDS)}")
        self._root = Path(remotion_root)
        self.node_executable = node_executable
        self._gl, self._reporter = gl, reporter

    def render_settings(self) -> dict:
        return {"gl": self._gl}

    def _components_table(self) -> dict[str, str]:
        cfg = self._root / "components.json"
        if not cfg.is_file():
            raise MediaError("Remotion components.json not found", file=str(cfg), fix="verify tools/vidkit/remotion/components.json exists")
        data = json.loads(cfg.read_text(encoding="utf-8"))
        return {str(k): str(v) for k, v in data.get("components", {}).items()}

    def component_version(self, component: str) -> str:
        table = self._components_table()
        if component not in table:
            raise MediaError(f"unknown Remotion component {component!r}", file=str(self._root / "components.json"),
                             fix=f"use one of: {', '.join(sorted(table))}")
        return table[component]

    def source_digest(self) -> str:
        """SHA-256 digest of Remotion package.json, components.json, src/ and scripts/ for automatic cache invalidation."""
        h = hashlib.sha256()
        for rel in ("package.json", "components.json"):
            f = self._root / rel
            if f.is_file():
                h.update(f.read_bytes())
        for sub in ("src", "scripts"):
            d = self._root / sub
            if d.is_dir():
                for p in sorted(d.rglob("*")):
                    if p.is_file():
                        h.update(p.relative_to(self._root).as_posix().encode("utf-8"))
                        h.update(p.read_bytes())
        return h.hexdigest()[:16]

    def _run_bridge(self, mode: str, request: dict, out_path: Path, frame: int = 0) -> None:
        try:
            self._call_bridge(mode, request, out_path, frame, self._gl)
        except ToolNotFound:
            raise
        except MediaError as e:
            if self._gl == "null":
                raise
            if self._reporter is not None:
                self._reporter.warn(f"Remotion render with gl={self._gl} failed, trying again with gl=null: {e}")
            self._call_bridge(mode, request, out_path, frame, "null")

    def _call_bridge(self, mode: str, request: dict, out_path: Path, frame: int, gl: str) -> None:
        exe = shutil.which(self.node_executable)
        if exe is None:
            raise ToolNotFound("node was not found on PATH", fix="install Node.js and ensure `node` is on PATH")
        script = (self._root / "scripts" / "render_bridge.mjs").resolve()
        if not script.is_file():
            raise MediaError("Remotion bridge script not found", file=str(script), fix="install tools/vidkit/remotion/scripts/render_bridge.mjs")
        abs_out = Path(out_path).resolve()
        with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False) as tf:
            json.dump(request, tf, ensure_ascii=False)
            req_path = Path(tf.name).resolve()
        try:
            cmd = [exe, str(script), "--mode", mode, "--request", str(req_path), "--out", str(abs_out), "--frame", str(frame), "--gl", gl]
            run = subprocess.run(cmd, cwd=str(self._root.resolve()), capture_output=True)
            if run.returncode != 0:
                said = (run.stderr.decode("utf-8", "replace") or run.stdout.decode("utf-8", "replace")).strip()
                raise MediaError(f"Remotion render failed ({mode}): {said[-400:]}", file=str(script),
                                 fix="check motion props/schema and ensure `npm.cmd install` ran in tools/vidkit/remotion")
        finally:
            req_path.unlink(missing_ok=True)

    def render_sequence(self, request: dict, output_dir: Path) -> Path:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        self._run_bridge("sequence", request, output_dir)
        mpath = output_dir / "bridge-manifest.json"
        if not mpath.is_file():
            raise MediaError("Remotion finished without writing bridge-manifest.json", file=str(output_dir), fix="check scripts/render_bridge.mjs")
        validate_bridge_manifest(json.loads(mpath.read_text(encoding="utf-8")), file=str(mpath))
        return output_dir

    def render_still(self, request: dict, output_path: Path, frame: int = 0) -> Path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        self._run_bridge("still", request, output_path, frame=frame)
        if not output_path.is_file():
            raise MediaError("Remotion still render produced no PNG", file=str(output_path), fix="check frame index and Remotion composition")
        return output_path
