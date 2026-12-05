"""HTML renderers for TPL-01..TPL-04 (VK-173)."""
from __future__ import annotations

from typing import Any

from .presentation_theme import esc


def _variant_detail_html(item: dict[str, Any]) -> str:
    variant = item.get("note_variant", "visual_meaning")
    if variant == "before_after" and isinstance(item.get("before_after"), dict):
        ba = item["before_after"]
        return (
            "<div style='display:flex;gap:18px;margin-top:18px;'>"
            f"<div class='torn-card' style='flex:1;padding:16px 20px;background:#EAE0CE;'>"
            f"<div style='font-size:18px;color:#5C5462;'>BEFORE</div><div class='kalam' style='font-size:28px;'>{esc(ba.get('before',''))}</div></div>"
            f"<div class='torn-card' style='flex:1;padding:16px 20px;border-color:#AC557E;'>"
            f"<div style='font-size:18px;color:#AC557E;'>AFTER</div><div class='kalam' style='font-size:28px;'>{esc(ba.get('after',''))}</div></div></div>"
        )
    if variant == "mini_dialogue" and isinstance(item.get("mini_dialogue"), list):
        lines = "".join(
            f"<div style='margin:6px 0;font-size:24px;'><strong>{esc(ln.get('speaker',''))}:</strong> {esc(ln.get('line',''))}</div>"
            for ln in item["mini_dialogue"][:3]
        )
        return f"<div class='torn-card' style='padding:14px 20px;margin-top:16px;'>{lines}</div>"
    if variant == "context_comparison" and isinstance(item.get("context_comparison"), dict):
        cc = item["context_comparison"]
        return (
            f"<div class='torn-card' style='padding:14px 20px;margin-top:16px;font-size:24px;'>"
            f"<strong>{esc(cc.get('left_label','A'))}:</strong> {esc(cc.get('left_text',''))}<br>"
            f"<strong>{esc(cc.get('right_label','B'))}:</strong> {esc(cc.get('right_text',''))}</div>"
        )
    if variant == "sentence_pattern" and isinstance(item.get("sentence_pattern"), dict):
        sp = item["sentence_pattern"]
        return f"<div class='torn-card kalam' style='padding:14px 20px;margin-top:16px;font-size:28px;color:#AC557E;'>{esc(sp.get('pattern',''))}</div>"
    if variant == "usage_note" and item.get("usage_note"):
        return f"<div class='torn-card' style='padding:14px 20px;margin-top:16px;font-size:23px;'>{esc(item['usage_note'])}</div>"
    ex = item.get("visual_example", "")
    return f"<div style='margin-top:16px;font-size:24px;color:#5C5462;'>{esc(ex)}</div>" if ex else ""


def render_tpl01(pub: dict[str, Any], bg_uri: str, masthead_uri: str) -> str:
    """Render TPL-01 Episode Opening."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    mast = f"<img src='{masthead_uri}' style='height:84px;object-fit:contain;margin-bottom:14px;'/>" if masthead_uri else ""
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        "<div style='position:absolute;left:7%;bottom:11%;max-width:62%;padding:30px 36px;' class='torn-card'>"
        f"{mast}<div class='kalam' style='font-size:28px;color:#AC557E;'>{esc(pub['series_title'])} · Episode {int(pub['episode_number']):02d}</div>"
        f"<h1 class='fraunces' style='font-size:66px;line-height:1.08;margin-top:6px;'>{esc(pub['episode_title'])}</h1>"
        f"<div style='font-size:24px;color:#5C5462;margin-top:10px;'>{esc(pub['level_range'])} · Everyday Spoken English</div></div></div>"
    )


def render_tpl02(item: dict[str, Any], idx: int, bg_uri: str) -> str:
    """Render TPL-02 Learning Notebook supporting all 6 ``note_variant`` modes."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.22;'/>" if bg_uri else ""
    detail = _variant_detail_html(item)
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        "<div style='position:absolute;inset:9% 7%;padding:34px 42px;' class='torn-card'>"
        f"<div class='kalam' style='font-size:24px;color:#AC557E;'>Phrase {idx:02d} · {esc(item.get('note_variant','visual_meaning'))}</div>"
        f"<h2 class='kalam' style='font-size:64px;line-height:1.12;margin:10px 0;background:linear-gradient(transparent 58%,rgba(199,160,87,.42) 58%);display:inline-block;padding:0 10px;'>{esc(item['phrase'])}</h2>"
        f"<div style='font-size:34px;font-weight:700;color:#29242D;margin-top:8px;'>{esc(item['meaning_en'])}</div>"
        f"{detail}</div></div>"
    )


def render_tpl03(item: dict[str, Any], state: str, bg_uri: str) -> str:
    """Render TPL-03 Listen Again (``pass_1_clean`` vs ``pass_2_transcript``)."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    label = "Pass 1 · Listen Without Text" if state == "pass_1_clean" else "Pass 2 · Listen With Transcript"
    transcript = "" if state == "pass_1_clean" else (
        "<div class='torn-card' style='position:absolute;left:7%;right:7%;bottom:9%;padding:24px 32px;'>"
        f"<div class='kalam' style='font-size:40px;color:#29242D;'>{esc(item['phrase'])}</div>"
        f"<div style='font-size:26px;color:#5C5462;margin-top:4px;'>{esc(item.get('visual_example', item['meaning_en']))}</div></div>"
    )
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        f"<div class='torn-card kalam' style='position:absolute;top:7%;left:7%;padding:10px 22px;font-size:26px;color:#AC557E;'>{esc(label)}</div>"
        f"{transcript}</div>"
    )


def render_tpl04(item: dict[str, Any], state: str, bg_uri: str) -> str:
    """Render TPL-04 Comic Recall (``question`` -> ``hold`` -> ``answer_reveal``)."""
    bg = f"<img src='{bg_uri}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'/>" if bg_uri else ""
    prompt = item.get("recall_prompt") or f"How do you say: {item['meaning_en']}?"
    body = esc(prompt) if state != "answer_reveal" else esc(item["phrase"])
    badge = "Comic Recall" if state == "question" else ("Think & Say It Out Loud..." if state == "hold" else "Natural Phrase")
    return (
        f"<div style='position:relative;width:100%;height:100%;'>{bg}"
        "<div class='torn-card' style='position:absolute;left:7%;right:7%;bottom:9%;padding:24px 32px;'>"
        f"<div class='kalam' style='font-size:24px;color:#AC557E;'>{esc(badge)}</div>"
        f"<div class='kalam' style='font-size:44px;margin-top:6px;'>{body}</div></div></div>"
    )


__all__ = ["render_tpl01", "render_tpl02", "render_tpl03", "render_tpl04"]
