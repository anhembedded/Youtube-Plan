"""Renders one demo frame per map gap of EPIC-018H (descent, several tracks and zones, glass look, readable labels, chart tone) into this folder.

Run from `tools/vidkit`: `python demos/map_gaps/render_map_gaps.py`. Needs the Natural Earth files in `cache/natural_earth` (or a network to fetch them).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from vidkit.assets import CachedNaturalEarthSource, FileFontSource
from vidkit.core import Ctx, Picture, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import ChartTone, GlassMapStyle, MapPlate
from vidkit.project import ConsoleReporter

OUT = Path(__file__).parent
SIZE = (1920, 1080)
TONKIN = (104.0, 112.0, 15.5, 22.5)
WIDE = (88.0, 128.0, -8.0, 32.0)
PLACES = [{"name": "Hà Nội", "lon": 105.85, "lat": 21.03, "side": "l"}, {"name": "Vinh", "lon": 105.69, "lat": 18.67, "side": "l"},
          {"name": "Đà Nẵng", "lon": 108.2, "lat": 16.05, "side": "l"}, {"name": "Hải Nam", "lon": 109.8, "lat": 19.2, "side": "l"},
          {"name": "VỊNH BẮC BỘ", "lon": 107.4, "lat": 19.9, "tier": "sea"}]


def ctx() -> Ctx:
    fonts = FileFontSource("BeVietnamPro", fonts={"serif": "SourceSerif4-Regular.ttf", "serif_semibold": "SourceSerif4-Semibold.ttf", "serif_italic": "SourceSerif4-It.ttf",
                                                  "sans": "BeVietnamPro-Regular.ttf", "sans_bold": "BeVietnamPro-Bold.ttf"})
    return Ctx(Theme(map_style="glass", card_style="label", panel_opacity=1.0), fonts, ConsoleReporter(), PillowTextRenderer())


def save(plate: MapPlate, name: str, t: float, c: Ctx) -> None:
    canvas = PillowCanvas(SIZE, (6, 8, 10))
    plate.draw(canvas, t, c)
    canvas.image.convert("RGB").save(OUT / name, quality=88)


def main() -> None:
    c, src, glass = ctx(), CachedNaturalEarthSource(cache_dir=Path(__file__).resolve().parents[2] / "cache" / "natural_earth"), GlassMapStyle()
    span = (0.0, 8.0)
    descent = MapPlate(span, TONKIN, map_source=src, fill=True, descend_from=WIDE, style=glass, places=PLACES, subtitle_top=0.76, label_scale=1.5, tilt=False,
                       fig="", title="", footer="", border_policy="dashed")
    save(descent, "1a_descent_start.jpg", 0.9, c)
    save(descent, "1b_descent_mid.jpg", 4.0, c)
    save(descent, "1c_descent_end.jpg", 7.2, c)
    few = [PLACES[2], PLACES[3]]
    arcs = MapPlate(span, TONKIN, map_source=src, fill=True, style=glass, places=few, label_scale=1.5, subtitle_top=0.76, tilt=False, route_span=(0.5, 3.5), fig="", title="",
                    tracks=[{"points": [[107.4, 20.2], [105.0, 21.4]], "label": "Radio · Aug 2", "bend": 0.2},
                            {"points": [[111.4, 16.4], [109.4, 17.5]], "label": "MADDOX track", "bend": 0.25},
                            {"points": [[105.6, 17.0], [106.6, 18.2], [107.6, 19.2]], "kind": "line"},
                            {"points": [[106.2, 16.4], [107.2, 17.6], [108.2, 18.4]], "kind": "line"}],
                    zones=[{"lon": 106.6, "lat": 19.9, "radius_km": 70, "label": "ZONE A"}, {"lon": 108.9, "lat": 19.0, "radius_km": 50, "label": "ZONE B"}])
    save(arcs, "2_two_arcs_flights_zones.jpg", 6.0, c)
    tilted = MapPlate(span, TONKIN, map_source=src, style=glass, places=PLACES, label_scale=1.5, subtitle_top=0.76, fig="TACTICAL GLASS", title="Gulf of Tonkin",
                      subtitle="Schematic · Natural Earth", border_policy="dashed", tracks=[{"points": [[107.6, 19.8], [105.4, 21.0]], "label": "Schematic link"}])
    save(tilted, "3_glass_tilt_bevel_bloom.jpg", 6.0, c)
    flat = MapPlate(span, TONKIN, map_source=src, style=glass, places=PLACES, label_scale=1.0, subtitle_top=None, tilt=False, border_policy="dashed")
    save(flat, "4a_labels_default.jpg", 6.0, c)
    save(MapPlate(span, TONKIN, map_source=src, style=glass, places=PLACES, label_scale=1.7, subtitle_top=0.76, tilt=False, border_policy="dashed"), "4b_labels_phone_above_subtitles.jpg", 6.0, c)
    chart = Image.new("RGBA", (1600, 900), (248, 246, 240, 255))
    d = ImageDraw.Draw(chart)
    for i in range(12):
        d.line((0, 80 + i * 70, 1600, 60 + i * 70), fill=(60, 60, 60, 255), width=2)
    d.text((700, 400), "Lt Tu Killed", fill=(0, 0, 0, 255), font=c.fonts.load_role("serif_semibold", 40))
    d.text((200, 160), "DD-731 MADDOX  18:45", fill=(0, 0, 0, 255), font=c.fonts.load_role("serif_semibold", 40))
    pic = Picture(chart, (248, 246, 240))
    chart.convert("RGB").save(OUT / "5a_printed_chart_source.jpg", quality=88)
    ChartTone("night", cover=[(0.42, 0.40, 0.62, 0.52)]).apply(pic).image.convert("RGB").save(OUT / "5b_chart_night_with_cover.jpg", quality=88)
    ChartTone("dim", dim=0.4).apply(pic).image.convert("RGB").save(OUT / "5c_chart_dim.jpg", quality=88)


if __name__ == "__main__":
    main()
