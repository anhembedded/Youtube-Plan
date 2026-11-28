"""Unit tests for typographic roles and RoleFontSource (VK-68)."""
from __future__ import annotations

import unittest
from PIL import ImageFont

from vidkit.core import FONT_ROLES, FontSource, RoleFontSource


class _FakeRoleFontSource(RoleFontSource):
    def load_role(self, role: str, size: int):
        return ImageFont.load_default(size)


class _LegacyFontSource(FontSource):
    def __init__(self) -> None:
        self.calls: list[tuple[int, bool]] = []

    def load(self, size: int, bold: bool = False):
        self.calls.append((size, bold))
        return ImageFont.load_default(size)


class _TrackingRoleFontSource(RoleFontSource):
    def __init__(self) -> None:
        self.role_calls: list[tuple[str, int]] = []

    def load_role(self, role: str, size: int):
        self.role_calls.append((role, size))
        return ImageFont.load_default(size)


class TestFontRolesUnit(unittest.TestCase):
    def test_font_roles_tuple_contains_standard_six_roles(self):
        self.assertEqual(FONT_ROLES, ("sans", "sans_bold", "serif", "serif_semibold", "serif_italic", "display"))

    def test_font_source_load_role_delegates_to_load_with_bold_mapping(self):
        src = _LegacyFontSource()
        src.load_role("sans", 20)
        src.load_role("sans_bold", 22)
        src.load_role("serif", 24)
        src.load_role("serif_semibold", 26)
        src.load_role("serif_italic", 28)
        src.load_role("display", 32)
        self.assertEqual(src.calls, [(20, False), (22, True), (24, False), (26, True), (28, False), (32, True)])

    def test_role_font_source_load_delegates_to_load_role(self):
        src = _TrackingRoleFontSource()
        src.load(18, bold=False)
        src.load(32, bold=True)
        self.assertEqual(src.role_calls, [("sans", 18), ("sans_bold", 32)])

    def test_role_font_source_abstract_methods(self):
        self.assertEqual(sorted(RoleFontSource.__abstractmethods__), ["load_role"])

    def test_role_font_source_handles_both_roles_and_legacy_load(self):
        fake = _FakeRoleFontSource()
        self.assertEqual(fake.load_role("serif", 24).size, 24)
        self.assertEqual(fake.load(20, bold=True).size, 20)
