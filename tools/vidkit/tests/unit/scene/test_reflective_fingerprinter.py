import subprocess
import sys
import unittest
from pathlib import Path

from PIL import Image

from vidkit.scene import FileFingerprintReader, ReflectiveFingerprinter, SceneError, UnfingerprintableError

REPO = Path(__file__).resolve().parents[3]


class Holder:
    def __init__(self, **attrs):
        self.__dict__.update(attrs)


class FakeFileFingerprintReader(FileFingerprintReader):
    def __init__(self):
        self.values = {}

    def fingerprint_path(self, path):
        return self.values.get(path, "unchanged")


class TestReflectiveFingerprinter(unittest.TestCase):
    def setUp(self):
        self.reader = FakeFileFingerprintReader()
        self.fp = ReflectiveFingerprinter("SC-1", self.reader)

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

    def test_file_and_directory_snapshots_are_supplied_by_the_injected_port(self):
        """VK-145, code rules 2.4: scene hashes injected snapshots and does no filesystem access itself."""
        file, folder = Path("clip.bin"), Path("clip-frames")
        before = self.fp.fingerprint(Holder(path=file, folder=folder))
        self.reader.values[file] = "changed-file"
        self.assertNotEqual(before, self.fp.fingerprint(Holder(path=file, folder=folder)))
        self.reader.values[folder] = "changed-directory"
        self.assertNotEqual(before, self.fp.fingerprint(Holder(path=file, folder=folder)))

    def test_a_path_without_an_injected_reader_is_refused_with_its_pointer(self):
        """VK-145, N2: missing filesystem capability prevents caching and identifies the path field."""
        with self.assertRaises(UnfingerprintableError) as cm:
            ReflectiveFingerprinter().fingerprint(Holder(clip=Path("clip")))
        self.assertIn("subject.clip", str(cm.exception))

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
