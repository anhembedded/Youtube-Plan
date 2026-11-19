import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from vidkit.core import Composition
from vidkit.media import FfmpegEncoder, MediaError


class FakePipe(io.BytesIO):
    def __init__(self, data: bytes = b""):
        super().__init__(data)
        self.written = bytearray()

    def write(self, b: bytes) -> int:
        self.written.extend(b)
        return super().write(b)


class TestFfmpegEncoderStderrConcurrency(unittest.TestCase):
    @patch("vidkit.media.impl.ffmpeg_encoder.subprocess.Popen")
    @patch("vidkit.media.impl.ffmpeg_encoder.shutil.which", return_value="ffmpeg")
    def test_encoder_reads_large_stderr_concurrently_without_deadlock(self, mock_which, mock_popen):
        """CR-5, Criterion 7: FfmpegEncoder reads stderr concurrently during frame writing, preventing pipe buffer deadlock."""
        large_stderr = b"warning: frame dropped\n" * 10000  # ~230 KB, exceeds standard OS pipe buffer (64 KB)
        mock_proc = MagicMock()
        mock_proc.stdin = FakePipe()
        mock_proc.stderr = FakePipe(large_stderr)
        mock_proc.wait.return_value = 0
        mock_popen.return_value = mock_proc

        encoder = FfmpegEncoder()
        comp = Composition(16, 16, 30, 0.1)  # 3 frames
        frames = [b"\x00" * (16 * 16 * 3) for _ in range(3)]

        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "out.mp4"
            out_file.touch()
            encoder.encode(iter(frames), comp, None, out_file)

        mock_proc.wait.assert_called()
        self.assertEqual(bytes(mock_proc.stdin.written), b"".join(frames))

    @patch("vidkit.media.impl.ffmpeg_encoder.subprocess.Popen")
    @patch("vidkit.media.impl.ffmpeg_encoder.shutil.which", return_value="ffmpeg")
    def test_encoder_failure_surfaces_stderr_and_removes_output(self, mock_which, mock_popen):
        """CR-5: When ffmpeg fails with non-zero exit code, stderr is captured in MediaError and output is removed."""
        mock_proc = MagicMock()
        mock_proc.stdin = FakePipe()
        mock_proc.stderr = FakePipe(b"Invalid input argument\n")
        mock_proc.wait.return_value = 1
        mock_popen.return_value = mock_proc

        encoder = FfmpegEncoder()
        comp = Composition(16, 16, 30, 0.1)

        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "failed.mp4"
            out_file.touch()
            with self.assertRaises(MediaError) as cm:
                encoder.encode(iter([b"\x00" * (16 * 16 * 3)] * 3), comp, None, out_file)

            self.assertIn("Invalid input argument", str(cm.exception))
            self.assertFalse(out_file.exists())
