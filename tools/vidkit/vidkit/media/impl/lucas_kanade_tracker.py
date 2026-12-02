"""Region tracking with pyramidal Lucas-Kanade optical flow (VK-135, D-199 section 3.8, measured in EPIC-036A M2)."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.motion_tracker import MotionTracker
from ..models.track_result import TrackResult

__all__ = ["LucasKanadeTracker"]

FEATURES = 40         # corners followed inside the region
MIN_FEATURES = 6      # fewer good corners than this and the region is lost
MAX_ERROR = 30.0      # flow error above which a corner is dropped
WINDOW = 15           # search window of one pyramid level, pixels (measured against 21 and 41 in EPIC-036J: the small window follows fast motion best)
LEVELS = 5            # pyramid levels
OUTLIER_PX = 1.5      # a corner whose motion differs from the median by more than this (and 3 times the typical spread) is dropped
CUT_DIFF = 30.0       # mean grey-level change between two frames above which the shot is taken to have cut: the region is lost from there on, not guessed
ROUND_TRIP_PX = 0.7   # largest distance a corner may be from its start after following it forward and back
INSET = 4             # corners this close to the edge of the region are not used: they sit on the background


def _modules():
    try:
        import cv2
        import numpy
    except ImportError as e:
        raise VidkitError("tracking needs OpenCV and numpy, which are not installed", fix="run `pip install vidkit[motion]` (opencv-python-headless and numpy)") from e
    return cv2, numpy


class LucasKanadeTracker(MotionTracker):
    """The median motion of the corners inside the region moves the region from frame to frame; when too few corners survive, new ones are found in the region's last place,
    and when none can be found the second is marked lost and the region holds still. A cut (a sudden change of the whole picture) ends the path and is marked lost.

    >>> LucasKanadeTracker.track.__name__
    'track'
    """

    def track(self, clip: Path, box: tuple[int, int, int, int], start: float = 0.0, end: float | None = None) -> TrackResult:
        cv2, np = _modules()
        cap = cv2.VideoCapture(str(clip))
        try:
            if not cap.isOpened():
                raise VidkitError(f"cannot open {clip.name}", file=str(clip), fix="use a video file OpenCV can read (mp4, mkv)")
            fps = cap.get(cv2.CAP_PROP_FPS) or 0.0
            if fps <= 0:
                raise VidkitError(f"{clip.name} reports no frame rate", file=str(clip), fix="re-encode the clip with ffmpeg")
            cap.set(cv2.CAP_PROP_POS_FRAMES, round(start * fps))
            ok, first = cap.read()
            if not ok:
                raise VidkitError(f"{clip.name} has no frame at {start:g} s", file=str(clip), fix="use a start inside the clip")
            return self._follow(cv2, np, cap, first, box, fps, start, end)
        finally:
            cap.release()

    def _seed(self, cv2, np, gray, box: tuple[float, float, float, float]):
        h, w = gray.shape
        x0, y0, x1, y1 = (int(round(v)) for v in box)
        if not (0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h):
            raise VidkitError(f"the box {list(box)} is outside the {w}x{h} frame", fix="give `x0 y0 x1 y1` inside the frame")
        mask = np.zeros_like(gray)
        mask[y0 + INSET:y1 - INSET, x0 + INSET:x1 - INSET] = 255
        pts = cv2.goodFeaturesToTrack(gray, FEATURES, 0.01, 3, mask=mask)
        return None if pts is None or len(pts) < MIN_FEATURES else pts

    def _follow(self, cv2, np, cap, first, box, fps: float, start: float, end: float | None) -> TrackResult:
        gray = cv2.cvtColor(first, cv2.COLOR_BGR2GRAY)
        pts = self._seed(cv2, np, gray, box)
        if pts is None:
            raise VidkitError("the box has too little detail to follow", fix="choose a box over a textured part (edges, corners), not a flat sky or wall")
        half = ((box[2] - box[0]) / 2.0, (box[3] - box[1]) / 2.0)
        cx, cy = (box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0
        samples, lost, i = [(start, cx, cy)], [], 1
        while end is None or start + i / fps <= end + 1e-9:
            ok, frame = cap.read()
            if not ok:
                break
            nxt = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            if float(np.abs(nxt.astype(np.int16) - gray.astype(np.int16)).mean()) > CUT_DIFF:
                lost.append(start + i / fps)                      # a cut: nothing says where the region went, so the path ends here
                break
            moved = self._flow(cv2, np, gray, nxt, pts)
            if moved is None:
                pts = self._seed(cv2, np, nxt, (cx - half[0], cy - half[1], cx + half[0], cy + half[1]))
                if pts is None:
                    lost.append(start + i / fps)
                    pts = np.empty((0, 1, 2), np.float32)
            else:
                (dx, dy), pts = moved
                cx, cy = cx + dx, cy + dy
                if len(pts) < FEATURES // 2:                          # refresh the corners so the region does not run out of them
                    fresh = self._seed(cv2, np, nxt, (cx - half[0], cy - half[1], cx + half[0], cy + half[1]))
                    pts = pts if fresh is None else fresh
            samples.append((start + i / fps, cx, cy))
            gray, i = nxt, i + 1
        return TrackResult((gray.shape[1], gray.shape[0]), tuple(samples), tuple(lost))

    @staticmethod
    def _flow(cv2, np, prev, nxt, pts):
        """`((dx, dy), kept corners)` or `None` when fewer than `MIN_FEATURES` corners were followed."""
        if len(pts) < MIN_FEATURES:
            return None
        win = (WINDOW, WINDOW)
        new, status, err = cv2.calcOpticalFlowPyrLK(prev, nxt, pts, None, winSize=win, maxLevel=LEVELS)
        back, status_b, _ = cv2.calcOpticalFlowPyrLK(nxt, prev, new, None, winSize=win, maxLevel=LEVELS)
        round_trip = np.hypot(*(back - pts).reshape(-1, 2).T)       # forward then backward must return to the start: a corner that does not is unreliable
        good = (status.reshape(-1) == 1) & (status_b.reshape(-1) == 1) & (err.reshape(-1) < MAX_ERROR) & (round_trip < ROUND_TRIP_PX)
        if int(good.sum()) < MIN_FEATURES:
            return None
        flow = (new[good] - pts[good]).reshape(-1, 2)
        step = np.median(flow, axis=0)
        agree = np.hypot(*(flow - step).T) <= max(OUTLIER_PX, 3.0 * float(np.median(np.hypot(*(flow - step).T))))     # corners that moved with the region, not with the background
        if int(agree.sum()) < MIN_FEATURES:
            return None
        step = np.median(flow[agree], axis=0)
        return (float(step[0]), float(step[1])), new[good][agree]
