"""VK-147: the vidkit source is part of every cache key (EPIC-039I review, 2026-12-03)."""
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.source_digest import source_digest


class TestSourceDigest(unittest.TestCase):
    def test_regression_vk147_editing_a_layer_changes_the_digest(self):
        """The salt carried only the constant `__version__`, so editing a layer's `draw()` kept every key; now a one-byte edit, a new file or a rename changes it (independent review of EPIC-039 D, 2026-12-03)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "layer.py").write_text("def draw(): return 1\n", encoding="utf-8")
            first = source_digest(root)
            self.assertEqual(first, source_digest(root))
            (root / "layer.py").write_text("def draw(): return 2\n", encoding="utf-8")
            second = source_digest(root)
            (root / "new.py").write_text("", encoding="utf-8")
            self.assertEqual(len({first, second, source_digest(root)}), 3)


if __name__ == "__main__":
    unittest.main()
