"""Module tests for PNG-sequence bridge reading, straight-RGBA preservation, and content-addressed motion caching (VK-91)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.fakes.doubles import FakeMotionRenderer
from tests.unit.core.test_bridge_manifest import valid_manifest
from vidkit.core import MotionCache
from vidkit.media import ContentAddressedMotionCache, FfmpegFootageSource, LazyMotionFootageClip, MediaError, SequenceFootageClip


def write_png_sequence(folder: Path, colours: list[tuple[int, int, int, int]], fps: float = 10.0) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    for idx, rgba in enumerate(colours):
        Image.new("RGBA", (16, 12), rgba).save(folder / f"{idx:06d}.png")
    manifest = valid_manifest(frames=len(colours), alpha="straight_rgba", fps=fps)
    (folder / "bridge-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return folder


class TestPngSequenceClipAndSource(unittest.TestCase):
    def test_sequence_clip_preserves_straight_rgba_and_layout_boxes_while_keeping_rgb_default(self) -> None:
        """VK-91: SequenceFootageClip preserves straight RGBA when requested and keeps RGB default for existing JPEG cuts."""
        with tempfile.TemporaryDirectory() as tmp:
            seq = write_png_sequence(Path(tmp) / "seq", [(220, 180, 90, 0), (220, 180, 90, 128), (220, 180, 90, 255)])
            files = sorted(seq.glob("*.png"))
            boxes = ({"id": "title", "role": "title", "box": [0.1, 0.1, 0.4, 0.2]},)
            rgba_clip = SequenceFootageClip(files, (16, 12), 10.0, rgba=True, layout_boxes=boxes)
            self.assertEqual(rgba_clip.frame(0).mode, "RGBA")
            self.assertEqual(rgba_clip.frame(0).getpixel((0, 0)), (220, 180, 90, 0))
            self.assertEqual(rgba_clip.frame(1).getpixel((0, 0)), (220, 180, 90, 128))
            self.assertEqual(rgba_clip.layout_boxes(), boxes)
            rgb_clip = SequenceFootageClip(files, (16, 12), 10.0)
            self.assertEqual(rgb_clip.frame(0).mode, "RGB")
            self.assertEqual(rgb_clip.layout_boxes(), ())

    def test_footage_source_opens_png_sequence_folder_without_ffmpeg_and_validates_manifest(self) -> None:
        """VK-91: FfmpegFootageSource opens a PNG sequence directory via bridge-manifest.json without invoking ffmpeg."""
        with tempfile.TemporaryDirectory() as tmp:
            seq = write_png_sequence(
                Path(tmp) / "seq",
                [(10, 20, 30, 0), (40, 50, 60, 128), (70, 80, 90, 255), (100, 110, 120, 255)],
                fps=10.0,
            )
            source = FfmpegFootageSource(Path(tmp) / "cache", ffmpeg="no-such-ffmpeg")
            clip = source.open(seq, 0.1, 0.2, 10.0)
            self.assertEqual((clip.frames, clip.size, clip.fps), (2, (16, 12), 10.0))
            self.assertEqual(clip.frame(0).getpixel((0, 0)), (40, 50, 60, 128))
            self.assertEqual(len(clip.layout_boxes()), 1)
            with self.assertRaises(MediaError):
                source.open(seq, 0.0, 0.2, 24.0)
            (seq / "000003.png").unlink()
            with self.assertRaises(MediaError):
                source.open(seq, 0.0, 0.4, 10.0)


class TestContentAddressedMotionCache(unittest.TestCase):
    def test_cache_hashes_source_digest_resources_stills_and_prunes_lru(self) -> None:
        """VK-91: ContentAddressedMotionCache invalidates on source_digest, resource_files, assets and resolution, supports stills, and prunes LRU."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            asset = root / "map.geojson"
            asset.write_text('{"type":"FeatureCollection","features":[]}', encoding="utf-8")
            font = root / "font.ttf"
            font.write_bytes(b"font-v1")
            renderer = FakeMotionRenderer(version="1.0.0", digest="src_v1")
            cache: MotionCache = ContentAddressedMotionCache(root / "motion_cache", renderer, keep_recent_seconds=0)
            req = {
                "component": "HistoricalMap",
                "width": 32,
                "height": 18,
                "fps": 10.0,
                "frames": 3,
                "alpha": "straight_rgba",
                "props": {"title": "Silk Road"},
                "theme_pack": {"name": "AMN-8", "theme": {"accent": [206, 175, 91]}},
                "assets": {"land": str(asset)},
                "resource_files": {"font_sans": str(font)},
            }
            first = cache.resolve_sequence(req)
            self.assertEqual(cache.resolve_sequence(req), first)
            self.assertEqual(len(renderer.calls), 1)

            still_path = cache.resolve_still(req, frame=1)
            self.assertEqual(still_path, first / "000001.png")
            self.assertEqual(len(renderer.stills), 0)

            renderer._digest = "src_v2"
            uncached_still = cache.resolve_still(req, frame=2)
            self.assertTrue(uncached_still.is_file())
            self.assertEqual(len(renderer.stills), 1)

            font.write_bytes(b"font-v2")
            after_font = cache.resolve_sequence(req)
            self.assertNotEqual(first, after_font)
            asset.write_text('{"type":"FeatureCollection","features":[1]}', encoding="utf-8")
            after_asset = cache.resolve_sequence(req)
            self.assertNotEqual(after_font, after_asset)
            (after_asset / "last_used.txt").write_text("", encoding="utf-8")
            self.assertEqual(cache.prune(max_entries=1), 2)
            self.assertTrue(after_asset.is_dir())

    def test_lazy_motion_clip_defers_render_until_frame_drawn_and_honors_still_only(self) -> None:
        """VK-91: LazyMotionFootageClip exposes boxes without rendering and switches cleanly between still and sequence."""
        with tempfile.TemporaryDirectory() as tmp:
            renderer = FakeMotionRenderer()
            cache = ContentAddressedMotionCache(Path(tmp) / "mc", renderer)
            req = {
                "component": "HistoricalMap", "width": 16, "height": 12, "fps": 10.0, "frames": 4,
                "alpha": "opaque", "props": {}, "theme_pack": {"name": "AMN-8", "theme": {"accent": [206, 175, 91]}},
                "layout_boxes": [{"id": "title_cartouche", "role": "title", "box": [0.05, 0.05, 0.4, 0.2]}],
            }
            lazy = LazyMotionFootageClip(cache, req, 0, 4)
            self.assertEqual(len(lazy.layout_boxes()), 1)
            self.assertEqual((len(renderer.calls), len(renderer.stills)), (0, 0))
            lazy.still_only = True
            self.assertEqual(lazy.frame(2).size, (16, 12))
            self.assertEqual((len(renderer.calls), len(renderer.stills)), (0, 1))
            lazy.still_only = False
            self.assertEqual(lazy.frame(1).size, (16, 12))
            self.assertEqual(len(renderer.calls), 1)


if __name__ == "__main__":
    unittest.main()
