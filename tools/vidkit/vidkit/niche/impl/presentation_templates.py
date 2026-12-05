"""HTML renderers for TPL-01..TPL-04 using Complete Artwork First (VK-173)."""
from __future__ import annotations

from typing import Any

from .presentation_theme import esc


def _torn_box_html(strip_uri: str, inner_html: str, style: str) -> str:
    bg_img = f"<img src='{strip_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:fill;z-index:0;'/>" if strip_uri else ""
    fallback = "" if strip_uri else "background:rgba(243,233,217,.94);border:2px solid #C7A057;"
    return f"<div style='{style}{fallback}'>{bg_img}<div style='position:relative;z-index:1;'>{inner_html}</div></div>"


def render_tpl01(pub: dict[str, Any], bg_uri: str, strip_uri: str, masthead_uri: str) -> str:
    """Render TPL-01 Episode Opening over Complete Artwork."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    mast = f"<img src='{masthead_uri}' style='height:74px;object-fit:contain;margin-bottom:8px;'/>" if masthead_uri else ""
    inner = (
        f"{mast}<div class='kalam' style='font-size:28px;color:#AC557E;'>{esc(pub['series_title'])} · Episode {int(pub['episode_number']):02d}</div>"
        f"<h1 class='fraunces' style='font-size:60px;line-height:1.08;margin-top:4px;'>{esc(pub['episode_title'])}</h1>"
        f"<div style='font-size:23px;color:#5C5462;margin-top:8px;'>{esc(pub['level_range'])} · Everyday Spoken English</div>"
    )
    box = _torn_box_html(strip_uri, inner, "position:absolute;left:6%;bottom:8%;width:58%;padding:42px 54px;")
    return f"<div style='position:relative;width:100%;height:100%;'>{bg}{box}</div>"


def _tpl02_variant_zones(item: dict[str, Any]) -> str:
    variant = item.get("note_variant", "visual_meaning")
    ba = item.get("before_after") if isinstance(item.get("before_after"), dict) else {}
    before_txt = ba.get("before_text", ba.get("before", "Before")) if variant == "before_after" else ""
    after_txt = ba.get("after_text", ba.get("after", "After")) if variant == "before_after" else ""
    note_txt = item.get("character_note") or item.get("margin_note") or item.get("usage_note", "")
    if isinstance(note_txt, dict):
        note_txt = note_txt.get("when_to_use", "")
    cal_html = ""
    if before_txt or after_txt:
        cal_html = (
            "<div style='position:absolute;left:5.5%;bottom:13.5%;width:21%;text-align:center;transform:rotate(-2deg);'>"
            "<div class='caveat' style='font-size:36px;color:#AC557E;'>BEFORE</div>"
            f"<div class='kalam' style='font-size:46px;margin-top:10px;white-space:pre-line;'>{esc(before_txt)}</div></div>"
            "<div style='position:absolute;left:34%;bottom:13.5%;width:22%;text-align:center;transform:rotate(1.5deg);'>"
            "<div class='caveat' style='font-size:36px;color:#70849E;'>AFTER</div>"
            f"<div class='kalam' style='font-size:46px;margin-top:10px;white-space:pre-line;'>{esc(after_txt)}</div></div>"
        )
    return (
        f"{cal_html}<div style='position:absolute;right:6.5%;bottom:13.5%;width:28%;transform:rotate(-2.2deg);'>"
        "<div class='caveat' style='font-size:32px;color:#AC557E;'>Gemma&#x27;s Margin Note</div>"
        f"<div class='caveat' style='font-size:40px;line-height:1.15;margin-top:4px;'>{esc(note_txt)}</div></div>"
    )


def render_tpl02(pub: dict[str, Any], item: dict[str, Any], idx: int, bg_uri: str, polaroid_uri: str) -> str:
    """Render TPL-02 Learning Notebook using Complete Artwork zones."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    photo = (
        f"<img src='{polaroid_uri}' style='position:absolute;right:8.7%;top:11.8%;width:23.8%;height:33.5%;"
        "object-fit:cover;transform:rotate(4.2deg);border-radius:3px;'/>"
        if polaroid_uri else ""
    )
    example = item.get("visual_example", "")
    caption = item.get("polaroid_caption") or (example.get("caption", "") if isinstance(example, dict) else example)
    phrase = esc(item.get("phrase_display", item["phrase"]))
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}{photo}"
        f"<div class='kalam' style='position:absolute;left:11%;top:6.6%;font-size:26px;transform:rotate(-7deg);'>{esc(pub['series_title'])}</div>"
        f"<div class='kalam' style='position:absolute;left:35.5%;top:6.2%;font-size:24px;transform:rotate(-4deg);'>EP. {int(pub['episode_number']):02d} · NOTE {idx:02d}</div>"
        "<div style='position:absolute;left:10%;top:21%;width:48%;'>"
        f"<h2 class='kalam' style='font-size:88px;line-height:1.12;white-space:pre-line;'>{phrase}</h2>"
        "<svg width='85%' height='16' viewBox='0 0 600 16' preserveAspectRatio='none' aria-hidden='true'><path d='M4 10 Q140 1 290 9 T590 6' fill='none' stroke='#AC557E' stroke-width='6' stroke-linecap='round'/></svg>"
        f"<div style='font-size:42px;font-weight:700;color:#3C3542;margin-top:10px;line-height:1.2;'>{esc(item['meaning_en'])}</div></div>"
        f"<div class='caveat' style='position:absolute;right:9%;top:49%;width:23%;text-align:center;font-size:30px;transform:rotate(4.2deg);'>{esc(caption)}</div>"
        f"{_tpl02_variant_zones(item)}</div>"
    )


def render_tpl03(item: dict[str, Any], state: str, bg_uri: str, strip_uri: str, ribbon_uri: str) -> str:
    """Render TPL-03 Listen Again (``pass_1_clean`` vs ``pass_2_transcript``)."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    label = "Pass 1 · Listen Clean" if state == "pass_1_clean" else "Pass 2 · Listen With Transcript"
    badge = _torn_box_html(ribbon_uri, f"<span class='kalam' style='font-size:26px;color:#29242D;'>{esc(label)}</span>", "position:absolute;top:5%;left:5%;padding:16px 34px;")
    if state == "pass_1_clean":
        return f"<div style='position:relative;width:100%;height:100%;'>{bg}{badge}</div>"
    inner = (
        f"<div class='kalam' style='font-size:40px;color:#29242D;'>{esc(item['phrase'])}</div>"
        f"<div style='font-size:25px;color:#5C5462;margin-top:4px;'>{esc(item.get('replay', {}).get('line_text', item['meaning_en']))}</div>"
    )
    bar = _torn_box_html(strip_uri, inner, "position:absolute;left:7%;right:7%;bottom:6%;padding:30px 46px;")
    return f"<div style='position:relative;width:100%;height:100%;'>{bg}{badge}{bar}</div>"


def render_tpl04(item: dict[str, Any], state: str, bg_uri: str, strip_uri: str) -> str:
    """Render TPL-04 Comic Recall (``question`` -> ``hold`` -> ``answer_reveal``)."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    prompt = item.get("recall", {}).get("prompt") or item.get("recall_prompt") or f"How do you say: {item['meaning_en']}?"
    body = esc(prompt) if state != "answer_reveal" else esc(item["phrase"])
    label = "Comic Recall" if state == "question" else ("Think & Say It Out Loud..." if state == "hold" else "Natural Phrase")
    inner = f"<div class='kalam' style='font-size:24px;color:#AC557E;'>{esc(label)}</div><div class='kalam' style='font-size:42px;margin-top:4px;'>{body}</div>"
    bar = _torn_box_html(strip_uri, inner, "position:absolute;left:7%;right:7%;bottom:6%;padding:30px 46px;")
    return f"<div style='position:relative;width:100%;height:100%;'>{bg}{bar}</div>"


__all__ = ["render_tpl01", "render_tpl02", "render_tpl03", "render_tpl04"]
