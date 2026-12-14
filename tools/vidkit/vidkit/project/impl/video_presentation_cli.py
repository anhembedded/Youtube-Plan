"""CLI and command implementation for rendering TPL-01..08, PL-01, and BK-01..06."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from vidkit.niche import (
    Amn15BookletBuilder,
    Amn15PresentationBuilder,
    BookletBuilder,
    EpisodeLearningLoader,
    HtmlRenderer,
    JsonEpisodeLearningLoader,
    PdfBookletWriter,
    PresentationBuilder,
)
from ..contracts.presentation import PresentationCommand
from .chrome_html_renderer import ChromeHtmlRenderer, PillowPdfBookletWriter
from .repo_root import find_repo_root


def _parse_size(raw: str) -> tuple[int, int]:
    parts = raw.lower().split("x", maxsplit=1)
    if len(parts) != 2:
        raise ValueError(f"Invalid size {raw!r}; expected WIDTHxHEIGHT.")
    return int(parts[0]), int(parts[1])


class StandardPresentationCommand(PresentationCommand):
    """Orchestrate loading ``episode-learning.json`` and rendering Video + Booklet outputs.

    >>> StandardPresentationCommand.__name__
    'StandardPresentationCommand'
    """

    def __init__(
        self,
        loader: EpisodeLearningLoader,
        pres_builder: PresentationBuilder,
        booklet_builder: BookletBuilder,
        renderer: HtmlRenderer,
        pdf_writer: PdfBookletWriter,
    ) -> None:
        self._loader = loader
        self._pres_builder = pres_builder
        self._booklet_builder = booklet_builder
        self._renderer = renderer
        self._pdf_writer = pdf_writer

    def run(
        self,
        episode_json: Path,
        assets_root: Path,
        out_dir: Path,
        video_size: tuple[int, int],
        booklet_size: tuple[int, int],
        strict_production: bool = True,
    ) -> dict[str, object]:
        """Render all video plates, booklet PNGs, merged PDF, and static ``index.html``."""
        episode = self._loader.load(episode_json)
        video_dir = out_dir / "video"
        booklet_dir = out_dir / "booklet"
        video_pngs: list[str] = []
        for frame in self._pres_builder.build_frames(episode, assets_root, video_size[0], video_size[1], strict_production=strict_production):
            png_path = self._renderer.render_png(frame["html"], video_dir / f"{frame['id']}.png", video_size[0], video_size[1])
            video_pngs.append(png_path.as_posix())
        page_pngs: list[Path] = []
        for page in self._booklet_builder.build_pages(episode, assets_root, booklet_size[0], booklet_size[1], strict_production=strict_production):
            page_pngs.append(self._renderer.render_png(page["html"], booklet_dir / page["filename"], booklet_size[0], booklet_size[1]))
        pdf_path = self._pdf_writer.write_pdf(page_pngs, booklet_dir / "booklet.pdf")
        index_path = booklet_dir / "index.html"
        index_path.write_text(
            self._booklet_builder.build_index_html(episode, [p.name for p in page_pngs], pdf_path.name),
            encoding="utf-8",
        )
        return {"video_frames": video_pngs, "booklet_pages": [p.as_posix() for p in page_pngs], "booklet_pdf": pdf_path.as_posix(), "booklet_index": index_path.as_posix()}


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint: ``python -m vidkit.project.impl.video_presentation_cli``."""
    parser = argparse.ArgumentParser(description="Render AMN-15 presentation plates and booklet.")
    parser.add_argument("episode_json", type=Path, help="Path to episode-learning.json")
    parser.add_argument("--assets-root", type=Path, required=True, help="Channel assets root directory")
    parser.add_argument("--out-dir", type=Path, required=True, help="Output directory")
    parser.add_argument("--video-size", default="1920x1080", help="Video frame WIDTHxHEIGHT")
    parser.add_argument("--booklet-size", default="1200x1700", help="Booklet page WIDTHxHEIGHT")
    parser.add_argument("--chrome-path", type=Path, default=None, help="Optional Chrome/Edge executable")
    parser.add_argument("--fonts-root", type=Path, default=None, help="Optional Resources/Fonts directory")
    parser.add_argument("--debug-fallback", action="store_true", help="Allow debug fallback templates when production assets are missing")
    args = parser.parse_args(argv)
    fonts_root = args.fonts_root or (find_repo_root(args.assets_root.resolve()) / "Resources" / "Fonts")
    cmd = StandardPresentationCommand(
        JsonEpisodeLearningLoader(),
        Amn15PresentationBuilder(fonts_root),
        Amn15BookletBuilder(fonts_root),
        ChromeHtmlRenderer(args.chrome_path),
        PillowPdfBookletWriter(),
    )
    result = cmd.run(
        args.episode_json,
        args.assets_root,
        args.out_dir,
        _parse_size(args.video_size),
        _parse_size(args.booklet_size),
        strict_production=not args.debug_fallback,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())


__all__ = ["StandardPresentationCommand", "main"]
