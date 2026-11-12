"""project: the composition root and the build pipeline (SAD section 4). Skeleton: the one-clip build."""
from .contracts.builders import ClipBuilder, ManifestWriter
from .contracts.clock import Clock
from .contracts.fx_demos import FxDemoSpecs, FxDemoSuite
from .contracts.manifest import BuildManifest
from .contracts.video_projects import ProjectChecker, ProjectLoader
from .impl.cli import available_cores, compose, main, renderer, workers_for
from .impl.amn_fx_demo_specs import AmnFxDemoSpecs
from .impl.file_project_checker import FileProjectChecker
from .impl.json_build_manifest import JsonBuildManifest
from .impl.json_manifest_writer import JsonManifestWriter
from .impl.standard_fx_demo_suite import StandardFxDemoSuite
from .impl.json_project_loader import JsonProjectLoader
from .impl.standard_clip_builder import StandardClipBuilder
from .impl.console_reporter import ConsoleReporter
from .impl.system_clock import SystemClock
from .models.build import BuildRequest, BuildResult
from .models.dependencies import Dependencies
from .models.fx_demo import DemoArt, FxDemo
from .models.video_project import VideoProject

__all__ = ["FileProjectChecker", "JsonProjectLoader", "ProjectChecker", "ProjectLoader", "VideoProject", "AmnFxDemoSpecs", "DemoArt", "FxDemo", "FxDemoSpecs", "FxDemoSuite", "StandardFxDemoSuite", "BuildManifest", "BuildRequest", "BuildResult", "JsonBuildManifest", "ClipBuilder", "Clock", "ConsoleReporter", "Dependencies", "JsonManifestWriter", "ManifestWriter",
           "StandardClipBuilder", "SystemClock", "available_cores", "compose", "main", "renderer", "workers_for"]
