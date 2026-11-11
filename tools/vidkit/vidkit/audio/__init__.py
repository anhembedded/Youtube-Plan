"""audio: sound tracks (SAD section 4). Skeleton: a silent track."""
from .contracts.track_writer import TrackWriter
from .impl.wave_track_writer import WaveTrackWriter

__all__ = ["TrackWriter", "WaveTrackWriter"]
