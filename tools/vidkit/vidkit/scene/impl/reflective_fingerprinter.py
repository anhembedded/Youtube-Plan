"""Fingerprints a built scene by walking everything reachable from it (VK-145, D-205 section 3.1)."""
from __future__ import annotations

import enum
import hashlib
import struct
import types
from pathlib import Path

from ..contracts.scene_fingerprinter import SceneFingerprinter
from ..contracts.file_fingerprint_reader import FileFingerprintReader
from ..models.errors import UnfingerprintableError

__all__ = ["ReflectiveFingerprinter"]

_SCALARS = (bool, int, str, bytes)


class ReflectiveFingerprinter(SceneFingerprinter):
    """Hashes classes, attributes, numbers, texts, picture bytes and array bytes; a `Path` counts as the file it names (size and modification time), a function or an opaque
    object is refused with the place it sits at. Cycles and shared parts are hashed once, in the order they are met.

    >>> f = ReflectiveFingerprinter()
    >>> f.fingerprint({"a": [1, 2.5, "x"]}) == f.fingerprint({"a": [1, 2.5, "x"]})
    True
    >>> f.fingerprint((1, 2)) == f.fingerprint((1, 3))
    False
    """

    def __init__(self, scene_name: str = "", file_reader: FileFingerprintReader | None = None) -> None:
        self._scene, self._file_reader = scene_name, file_reader

    def fingerprint(self, subject: object) -> str:
        digest = hashlib.sha256()
        self._walk(subject, digest, {}, "subject")
        return digest.hexdigest()[:16]

    def _refuse(self, path: str, what: str) -> UnfingerprintableError:
        return UnfingerprintableError(f"{path} holds {what}, whose content cannot be fingerprinted", scene=self._scene or None,
                                      fix="make it a plain value or a class with attributes (not a function, handle or extension object), or do not cache this scene")

    @staticmethod
    def _tag(digest, tag: bytes, payload: bytes) -> None:
        digest.update(tag + struct.pack("<I", len(payload)) + payload)

    def _leaf(self, o: object, digest, path: str) -> bool:
        """Hash `o` when it is a plain value; return whether it was."""
        if o is None:
            self._tag(digest, b"n", b"")
        elif isinstance(o, float):
            self._tag(digest, b"f", struct.pack("<d", o))
        elif isinstance(o, _SCALARS):
            self._tag(digest, b"s", repr(o).encode())
        elif isinstance(o, enum.Enum):
            self._tag(digest, b"e", f"{type(o).__qualname__}.{o.name}".encode())
        elif isinstance(o, Path):
            if self._file_reader is None:
                raise self._refuse(path, f"a path ({o}) without an injected file fingerprint reader")
            try:
                snapshot = self._file_reader.fingerprint_path(o)
            except OSError as exc:
                raise self._refuse(path, f"a path ({o}) that cannot be fingerprinted: {exc}") from exc
            self._tag(digest, b"p", f"{o.as_posix()}|{snapshot}".encode())
        elif hasattr(o, "tobytes") and hasattr(o, "size") and hasattr(o, "mode"):                 # a Pillow image
            self._tag(digest, b"i", f"{o.size}{o.mode}".encode() + hashlib.sha256(o.tobytes()).digest())
        elif hasattr(o, "tobytes") and hasattr(o, "dtype") and hasattr(o, "shape"):                # a numpy array
            self._tag(digest, b"a", f"{o.dtype}{o.shape}".encode() + hashlib.sha256(o.tobytes()).digest())
        else:
            return False
        return True

    def _walk(self, o: object, digest, seen: dict[int, int], path: str) -> None:
        if self._leaf(o, digest, path):
            return
        if isinstance(o, (list, tuple)):
            self._tag(digest, b"l", str(len(o)).encode())
            for i, item in enumerate(o):
                self._walk(item, digest, seen, f"{path}[{i}]")
        elif isinstance(o, dict):
            self._tag(digest, b"d", str(len(o)).encode())
            for key in sorted(o, key=repr):
                self._walk(key, digest, seen, path)
                self._walk(o[key], digest, seen, f"{path}[{key!r}]")
        elif isinstance(o, (set, frozenset)):
            self._tag(digest, b"t", str(len(o)).encode())
            for item in sorted(o, key=repr):
                self._walk(item, digest, seen, path)
        else:
            self._walk_object(o, digest, seen, path)

    def _walk_object(self, o: object, digest, seen: dict[int, int], path: str) -> None:
        if isinstance(o, (types.FunctionType, types.MethodType, types.BuiltinFunctionType, types.GeneratorType)):
            raise self._refuse(path, f"a function ({getattr(o, '__qualname__', type(o).__name__)})")
        if id(o) in seen:
            self._tag(digest, b"@", str(seen[id(o)]).encode())
            return
        seen[id(o)] = len(seen)
        fingerprint_data = getattr(o, "__scene_cache_fingerprint__", None)
        attrs = {"scene_cache_fingerprint": fingerprint_data()} if callable(fingerprint_data) else self._attributes(o)
        if attrs is None:
            raise self._refuse(path, f"an object of type {type(o).__qualname__} with no readable attributes")
        self._tag(digest, b"o", f"{type(o).__module__}.{type(o).__qualname__}".encode())
        for name in sorted(attrs):
            self._tag(digest, b"k", name.encode())
            self._walk(attrs[name], digest, seen, f"{path}.{name}")

    @staticmethod
    def _attributes(o: object) -> dict[str, object] | None:
        found = getattr(o, "__dict__", None)
        if found is not None:
            return dict(found)
        slots = [s for c in type(o).__mro__ for s in getattr(c, "__slots__", ()) if hasattr(o, s)]
        return {s: getattr(o, s) for s in slots} if slots else None
