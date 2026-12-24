"""The name of every catalogue effect, next to its permanent `FX-nn` code (VK-149, D-205 section 3.2, owner Q-053).

A scene file may write `"fx": "micro-push"` or `"fx": "FX-01"`; both build the same layer. The table is the one place the names are declared; a test keeps it equal
to the "Tên" column of `docs/fx/README.md`.
"""
from __future__ import annotations

__all__ = ["FX_NAMES", "NAME_CLASH"]

FX_NAMES: tuple[tuple[str, str], ...] = (
    ("micro-push", "FX-01"), ("pan-and-tilt-reveal", "FX-02"), ("spotlight", "FX-03"), ("scale-bracket", "FX-04"), ("loupe-inset", "FX-05"),
    ("split-compare", "FX-06"), ("info-card", "FX-07"), ("map-journey", "FX-08"), ("question-card", "FX-09"), ("two-layer-card", "FX-10"),
    ("crossfade", "FX-11"), ("soft-open", "FX-12"), ("wipe", "FX-13"), ("subtitles", "FX-14"), ("timeline", "FX-15"),
    ("detail-grid", "FX-16"), ("footage-clip", "FX-17"), ("moving-tracks", "FX-18"), ("source-tag", "FX-19"), ("dateline", "FX-20"),
    ("end-card", "FX-21"), ("object-caption", "FX-22"), ("mini-map", "FX-23"), ("document-highlight", "FX-24"), ("artillery-flash", "FX-25"),
    ("night-grade", "FX-26"), ("sonar-rings", "FX-27"), ("cell-grid", "FX-28"), ("editorial-title", "FX-29"),
)

# Words that already name something in the `fx` key of a layer; no effect may take one.
NAME_CLASH: tuple[str, ...] = ("group", "adjust", "effect", "warp", "particles", "null",
                               "comic-panel", "comic-motion", "comic-bubble", "comic-sfx", "comic-manpu", "comic-fx",
                               "cinematic-fullbleed", "title-typography", "chapter-typography")
