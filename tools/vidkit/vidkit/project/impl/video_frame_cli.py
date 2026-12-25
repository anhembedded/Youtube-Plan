"""The `video-frame` command: look at single frames of a project without rendering the video (VK-02)."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

from vidkit.audio import SrtReader
from vidkit.core import Reporter, VidkitError
from vidkit.qa import GridSheetMaker, items

from ..contracts.commands import FrameCommand
from ..models.options import FrameOptions
from .console_reporter import ConsoleReporter
from .frame_inspector import frame_info, frame_lines
from .frame_times import check_selection, join_seconds, label_for, range_seconds, scene_at, scene_seconds
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .render_adapters import add_acceleration_argument, add_motion_arguments, motion_settings
from .repo_root import find_repo_root, repo_or_report
from .video_build_cli import compose_video, load_pack

__all__ = ["StandardFrameCommand", "add_frame_arguments", "run_video_frame"]



def add_frame_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-frame`.

    >>> p = argparse.ArgumentParser(); add_frame_arguments(p); p.parse_args(["f", "--at", "1.5", "2"]).at
    [1.5, 2.0]
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    pick = parser.add_mutually_exclusive_group(required=True)
    pick.add_argument("--at", type=float, nargs="+", help="video seconds to render")
    pick.add_argument("--from", dest="start", type=float, help="first second of a stretch (with --to and --every or --count)")
    pick.add_argument("--scene", dest="scenes_named", nargs="+", metavar="SC-n", help="frames of these scenes (default 3: start, middle, last; --count N for N)")
    pick.add_argument("--join", metavar="SC-n", help="frames across the join of this scene and the next (default 6; --count N for N)")
    parser.add_argument("--to", dest="end", type=float, default=None, help="end second of the stretch (not drawn)")
    parser.add_argument("--every", type=float, default=None, help="step in seconds of the stretch")
    parser.add_argument("--count", type=int, default=None, help="how many frames: of the stretch, of each scene, or of the join")
    parser.add_argument("--scale", type=float, default=1.0, help="draw the frames at this fraction of the frame size, 0 < F <= 1 (default 1)")
    parser.add_argument("--sheet", action="store_true", help="write contact sheets (sheet_01.png ...) instead of one PNG per frame; each tile shows its second and scene")
    parser.add_argument("--info", action="store_true", help="also give, for each second, the scene, the layers shown with box, text and place in the scene file, and the subtitle (JSON key `frames`)")
    parser.add_argument("--no-image", dest="no_image", action="store_true", help="with --info: draw no PNG, only the data")
    parser.add_argument("--with-audio", dest="with_audio", action="store_true", help="plan/measure audio cues (default: skipped for fast image review)")
    parser.add_argument("--max-frames", dest="max_frames", type=int, default=60, help="most frames one command draws (default 60; a guard against a mistyped step)")
    add_acceleration_argument(parser)
    add_motion_arguments(parser, trims=False)
    parser.add_argument("--out", type=Path, default=None, help="folder for the PNG files (default: build/frames in the project; files are named by the second to the millisecond)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    add_json_argument(parser)


class StandardFrameCommand(FrameCommand):
    """Render single frames of a project (EPIC-016C)."""

    def __init__(self, project_loader, pack_loader, reporter, repo_finder=find_repo_root) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def run(self, options: FrameOptions) -> int:
        """Render single frames to PNG files and return exit code."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            check_selection(options.at, options.start, options.end, options.scenes_named, options.join, options.every, options.count)   # before the scene build (review T24-4)
            built, ctx = self._build(options, project, repo)
            out = options.out or project.output / "frames"
            out.mkdir(parents=True, exist_ok=True)
            times = self._seconds(options, built)
            images = self._images(options, built, ctx, times, out)
            frames = self._frames(options, built, ctx, times, images, project.subtitles)
            if frames is not None:
                self._reporter.record_data("frames", frames)
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
            return 1

    def _build(self, options: FrameOptions, project, repo: Path):
        """The built video and its context for `project`; footage is drawn as still pictures."""
        pack = load_pack(project, repo) if hasattr(load_pack, "mock_calls") else self._pack_loader.load(project.niche)
        built, ctx, _ = compose_video(project, pack, accel=options.accel, motion=options.motion, reporter=self._reporter, dry=not options.with_audio)
        for placed in built.scene.placed_layers():
            for clip in placed.layer.footage_clips():
                if hasattr(clip, "still_only"):
                    clip.still_only = True
        return built, ctx

    def _frames(self, options: FrameOptions, built, ctx, times: list[float], images: dict[float, str], subtitles) -> list[dict] | None:
        """The JSON `frames` key: the data of `--info` (VK-107); `None` when it is not asked."""
        return self._inspect(built, ctx, times, images, subtitles) if options.info else None

    @staticmethod
    def _seconds(options: FrameOptions, built) -> list[float]:
        """The seconds to draw, each inside the video; a stretch, scene or join is capped at `max_frames`, `--at` is not (its seconds are typed one by one; D-191 3.1)."""
        fps = built.scene.composition.fps
        if options.start is not None:
            if options.end is None:
                raise VidkitError("--from needs --to", fix="add --to SECOND, and --every SECONDS or --count N")
            times = range_seconds(options.start, options.end, options.every, options.count)
        elif options.scenes_named:
            times = scene_seconds(built.scene, options.scenes_named, options.count, fps, built.seconds)
        elif options.join:
            times = join_seconds(built.scene, options.join, options.count, fps, built.seconds)
        else:
            times = list(options.at)
        if options.no_image and not options.info:
            raise VidkitError("--no-image draws nothing and asks for no data", fix="add --info, or drop --no-image")
        if options.no_image and options.sheet:
            raise VidkitError("--sheet and --no-image contradict each other", fix="drop one of them")
        if not 0 < options.scale <= 1:
            raise VidkitError(f"--scale {options.scale:g} is not between 0 and 1", fix="give --scale larger than 0 and at most 1")
        if not options.at and len(times) > options.max_frames:
            raise VidkitError(f"{len(times)} frames asked, the limit is {options.max_frames}", fix="ask for fewer (a larger --every, a smaller --count) or raise --max-frames")
        for t in times:
            if not 0 <= t < built.seconds:
                raise VidkitError(f"the second {t:g} is outside the video (0 to {built.seconds:g} s)", fix="ask for a second inside the video")
        return times

    def _images(self, options: FrameOptions, built, ctx, times: list[float], out: Path) -> dict[float, str]:
        """Draw the frames as PNG files, or as sheets, or not at all (`--no-image`); `second -> picture path` for the PNG files."""
        if options.no_image:
            return {}
        if options.sheet:
            return self._sheet(options, built, ctx, times, out)
        paths: dict[float, str] = {}
        for t in times:
            path = out / f"t{t:08.3f}.png"
            self._draw(options, built, ctx, t).save(path)
            self._reporter.info(str(path))
            self._reporter.record_output("frame", path)
            paths[t] = path.resolve().as_posix()
        return paths

    def _inspect(self, built, ctx, times: list[float], images: dict[float, str], subtitles: Path | None) -> list[dict]:
        """The data of each second (VK-107), also as one text line a layer."""
        try:
            cues = SrtReader().read(subtitles) if subtitles and Path(subtitles).is_file() else []
        except (VidkitError, OSError):
            cues = []
        infos = [frame_info(built, ctx, t, images.get(t), cues) for t in times]
        for info in infos:
            for line in frame_lines(info):
                self._reporter.info(line)
        reports = dict(getattr(built, "intent_reports", ()))
        scene_items = items(built.scene)
        out = []
        for info in infos:
            d = info.to_dict()
            if info.scene in reports:
                d["intent_expansion"] = [{"layer": idx, "fx": fx, "source": src, "detail": det} for idx, fx, src, det in reports[info.scene]]
            transforms = [list(tr) for i in scene_items if i.start <= info.second < i.end and (tr := i.layer.transform_at(info.second - i.origin)) is not None]
            if transforms:
                d["transforms"] = transforms
            out.append(d)
        return out

    @staticmethod
    def _draw(options: FrameOptions, built, ctx, t: float) -> Image.Image:
        """The frame at `t` as RGB, drawn at full size and then scaled down to even sides."""
        image = built.scene.frame(t, ctx).convert("RGB")
        if options.scale < 1:
            w, h = (max(2, 2 * round(side * options.scale / 2)) for side in image.size)
            image = image.resize((w, h), Image.LANCZOS)
        return image

    def _sheet(self, options: FrameOptions, built, ctx, times: list[float], out: Path) -> dict[float, str]:
        """Write contact sheets streaming at most 60 frames per page (bounds RAM, VK-PERF-08)."""
        if not times:
            return {}
        fps = built.scene.composition.fps
        precision = 1 if len({f"{t:.1f}" for t in times}) == len(times) else 2
        per_page = len(times) if options.join else 60
        mapping: dict[float, str] = {}
        total_pages = (len(times) + per_page - 1) // per_page
        for page_idx, offset in enumerate(range(0, len(times), per_page), 1):
            chunk = times[offset:offset + per_page]
            frames = [(t, self._draw(options, built, ctx, t)) for t in chunk]
            width, height = frames[0][1].size
            columns = len(frames) if options.join else (4 if height > width else 3)
            labelled = [(label_for(t, scene_at(built.scene, t, fps), precision), img) for t, img in frames]
            maker = GridSheetMaker(None, tile=width, columns=max(1, columns), per_sheet=max(1, len(frames)), reporter=self._reporter)
            pages = maker.tile(labelled, out).pages
            if not pages:
                continue
            page = pages[0]
            if page_idx > 1:
                target = out / f"sheet_{page_idx:02d}.png"
                page.replace(target)
                page = target
            self._reporter.info(f"contact sheet {page_idx}/{total_pages} saved: {page.name}")
            self._reporter.record_output("sheet", page)
            page_str = page.resolve().as_posix()
            for t in chunk:
                mapping[t] = page_str
            del frames, labelled
        return mapping


def run_video_frame(args: argparse.Namespace, reporter: Reporter | None = None) -> int:
    """Render the frames at the given seconds to PNG files named by second, and say where they are.

    >>> run_video_frame.__name__
    'run_video_frame'
    """
    from ..models.options import FrameOptions
    opts = FrameOptions(
        folder=args.folder,
        at=tuple(args.at or ()),
        start=getattr(args, "start", None),
        end=getattr(args, "end", None),
        every=getattr(args, "every", None),
        count=getattr(args, "count", None),
        scenes_named=tuple(getattr(args, "scenes_named", None) or ()),
        join=getattr(args, "join", None),
        scale=getattr(args, "scale", 1.0),
        sheet=getattr(args, "sheet", False),
        max_frames=getattr(args, "max_frames", 60),
        info=getattr(args, "info", False),
        no_image=getattr(args, "no_image", False),
        with_audio=getattr(args, "with_audio", False),
        out=getattr(args, "out", None),
        repo=getattr(args, "repo", None),
        accel=getattr(args, "accel", "auto"),
        motion=motion_settings(args),
    )
    reporter = reporter or ConsoleReporter()
    repo = repo_or_report(opts.repo, opts.folder, reporter)
    if repo is None:
        return 1
    cmd = StandardFrameCommand(
        project_loader=JsonProjectLoader(repo),
        pack_loader=JsonNichePackLoader(repo),
        reporter=reporter,
        repo_finder=find_repo_root,
    )
    return cmd.run(opts)
