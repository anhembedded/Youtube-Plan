"""VK-135: the Lucas-Kanade tracker follows a known path, flags a cut, refuses a flat box and names the fix when OpenCV is missing."""
import math
import tempfile
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.media import LucasKanadeTracker

try:
    import cv2
    import numpy as np
except ImportError:       # the optional `motion` extra (D-116)
    cv2 = None


def write_clip(path: Path, frames: int, cut_at: int | None = None) -> list[tuple[float, float]]:
    """A noise patch moving on a smooth background; returns the true centre of the patch in each frame."""
    rng = np.random.default_rng(3)
    patch = cv2.GaussianBlur(rng.integers(0, 255, (60, 60, 3), dtype=np.uint8), (3, 3), 0)
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), 10, (320, 240))
    truth = []
    for i in range(frames):
        frame = np.full((240, 320, 3), 90 if cut_at is None or i < cut_at else 200, np.uint8)
        x, y = 100 + 3 * i, 90 + int(10 * math.sin(i / 5))
        frame[y - 30:y + 30, x - 30:x + 30] = patch
        writer.write(frame)
        truth.append((float(x), float(y)))
    writer.release()
    return truth


@unittest.skipIf(cv2 is None, "the `motion` extra (opencv-python-headless, numpy) is not installed")
class TestVk135Tracker(unittest.TestCase):
    def test_vk135_follows_a_known_path_within_half_a_percent_of_the_width(self):
        """VK-135: a patch moving 3 px a frame is followed with a mean error under 0.5% of the frame width (1.6 px of 320) and never lost."""
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "c.avi"
            truth = write_clip(clip, 30)
            r = LucasKanadeTracker().track(clip, (70, 60, 130, 120))
            err = [math.hypot(s[1] - g[0], s[2] - g[1]) for s, g in zip(r.samples, truth)]
            self.assertLess(sum(err) / len(err), 0.005 * 320)
            self.assertEqual((len(r.samples), r.lost), (30, ()))

    def test_vk135_a_cut_ends_the_path_and_is_flagged(self):
        """VK-135: a sudden change of the whole picture ends the path at that second and lists it as lost."""
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "c.avi"
            write_clip(clip, 20, cut_at=10)
            r = LucasKanadeTracker().track(clip, (70, 60, 130, 120))
            self.assertEqual(len(r.samples), 10)
            self.assertAlmostEqual(r.lost[0], 1.0, places=2)

    def test_vk135_a_flat_box_is_refused_with_a_fix(self):
        """VK-135: a box over a flat wall has no corners to follow; the error says to choose a textured part."""
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "c.avi"
            write_clip(clip, 5)
            with self.assertRaises(VidkitError) as c:
                LucasKanadeTracker().track(clip, (200, 150, 300, 230))
            self.assertIn("textured", c.exception.fix)

    def test_vk135_same_clip_same_path(self):
        """VK-135: tracking the same clip and box twice gives the same samples."""
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "c.avi"
            write_clip(clip, 12)
            a = LucasKanadeTracker().track(clip, (70, 60, 130, 120))
            self.assertEqual(a, LucasKanadeTracker().track(clip, (70, 60, 130, 120)))


if __name__ == "__main__":
    unittest.main()
