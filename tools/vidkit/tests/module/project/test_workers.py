import unittest

from vidkit.project import available_cores, renderer, workers_for
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer


class TestWorkers(unittest.TestCase):
    def test_render_uses_every_core_but_one_by_default(self):
        """VK-32, EPIC-014C, EPIC-016F: with no number asked for, workers are sized for physical cores and encoder headroom (at least one)."""
        self.assertEqual([workers_for(n) for n in (1, 2, 3, 4, 8, 12, 16)], [1, 1, 2, 3, 7, 10, 14])

    def test_an_explicit_number_wins_and_is_at_least_one(self):
        """VK-32: `--workers 3` is 3 whatever the cores; 0 or a negative number becomes 1."""
        self.assertEqual((workers_for(8, 3), workers_for(2, 5), workers_for(8, 0), workers_for(8, -2)), (3, 5, 1, 1))

    def test_one_worker_renders_in_the_main_process_and_more_use_a_pool(self):
        """VK-32: 1 worker gives the sequential renderer (no process pool to start), 2 or more the parallel one."""
        self.assertIsInstance(renderer(1), FrameSceneRenderer)
        self.assertNotIsInstance(renderer(1), ParallelSceneRenderer)
        self.assertIsInstance(renderer(3), ParallelSceneRenderer)

    def test_available_cores_is_at_least_one(self):
        self.assertGreaterEqual(available_cores(), 1)
