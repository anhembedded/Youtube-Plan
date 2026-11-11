"""Writes the golden frames: `python -m tests.regression.golden_tool` from tools/vidkit/. Record the reason in golden/GOLDEN.md (VK-29)."""
from tests.fakes.doubles import SMALL, make_ctx
from tests.regression.test_regressions import GOLDEN, golden_scene

if __name__ == "__main__":
    for i in (45, 59):
        golden_scene().frame(SMALL.time_of(i), make_ctx()).convert("RGB").save(GOLDEN / f"frame_{i}.png")
        print("wrote", GOLDEN / f"frame_{i}.png")
