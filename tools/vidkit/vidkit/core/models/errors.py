"""The one error type of vidkit; every failure names the file, scene and second at fault and how to fix it (VK-42)."""
from __future__ import annotations

__all__ = ["VidkitError"]


class VidkitError(Exception):
    """Base of every vidkit error.

    >>> e = VidkitError("image is too large", file="a.png", scene="SC-1", second=1.5, fix="shrink the file")
    >>> str(e)
    'image is too large (file: a.png, scene: SC-1, second: 1.50) - fix: shrink the file'
    """

    def __init__(self, message: str, *, file: str | None = None, scene: str | None = None,
                 second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        self.message, self.file, self.scene, self.second, self.fix, self.pointer = message, file, scene, second, fix, pointer
        where = [f"file: {file}"] if file else []
        if scene: where.append(f"scene: {scene}")
        if second is not None: where.append(f"second: {second:.2f}")
        if pointer: where.append(f"pointer: {pointer}")
        text = message + (f" ({', '.join(where)})" if where else "")
        if fix: text += f" - fix: {fix}"
        super().__init__(text)
