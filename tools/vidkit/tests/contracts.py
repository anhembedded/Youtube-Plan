"""Shared contract tests (VK-47, Liskov): every concrete implementation of a port is checked against the same contract.

`concrete_subclasses(port)` finds the implementations by walking `__subclasses__`, so a new implementation is found the moment it is imported
by the package. A contract test class lists one sample (a factory) for each implementation; an implementation with no sample fails the test
and the message says which one to add, so a new class cannot slip past its contract.
"""
from __future__ import annotations

import inspect


def concrete_subclasses(port: type) -> list[type]:
    """Every non-abstract class below `port`, at any depth, sorted by name."""
    seen, stack = {}, list(port.__subclasses__())
    while stack:
        cls = stack.pop()
        stack.extend(cls.__subclasses__())
        if not inspect.isabstract(cls):
            seen[cls] = None
    return sorted(seen, key=lambda c: f"{c.__module__}.{c.__qualname__}")


def check_samples(testcase, port: type, samples: dict[type, object], skip: tuple[type, ...] = (), include_tests: bool = False) -> list[tuple[type, object]]:
    """Return `(class, instance)` for each implementation of `port`; fail the test when one has no sample (or a sample names a class that is gone)."""
    found = [c for c in concrete_subclasses(port) if (include_tests or not (c.__module__.startswith("tests.") or "tests." in c.__module__ or ".test_" in c.__module__ or c.__module__.startswith("test_"))) and c not in skip]
    missing = [c.__name__ for c in found if c not in samples]
    testcase.assertEqual(missing, [], f"implementation(s) of {port.__name__} without a contract sample: add them to SAMPLES in the contract test")
    stale = [c.__name__ for c in samples if c not in found]
    testcase.assertEqual(stale, [], f"SAMPLES of {port.__name__} names a class that no longer exists")
    return [(c, samples[c]()) for c in found]
