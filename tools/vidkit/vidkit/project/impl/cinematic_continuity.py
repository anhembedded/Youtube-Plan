"""Check rendered crop, depth position/scale, and clamp warnings across cinematic continuations (D-251)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CinematicFullbleed
from vidkit.qa import Finding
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
        if any(d > 1e-6 for d in diffs) and any(d < -1e-6 for d in diffs):
            hits.append(name)
    return tuple(hits)


def _depth_boundary_problems(left, right, boundary, size, step):
    depth_end, depth_start = left.depth_offsets(boundary, size), right.depth_offsets(0.0, size)
    scale_end = left.depth_scales(boundary) if hasattr(left, "depth_scales") else ()
    scale_start = right.depth_scales(0.0) if hasattr(right, "depth_scales") else ()
    pos_tol, scale_tol = size[0] * 0.001, 0.005
    if depth_end and not depth_start:
        if any(abs(x) > pos_tol for x in depth_end):
            yield "depth plate position jumps to 0 exiting hero"
        if any(abs(s - 1.0) > scale_tol for s in scale_end):
            yield "depth plate scale jumps to 1.0 exiting hero"
        return
    if depth_start and not depth_end:
        if any(abs(x) > pos_tol for x in depth_start):
            yield "depth plate position jumps from 0 entering hero"
        if any(abs(s - 1.0) > scale_tol for s in scale_start):
            yield "depth plate scale jumps from 1.0 entering hero"
        return
    if len(depth_end) != len(depth_start) or any(abs(x) > pos_tol for x in _difference(depth_start, depth_end)):
        yield "depth plate position jumps at the cut"
    elif depth_end:
        d_before = _difference(depth_end, left.depth_offsets(boundary - step, size))
        d_after = _difference(right.depth_offsets(step, size), depth_start)
        if any(a * b < 0 and min(abs(a), abs(b)) > 1e-4 for a, b in zip(d_before, d_after)):
            yield "depth parallax reverses at the cut"
    if len(scale_end) == len(scale_start) and any(abs(a - b) > scale_tol for a, b in zip(scale_end, scale_start)):
        yield "depth plate scale jumps at the cut"


def _problems(left, right, boundary, right_duration, size, step):
    end, start = _transform(left, boundary, size), _transform(right, 0.0, size)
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
    yield from _depth_boundary_problems(left, right, boundary, size, step)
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
    """Return structured records for undeclared same-master issues and mid-clip reversals."""
    return [issue for issue in continuity_report(video)["issues"] if not issue.get("declared")]


def continuity_lint_findings(video: SequentialScene) -> list[Finding]:
    """Single lint path emitting ``LINT-CAM-CONT`` errors and ``LINT-CLAMP`` warnings (RF-05, RF-19)."""
    if not hasattr(video, "scenes"):
        return []
    out: list[Finding] = [
        Finding("LINT-CAM-CONT", "; ".join(ci["problems"]), ci["scene"], ci["second"], "error",
                fix="match rendered crops/parallax/scale/speeds (or return hero to 0/1.0 before exiting) or declare camera.continuity")
        for ci in continuity_findings(video)
    ]
    fps = video.composition.fps
    for scene, slot in zip(video.scenes, video.slots):
        cam = _camera(scene)
        for msg in (getattr(cam, "clamp_warnings", ()) if cam is not None else ()):
            out.append(Finding("LINT-CLAMP", msg, scene.name, round(slot.start / fps, 4), "warning",
                               fix="stay within skin-safe caps or adjust the value explicitly"))
    return out


def check_cinematic_continuity(video: SequentialScene, *, strict: bool = False) -> None:
    """Reject continuity violations via ``continuity_report()`` (single traversal loop)."""
    report = continuity_report(video)
    candidates = report["issues"] if strict else [i for i in report["issues"] if i.get("declared")]
    if candidates:
        first = candidates[0]
        raise VidkitError("cinematic continuity: " + "; ".join(first["problems"]),
                          scene=first["scene"], second=first["second"],
                          fix="match rendered crops, parallax, scale and camera speed, or use separate groups for a deliberate cut")
