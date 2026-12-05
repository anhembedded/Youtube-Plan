"""Shared ZUP-01 CSS tokens, fonts, and strict asset URI helpers for AMN-15 templates."""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from vidkit.core import VidkitError


def esc(text: Any) -> str:
    """Escape text safely for HTML templates."""
    return html.escape(str(text or ""), quote=True)


def font_face_css(fonts_root: Path) -> str:
    """Return ``@font-face`` CSS declarations for the 4 official ZUP-01 fonts."""
    kalam = (fonts_root / "Kalam-Bold.ttf").resolve().as_uri()
    caveat = (fonts_root / "Caveat-Variable.ttf").resolve().as_uri()
    nunito = (fonts_root / "NunitoSans-Variable.ttf").resolve().as_uri()
    fraunces = (fonts_root / "Fraunces-Variable.ttf").resolve().as_uri()
    return (
        f"@font-face{{font-family:'Kalam';src:url('{kalam}') format('truetype');font-weight:700;}}\n"
        f"@font-face{{font-family:'Caveat';src:url('{caveat}') format('truetype');font-weight:400 700;}}\n"
        f"@font-face{{font-family:'Nunito Sans';src:url('{nunito}') format('truetype');font-weight:400 800;}}\n"
        f"@font-face{{font-family:'Fraunces';src:url('{fraunces}') format('truetype');font-weight:400 700;}}"
    )


def base_page_css(width: int, height: int, fonts_root: Path) -> str:
    """Return base ZUP-01 CSS with viewport dimensions and paper palette."""
    faces = font_face_css(fonts_root)
    return (
        f"{faces}\n"
        ":root{--paper:#F3E9D9;--paper-alt:#EAE0CE;--ink:#29242D;--ink-muted:#5C5462;"
        "--rose:#AC557E;--lavender:#9580A9;--slate:#70849E;--gold:#C7A057;}\n"
        "*{box-sizing:border-box;margin:0;padding:0;}\n"
        f"html,body{{width:{width}px;height:{height}px;overflow:hidden;position:relative;"
        "background:var(--paper);color:var(--ink);font-family:'Nunito Sans',sans-serif;}}\n"
        ".paper-bg{background-color:var(--paper);"
        "background-image:radial-gradient(rgba(41,36,45,.045) 1px,transparent 1px);background-size:18px 18px;}\n"
        ".kalam{font-family:'Kalam',cursive;font-weight:700;}\n"
        ".caveat{font-family:'Caveat',cursive;font-weight:700;}\n"
        ".fraunces{font-family:'Fraunces',serif;font-weight:700;}"
    )


def resolve_uri(assets_root: Path, rel_or_abs: str) -> str:
    """Resolve an asset path relative to ``assets_root`` into a ``file://`` URI."""
    candidate = Path(rel_or_abs)
    target = candidate if candidate.is_absolute() else (assets_root / rel_or_abs)
    return target.resolve().as_uri()


def require_asset_uri(assets_root: Path, rel_or_abs: str | None, label: str, strict: bool) -> str:
    """Resolve ``rel_or_abs`` and fail with ``VidkitError`` in strict mode if missing."""
    if not rel_or_abs:
        if strict:
            raise VidkitError(f"Missing required production asset '{label}'. Fix: provide '{label}' or pass --debug-fallback.")
        return ""
    candidate = Path(rel_or_abs)
    target = candidate if candidate.is_absolute() else (assets_root / rel_or_abs)
    if strict and not target.exists():
        raise VidkitError(f"Required asset '{label}' not found at {target}. Fix: check path in episode-learning.json.")
    return target.resolve().as_uri() if target.exists() else ""


def load_manifest_uris(presentation_assets_dir: Path) -> dict[str, str]:
    """Load ``manifest.json`` entries from ``presentation_assets_dir`` as ``file://`` URIs."""
    manifest_path = presentation_assets_dir / "manifest.json"
    if not manifest_path.exists():
        return {}
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    uris: dict[str, str] = {}
    for entry in data.get("assets", []):
        asset_id = entry.get("id")
        rel_path = entry.get("file") or entry.get("path")
        if asset_id and rel_path:
            asset_file = presentation_assets_dir / str(rel_path)
            if asset_file.exists():
                uris[str(asset_id)] = asset_file.resolve().as_uri()
    return uris


__all__ = ["base_page_css", "esc", "font_face_css", "load_manifest_uris", "require_asset_uri", "resolve_uri"]
