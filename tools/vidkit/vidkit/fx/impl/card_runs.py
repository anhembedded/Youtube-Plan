"""Splits the wrapped rows of a card line into plain and emphasised runs (VK-80)."""
from __future__ import annotations

from collections.abc import Sequence

__all__ = ["row_runs"]


def row_runs(full: str, rows: Sequence[str], phrases: Sequence[str]) -> list[tuple[tuple[int, int, bool], ...]]:
    """For each wrapped row of `full`, its runs as (start, end, hot) character ranges of the row; `hot` runs are the first occurrence of each phrase
    (without regard to case). A row with no phrase has an empty tuple.

    >>> row_runs("A B C", ["A B", "C"], ["b c"])
    [((0, 2, False), (2, 3, True)), ((0, 1, True),)]
    """
    mask = [False] * len(full)
    low = full.lower()
    for phrase in phrases:
        i = low.find(phrase.lower())
        if i >= 0:
            mask[i:i + len(phrase)] = [True] * len(phrase)
    out, pointer = [], 0
    for row in rows:
        i = full.find(row, pointer)
        i = pointer if i < 0 else i
        pointer = i + len(row)
        flags = mask[i:i + len(row)]
        if not any(flags):
            out.append(())
            continue
        runs, start = [], 0
        for j in range(1, len(row) + 1):
            if j == len(row) or flags[j] != flags[start]:
                runs.append((start, j, flags[start]))
                start = j
        out.append(tuple(runs))
    return out
