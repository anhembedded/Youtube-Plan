import unittest
from unittest import mock

from tests.fakes.doubles import FakeLayer, FakeStopwatch, RecordingEncoder, make_ctx
from vidkit.core import Composition
from vidkit.render import ParallelSceneRenderer
from vidkit.scene import LayeredScene


class _Stop(Exception):
    pass


class TestParallelWorkersSpawn(unittest.TestCase):
    def test_regression_render_workers_never_fork_a_process_that_has_used_threads(self):
        """The whole test suite, and a `video-build` after the run-time estimate, hung for ever on Linux with OpenCV installed (EPIC-034, 2026-12-01; TASK-024): the parent had used OpenCV threads
        and the frame workers were forked from it. The workers now start with `spawn`, which carries no thread state over."""
        seen = {}

        def capture(workers, mp_context=None, initializer=None, initargs=()):
            seen["start"] = mp_context.get_start_method() if mp_context is not None else "default"
            raise _Stop()

        scene = LayeredScene("A", Composition(32, 32, 10, 1.0), [FakeLayer()])
        with mock.patch("vidkit.render.impl.parallel_scene_renderer.ProcessPoolExecutor", capture), self.assertRaises(_Stop):
            ParallelSceneRenderer(FakeStopwatch(), workers=2).render(scene, make_ctx(), RecordingEncoder(), None, "out.mkv")
        self.assertEqual(seen["start"], "spawn")


if __name__ == "__main__":
    unittest.main()
