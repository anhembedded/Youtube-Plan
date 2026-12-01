"""Module test: the labels and layout `video-frame --sheet` gives its tiles (D-191 3.1, VK-106)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

from PIL import Image

from vidkit.project.impl import video_frame_cli as cli
from vidkit.project.models.options import FrameOptions


class _Spy:
    calls: list = []

    def __init__(self, grabber, tile, columns, per_sheet, reporter=None):
        _Spy.calls.append(dict(tile=tile, columns=columns, per_sheet=per_sheet))

    def tile(self, frames, out):
        _Spy.calls[-1]["labels"] = [label for label, _ in frames]
        return NS(pages=())


class TestSheetLabels(unittest.TestCase):
    def _built(self, size=(8, 16)):
        scene = NS(composition=NS(fps=10), scene_names=("SC-1", "SC-2"), slots=(NS(start=0, frames=10), NS(start=10, frames=10)), frame=lambda t, ctx: Image.new("RGB", size))
        return NS(scene=scene)

    def _sheet(self, options, times):
        _Spy.calls = []
        cmd = cli.StandardFrameCommand(None, None, mock.Mock())
        with mock.patch.object(cli, "GridSheetMaker", _Spy), tempfile.TemporaryDirectory() as d:
            cmd._sheet(options, self._built(), None, times, Path(d))
        return _Spy.calls[0]

    def test_each_tile_is_labelled_with_its_second_and_scene(self):
        """VK-106: a tile reads `<second>s <scene>`; a tall frame gets 4 columns and the whole stretch is one page."""
        call = self._sheet(FrameOptions(Path("p"), sheet=True), [0.5, 1.0, 1.5])
        self.assertEqual(call["labels"], ["0.5s SC-1", "1.0s SC-2", "1.5s SC-2"])
        self.assertEqual((call["columns"], call["per_sheet"]), (4, 3))

    def test_a_join_is_one_row_and_close_seconds_get_two_decimals(self):
        """VK-106: `--join` puts all its tiles in one row; seconds that would collide at one decimal are written with two."""
        call = self._sheet(FrameOptions(Path("p"), join="SC-1", sheet=True), [1.0, 1.03, 1.07])
        self.assertEqual(call["columns"], 3)
        self.assertEqual(call["labels"], ["1.00s SC-2", "1.03s SC-2", "1.07s SC-2"])


if __name__ == "__main__":
    unittest.main()
