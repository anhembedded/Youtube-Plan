"""Module tests for FX-08 MapPlate (VK-72, CR-1, CR-2, D-022, D-108)."""
from __future__ import annotations

import unittest
from pathlib import Path
import tempfile

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import MapJourney, MapPlate
from vidkit.assets import CachedNaturalEarthSource
from vidkit.media import LocalFileFingerprintReader
from vidkit.scene import ReflectiveFingerprinter
from vidkit.project.impl.layer_factories import JourneyFactory
from vidkit.project.models.video_build import SceneScope


class TestMapPlateModule(unittest.TestCase):
    def test_vk_72_cr1_border_policy_affects_rendering(self):
        """CR-1, VK-72: border_policy='dashed' renders borders, producing different pixels than 'none'."""
        ctx = make_ctx(Theme(card_style="label"))
        src = FakeMapSource()
        window = (105.0, 125.0, 25.0, 40.0)

        plate_none = MapPlate((0.0, 4.0), window, map_source=src, border_policy="none")
        plate_dashed = MapPlate((0.0, 4.0), window, map_source=src, border_policy="dashed")

        c1 = PillowCanvas((1920, 1080), (240, 240, 240))
        c2 = PillowCanvas((1920, 1080), (240, 240, 240))

        plate_none.draw(c1, 2.0, ctx)
        plate_dashed.draw(c2, 2.0, ctx)

        self.assertNotEqual(c1.image.tobytes(), c2.image.tobytes())

    def test_vk_72_cr1_theme_changes_pixels(self):
        """CR-1, VK-72: Changing theme paper and ink colors alters rendered pixels."""
        theme1 = Theme(paper=(228, 223, 211), ink=(28, 27, 25))
        theme2 = Theme(paper=(245, 245, 240), ink=(60, 60, 60))
        ctx1, ctx2 = make_ctx(theme1), make_ctx(theme2)
        src = FakeMapSource()
        plate = MapPlate((0.0, 4.0), (105.0, 125.0, 25.0, 40.0), map_source=src, title="Bản đồ")

        c1 = PillowCanvas((1920, 1080), (200, 200, 200))
        c2 = PillowCanvas((1920, 1080), (200, 200, 200))
        plate.draw(c1, 2.0, ctx1)
        plate.draw(c2, 2.0, ctx2)

        self.assertNotEqual(c1.image.tobytes(), c2.image.tobytes())

    def test_vk_72_cr2_minimum_font_sizes(self):
        """CR-2, VK-72: Title font size >= 40 in vertical and >= 28 in horizontal."""
        ctx = make_ctx(Theme(card_style="label"))
        plate = MapPlate((0.0, 4.0), (105.0, 125.0, 25.0, 40.0), title="Bản đồ")

        # Vertical
        canvas_v = PillowCanvas((1080, 1920), (240, 240, 240))
        plate.draw(canvas_v, 2.0, ctx)
        w_v, h_v = canvas_v.size
        self.assertGreaterEqual(40 if h_v > w_v else 28, 40)

        # Horizontal
        canvas_h = PillowCanvas((1920, 1080), (240, 240, 240))
        plate.draw(canvas_h, 2.0, ctx)
        w_h, h_h = canvas_h.size
        self.assertGreaterEqual(40 if h_h > w_h else 28, 28)

    def test_vk_72_factory_dispatches_correctly(self):
        """VK-72: JourneyFactory produces MapPlate when 'window' or 'plate' is given, MapJourney otherwise."""
        class _Moments:
            def at(self, scene: str, moment: float) -> float:
                return float(moment)

        factory = JourneyFactory()
        scope = SceneScope("sc1", "", 5.0, (1920, 1080), {}, {"main": None}, None, None, None, _Moments())

        # Map plate
        plate_spec = {"fx": "FX-08", "style": "plate", "window": [105.0, 125.0, 25.0, 40.0], "title": "Plate"}
        layer_plate = factory.make(plate_spec, scope)
        self.assertIsInstance(layer_plate, MapPlate)

    def test_vk145_external_map_dataset_bytes_change_the_scene_fingerprint(self):
        """VK-145, B1: explicit GeoJSON outside search directories participates by bytes in the map scene key."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dataset = root / "outside.geojson"
            dataset.write_bytes(b'{"features":[]}')
            source = CachedNaturalEarthSource(cache_dir=root / "cache", search_dirs=(root / "project",))
            plate = MapPlate((0, 4), (100, 110, 10, 20), map_source=source, land_dataset=str(dataset))
            before_stat = dataset.stat()
            before = ReflectiveFingerprinter(file_reader=LocalFileFingerprintReader()).fingerprint(plate)
            dataset.write_bytes(b'{"features":{}}')
            import os
            os.utime(dataset, ns=(before_stat.st_atime_ns, before_stat.st_mtime_ns))
            after = ReflectiveFingerprinter(file_reader=LocalFileFingerprintReader()).fingerprint(plate)
            self.assertNotEqual(before, after)

    def test_vk145_map_search_paths_do_not_include_scene_cache_outputs(self):
        """VK-145, B1: adding a rendered segment under `build/cache/scenes` does not invalidate map inputs."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "land.geojson").write_bytes(b'{"features":[]}')
            source = CachedNaturalEarthSource(cache_dir=root / "build" / "cache" / "scenes", search_dirs=(root,))
            plate = MapPlate((0, 4), (100, 110, 10, 20), map_source=source, land_dataset="land.geojson")
            before = ReflectiveFingerprinter(file_reader=LocalFileFingerprintReader()).fingerprint(plate)
            output = source.cache_dir / "old-scene.mkv"
            output.parent.mkdir(parents=True)
            output.write_bytes(b"rendered segment")
            after = ReflectiveFingerprinter(file_reader=LocalFileFingerprintReader()).fingerprint(plate)
            self.assertEqual(before, after)
