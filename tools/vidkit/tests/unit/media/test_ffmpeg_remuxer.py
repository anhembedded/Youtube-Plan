"""Unit tests for FfmpegRemuxer (VK-85)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from vidkit.core import SubtitleTrack
from vidkit.media import FfmpegRemuxer, MediaError, ToolNotFound


class TestFfmpegRemuxer(unittest.TestCase):
    """Tests for VK-85 FfmpegRemuxer."""

    def test_vk85_command_copies_video_and_encodes_aac(self) -> None:
        cmd = FfmpegRemuxer.command("ffmpeg", Path("a.mkv"), Path("mix.wav"), Path("b.mkv"), 2.0)
        self.assertIn("-c:v", cmd)
        self.assertEqual(cmd[cmd.index("-c:v") + 1], "copy")
        self.assertEqual(cmd[cmd.index("-c:a") + 1], "aac")
        self.assertEqual((cmd[-1], cmd[cmd.index("-t") + 1]), ("b.mkv", "2"))
        self.assertFalse({"-shortest", "-movflags", "-c:s"} & set(cmd))

    def test_remux_takes_the_new_track_with_the_flags_of_the_encoder(self) -> None:
        """VK-103: the old track is not copied; the new SRT is mapped with its codec, language and disposition."""
        track = SubtitleTrack(Path("n.srt"), "eng", "English", True)
        cmd = FfmpegRemuxer.command("ffmpeg", Path("a.mkv"), Path("mix.wav"), Path("b.mkv"), 2.0, track)
        self.assertEqual([cmd[i + 1] for i, part in enumerate(cmd) if part == "-map"], ["0:v:0", "1:a:0", "2:s:0"])
        self.assertEqual((cmd[cmd.index("-c:s") + 1], cmd[cmd.index("-disposition:s:0") + 1], cmd[cmd.index("-default_mode") + 1]), ("srt", "default", "passthrough"))

    def test_vk85_missing_ffmpeg_raises_tool_not_found(self) -> None:
        with patch("shutil.which", return_value=None):
            with self.assertRaises(ToolNotFound):
                FfmpegRemuxer().remux_audio(Path("a.mkv"), Path("mix.wav"), Path("b.mkv"), 2.0)

    def test_vk85_in_place_remux_uses_temp_file_and_replaces(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "out.mp4"
            p.write_bytes(b"old")
            aud = Path(tmp) / "mix.wav"
            aud.write_bytes(b"wav")
            seen_targets: list[Path] = []

            def fake_run(cmd, capture_output=True, text=True):
                target = Path(cmd[-1])
                seen_targets.append(target)
                target.write_bytes(b"new-remuxed")

                class R:
                    returncode = 0
                    stderr = ""
                return R()

            with patch("shutil.which", return_value="ffmpeg"), patch("subprocess.run", side_effect=fake_run):
                FfmpegRemuxer().remux_audio(p, aud, p, 2.0)

            self.assertEqual(p.read_bytes(), b"new-remuxed")
            self.assertNotEqual(seen_targets[0], p)
            self.assertFalse(seen_targets[0].exists())

    def test_vk85_nonzero_exit_raises_media_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src, aud, dst = Path(tmp) / "a.mp4", Path(tmp) / "mix.wav", Path(tmp) / "b.mp4"

            class R:
                returncode = 1
                stderr = "bad stream"

            with patch("shutil.which", return_value="ffmpeg"), patch("subprocess.run", return_value=R()):
                with self.assertRaises(MediaError):
                    FfmpegRemuxer().remux_audio(src, aud, dst, 2.0)


if __name__ == "__main__":
    unittest.main()
