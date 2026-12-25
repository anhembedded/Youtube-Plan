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
    depth_end = left.depth_offsets(boundary, size)
    depth_start = right.depth_offsets(0.0, size)
    if len(depth_end) != len(depth_start) or any(abs(x) > size[0] * 0.001
                                                for x in _difference(depth_start, depth_end)):
        yield "depth plate position jumps at the cut"
    if any(abs(x) / step > 0.005 for x in _difference(after, before)):
        yield "camera speed changes by more than 0.005 per second"


def check_cinematic_continuity(video: SequentialScene) -> None:
    """Reject mismatched direct cuts within an explicitly declared group."""
    cameras = [_camera(scene) for scene in video.scenes]
    fps = video.composition.fps
    for index, (left, right) in enumerate(zip(cameras, cameras[1:])):
        if not left or not right or not left.continuity or left.continuity != right.continuity:
            continue
        slot = video.slots[index]
        boundary = slot.frames / fps
        same_master = (left.master_id == right.master_id if left.master_id and right.master_id
                       else left.picture_identity is right.picture_identity)
        if not same_master:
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
