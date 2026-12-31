"""Unit tests for the zone boxes of the ffmpeg command and the frame rate read from a 1 fps file (VK-179, VK-182)."""
from __future__ import annotations

import unittest
from pathlib import Path

from vidkit.core import Composition
from vidkit.media import EncodeProfile, FfmpegCommandBuilder
from vidkit.media.impl.ffprobe_probe import FfprobeProbe


def _filters(builder: FfmpegCommandBuilder) -> str:
    cmd = builder.build("ffmpeg", Composition(1080, 1920, 30, 2.0), None, Path("o.mkv"), EncodeProfile.sample())
    return cmd[cmd.index("-vf") + 1]


class TestZoneBoxes(unittest.TestCase):
    def test_vk182_no_zone_leaves_the_filter_as_it_was(self):
        """VK-182: with no zone the video filter is the channel's own, so a delivery is byte for byte as before."""
        self.assertEqual(_filters(FfmpegCommandBuilder()), "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv")

    def test_vk182_each_zone_is_one_translucent_box_drawn_before_the_colour_conversion(self):
        """VK-182: every zone is a `drawbox` of red you can see through, ahead of `scale`."""
        got = _filters(FfmpegCommandBuilder(zones=((0, 0, 1080, 288), (0, 1421, 1080, 499))))
        self.assertTrue(got.startswith("drawbox=x=0:y=0:w=1080:h=288:color=red@0.28:t=fill,drawbox=x=0:y=1421:w=1080:h=499:color=red@0.28:t=fill,scale="), got)

    def test_vk182_a_zone_with_no_size_is_refused(self):
        """VK-182: a width or a height of 0 or less is a programming error, not a silent no-op."""
        with self.assertRaises(ValueError):
            FfmpegCommandBuilder(zones=((0, 0, 0, 10),))


class TestFrameRate(unittest.TestCase):
    def test_vk179_the_average_rate_wins_when_the_reported_rate_is_a_multiple_of_it(self):
        """VK-179: a file of 1 frame a second reports `r_frame_rate` 2/1 and `avg_frame_rate` 1/1; the real rate is 1."""
        self.assertEqual(FfprobeProbe._fps({"r_frame_rate": "2/1", "avg_frame_rate": "1/1"}), 1.0)

    def test_vk179_a_normal_file_keeps_its_reported_rate(self):
        """VK-179: 30 fps, 29.97 fps, a variable-rate average a little off, and an unknown average all keep `r_frame_rate`."""
        for avg in ("30/1", "29/1", "0/0", None, "x"):
            got = FfprobeProbe._fps({"r_frame_rate": "30/1", **({} if avg is None else {"avg_frame_rate": avg})})
            self.assertEqual(got, 30.0, avg)
        self.assertAlmostEqual(FfprobeProbe._fps({"r_frame_rate": "30000/1001", "avg_frame_rate": "30000/1001"}), 29.97, places=2)


if __name__ == "__main__":
    unittest.main()
