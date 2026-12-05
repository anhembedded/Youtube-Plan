"""Presentation HTML builder for TPL-01..08 and PL-01 (VK-173)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..contracts.presentation import PresentationBuilder
from .presentation_templates import render_tpl01, render_tpl02, render_tpl03, render_tpl04
from .presentation_theme import base_page_css, esc, load_manifest_uris, resolve_uri


def _wrap_html(width: int, height: int, fonts_root: Path, body: str) -> str:
    css = base_page_css(width, height, fonts_root)
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body class='paper-bg'>{body}</body></html>"


def _render_tpl05(your_turn: dict[str, Any], state: str, bg_uri: str) -> str:
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    if state == "question":
        head, main = "Your Turn", your_turn.get("prompt_en", "")
    elif state == "hold":
        head, main = "Think & Speak", your_turn.get("prompt_en", "")
    else:
        head, main = "One natural reply", your_turn.get("one_natural_reply", "")
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        "<div class='torn-card' style='position:absolute;left:7%;bottom:9%;max-width:58%;padding:26px 34px;'>"
        f"<div class='kalam' style='font-size:26px;color:#AC557E;'>{esc(head)}</div>"
        f"<div class='kalam' style='font-size:38px;margin-top:8px;line-height:1.22;'>{esc(main)}</div></div></div>"
    )


def _render_tpl06(episode: dict[str, Any], masthead_uri: str) -> str:
    items = episode["learning_items"]
    closure = episode["closure"]
    rows = "".join(
        f"<div class='torn-card' style='padding:12px 20px;margin-bottom:10px;'>"
        f"<div class='kalam' style='font-size:30px;color:#29242D;'>{idx}. {esc(it['phrase'])}</div>"
        f"<div style='font-size:21px;color:#5C5462;'>{esc(it['meaning_en'])}</div></div>"
        for idx, it in enumerate(items, start=1)
    )
    mast = f"<img src='{masthead_uri}' style='height:64px;object-fit:contain;margin-bottom:10px;'/>" if masthead_uri else ""
    cta = closure.get("booklet_cta_text", "Get your free illustrated notebook! Link in pinned comment & description.")
    return (
        "<div style='position:relative;width:100%;height:100%;padding:5% 6%;display:flex;gap:34px;'>"
        "<div style='flex:0 0 34%;display:flex;flex-direction:column;justify-content:space-between;'>"
        f"<div class='torn-card' style='padding:22px;'>{mast}"
        f"<div class='kalam' style='font-size:34px;color:#AC557E;'>{esc(closure.get('summary_title','Things to Remember'))}</div>"
        f"<div style='font-size:22px;margin-top:10px;color:#29242D;'>{esc(cta)}</div></div></div>"
        f"<div style='flex:1;'>{rows}</div></div>"
    )


def _render_tpl07_and_08(episode: dict[str, Any], bg_uri: str, tpl_id: str) -> str:
    pub, closure = episode["publication"], episode["closure"]
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    if tpl_id == "TPL-07":
        return (
            f"<div style='position:relative;width:100%;height:100%;'>{bg}"
            "<div class='torn-card' style='position:absolute;left:7%;bottom:10%;max-width:60%;padding:24px 32px;'>"
            f"<div class='kalam' style='font-size:36px;color:#AC557E;'>{esc(closure.get('callback_line','See you at the corner table!'))}</div></div></div>"
        )
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        "<div class='torn-card' style='position:absolute;left:6%;top:16%;width:38%;padding:28px 30px;'>"
        f"<div class='kalam' style='font-size:34px;color:#AC557E;'>{esc(pub['series_title'])}</div>"
        f"<div style='font-size:23px;margin-top:12px;'>Free Illustrated Corner Notebook in the pinned comment & description.</div></div></div>"
    )


def _render_pl01(episode: dict[str, Any], line: dict[str, Any], assets_root: Path, uris: dict[str, str]) -> str:
    cfg = episode["passive_listening"]
    env_uri = resolve_uri(assets_root, str(cfg.get("environment_image", ""))) if cfg.get("environment_image") else ""
    left_sp, right_sp = (cfg.get("speakers") or [{}, {}])[:2]
    active = line.get("speaker", "")
    left_uri = resolve_uri(assets_root, str(left_sp.get("sprite_image", ""))) if left_sp.get("sprite_image") else ""
    right_uri = resolve_uri(assets_root, str(right_sp.get("sprite_image", ""))) if right_sp.get("sprite_image") else ""
    l_flt = "brightness(1)" if active == left_sp.get("character") else "brightness(.78)"
    r_flt = "brightness(1)" if active == right_sp.get("character") else "brightness(.78)"
    fg_uri = uris.get("fg-cafe-table-occlusion", "")
    fg_tag = f"<img src='{fg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none;'/>" if fg_uri else ""
    return (
        f"<div style='position:relative;width:100%;height:100%;'>"
        f"<img src='{env_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>"
        f"<img src='{left_uri}' style='position:absolute;left:6%;bottom:10%;height:74%;filter:{l_flt};'/>"
        f"<img src='{right_uri}' style='position:absolute;right:6%;bottom:10%;height:74%;filter:{r_flt};'/>"
        f"{fg_tag}<div class='torn-card' style='position:absolute;left:8%;right:8%;bottom:6%;padding:20px 30px;'>"
        f"<div class='kalam' style='font-size:24px;color:#AC557E;'>{esc(active.title())}</div>"
        f"<div style='font-size:32px;font-weight:700;'>{esc(line.get('text',''))}</div></div></div>"
    )


class Amn15PresentationBuilder(PresentationBuilder):
    """Build ``TPL-01..08`` and ``PL-01`` HTML frames from ``episode-learning.json``.

    >>> builder = Amn15PresentationBuilder(Path('.'))
    >>> isinstance(builder, PresentationBuilder)
    True
    """

    def __init__(self, fonts_root: Path) -> None:
        self._fonts_root = fonts_root

    def build_frames(self, episode: dict[str, Any], assets_root: Path, width: int, height: int) -> list[dict[str, Any]]:
        """Return ordered frame specs for ``TPL-01..08`` and ``PL-01``."""
        pub = episode["publication"]
        items = episode["learning_items"]
        uris = load_manifest_uris(assets_root / "presentation-assets")
        bg_uri = resolve_uri(assets_root, str(episode["passive_listening"].get("environment_image", ""))) if episode["passive_listening"].get("environment_image") else ""
        mast_stories = uris.get("brand-the-corner-stories", "")
        mast_book = uris.get("brand-the-corner-notebook", "")
        frames: list[dict[str, Any]] = [
            {"id": "TPL-01", "template": "TPL-01", "state": "open", "duration_sec": 4.0, "html": _wrap_html(width, height, self._fonts_root, render_tpl01(pub, bg_uri, mast_stories))},
        ]
        for idx, item in enumerate(items, start=1):
            frames.append({"id": f"TPL-02_{idx:02d}", "template": "TPL-02", "state": item.get("note_variant", "visual_meaning"), "duration_sec": 6.0, "html": _wrap_html(width, height, self._fonts_root, render_tpl02(item, idx, bg_uri))})
            for pass_state in ("pass_1_clean", "pass_2_transcript"):
                frames.append({"id": f"TPL-03_{idx:02d}_{pass_state}", "template": "TPL-03", "state": pass_state, "duration_sec": 3.5, "html": _wrap_html(width, height, self._fonts_root, render_tpl03(item, pass_state, bg_uri))})
            wait_sec = float(item.get("wait_sec", 4.0))
            for st, dur in (("question", 2.0), ("hold", wait_sec), ("answer_reveal", 2.5)):
                frames.append({"id": f"TPL-04_{idx:02d}_{st}", "template": "TPL-04", "state": st, "duration_sec": dur, "html": _wrap_html(width, height, self._fonts_root, render_tpl04(item, st, bg_uri))})
        yt_wait = float(episode["your_turn"].get("wait_sec", 5.0))
        for st, dur in (("question", 2.5), ("hold", yt_wait), ("one_natural_reply", 3.5)):
            frames.append({"id": f"TPL-05_{st}", "template": "TPL-05", "state": st, "duration_sec": dur, "html": _wrap_html(width, height, self._fonts_root, _render_tpl05(episode["your_turn"], st, bg_uri))})
        frames.append({"id": "TPL-06", "template": "TPL-06", "state": "summary", "duration_sec": 6.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl06(episode, mast_book))})
        frames.append({"id": "TPL-07", "template": "TPL-07", "state": "closure", "duration_sec": 4.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl07_and_08(episode, bg_uri, "TPL-07"))})
        frames.append({"id": "TPL-08", "template": "TPL-08", "state": "end_screen", "duration_sec": 10.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl07_and_08(episode, bg_uri, "TPL-08"))})
        for idx, line in enumerate(episode["passive_listening"].get("lines", [{"speaker": "gemma", "text": items[0]["phrase"]}]), start=1):
            frames.append({"id": f"PL-01_{idx:02d}", "template": "PL-01", "state": line.get("speaker", "gemma"), "duration_sec": 3.0, "html": _wrap_html(width, height, self._fonts_root, _render_pl01(episode, line, assets_root, uris))})
        return frames


__all__ = ["Amn15PresentationBuilder"]
