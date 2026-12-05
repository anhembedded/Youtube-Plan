"""Booklet HTML builder for BK-01..06 and static web index (VK-174)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..contracts.presentation import BookletBuilder
from .presentation_theme import base_page_css, esc, resolve_uri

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
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<style>{css}</style></head><body class='paper-bg'>{body}</body></html>"
    )


def _artwork_page(bg_uri: str, header_badge: str, footer_note: str, overlay_html: str) -> str:
    bg_tag = f"<img src='{bg_uri}' style='width:100%;height:100%;object-fit:cover;display:block;'/>" if bg_uri else ""
    return (
        f"<div style='position:relative;width:100%;height:100%;'>"
        f"{bg_tag}"
        f"{overlay_html}"
        f"<div style='position:absolute;top:18px;left:24px;padding:6px 14px;background:rgba(243,233,217,.92);"
        f"border-radius:10px;font-size:18px;color:#29242D;' class='kalam'>{esc(header_badge)}</div>"
        f"<div style='position:absolute;bottom:14px;right:24px;padding:4px 12px;background:rgba(243,233,217,.88);"
        f"border-radius:8px;font-size:15px;color:#5C5462;'>{esc(footer_note)}</div></div>"
    )


def _fallback_items_html(episode: dict[str, Any], page_id: str) -> str:
    pub = episode["publication"]
    items = episode["learning_items"]
    if page_id == "BK-01":
        return (
            "<div style='position:absolute;inset:8% 7%;display:flex;flex-direction:column;justify-content:space-between;'>"
            f"<div class='torn-card' style='padding:24px 28px;'><div style='color:#AC557E;font-size:24px;' class='kalam'>"
            f"{esc(pub['series_title'])} · Ep. {int(pub['episode_number']):02d}</div>"
            f"<h1 class='fraunces' style='font-size:56px;margin-top:8px;'>{esc(pub['episode_title'])}</h1></div></div>"
        )
    if page_id in ("BK-03", "BK-04"):
        rows = "".join(
            f"<div class='torn-card' style='padding:16px 20px;margin-bottom:14px;'>"
            f"<div class='kalam' style='font-size:30px;color:#29242D;'>{esc(it['phrase'])}</div>"
            f"<div style='font-size:21px;color:#5C5462;margin-top:4px;'>{esc(it['meaning_en'])}</div></div>"
            for it in items
        )
        return f"<div style='position:absolute;inset:9% 7%;'>{rows}</div>"
    if page_id == "BK-05":
        prompt = episode["your_turn"].get("prompt_en", "")
        return (
            "<div style='position:absolute;inset:12% 7%;'><div class='torn-card' style='padding:28px;'>"
            "<div class='kalam' style='font-size:38px;color:#AC557E;'>Your Turn</div>"
            f"<div style='font-size:26px;margin-top:14px;'>{esc(prompt)}</div></div></div>"
        )
    if page_id == "BK-06":
        reply = episode["your_turn"].get("one_natural_reply", "")
        return (
            "<div style='position:absolute;inset:12% 7%;'><div class='torn-card' style='padding:28px;'>"
            "<div class='kalam' style='font-size:36px;color:#AC557E;'>Answer Key · One Natural Reply</div>"
            f"<div style='font-size:26px;margin-top:14px;'>{esc(reply)}</div></div></div>"
        )
    return ""


class Amn15BookletBuilder(BookletBuilder):
    """Build ``BK-01..06`` HTML pages and responsive ``index.html`` from ``episode-learning.json``.

    >>> b = Amn15BookletBuilder(Path('.'))
    >>> 'index.html' != ''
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
    ) -> list[dict[str, Any]]:
        """Build ordered HTML documents for ``BK-01..06``."""
        pub = episode["publication"]
        badge = f"{pub['series_title']} · Ep. {int(pub['episode_number']):02d}"
        footer = f"{pub['channel_name']} · {pub['level_range']}"
        pages_map = episode.get("booklet_pages", {})
        out: list[dict[str, Any]] = []
        for idx, (page_id, fname, title) in enumerate(_BOOKLET_SPECS, start=1):
            art = pages_map.get(page_id) if isinstance(pages_map, dict) else None
            if art:
                bg_uri = resolve_uri(assets_root, str(art))
                body = _artwork_page(bg_uri, f"{badge} · {title}", f"{footer} · Page {idx}/6", "")
            else:
                body = _artwork_page("", f"{badge} · {title}", f"{footer} · Page {idx}/6", _fallback_items_html(episode, page_id))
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
            f"<title>{esc(title)}</title>"
            "<style>body{margin:0;background:#F3E9D9;color:#29242D;font-family:system-ui,sans-serif;}"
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
