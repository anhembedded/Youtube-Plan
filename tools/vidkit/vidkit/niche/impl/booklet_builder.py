"""Booklet HTML builder for BK-01..06 and static web index (VK-174)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..contracts.presentation import BookletBuilder
from .presentation_theme import base_page_css, esc, require_asset_uri

_BOOKLET_SPECS = (
    ("BK-01", "bk-01_episode-cover.png", "Episode Cover"),
    ("BK-02", "bk-02_story-recap.png", "Story Recap"),
    ("BK-03", "bk-03_key-expressions.png", "Key Expressions"),
    ("BK-04", "bk-04_field-notes.png", "Field Notes"),
    ("BK-05", "bk-05_your-turn.png", "Your Turn"),
    ("BK-06", "bk-06_answer-key.png", "Answer Key"),
)


def _wrap_doc(width: int, height: int, fonts_root: Path, body: str) -> str:
    css = base_page_css(width, height, fonts_root)
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body class='paper-bg'>{body}</body></html>"


def _fallback_items_html(episode: dict[str, Any], page_id: str, title: str) -> str:
    pub, items = episode["publication"], episode["learning_items"]
    rows = "".join(
        f"<div style='margin-bottom:14px;padding:12px 16px;border-bottom:2px dashed #C7A057;'>"
        f"<div class='kalam' style='font-size:30px;'>{esc(it['phrase'])}</div>"
        f"<div style='font-size:21px;color:#5C5462;'>{esc(it['meaning_en'])}</div></div>"
        for it in items
    )
    return (
        "<div style='padding:48px 42px;'>"
        f"<div class='kalam' style='font-size:24px;color:#AC557E;'>{esc(pub['series_title'])} · {esc(title)}</div>"
        f"<h1 class='fraunces' style='font-size:44px;margin:8px 0 22px;'>{esc(pub['episode_title'])}</h1>"
        f"{rows if page_id in ('BK-03', 'BK-04') else ''}</div>"
    )


class Amn15BookletBuilder(BookletBuilder):
    """Build ``BK-01..06`` HTML pages and responsive ``index.html`` from ``episode-learning.json``.

    >>> b = Amn15BookletBuilder(Path('.'))
    >>> isinstance(b, BookletBuilder)
    True
    """

    def __init__(self, fonts_root: Path) -> None:
        self._fonts_root = fonts_root

    def build_pages(
        self,
        episode: dict[str, Any],
        assets_root: Path,
        width: int,
        height: int,
        strict_production: bool = True,
    ) -> list[dict[str, Any]]:
        """Build ordered HTML documents for ``BK-01..06`` using Complete Artwork First."""
        pages_map = episode.get("booklet_pages", {})
        if not isinstance(pages_map, dict):
            pages_map = {}
        out: list[dict[str, Any]] = []
        for page_id, fname, title in _BOOKLET_SPECS:
            art_uri = require_asset_uri(assets_root, pages_map.get(page_id), f"booklet_pages.{page_id}", strict_production)
            if art_uri:
                body = f"<img src='{art_uri}' style='width:100%;height:100%;object-fit:cover;display:block;'/>"
            else:
                body = _fallback_items_html(episode, page_id, title)
            out.append({"id": page_id, "filename": fname, "title": title, "html": _wrap_doc(width, height, self._fonts_root, body)})
        return out

    def build_index_html(
        self,
        episode: dict[str, Any],
        page_filenames: list[str],
        pdf_filename: str,
    ) -> str:
        """Return responsive static web reader HTML linking all pages and PDF."""
        pub = episode["publication"]
        title = f"{pub['series_title']} — Ep. {int(pub['episode_number']):02d}: {pub['episode_title']}"
        imgs = "\n".join(
            f"<figure class='page'><img src='{esc(fn)}' alt='{esc(title)} page {i}' loading='lazy'/></figure>"
            for i, fn in enumerate(page_filenames, start=1)
        )
        return (
            "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<link rel='preconnect' href='https://fonts.googleapis.com'>"
            "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Kalam:wght@700&family=Nunito+Sans:wght@600;700&display=swap'>"
            f"<title>{esc(title)}</title>"
            "<style>body{margin:0;background:#F3E9D9;color:#29242D;font-family:'Nunito Sans',system-ui,sans-serif;}"
            "h1{font-family:'Kalam',cursive;margin:4px 0 0;}"
            ".wrap{max-width:760px;margin:0 auto;padding:20px 14px 48px;}"
            ".top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:18px;}"
            ".btn{background:#AC557E;color:#fff;text-decoration:none;padding:10px 16px;border-radius:10px;font-weight:700;}"
            ".page{margin:0 0 18px;}.page img{width:100%;height:auto;border-radius:12px;box-shadow:0 8px 24px rgba(41,36,45,.14);}"
            "</style></head><body><main class='wrap'><header class='top'>"
            f"<div><strong>{esc(pub['channel_name'])}</strong><h1>{esc(title)}</h1></div>"
            f"<a class='btn' href='{esc(pdf_filename)}' download>Download PDF</a></header>"
            f"{imgs}</main></body></html>"
        )


__all__ = ["Amn15BookletBuilder"]
