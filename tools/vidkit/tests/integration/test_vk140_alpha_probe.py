"""Integration (needs ffmpeg): the alpha probe tells a ProRes 4444 file from a plain one (VK-140, D-200)."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from vidkit.media import FfprobeAlphaProbe


class TestVk140AlphaProbe(unittest.TestCase):
    def test_vk140_alpha_probe_says_no_for_an_opaque_video(self):
        """VK-140: a plain H.264 file has no alpha; a ProRes 4444 file has (needs ffmpeg)."""
        with tempfile.TemporaryDirectory() as tmp:
            plain, alpha = Path(tmp) / "a.mp4", Path(tmp) / "b.mov"
            base = ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=red:s=64x64:d=0.2:r=10"]
            subprocess.run([*base, "-pix_fmt", "yuv420p", str(plain)], check=True)
            subprocess.run([*base, "-vf", "format=yuva444p10le", "-c:v", "prores_ks", "-profile:v", "4444", str(alpha)], check=True)
            probe = FfprobeAlphaProbe()
            self.assertFalse(probe.has_alpha(plain))
            self.assertTrue(probe.has_alpha(alpha))


if __name__ == "__main__":
    unittest.main()
