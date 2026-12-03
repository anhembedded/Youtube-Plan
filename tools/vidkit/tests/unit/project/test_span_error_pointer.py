"""VK-151: a missing spoken phrase reports the span entry that requested it."""
import unittest
from types import SimpleNamespace

from vidkit.core import VidkitError
from vidkit.project.impl.factory_helpers import span_of


class TestSpanErrorPointer(unittest.TestCase):
    def test_vk151_missing_phrase_has_original_file_and_span_pointer(self):
        def resolve(moment):
            if isinstance(moment, dict):
                raise VidkitError("phrase missing", scene="SC-1", fix="check words")
            return float(moment)
        scope = SimpleNamespace(name="SC-1", seconds=3, at=resolve,
                                origin=("scene.json", "/scenes/0/layers/2", True))
        with self.assertRaises(VidkitError) as ctx:
            span_of({"span": [0, {"say": "absent"}]}, scope)
        self.assertEqual((ctx.exception.file, ctx.exception.pointer, ctx.exception.fix),
                         ("scene.json", "/scenes/0/layers/2/span/1", "check words"))

    def test_vk151_generated_or_localized_layer_points_to_scene(self):
        from vidkit.project.impl.scene_file_reader import _contains_lang
        self.assertTrue(_contains_lang([{"span": [0, {"$lang": {"en": "end"}}]}]))
        scope = SimpleNamespace(name="SC-1", seconds=3, origin=("scene.json", "/scenes/0", False),
                                at=lambda _: (_ for _ in ()).throw(VidkitError("phrase missing")))
        with self.assertRaises(VidkitError) as ctx:
            span_of({"span": [0, 1]}, scope)
        self.assertEqual(ctx.exception.pointer, "/scenes/0")
