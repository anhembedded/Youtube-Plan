"""D-200 section 6 leftovers: `reverse` cap and moment anchors of `time_map` (VK-134), percentile loudness (VK-139), alpha probe (VK-140)."""
import tempfile
import unittest
from pathlib import Path

from vidkit.audio import WaveEnvelopeAnalyst
from vidkit.core import VidkitError
from vidkit.project.impl.footage_remap import MAX_REVERSE_SECONDS, remapper_of
from tests.unit.audio.test_vk139_envelope import write_wav


class TestVk145Remaining(unittest.TestCase):
    def test_vk134_reverse_longer_than_the_cap_is_refused_with_a_fix(self):
        """VK-134: a reversed stretch of more than 10 s is refused and the fix says how to shorten it."""
        self.assertIsNotNone(remapper_of({"reverse": True}, MAX_REVERSE_SECONDS, 1.0, "SC-1"))
        with self.assertRaises(VidkitError) as cm:
            remapper_of({"reverse": True}, MAX_REVERSE_SECONDS + 1, 1.0, "SC-1")
        self.assertIn("shorten", cm.exception.fix)

    def test_vk134_time_map_first_number_may_be_a_moment(self):
        """VK-134: `[{"say": "x"}, 1.5]` becomes the layer second the words are said at, counted from the layer's start."""
        at = lambda m: 5.0 if m == {"say": "x"} else float(m)
        remap = remapper_of({"time_map": [[0, 0], [{"say": "x"}, 1.5]]}, 4.0, 1.0, "SC-1", at, 3.0)
        self.assertAlmostEqual(remap.source_time(2.0), 1.5, places=3)

    def test_vk139_one_loud_click_does_not_flatten_the_rest(self):
        """VK-139: a 0.02 s click at full level among a 4 s tone at 0.3: the tone stays near 1 (98th percentile), not near 0.3."""
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "v.wav"
            write_wav(wav, [(2.0, 0.3), (0.02, 1.0), (2.0, 0.3)], rate=8000)
            env = WaveEnvelopeAnalyst(0.02).envelope(wav)
            tone = [v for v in env.values[: int(1.9 / 0.02)]]
            self.assertGreater(min(tone[5:]), 0.95)           # the tone is at 0.3 of full scale, the click at 1.0: by the peak the tone would be 0.3
            self.assertEqual(max(env.values), 1.0)


if __name__ == "__main__":
    unittest.main()
