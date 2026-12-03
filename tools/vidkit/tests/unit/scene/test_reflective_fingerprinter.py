import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.scene import ReflectiveFingerprinter, SceneError, UnfingerprintableError

REPO = Path(__file__).resolve().parents[3]


class Holder:
    def __init__(self, **attrs):
        self.__dict__.update(attrs)


class TestReflectiveFingerprinter(unittest.TestCase):
    def setUp(self):
        self.fp = ReflectiveFingerprinter("SC-1")

    def test_equal_content_gives_equal_fingerprints_and_any_change_gives_another(self):
        """VK-145: the same parts hash alike; a number, a text, a class or a picture byte that differs changes it; dict order does not."""
        base = Holder(a=1, b="x", c=[1.5, 2.5], d={"k": 1, "j": 2}, img=Image.new("RGB", (4, 4), (9, 9, 9)))
        same = Holder(a=1, b="x", c=[1.5, 2.5], d={"j": 2, "k": 1}, img=Image.new("RGB", (4, 4), (9, 9, 9)))
        self.assertEqual(self.fp.fingerprint(base), self.fp.fingerprint(same))
        for change in (dict(a=2), dict(b="y"), dict(c=[1.5, 2.6]), dict(img=Image.new("RGB", (4, 4), (9, 9, 8)))):
            other = Holder(**{**base.__dict__, **change})
            self.assertNotEqual(self.fp.fingerprint(base), self.fp.fingerprint(other), change)

    def test_a_function_is_refused_with_its_place_and_a_fix(self):
        """VK-145, VK-42: a lambda inside a layer cannot be read, so the scene is not cached; the error names where it sits and what to do."""
        with self.assertRaises(UnfingerprintableError) as cm:
            self.fp.fingerprint(Holder(layers=[Holder(fn=lambda t: t)]))
        text = str(cm.exception)
        self.assertIn("subject.layers[0].fn", text)
        self.assertIn("fix:", text)
        self.assertIn("SC-1", text)
        self.assertIsInstance(cm.exception, SceneError)

    def test_a_file_counts_by_its_size_and_time_a_folder_by_its_name(self):
        """VK-145: editing a file a layer points at changes the fingerprint; the content of a folder is not read."""
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "clip.bin"
            f.write_bytes(b"a")
            before = self.fp.fingerprint(Holder(path=f, folder=Path(tmp)))
            f.write_bytes(b"abc")
            self.assertNotEqual(before, self.fp.fingerprint(Holder(path=f, folder=Path(tmp))))
            again = self.fp.fingerprint(Holder(folder=Path(tmp)))
            (Path(tmp) / "other.txt").write_text("x")
            self.assertEqual(again, self.fp.fingerprint(Holder(folder=Path(tmp))))

    def test_shared_and_cyclic_parts_are_hashed_without_looping(self):
        """VK-145: an object that holds itself, or two parents that share a child, hash fine and differently from unshared copies."""
        a = Holder(n=1)
        a.me = a
        shared = Holder(x=a, y=a)
        self.assertTrue(self.fp.fingerprint(shared))
        b = Holder(n=1)
        b.me = b
        c = Holder(n=1)
        c.me = c
        self.assertNotEqual(self.fp.fingerprint(shared), self.fp.fingerprint(Holder(x=b, y=c)))

    def test_the_fingerprint_is_the_same_in_another_process(self):
        """VK-145: no memory address, hash seed or dict order leaks in, so a second Python process computes the same text."""
        code = ("from vidkit.scene import ReflectiveFingerprinter as F\n"
                "class H:\n    def __init__(self):\n        self.s={'b',' a'}\n        self.d={'z':1,'y':(2.5,None)}\n"
                "print(F().fingerprint(H()))\n")
        out = {subprocess.run([sys.executable, "-c", code, ], capture_output=True, text=True, cwd=REPO, env={"PYTHONHASHSEED": seed, "PYTHONPATH": str(REPO)}).stdout.strip() for seed in ("1", "2")}
        self.assertEqual(len(out), 1)
        self.assertTrue(next(iter(out)))
