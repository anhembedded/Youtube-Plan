"""Scenes one after another, each in a slot of whole frames, with hard cuts or transitions between them."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import Composition, Ctx, Easing, Frame

from ..contracts.layer import Layer
from ..contracts.scene import Scene
from ..models.errors import SceneError
from ..models.slots import Join, PlacedLayer, Slot

__all__ = ["SequentialScene"]


class SequentialScene(Scene):
    """`scenes[k]` starts at frame `slots[k].start`; `joins[k]` joins scene k to scene k + 1. Scene k runs on past its slot by `joins[k].frames`, so
    its local time is unchanged and the voice marks stay right (VK-10). `frame(t)` rounds `t` to the nearest frame `i` and chooses the scene by integer.

    >>> from vidkit.core import PillowCanvasFactory, Theme
    >>> from .layered_scene import LayeredScene
    >>> c = Composition(4, 4, 10, 0.2)
    >>> one = LayeredScene("A", Composition(4, 4, 10, 0.1), ())
    >>> seq = SequentialScene("S", c, [one, one], [Slot(0, 1), Slot(1, 1)], [Join(0)], None)
    >>> seq.frame(0.1, Ctx(Theme(), None, None, None, PillowCanvasFactory())).size
    (4, 4)
    """

    def __init__(self, name: str, composition: Composition, scenes: Sequence[Scene], slots: Sequence[Slot], joins: Sequence[Join], easing: Easing | None) -> None:
        self._name, self._composition = name, composition
        self._scenes, self._slots, self._joins, self._easing = tuple(scenes), tuple(slots), tuple(joins), easing
        self._released_up_to = 0
        self._validate()

    def _fail(self, message: str, fix: str) -> SceneError:
        return SceneError(message, scene=self._name, fix=fix)

    def _validate(self) -> None:
        n = len(self._scenes)
        if n == 0 or len(self._slots) != n:
            raise self._fail("a sequence needs one slot per scene and at least one scene", "give the same number of slots as scenes")
        if len(self._joins) != n - 1:
            raise self._fail(f"{n} scenes need {n - 1} joins, got {len(self._joins)}", "give one join for each pair of neighbouring scenes")
        for sc in self._scenes:
            c = sc.composition
            if c.size != self._composition.size or c.fps != self._composition.fps:
                raise self._fail(f"scene {sc.name} is {c.size} at {c.fps} fps, the sequence is {self._composition.size} at {self._composition.fps} fps", "make every scene use the sequence's size and fps")
        end = 0
        for k, slot in enumerate(self._slots):
            if slot.start != end:
                raise self._fail(f"slot {k + 1} starts at frame {slot.start}, expected {end}", "make slots follow each other without a gap")
            end = slot.start + slot.frames
        if end != self._composition.frames:
            raise self._fail(f"slots end at frame {end}, the composition has {self._composition.frames} frames", "make the composition as long as the slots")
        self._check_joins()

    def _check_joins(self) -> None:
        if any(j.frames >= 1 and self._easing is None for j in self._joins):
            raise self._fail("a join with overlap needs an easing", "pass an Easing, or use Join(0) for a hard cut")
        for k, slot in enumerate(self._slots):
            before = self._joins[k - 1].frames if k >= 1 else 0
            after = self._joins[k].frames if k < len(self._joins) else 0
            if before + after > slot.frames:
                raise self._fail(f"joins around scene {k + 1} overlap {before + after} frames, its slot has {slot.frames}", "shorten a join so no three scenes overlap")

    @property
    def name(self) -> str:
        return self._name

    @property
    def composition(self) -> Composition:
        return self._composition

    @property
    def joins(self) -> tuple[Join, ...]:
        """The joins between neighbouring scenes (a lint rule reads their transitions)."""
        return self._joins

    @property
    def slots(self) -> tuple[Slot, ...]:
        """Where each scene starts and how long its slot is, in whole frames (`video-scene` cuts a scene out by them, VK-59)."""
        return self._slots

    @property
    def scenes(self) -> tuple[Scene, ...]:
        """The child scenes, in order (the cache of rendered scenes fingerprints them one by one, VK-145)."""
        return tuple(self._scenes)

    @property
    def easing(self) -> Easing | None:
        """The easing of the joins."""
        return self._easing

    @property
    def scene_names(self) -> tuple[str, ...]:
        """The names of the scenes, in order."""
        return tuple(s.name for s in self._scenes)

    def placed_layers(self) -> tuple[PlacedLayer, ...]:
        out: list[PlacedLayer] = []
        for scene, slot in zip(self._scenes, self._slots):
            out.extend(PlacedLayer(p.layer, slot.start + p.offset, p.scene_name) for p in scene.placed_layers())
        return tuple(out)

    def frame(self, t: float, ctx: Ctx) -> Frame:
        fps = self._composition.fps
        i = min(max(round(t * fps), 0), self._composition.frames - 1)
        k = max(j for j, s in enumerate(self._slots) if s.start <= i)
        start = self._slots[k].start
        if k >= 1 and i - start < self._joins[k - 1].frames:
            join = self._joins[k - 1]
            a = self._scenes[k - 1].frame((i - self._slots[k - 1].start) / fps, ctx)
            b = self._scenes[k].frame((i - start) / fps, ctx)
            u = min(1.0, max(0.0, self._easing.value((i - start) / join.frames)))
            return join.transition.blend(a, b, u)
        return self._scenes[k].frame((i - start) / fps, ctx)

    def clear_cache(self) -> None:
        """Clears transient render caches across all child scenes (PRB-5, EPIC-016F)."""
        for sc in self._scenes:
            sc.clear_cache()
        self._released_up_to = 0

    def release_before(self, frame_index: int) -> int:
        """Clear caches of newly finished child scenes (monotonic cursor avoids thrashing active sampler cache).

        Returns the number of scenes newly released (keeps the outgoing join scene alive until the join ends).
        """
        released = 0
        while self._released_up_to < len(self._slots):
            j = self._released_up_to
            slot = self._slots[j]
            join_tail = self._joins[j].frames if j < len(self._joins) else 0
            if slot.start + slot.frames + join_tail <= frame_index:
                self._scenes[j].clear_cache()
                self._released_up_to += 1
                released += 1
            else:
                break
        return released
