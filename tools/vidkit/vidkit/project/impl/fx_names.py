"""Turns an effect name into its permanent code (VK-149)."""
from __future__ import annotations

from ..models.fx_names import FX_NAMES

__all__ = ["canonical_fx"]


def canonical_fx(value: object) -> object:
    """The `FX-nn` code of an effect name; anything else (a code, `group`, an unknown word, not a string) comes back unchanged so the usual checks still speak.

    >>> canonical_fx("micro-push"), canonical_fx("FX-01"), canonical_fx("group"), canonical_fx(None)
    ('FX-01', 'FX-01', 'group', None)
    """
    if isinstance(value, str):
        for name, code in FX_NAMES:
            if name == value:
                return code
    return value
