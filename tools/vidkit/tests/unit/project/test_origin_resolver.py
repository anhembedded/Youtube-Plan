"""VK-178: where a plate comes from, read from the asset register and from its file name."""
from __future__ import annotations

import unittest

from vidkit.project import RegisterOriginResolver


class TestOriginResolver(unittest.TestCase):
    """VK-178 (OriginResolver)."""

    def test_vk178_the_register_row_names_the_origin(self):
        self.assertEqual(RegisterOriginResolver({"PL-401": "VF-11 `clip` (Public domain)"}).resolve("PL-401", None), "VF-11")
        self.assertEqual(RegisterOriginResolver({"PL-408": "from VA-24 and VA-11"}).resolve("PL-408", None), "VA-24")

    def test_vk178_the_file_name_is_read_when_the_register_has_none(self):
        resolver = RegisterOriginResolver({"PL-402": "In-house"})
        self.assertEqual(resolver.resolve("PL-402", "plates/PL-402_vf05-vertical.mp4"), "VF-05")
        self.assertEqual(resolver.resolve("PL-403", "C:\\x\\VA-7_photo.jpg"), "VA-07")

    def test_vk178_the_register_wins_over_the_file_name(self):
        self.assertEqual(RegisterOriginResolver({"PL-1": "VA-02"}).resolve("PL-1", "PL-1_vf09.mp4"), "VA-02")

    def test_vk178_a_plate_with_no_origin_is_none(self):
        self.assertIsNone(RegisterOriginResolver({"PL-400": "In-house"}).resolve("PL-400", "plates/PL-400_matte.png"))
        self.assertIsNone(RegisterOriginResolver({}).resolve("PL-400", None))

    def test_vk178_a_letter_after_the_number_keeps_the_picture(self):
        self.assertEqual(RegisterOriginResolver({"PL-1": "VA-04b crop"}).resolve("PL-1", None), "VA-04")

    def test_vk178_a_word_that_ends_in_va_is_not_an_origin(self):
        self.assertIsNone(RegisterOriginResolver({}).resolve("PL-1", "plates/lava-12.png"))


if __name__ == "__main__":
    unittest.main()
