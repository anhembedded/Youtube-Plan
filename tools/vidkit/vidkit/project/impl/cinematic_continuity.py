"""Check the render crop on both sides of declared cinematic continuations."""
from vidkit.core import VidkitError
from vidkit.fx import CinematicFullbleed
from vidkit.scene import SequentialScene


def _unwrap(layer):
    seen = set()
    current = layer
    while current is not None and id(current) not in seen:
        seen.add(id(current))
        if isinstance(current, CinematicFullbleed):
            return current
        current = getattr(current, "_inner", None)
    return None


def _camera(scene):
    for item in scene.placed_layers():
        cam = _unwrap(item.layer)
        if cam is not None:
            return cam
    return None


def _transform(camera, time, size):
    width, height = camera.picture_identity.size
    crop = camera.crop_at(time, size)
    crop_height = crop.width * size[1] / size[0]
    return (min(width, height * size[0] / size[1]) / crop.width,
            (crop.left + crop.width / 2) / width,
            (crop.top + crop_height / 2) / height)


def _difference(after, before):
    return tuple(a - b for a, b in zip(after, before))


def _same_master(left, right):
    return (left.master_id == right.master_id if left.master_id and right.master_id
            else left.picture_identity is right.picture_identity)


def _mid_clip_reversals(camera, duration, size, samples=5):
    if samples < 2 or duration <= 0:
        return ()
    pts = [_transform(camera, duration * i / samples, size) for i in range(samples + 1)]
    hits = []
    for axis, name in enumerate(("zoom", "focal_x", "focal_y")):
        diffs = [pts[i + 1][axis] - pts[i][axis] for i in range(samples)]
        pos = any(d > 1e-6 for d in diffs)
        neg = any(d < -1e-6 for d in diffs)
        if pos and neg:
            hits.append(name)
    return tuple(hits)


def _problems(left, right, boundary, right_duration, size, step):
    end = _transform(left, boundary, size)
    start = _transform(right, 0.0, size)
    before = _difference(end, _transform(left, boundary - step, size))
    after = _difference(_transform(right, step, size), start)
    if any(abs(x) > 0.001 for x in _difference(start, end)):
        yield "crop jumps by more than 0.001 (zoom or normalized focal position)"
    travel_left = _difference(end, _transform(left, 0.0, size))
    travel_right = _difference(_transform(right, right_duration, size), start)
    if any(a * b < 0 and min(abs(a), abs(b)) > 1e-6 for a, b in zip(travel_left, travel_right)):
        yield "camera reverses at the cut"
    mid = _mid_clip_reversals(right, right_duration, size)
    if mid:
        yield f"camera reverses mid-clip on {', '.join(mid)}"
    depth_end = left.depth_offsets(boundary, size)
    depth_start = right.depth_offsets(0.0, size)
    if len(depth_end) != len(depth_start) or any(abs(x) > size[0] * 0.001
                                                for x in _difference(depth_start, depth_end)):
        yield "depth plate position jumps at the cut"
    elif depth_end:
        d_before = _difference(depth_end, left.depth_offsets(boundary - step, size))
        d_after = _difference(right.depth_offsets(step, size), depth_start)
        if any(a * b < 0 and min(abs(a), abs(b)) > 1e-4 for a, b in zip(d_before, d_after)):
            yield "depth parallax reverses at the cut"
    if any(abs(x) / step > 0.005 for x in _difference(after, before)):
        yield "camera speed changes by more than 0.005 per second"


def _sample_transforms(video: SequentialScene, cameras) -> list[dict]:
    fps, size = video.composition.fps, video.composition.size
    samples = []
    for index, camera in enumerate(cameras):
        if camera is None:
            continue
        slot = video.slots[index]
        dur = slot.frames / fps
        for frac in (0.0, 0.5, 1.0):
            t_local = dur * frac
            z, fx, fy = _transform(camera, t_local, size)
            samples.append({
                "scene": video.scenes[index].name, "time": round(slot.start / fps + t_local, 4),
                "scale": round(z, 6), "focal_x": round(fx, 6), "focal_y": round(fy, 6),
                "depth_offsets": [round(v, 3) for v in camera.depth_offsets(t_local, size)],
            })
    return samples


def _boundary_issues(video: SequentialScene, cameras) -> tuple[list[dict], int, int, float]:
    fps, size = video.composition.fps, video.composition.size
    issues, reversals, boundary_jumps, max_jump = [], 0, 0, 0.0
    for index, camera in enumerate(cameras):
        if camera is None:
            continue
        slot = video.slots[index]
        mid = _mid_clip_reversals(camera, slot.frames / fps, size)
        if mid:
            reversals += 1
            issues.append({"scene": video.scenes[index].name, "second": round(slot.start / fps, 4),
                           "declared": bool(camera.continuity), "problems": [f"camera reverses mid-clip on {', '.join(mid)}"]})
    for index, (left, right) in enumerate(zip(cameras, cameras[1:])):
        if not left or not right:
            continue
        declared = bool(left.continuity and left.continuity == right.continuity)
        same = _same_master(left, right)
        if not declared and not same:
            continue
        slot, boundary = video.slots[index], video.slots[index].frames / fps
        if declared and not same:
            problems = ["the continuation changes its master picture"]
        elif declared and video.joins[index].frames:
            problems = ["the continuation uses an overlapping transition"]
        else:
            problems = list(_problems(left, right, boundary, video.slots[index + 1].frames / fps, size, 1 / fps))
            if same:
                max_jump = max(max_jump, max(abs(x) for x in _difference(_transform(right, 0.0, size), _transform(left, boundary, size))))
        if problems:
            reversals += int(any("reverses" in p for p in problems))
            boundary_jumps += int(any("jumps" in p for p in problems))
            issues.append({"scene": video.scenes[index + 1].name, "second": round((slot.start + slot.frames) / fps, 4),
                           "declared": declared, "problems": problems})
    return issues, reversals, boundary_jumps, round(max_jump, 6)


def continuity_report(video: SequentialScene) -> dict:
    """Return structured transform/depth continuity samples and violation counts."""
    cameras = [_camera(scene) for scene in video.scenes]
    issues, reversals, boundary_jumps, max_jump = _boundary_issues(video, cameras)
    return {"samples": _sample_transforms(video, cameras), "issues": issues,
            "reversals": reversals, "boundary_jumps": boundary_jumps, "max_jump": max_jump}


def continuity_findings(video: SequentialScene) -> list[dict]:
    """Return structured warning records for undeclared same-master issues and mid-clip reversals."""
    return [issue for issue in continuity_report(video)["issues"] if not issue.get("declared")]


def check_cinematic_continuity(video: SequentialScene, *, strict: bool = False) -> None:
    """Reject mismatched direct cuts within declared continuity groups (or all same-master pairs when `strict=True`).

    Legacy timelines without `camera.continuity` remain buildable when `strict=False`;
    use `continuity_findings()` or `continuity_report()` to surface undeclared warnings.
    """
    if strict:
        report = continuity_report(video)
        if report["issues"]:
            first = report["issues"][0]
            raise VidkitError("cinematic continuity: " + "; ".join(first["problems"]),
                              scene=first["scene"], second=first["second"],
                              fix="match rendered crops and camera speed, or remove mid-clip reversals")
        return
    cameras = [_camera(scene) for scene in video.scenes]
    fps = video.composition.fps
    for index, (left, right) in enumerate(zip(cameras, cameras[1:])):
        if not left or not right or not left.continuity or left.continuity != right.continuity:
            continue
        slot = video.slots[index]
        boundary = slot.frames / fps
        if not _same_master(left, right):
            problems = ["the continuation changes its master picture"]
        elif video.joins[index].frames:
            problems = ["the continuation uses an overlapping transition"]
        else:
            problems = list(_problems(left, right, boundary, video.slots[index + 1].frames / fps,
                                      video.composition.size, 1 / fps))
        if problems:
            raise VidkitError("cinematic continuity: " + "; ".join(problems),
                              scene=video.scenes[index + 1].name,
                              second=(slot.start + slot.frames) / fps,
                              fix="match rendered crops and camera speed, or use separate groups for a deliberate cut")
