"""Tests for EPIC-016I: RGB ImagePatch from PaddedLanczosSampler and uncached FootageLayer sampling."""
from __future__ import annotations

import unittest

from PIL import Image

from tests.fakes.doubles import flat_footage, make_ctx, make_picture
from vidkit.core import Crop, PaddedLanczosSampler, PillowCanvas, Picture
from vidkit.fx import FootageLayer


class TestEpic016iSampler(unittest.TestCase):
    def test_padded_lanczos_sampler_returns_rgb_patch_with_opaque_getpixel(self):
        pic = make_picture(200, 120, rect=(40, 20, 120, 80), colour=(210, 40, 30))
        patch = PaddedLanczosSampler().sample(pic, Crop(0.0, 0.0, 200.0), (100, 60))
        self.assertEqual(patch.image.mode, "RGB")
        self.assertTrue(patch.opaque)
        self.assertEqual(len(patch.getpixel((30, 20))), 4)
        self.assertEqual(patch.getpixel((30, 20))[3], 255)
        canvas = PillowCanvas((100, 60), (0, 0, 0))
        canvas.paste(patch, (0, 0))
        self.assertEqual(canvas.image.mode, "RGBA")
        self.assertEqual(canvas.image.tobytes(), patch.to_image().tobytes())

    def test_footage_layer_does_not_pollute_sampler_cache(self):
        ctx = make_ctx()
        sampler = PaddedLanczosSampler(max_cached=2)
        still_pic = Picture(Image.new("RGB", (80, 60), (12, 34, 56)), (0, 0, 0))
        sampler.sample(still_pic, Crop(0, 0, 80), (40, 30))
        cached_keys_before = list(sampler._cache.keys())
        self.assertEqual(len(cached_keys_before), 1)

        clip = flat_footage([(100, 110, 120)] * 20)
        fl = FootageLayer(clip, sampler, "NARA", (0.0, 2.0))
        canvas = PillowCanvas((40, 30), (0, 0, 0))
        for i in range(10):
            fl.draw(canvas, i * 0.1, ctx)
        self.assertEqual(list(sampler._cache.keys()), cached_keys_before)

        inset = FootageLayer(clip, sampler, "NARA", (0.0, 2.0), rect=(0.1, 0.1, 0.5, 0.5), fade=(0.2, 0.2))
        for i in range(5):
            inset.draw(canvas, i * 0.2, ctx)
        self.assertEqual(list(sampler._cache.keys()), cached_keys_before)

    def test_padded_lanczos_zero_diff_edge_cases(self):
        sampler = PaddedLanczosSampler()
        # Translucent RGBA + wide crop (k > 1) + out-of-bounds padding
        im = Image.new("RGBA", (320, 240), (180, 60, 40, 128))
        pic = Picture(im, (10, 20, 30))
        patch = sampler.sample(pic, Crop(-40.0, -20.0, 400.0), (40, 30))
        self.assertEqual(patch.image.mode, "RGB")
        self.assertTrue(patch.opaque)

        # Composite with opacity < 1.0 matches RGBA equivalent byte-for-byte
        c_rgb = PillowCanvas((40, 30), (50, 60, 70))
        c_rgb.composite(patch, opacity=0.5)
        rgba_patch = patch.to_image()
        from vidkit.core.models.patch import ImagePatch
        c_rgba = PillowCanvas((40, 30), (50, 60, 70))
        c_rgba.composite(ImagePatch(rgba_patch, (0, 0), opaque=True, full_size=(40, 30)), opacity=0.5)
        self.assertEqual(c_rgb.image.tobytes(), c_rgba.image.tobytes())

    def test_cv_sampler_names_match_interpolation_and_manifest_records_sampler(self):
        import importlib.util
        import json
        import tempfile
        from pathlib import Path
        from vidkit.core import CvCubicSampler, CvLanczos4Sampler, MediaFacts
        from vidkit.project import JsonBuildManifest, VideoProject
        from vidkit.qa import Levels

        self.assertEqual(CvCubicSampler.interpolation_name, "cv2.INTER_CUBIC")
        self.assertEqual(CvLanczos4Sampler.interpolation_name, "cv2.INTER_LANCZOS4")
        pic = make_picture(120, 80, rect=(20, 10, 80, 60), colour=(230, 50, 40))
        cubic_bytes = CvCubicSampler().sample(pic, Crop(10.5, 5.5, 95.0), (180, 120)).tobytes()
        l4_bytes = CvLanczos4Sampler().sample(pic, Crop(10.5, 5.5, 95.0), (180, 120)).tobytes()
        if importlib.util.find_spec("cv2") is not None:
            self.assertNotEqual(cubic_bytes, l4_bytes)

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            proj_dir = repo / "proj"
            proj_dir.mkdir()
            for fname in ("script.md", "voice.mp3", "sub.srt", "scenes.json", "project.json"):
                (proj_dir / fname).write_text("{}", encoding="utf-8")
            video = proj_dir / "out.mp4"
            video.write_bytes(b"mp4")
            vp = VideoProject(
                id="VP-TEST",
                name="test",
                lang="en",
                niche="DEMO",
                folder=proj_dir,
                script=proj_dir / "script.md",
                voice=proj_dir / "voice.mp3",
                subtitles=proj_dir / "sub.srt",
                scenes=proj_dir / "scenes.json",
                music=None,
                width=1080,
                height=1920,
                fps=30,
                output=proj_dir,
                images=proj_dir,
                sounds=proj_dir,
                legacy_segments=None,
            )

            class _Clock:
                def now_iso(self) -> str:
                    return "2026-11-19T00:00:00Z"

            path = JsonBuildManifest(repo, _Clock()).write(
                vp, video, MediaFacts(90, 160, 30.0, 1.0, 1, 1), Levels(-14.0, 7.0, -1.5), (), sampler="CvCubicSampler"
            )
            doc = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(doc["sampler"], "CvCubicSampler")
