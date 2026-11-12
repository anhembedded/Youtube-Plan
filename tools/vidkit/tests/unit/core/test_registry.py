import unittest

from vidkit.core import DictRegistry, VidkitError


class TestRegistry(unittest.TestCase):
    def test_registry_rejects_duplicate_and_unknown_names(self):
        """VK-14: a repeated name and an unknown name are VidkitErrors with a fix; the unknown one lists what exists."""
        r = DictRegistry()
        r.register("a", lambda: 1)
        with self.assertRaises(VidkitError) as dup:
            r.register("a", lambda: 2)
        self.assertIn("fix:", str(dup.exception))
        with self.assertRaises(VidkitError) as unknown:
            r.get("b")
        self.assertIn("a", str(unknown.exception))
        with self.assertRaises(VidkitError):
            r.register("", lambda: 1)

    def test_registry_instances_do_not_share_state(self):
        """VK-44: two registries never see each other's entries."""
        a, b = DictRegistry(), DictRegistry()
        a.register("x", lambda: 1)
        self.assertEqual((a.names(), b.names()), (["x"], []))

    def test_registry_samples_build_instances(self):
        r = DictRegistry()
        r.register("pair", lambda a, b: (a, b), samples=((1, 2), (3, 4)))
        self.assertEqual([r.get("pair")(*s) for s in r.samples("pair")], [(1, 2), (3, 4)])
        self.assertEqual(r.names(), ["pair"])
