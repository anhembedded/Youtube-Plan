"""Integration (needs ffmpeg): `video-scene --alpha` keeps the transparent background and `video-proxy` makes a smaller footage copy (VK-140)."""
import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project

REPO = Path(__file__).resolve().parents[4].parent


def _run(argv: list[str]) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        code = main(argv)
    return code, buf.getvalue()


def _probe(path: Path, entry: str) -> str:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", f"stream={entry}", "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True, check=True)
    return out.stdout.strip()


class TestVk140AlphaIntegration(unittest.TestCase):
    def _scene(self, tmp: str, *extra: str) -> tuple[int, str, Path]:
        root = write_project(Path(tmp) / "VP-999_a", {"scenes": [{"name": "SC-1", "source": "Test", "base": False, "layers": []}]})
        out = Path(tmp) / "out"
        code, text = _run(["video-scene", str(root), "SC-1", "--repo", str(REPO), "--draft-scale", "0.25", "--out", str(out), *extra])
        return code, text, out

    def test_vk140_png_sequence_has_a_clear_background(self):
        """VK-140: a scene with only a source line exports 10 PNG frames whose corner is fully transparent and whose text is not."""
        with tempfile.TemporaryDirectory() as tmp:
            code, text, out = self._scene(tmp, "--alpha", "png")
            self.assertEqual(code, 0, text)
            frames = sorted(next(p for p in out.iterdir() if p.is_dir()).glob("*.png"))
            self.assertEqual(len(frames), 10)
            img = Image.open(frames[0])
            self.assertEqual((img.mode, img.getpixel((2, 2))[3]), ("RGBA", 0))
            self.assertGreater(img.getchannel("A").getextrema()[1], 0)
            self.assertIn("transparent", text)

    def test_vk140_prores_file_has_an_alpha_pixel_format(self):
        """VK-140: the ProRes 4444 export is a `.mov` whose pixel format carries alpha (`yuva...`) and whose frame count is that of the scene."""
        with tempfile.TemporaryDirectory() as tmp:
            code, text, out = self._scene(tmp, "--alpha", "prores4444")
            self.assertEqual(code, 0, text)
            mov = next(out.glob("*.mov"))
            self.assertTrue(_probe(mov, "pix_fmt").startswith("yuva"))
            self.assertEqual(_probe(mov, "nb_frames"), "10")

    def test_vk140_without_alpha_the_background_stays_opaque(self):
        """VK-140: no `--alpha` still writes the usual opaque `.mkv` and no alpha file."""
        with tempfile.TemporaryDirectory() as tmp:
            code, text, out = self._scene(tmp)
            self.assertEqual(code, 0, text)
            self.assertTrue(list(out.glob("*.mkv")))
            self.assertFalse(list(out.glob("*alpha*")))

    def test_vk140_proxy_is_smaller_than_the_source_and_made_once(self):
        """VK-140: a 720p clip gets a 144 px all-intra proxy smaller than the source; a second run leaves it alone."""
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "clip.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=10", "-t", "2", "-c:v", "libx264", "-crf", "16", str(src)], check=True)
            code, text = _run(["video-proxy", str(src), "--height", "144", "--json"])
            self.assertEqual(code, 0, text)
            proxy = Path(tmp) / "proxy" / "clip_proxy.mp4"
            self.assertLess(proxy.stat().st_size, src.stat().st_size)
            self.assertEqual(_probe(proxy, "height"), "144")
            self.assertIn("made", text)
            self.assertIn("already up to date", _run(["video-proxy", str(src), "--height", "144"])[1])

    def test_vk140_bad_proxy_height_names_the_fix(self):
        """VK-140: an odd proxy height fails with a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "c.mp4"
            src.write_bytes(b"x")
            code, text = _run(["video-proxy", str(src), "--height", "145"])
            self.assertEqual(code, 1)
            self.assertIn("even", text)


if __name__ == "__main__":
    unittest.main()
