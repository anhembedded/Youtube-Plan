"""Presentation HTML builder for TPL-01..08 and PL-01 (VK-173)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from vidkit.core import VidkitError
from ..contracts.presentation import PresentationBuilder
from .presentation_templates import render_tpl01, render_tpl02, render_tpl03, render_tpl04
from .presentation_theme import base_page_css, esc, load_manifest_uris, require_asset_uri


def _wrap_html(width: int, height: int, fonts_root: Path, body: str) -> str:
    css = base_page_css(width, height, fonts_root)
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body class='paper-bg'>{body}</body></html>"


def _check_passive_assets(episode: dict[str, Any], assets_root: Path) -> None:
    cfg = episode["passive_listening"]
    require_asset_uri(assets_root, cfg.get("environment_image"), "passive_listening.environment_image", True)
    speakers = cfg.get("speakers", [])
    if len(speakers) != 2:
        raise VidkitError("PL-01 requires two speakers. Fix: bind the left and right characters in passive_listening.speakers.")
    for idx, speaker in enumerate(speakers):
        require_asset_uri(assets_root, speaker.get("default_sprite", speaker.get("sprite_image")), f"passive_listening.speakers[{idx}].default_sprite", True)
    for idx, line in enumerate(cfg.get("lines", [])):
        for side in ("left", "right"):
            if line.get(f"{side}_sprite"):
                require_asset_uri(assets_root, line[f"{side}_sprite"], f"passive_listening.lines[{idx}].{side}_sprite", True)


def _torn_box(strip_uri: str, inner_html: str, style: str) -> str:
    bg_img = f"<img src='{strip_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:fill;z-index:0;'/>" if strip_uri else ""
    fb = "" if strip_uri else "background:rgba(243,233,217,.94);border:2px solid #C7A057;"
    return f"<div style='{style}{fb}'>{bg_img}<div style='position:relative;z-index:1;'>{inner_html}</div></div>"


def _render_tpl05(your_turn: dict[str, Any], state: str, pov_uri: str, strip_uri: str, med_uri: str) -> str:
    bg = f"<img src='{pov_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if pov_uri else ""
    prompt_txt = your_turn.get("prompt", your_turn.get("prompt_en", ""))
    if state == "question":
        head, main = "Your Turn · Listen", prompt_txt
    elif state == "hold":
        head, main = "Your Turn — What would you say?", prompt_txt
    else:
        raw_rep = your_turn.get("one_natural_reply", "")
        if isinstance(raw_rep, dict):
            head = raw_rep.get("label", "Sample Reply (You) · One natural reply")
            main = raw_rep.get("text", "")
        else:
            head, main = "Sample Reply (You) · One natural reply", raw_rep
    if len(str(main)) > 200 or str(main).count("\n") > 4 or len(str(head)) > 48:
        raise VidkitError(f"TPL-05 {state}: text exceeds the available paper. Fix: shorten or split the dialogue before rendering.")
    n_chars = len(str(main))
    main_px = 62 if n_chars <= 80 else (48 if n_chars <= 140 else 36)
    inner = (
        f"<div class='kalam' style='font-size:34px;color:#AC557E;margin-bottom:8px;overflow-wrap:anywhere;'>{esc(head)}</div>"
        f"<div class='kalam' style='font-size:{main_px}px;line-height:1.15;color:#29242D;white-space:pre-line;overflow-wrap:anywhere;'>{esc(main)}</div>"
    )
    body = _torn_box(strip_uri, inner, "position:absolute;left:5%;bottom:5%;width:max-content;max-width:78%;padding:70px 120px;")
    return f"<div class='tpl05-fit' style='position:relative;width:100%;height:100%;'>{bg}{body}</div>"


def _render_tpl06(episode: dict[str, Any], bg_uri: str, uris: dict[str, str]) -> str:
    pub, items, closure = episode["publication"], episode["learning_items"], episode["closure"]
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    icon_keys = ("icon-laptop", "icon-calendar", "icon-popcorn", "icon-coffee", "icon-signpost")
    rows = []
    for idx, it in enumerate(items, start=1):
        ico = uris.get(it.get("icon_id") or icon_keys[(idx - 1) % len(icon_keys)], "")
        ico_tag = f"<img src='{ico}' style='width:52px;height:52px;object-fit:contain;flex-shrink:0;'/>" if ico else ""
        rows.append(
            "<div style='display:flex;align-items:center;gap:14px;min-height:118px;padding:6px 12px;'>"
            f"<div class='kalam' style='width:44px;height:44px;border-radius:50%;background:#AC557E;color:#fff;display:flex;align-items:center;justify-content:center;font-size:22px;flex-shrink:0;'>{idx:02d}</div>"
            f"{ico_tag}<div><div class='kalam' style='font-size:54px;line-height:1.06;color:#29242D;'>{esc(it['phrase'])}</div>"
            f"<div style='font-size:32px;line-height:1.16;font-weight:700;color:#5C5462;margin-top:2px;'>{esc(it['meaning_en'])}</div></div></div>"
        )
    cta = closure.get("booklet_cta_text", "Get your free illustrated notebook! Link in pinned comment & description.")
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        f"<div class='kalam' style='position:absolute;left:13%;top:7.2%;font-size:30px;transform:rotate(-6.5deg);'>{esc(pub['series_title'])} · EP. {int(pub['episode_number']):02d}</div>"
        f"<div style='position:absolute;left:15.2%;bottom:5.2%;width:27.5%;text-align:center;'>"
        f"<div class='kalam' style='font-size:30px;line-height:1.15;white-space:pre-line;'>{esc(cta)}</div></div>"
        "<div style='position:absolute;left:45%;top:6.2%;'>"
        f"<div class='kalam' style='font-size:54px;line-height:1.05;'>{esc(closure.get('summary_title','5 Things to Remember'))}</div>"
        f"<div style='font-size:26px;font-weight:700;color:#AC557E;margin-top:2px;'>Episode {int(pub['episode_number']):02d} · {esc(pub['episode_title'])}</div></div>"
        f"<div style='position:absolute;left:44.5%;top:18.5%;right:6%;bottom:5%;display:flex;flex-direction:column;justify-content:center;gap:10px;'>{''.join(rows)}</div></div>"
    )


def _render_tpl07_and_08(episode: dict[str, Any], bg_uri: str, strip_uri: str, mast_uri: str, tpl_id: str, cover_uri: str = "") -> str:
    closure = episode["closure"]
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    if tpl_id == "TPL-07":
        cb = closure.get("callback_quote") or closure.get("callback_line", "See you at the corner table!")
        box = _torn_box(strip_uri, f"<div class='kalam' style='font-size:40px;color:#AC557E;'>{esc(cb)}</div>", "position:absolute;left:6%;bottom:7%;width:58%;padding:38px 110px;")
        return f"<div style='position:relative;width:100%;height:100%;'>{bg}{box}</div>"
    cov = (
        f"<img src='{cover_uri or mast_uri}' style='width:210px;height:298px;object-fit:cover;border-radius:8px;box-shadow:0 6px 18px rgba(41,36,45,.22);flex-shrink:0;'/>"
        if (cover_uri or mast_uri) else ""
    )
    inner = (
        f"<div style='display:flex;align-items:center;gap:24px;'>{cov}<div>"
        "<div class='kalam' style='font-size:46px;line-height:1.08;color:#AC557E;'>See you next time!</div>"
        "<div class='kalam' style='font-size:36px;line-height:1.15;margin-top:12px;'>Your free Corner Notebook</div>"
        "<div style='font-size:32px;font-weight:700;line-height:1.2;margin-top:10px;'>Link in pinned comment<br>&amp; description</div></div></div>"
    )
    box = _torn_box(strip_uri, inner, "position:absolute;left:4.5%;top:16.5%;width:45.5%;padding:46px 76px;")
    return f"<div style='position:relative;width:100%;height:100%;'>{bg}{box}</div>"


def _render_pl01(episode: dict[str, Any], line: dict[str, Any], idx: int, total: int, assets_root: Path, uris: dict[str, str]) -> str:
    cfg = episode["passive_listening"]
    env_uri = require_asset_uri(assets_root, cfg.get("environment_image"), "passive_listening.environment_image", False)
    speakers = cfg.get("speakers") or [{}, {}]
    left_sp = next((s for s in speakers if s.get("side") == "left"), speakers[0])
    right_sp = next((s for s in speakers if s.get("side") == "right"), speakers[-1])
    active = line.get("speaker", "")
    l_uri = require_asset_uri(assets_root, line.get("left_sprite") or left_sp.get("default_sprite", left_sp.get("sprite_image")), "left_sprite", False)
    r_uri = require_asset_uri(assets_root, line.get("right_sprite") or right_sp.get("default_sprite", right_sp.get("sprite_image")), "right_sprite", False)
    l_id = left_sp.get("character_id", left_sp.get("character"))
    r_id = right_sp.get("character_id", right_sp.get("character"))
    l_flt = "brightness(1.0)" if active in (l_id, "both") else "brightness(0.88) saturate(0.92)"
    r_flt = "brightness(1.0)" if active in (r_id, "both") else "brightness(0.88) saturate(0.92)"
    strip = uris.get("paper-cream-strip-wide", "")
    hud_txt = esc(line.get("hud_label", "Listen & Enjoy"))
    cnt_txt = esc(line.get("counter_label", f"{idx:02d} / {total:02d}"))
    hud = _torn_box(strip, f"<span class='kalam' style='font-size:32px;'>{hud_txt}</span>", "position:absolute;top:5%;left:5.5%;padding:16px 48px;")
    text = esc(line.get("line_text", line.get("text", "")))
    spans = line.get("highlight_spans") or ([line["highlight_span"]] if line.get("highlight_span") else [])
    for raw_hl in spans:
        hl = esc(raw_hl)
        if hl and hl in text:
            text = text.replace(hl, f"<mark style='background:#f5d987;padding:0 6px;border-radius:4px;color:inherit;'>{hl}</mark>")
    spk_title = "The Corner Stories" if active == "both" else active.title()
    dlg_inner = f"<div class='kalam' style='font-size:32px;color:#AC557E;'>{esc(spk_title)}</div><div style='font-size:44px;font-weight:700;line-height:1.2;color:#29242D;margin-top:4px;'>{text}</div>"
    dlg = _torn_box(strip, dlg_inner, "position:absolute;left:3.5%;right:3.5%;bottom:2.5%;padding:34px 128px;text-align:center;")
    return (
        f"<div style='position:relative;width:100%;height:100%;'>"
        f"<img src='{env_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>"
        f"<img src='{l_uri}' style='position:absolute;left:4.5%;bottom:4.5%;height:80%;width:auto;filter:{l_flt};'/>"
        f"<img src='{r_uri}' style='position:absolute;right:4.5%;bottom:4.5%;height:83%;width:auto;filter:{r_flt};'/>"
        f"{hud}<div class='kalam' style='position:absolute;top:5.5%;right:5.5%;padding:12px 26px;background:#AC557E;color:#fff;border-radius:10px;font-size:30px;'>{cnt_txt}</div>"
        f"{dlg}</div>"
    )


class Amn15PresentationBuilder(PresentationBuilder):
    """Build ``TPL-01..08`` and ``PL-01`` HTML frames from ``episode-learning.json``.

    >>> builder = Amn15PresentationBuilder(Path('.'))
    >>> isinstance(builder, PresentationBuilder)
    True
    """

    def __init__(self, fonts_root: Path) -> None:
        self._fonts_root = fonts_root

    def build_frames(self, episode: dict[str, Any], assets_root: Path, width: int, height: int, strict_production: bool = True) -> list[dict[str, Any]]:
        """Return ordered frame specs for ``TPL-01..08`` and ``PL-01``."""
        pub, items, closure = episode["publication"], episode["learning_items"], episode["closure"]
        uris = load_manifest_uris(assets_root / "presentation-assets")
        if strict_production and "paper-cream-strip-wide" not in uris:
            raise VidkitError("Missing production paper-cream-strip-wide. Fix: restore the manifest asset; use --debug-fallback only for fixtures.")
        if strict_production:
            _check_passive_assets(episode, assets_root)
        strip = uris.get("paper-cream-strip-wide", "")
        ribbon = uris.get("paper-cream-strip-medium") or uris.get("dialogue-pl01-torn-strip") or strip
        tpl01_bg = require_asset_uri(assets_root, pub.get("opening_bg_image") or episode["passive_listening"].get("environment_image"), "publication.opening_bg_image", strict_production)
        tpl02_bg = require_asset_uri(assets_root, closure.get("notebook_bg_image") or pub.get("notebook_bg_image"), "closure.notebook_bg_image", strict_production)
        pov_uri = require_asset_uri(assets_root, episode["your_turn"].get("context_image", episode["your_turn"].get("pov_image")), "your_turn.context_image", strict_production)
        sum_uri = require_asset_uri(assets_root, closure.get("summary_bg_image"), "closure.summary_bg_image", strict_production)
        end_uri = require_asset_uri(assets_root, closure.get("end_screen_bg_image") or episode["passive_listening"].get("environment_image"), "closure.end_screen_bg_image", strict_production)
        cover_uri = require_asset_uri(assets_root, episode.get("booklet_pages", {}).get("BK-01"), "booklet_pages.BK-01", strict_production)
        frames: list[dict[str, Any]] = [
            {"id": "TPL-01", "template": "TPL-01", "state": "open", "duration_sec": 4.0, "html": _wrap_html(width, height, self._fonts_root, render_tpl01(pub, tpl01_bg, strip, uris.get("brand-the-corner-stories", "")))},
        ]
        for idx, item in enumerate(items, start=1):
            example = item.get("visual_example", {})
            pol_uri = require_asset_uri(assets_root, item.get("polaroid_image") or (example.get("image") if isinstance(example, dict) else None), f"learning_items[{idx-1}].visual_example.image", strict_production)
            frames.append({"id": f"TPL-02_{idx:02d}", "template": "TPL-02", "state": item.get("note_variant", "visual_meaning"), "duration_sec": 6.0, "html": _wrap_html(width, height, self._fonts_root, render_tpl02(pub, item, idx, tpl02_bg, pol_uri))})
            for pass_state in ("pass_1_clean", "pass_2_transcript"):
                frames.append({"id": f"TPL-03_{idx:02d}_{pass_state}", "template": "TPL-03", "state": pass_state, "duration_sec": 3.5, "html": _wrap_html(width, height, self._fonts_root, render_tpl03(item, pass_state, pol_uri or tpl01_bg, strip, ribbon))})
            wait_sec = float(item.get("recall", {}).get("wait_sec", item.get("wait_sec", 4.0)))
            for st, dur in (("question", 2.0), ("hold", wait_sec), ("answer_reveal", 2.5)):
                frames.append({"id": f"TPL-04_{idx:02d}_{st}", "template": "TPL-04", "state": st, "duration_sec": dur, "html": _wrap_html(width, height, self._fonts_root, render_tpl04(item, st, pol_uri or tpl01_bg, strip))})
        yt_wait = float(episode["your_turn"].get("wait_sec", 5.0))
        for st, dur in (("question", 2.5), ("hold", yt_wait), ("one_natural_reply", 3.5)):
            frames.append({"id": f"TPL-05_{st}", "template": "TPL-05", "state": st, "duration_sec": dur, "html": _wrap_html(width, height, self._fonts_root, _render_tpl05(episode["your_turn"], st, pov_uri, strip, ribbon))})
        frames.append({"id": "TPL-06", "template": "TPL-06", "state": "summary", "duration_sec": 6.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl06(episode, sum_uri, uris))})
        frames.append({"id": "TPL-07", "template": "TPL-07", "state": "closure", "duration_sec": 4.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl07_and_08(episode, end_uri, strip, uris.get("brand-the-corner-notebook", ""), "TPL-07"))})
        frames.append({"id": "TPL-08", "template": "TPL-08", "state": "end_screen", "duration_sec": 10.0, "html": _wrap_html(width, height, self._fonts_root, _render_tpl07_and_08(episode, end_uri, strip, uris.get("brand-the-corner-notebook", ""), "TPL-08", cover_uri))})
        pl_lines = episode["passive_listening"].get("lines") or [line for item in items for line in item.get("passive_listening", {}).get("lines", [])] or [{"speaker": "gemma", "text": items[0]["phrase"]}]
        for idx, line in enumerate(pl_lines, start=1):
            frames.append({"id": f"PL-01_{idx:02d}", "template": "PL-01", "state": line.get("speaker", "gemma"), "duration_sec": float(line.get("duration_sec", 3.0)), "html": _wrap_html(width, height, self._fonts_root, _render_pl01(episode, line, idx, len(pl_lines), assets_root, uris))})
        return frames


__all__ = ["Amn15PresentationBuilder"]
