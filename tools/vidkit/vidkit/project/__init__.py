"""project: the composition root and the build pipeline (SAD section 4). Skeleton: the one-clip build."""
from .contracts.builders import ClipBuilder, ManifestWriter
from .contracts.clock import Clock
from .impl.cli import available_cores, compose, main, renderer, workers_for
from .impl.json_manifest_writer import JsonManifestWriter
from .impl.standard_clip_builder import StandardClipBuilder
from .impl.console_reporter import ConsoleReporter
from .impl.system_clock import SystemClock
from .models.build import BuildRequest, BuildResult
from .models.dependencies import Dependencies

__all__ = ["BuildRequest", "BuildResult", "ClipBuilder", "Clock", "ConsoleReporter", "Dependencies", "JsonManifestWriter", "ManifestWriter",
           "StandardClipBuilder", "SystemClock", "available_cores", "compose", "main", "renderer", "workers_for"]
