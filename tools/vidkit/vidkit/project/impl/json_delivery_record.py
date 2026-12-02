"""The delivery record as a small JSON file beside the video (VK-104)."""
from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path

from vidkit.audio import Cue
from vidkit.core import DeliveryPlan

from ..contracts.delivery_record import DeliveryRecord

__all__ = ["JsonDeliveryRecord"]


class JsonDeliveryRecord(DeliveryRecord):
    """`<name><suffix>.delivery.json`: `{"vidkit": 1, "fingerprint": ...}`.

    >>> plan = DeliveryPlan(True, False, True, "eng", "English")
    >>> record = JsonDeliveryRecord()
    >>> record.fingerprint(plan, (), [Cue(0.0, 1.0, "a")]) == record.fingerprint(plan, (), [Cue(0.0, 1.0, "b")])
    True
    """

    def fingerprint(self, plan: DeliveryPlan, setup: tuple, cues: Sequence[Cue]) -> str:
        what: list = [plan.speech, plan.burned, [[round(c.start * 1000), round(c.end * 1000)] for c in cues]]
        if plan.burned:
            what += [[list(scene) for scene in setup], [c.text for c in cues]]
        return hashlib.sha256(json.dumps(what, ensure_ascii=False).encode("utf-8")).hexdigest()

    def read(self, path: Path) -> str | None:
        try:
            found = json.loads(Path(path).read_text(encoding="utf-8"))["fingerprint"]
        except (OSError, ValueError, KeyError, TypeError):
            return None
        return found if isinstance(found, str) else None

    def write(self, path: Path, fingerprint: str) -> None:
        Path(path).write_text(json.dumps({"vidkit": 1, "fingerprint": fingerprint}) + "\n", encoding="utf-8", newline="\n")
