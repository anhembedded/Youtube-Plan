"""Regression: a plate map of the US east coast printed `-80°E` on its longitude axis (video gulf-of-tonkin-1964 short/en S09, independent review QG-7 ERR-06, 2026-11-19; VK-72, VK-48)."""
from __future__ import annotations

import unittest
from unittest import mock

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import MapPlate

WINDOW = (-82.0, -72.0, 36.5, 41.5)


def drawn_labels(theme: Theme) -> list[str]:
    """Every text the plate hands to `draw_spaced` while drawing one frame of the Washington window."""
    seen: list[str] = []

    def spy(module):
        original = module.draw_spaced

        def wrapper(d, xy, text, *a, **k):
            seen.append(text)
            return original(d, xy, text, *a, **k)
        return mock.patch.object(module, "draw_spaced", wrapper)

    from vidkit.fx.impl import map_axes, map_marks, map_plate, map_relief
    ctx = make_ctx(theme)
    plate = MapPlate((0.0, 4.0), WINDOW, map_source=FakeMapSource(), title="Washington", graticule=True)
    with spy(map_plate), spy(map_relief), spy(map_marks), spy(map_axes):
        plate.draw(PillowCanvas((1080, 1920), (15, 18, 22)), 2.0, ctx)
    return seen


class TestMapAxisHemisphereRegression(unittest.TestCase):
    def test_regression_a_western_longitude_is_labelled_west_on_a_paper_plate(self):
        """Video gulf-of-tonkin-1964 S09 (QG-7 ERR-06, 2026-11-19): the axis of the Washington window read `-80°E`; it must read `80°W`, on the paper plate and on the dark relief chart alike."""
        for theme in (Theme(card_style="label"), Theme(card_style="label", map_style="dark")):
            with self.subTest(map_style=theme.map_style):
                labels = drawn_labels(theme)
                self.assertTrue(any(t.endswith("°W") for t in labels), labels)
                self.assertFalse(any(t.startswith("-") for t in labels), labels)


if __name__ == "__main__":
    unittest.main()
