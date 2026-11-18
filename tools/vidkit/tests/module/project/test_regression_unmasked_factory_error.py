"""Regression test ensuring internal layer factory bugs are not masked by scene file guard (EPIC-016D, AC5, CR-5)."""
import unittest
from pathlib import Path

from vidkit.audio import SceneSpan
from vidkit.core import DictRegistry, Registry
from vidkit.project.contracts.video_builder import LayerFactory, MomentResolver
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.models.niche_pack import NichePack
from vidkit.project.models.scene_model import BaseLayerSpec, SceneFileSpec, SceneSpec
from vidkit.project.models.video_project import VideoProject


class BuggyFactory(LayerFactory):
    def make(self, spec: BaseLayerSpec, scope) -> None:
        # Intentionally raise an internal KeyError from developer bug
        raise KeyError("internal_developer_bug")


class MockMomentResolver(MomentResolver):
    def at(self, scene: str, moment: object) -> float:
        return 0.0


class TestRegressionUnmaskedFactoryError(unittest.TestCase):
    def test_internal_factory_bug_propagates_as_keyerror_without_masking(self):
        """CR-5: a KeyError raised inside a layer factory must NOT be masked as 'a value in scene file is not usable'."""
        layers = DictRegistry()
        layers.register("FX-BUG", BuggyFactory)

        # Create a mock ProjectSceneBuilder with the buggy layer
        builder = ProjectSceneBuilder(
            images=None,
            layers=layers,
            transitions=DictRegistry(),
            sampler=None,
            blender=None,
            cameras=None,
            scheduler=None,
            pack=NichePack("default")
        )

        spec = SceneFileSpec(
            scenes=(SceneSpec("SC-1", layers=(BaseLayerSpec("FX-BUG"),)),)
        )
        folder = Path("demo")
        project = VideoProject(
            id="VP-DEMO", name="demo", niche="AMN-8", lang="en",
            width=720, height=1280, fps=30,
            folder=folder, script=folder / "s.md", voice=folder / "v.mp3",
            subtitles=folder / "s.srt", images=folder / "images",
            sounds=folder / "sounds", legacy_segments=None, output=folder / "out.mp4"
        )
        spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
        resolver = MockMomentResolver()

        # When building, KeyError must be raised directly
        with self.assertRaises(KeyError) as ctx:
            builder._entry_layers(spec.scenes[0], None)
        self.assertEqual(ctx.exception.args[0], "internal_developer_bug")
