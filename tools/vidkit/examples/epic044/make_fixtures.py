"""Write the three EPIC-044 sample projects (inset placement, slab occlusion, Recall peel) into a folder; build each with `vidkit video-build`.

Usage: `PYTHONPATH=tools/vidkit python3 tools/vidkit/examples/epic044/make_fixtures.py <out folder>`
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from tests.integration.project.test_epic044c_occlusion_json import _occlusion_project
from tests.integration.project.test_epic044d_recall_reveal_json import _recall_project
from tests.integration.project.test_vk175_inset_placement_json import _project as _inset_project


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    _inset_project(out / "VP-901_inset", placement="panel", enter_scale=0.6, exit_seconds=0.3, exit_scale=0.5)
    _occlusion_project(out / "VP-902_occlusion")
    _recall_project(out / "VP-903_recall", peel=0.3)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
