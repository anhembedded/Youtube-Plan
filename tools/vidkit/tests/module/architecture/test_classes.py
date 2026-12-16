import ast
import dataclasses
import enum
import importlib
import inspect
import unittest

from tests.module.architecture.source_tree import LAYERS, MODULES, PKG, all_classdefs, py_files, trees

MAX_FUNCTION_LINES = 40     # set at M0 from the measured code (longest function 22 lines); only ever lowered

# VK-49: the only classes that may be concrete-only, keyed `module.Class`. Adding to this list needs the owner (D-072).
DATA_ALLOWLIST = {
    "core.Composition": "immutable value", "core.Span": "immutable value", "core.Rect": "immutable value", "core.CameraBox": "immutable value", "core.CameraKey": "immutable value", "core.Crop": "immutable value", "core.CropKey": "immutable value", "core.TextShadow": "immutable value", "core.TextStyle": "immutable value", "core.Picture": "immutable value", "core.ImagePatch": "immutable value (EPIC-016E, PRB-4)", "core.SoundCue": "immutable value", "core.Loudness": "immutable value", "qa.ReviewProfile": "immutable value", "qa.Levels": "immutable value", "qa.SubtitleLine": "immutable value", "qa.CheckRow": "immutable value", "qa.Sheets": "immutable value", "project.LintSettings": "immutable value", "project.SubtitleStyle": "immutable value", "project.ScriptTemplate": "immutable value", "project.VoiceSettings": "immutable value", "project.JoinSettings": "immutable value", "project.AssetSettings": "immutable value", "project.MapPolicy": "immutable value", "project.NichePack": "immutable value", "project.ScaffoldRequest": "immutable value", "project.NextStep": "immutable value", "fx.CardLine": "immutable value", "fx.GridCell": "immutable value (owner agreed, chat 2026-11-13, FX-16)", "fx.HighlightMark": "immutable value (EPIC-018C, FX-24)", "fx.Track": "immutable value (owner, chat 2026-11-15: put the animated chart into the kit, FX-18, VK-66)", "core.Theme": "immutable value",
    "timeline.EditTime": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditFrame": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditClip": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditTrack": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditPicture": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditTimeline": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditDefaults": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.PlacedClip": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.EditIssue": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.CompiledEdit": "immutable value (EPIC-041B, VK-162..166; owner 2026-12-04)",
    "timeline.TimelineError": "exception (EPIC-041B, VK-42; owner 2026-12-04)",
    "core.SubtitleTrack": "immutable value (TASK-021, VK-103; owner D-187)",
    "core.SubtitleStreamFacts": "immutable value (TASK-021, VK-103; owner D-187)",
    "core.DeliveryPlan": "immutable value (TASK-021, VK-104; owner D-187)",
    "core.MediaFacts": "immutable value", "core.Ctx": "immutable value", "niche.NicheProfile": "immutable value with one pure conversion (to_theme), no behaviour that could vary",
    "niche.SingleObjectRequest": "immutable value", "niche.ComparisonRequest": "immutable value", "niche.MapJourneyRequest": "immutable value", "niche.ArchivePhotoRequest": "immutable value", "niche.TimelineRequest": "immutable value", "project.BuildRequest": "immutable value", "project.BuildResult": "immutable value",
    "project.Dependencies": "immutable value", "qa.Finding": "immutable value", "qa.Item": "immutable value", "assets.AssetRecord": "immutable value", "assets.AssetIssue": "immutable value", "scene.Slot": "immutable value", "scene.Join": "immutable value",
    "scene.PlacedLayer": "immutable value", "scene.LayerKind": "immutable enum (EPIC-016G, PRB-9)", "project.FxDemo": "immutable value", "project.BuiltVideo": "immutable value", "project.SceneScope": "immutable value with one delegating method (at), no behaviour that could vary", "audio.Cue": "immutable value", "audio.Pause": "immutable value", "audio.Pauses": "immutable value", "audio.PausePlan": "immutable value", "audio.SentenceSpan": "immutable value", "audio.SubtitleDraft": "immutable value", "audio.PauseMark": "immutable value (owner, chat 2026-11-15, VK-65)", "audio.PacingRules": "immutable value with one lookup (range_of), no behaviour that could vary (VK-65)", "audio.PacingFinding": "immutable value (VK-65)", "audio.SceneStats": "immutable value (VK-65)", "audio.PacingReport": "immutable value (VK-65)", "audio.SceneSpan": "immutable value", "project.VideoProject": "immutable value", "project.DemoArt": "immutable value", "media.EncodeProfile": "immutable value (two named levels, no behaviour that could vary)",
    "assets.CutoutSettings": "immutable value (EPIC-024, VK-93)", "assets.CutoutReport": "immutable value (EPIC-024, VK-93)", "assets.Cutout": "immutable value (EPIC-024, VK-93)",
    "assets.MattingUnavailable": "exception", "project.CutoutOptions": "immutable value (EPIC-024, VK-93)",
    "project.StoryboardOptions": "immutable value (EPIC-031, VK-101; owner Q-038)",
    "project.KeySpec": "immutable value (EPIC-029, VK-98; owner Q-038)",
   
    "project.DescribeOptions": "immutable value (EPIC-029, VK-98; owner Q-038)",
    "project.RenderProfile": "immutable value (EPIC-025, VK-94)", "project.MotionSettings": "immutable value (EPIC-025, VK-95)",
    "project.BuildOptions": "immutable value (EPIC-016C, VK-79)", "project.MakeOptions": "immutable value (EPIC-016C, VK-79)", "project.CheckOptions": "immutable value (EPIC-016C, VK-79)", "project.FrameOptions": "immutable value (EPIC-016C, VK-79)", "project.SceneOptions": "immutable value (EPIC-016C, VK-79)", "project.ReviewOptions": "immutable value (EPIC-016C, VK-79)", "project.ReviewResult": "immutable value (EPIC-016C, VK-79)", "project.NextOptions": "immutable value (EPIC-016C, VK-79)", "project.FxDemoOptions": "immutable value (EPIC-016C, VK-79)", "project.BenchOptions": "immutable value (EPIC-016C, VK-79)",
    "project.LayerOrigin": "immutable value (EPIC-034E, VK-107; owner Q-045, SRC-532)", "project.LayerInfo": "immutable value (EPIC-034E, VK-107; owner Q-045, SRC-532)", "project.FrameInfo": "immutable value (EPIC-034E, VK-107; owner Q-045, SRC-532)",
    "project.RunEstimate": "immutable value with two pure conversions (to_dict, line), no behaviour that could vary (EPIC-034I, VK-112; owner Q-045, SRC-532)",
    "project.DoctorOptions": "immutable value (EPIC-034C, VK-111; owner Q-045, SRC-532)",
    "media.TrackResult": "immutable path of a tracked region with one range check (EPIC-036J, VK-135)",
    "audio.EnvelopeSamples": "immutable list of loudness values with one range check (EPIC-036N, VK-139)",
    "fx.WarpPin": "immutable value with one range check (EPIC-036K, VK-136; owner Q-049, SRC-543)",
    "fx.TimeMapPoint": "immutable value with one range check (EPIC-036I, VK-134; owner Q-049, SRC-543)",
    "fx.ParticlePreset": "immutable value with one range check (EPIC-036H, VK-133; owner Q-049, SRC-543)",
    "fx.EffectSpec": "immutable value with one lookup (EPIC-036G, VK-132; owner Q-049, SRC-543)",
    "fx.TrimRange": "immutable value with one validation and one flag (EPIC-036F, VK-131; owner Q-049, SRC-543)",
    "scene.AdjustSpec": "immutable value with one pure description (EPIC-036D, VK-129; owner Q-049, SRC-543)",
    "scene.ParentLink": "immutable value (EPIC-036C, VK-128; owner Q-049, SRC-543)",
    "intent.PictureMeta": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.IntentPack": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.VideoRegistry": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.ShotIntent": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.IntentScene": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.ExpandedEntry": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "intent.ExpansionResult": "immutable value (EPIC-035D, VK-113; owner SRC-535)",
    "project.SoundOptions": "immutable value (EPIC-034H, VK-110; owner Q-045, SRC-532)", "project.SceneSound": "immutable value (EPIC-034H, VK-110; owner Q-045, SRC-532)",
    "project.Diagnostic": "immutable value (EPIC-016D, VK-42)", "project.CameraKeySpec": "immutable value (EPIC-016D, PRB-7)", "project.CameraSpec": "immutable value (EPIC-016D, PRB-7)", "project.TitleSpec": "immutable value (EPIC-016D, PRB-7)", "project.SubtitleOverrideSpec": "immutable value (EPIC-016D, PRB-7)", "project.BaseLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.PushLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.PanLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.SpotlightLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.BracketLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.LoupeLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.SplitLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.CardLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.MapDeclarationSpec": "immutable value (EPIC-016D, PRB-7)", "project.JourneyLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.TimelineLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.GridLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.FootageLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.TrackLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.SourceTagLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.DatelineLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.EndCardLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.ObjectCaptionLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.MiniMapLayerSpec": "immutable value (EPIC-016D, PRB-7)", "project.DocumentHighlightLayerSpec": "immutable value (EPIC-018C, FX-24)", "project.ArtilleryFlashLayerSpec": "immutable value (EPIC-018D, FX-25)", "project.SfxSpec": "immutable value (EPIC-016D, PRB-7)", "project.SceneMusicSpec": "immutable value (EPIC-016D, PRB-7)", "project.JoinSpec": "immutable value (EPIC-016D, PRB-7)", "project.LoudnessSpec": "immutable value (EPIC-016D, PRB-7)", "project.SoundLevelSpec": "immutable value (EPIC-016D, PRB-7)", "project.SceneSpec": "immutable value (EPIC-016D, PRB-7)", "project.SceneFileSpec": "immutable value (EPIC-016D, PRB-7)",
    "core.VidkitError": "exception", "assets.AssetError": "exception", "assets.FontNotFound": "exception",
    "assets.ImageTooLarge": "exception", "media.MediaError": "exception", "media.ToolNotFound": "exception", "qa.LintFailed": "exception", "qa.CheckFailed": "exception", "qa.QaError": "exception", "scene.SceneError": "exception", "render.RenderError": "exception", "audio.AudioError": "exception", "scene.UnfingerprintableError": "exception (EPIC-039D, VK-145)",
    "comic.PolygonPoint": "immutable value (EPIC-040C, VK-156; owner SRC-552)",
    "comic.SplitKeyframe": "immutable value (EPIC-042D, VK-170; owner 2026-12-05)",
    "comic.PanelSpec": "immutable value (EPIC-040C, VK-156; owner SRC-552)",
    "comic.LayerRegion": "immutable value (EPIC-040C, VK-157; owner SRC-552)",
    "comic.MasterFrameSpec": "immutable value (EPIC-040C, VK-157; owner SRC-552)",
    "comic.SpeechBubbleSpec": "immutable value (EPIC-040C, VK-158; owner SRC-552)",
    "comic.SfxTextSpec": "immutable value (EPIC-040C, VK-158; owner SRC-552)",
    "comic.ManpuAnchorSpec": "immutable value (EPIC-040C, VK-159; owner SRC-552)",
    "comic.CharacterProfile": "immutable value (EPIC-040C, VK-160; owner SRC-552)",
    "comic.SignatureFxPreset": "immutable value (EPIC-040C, VK-160; owner SRC-552)",
    "comic.CharacterBundle": "immutable value (EPIC-040C, VK-160; owner SRC-552)",
    "comic.ComicMotionTag": "immutable value (EPIC-040C, VK-161; owner SRC-552)",
    "comic.ComicError": "exception (EPIC-040C, VK-42; owner SRC-552)",
    "qa.PictureShot": "immutable value (EPIC-051B, VK-178; owner approved in chat 2026-12-16 ("Duyệt"), EPIC-051)",
    "qa.OverlayShot": "immutable value (EPIC-051B, VK-178; owner approved in chat 2026-12-16 ("Duyệt"), EPIC-051)",
    "qa.JoinUse": "immutable value (EPIC-051B, VK-178; owner approved in chat 2026-12-16 ("Duyệt"), EPIC-051)",
    "qa.BedShot": "immutable value (EPIC-051B, VK-178; owner approved in chat 2026-12-16 ("Duyệt"), EPIC-051)",
    "qa.TimelineView": "immutable value (EPIC-051B, VK-178; owner approved in chat 2026-12-16 ("Duyệt"), EPIC-051)",
}


def classes_in(layer):
    """Yield (module, file, class) for every class defined in `<module>/<layer>/`; a class defined anywhere but the top level fails."""
    for m in MODULES:
        for f in py_files(PKG / m / layer):
            if f.name == "__init__.py":
                continue
            name = ".".join(f.relative_to(PKG.parent).with_suffix("").parts)
            mod = importlib.import_module(name)
            for node, top in all_classdefs(ast.parse(f.read_text(encoding="utf-8"))):
                assert top, f"{f}: class {node.name} must be defined at the top level of the file"
                yield m, f, getattr(mod, node.name)


class TestAbstractByDefault(unittest.TestCase):
    def test_no_class_is_defined_inside_a_function_or_class(self):
        for path, tree in trees():
            for node, top in all_classdefs(tree):
                self.assertTrue(top, f"{path}: nested class {node.name}")

    def test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed(self):
        """VK-49: contracts hold abstract classes with abstract methods, impl classes are concrete and implement one, models hold only
        listed values and errors."""
        abstract = []
        for m, f, c in classes_in("contracts"):
            self.assertTrue(inspect.isabstract(c), f"{f}: {c.__name__} in contracts/ must be abstract")
            self.assertTrue(issubclass(c, __import__("abc").ABC), f"{f}: {c.__name__} must derive from abc.ABC (not Protocol)")
            abstract.append(c)
        self.assertTrue(abstract)
        for m, f, c in classes_in("impl"):
            self.assertFalse(inspect.isabstract(c), f"{f}: {c.__name__} in impl/ must be concrete")
            self.assertTrue(any(issubclass(c, a) and c is not a for a in abstract), f"{f}: {c.__name__} implements no abstract class")
        seen = set()
        for m, f, c in classes_in("models"):
            key = f"{m}.{c.__name__}"
            seen.add(key)
            is_value = (dataclasses.is_dataclass(c) and c.__dataclass_params__.frozen) or issubclass(c, enum.Enum)
            self.assertTrue(is_value or issubclass(c, Exception), f"{f}: {c.__name__} in models/ must be a frozen dataclass, enum or exception")
            self.assertIn(key, DATA_ALLOWLIST, f"{key} is concrete-only and not in the exception list (needs the owner)")
        self.assertEqual(set(DATA_ALLOWLIST) - seen, set(), "an allowlist entry no longer exists: remove it")

    def test_public_api_has_docstring_with_example_and_all_examples_run(self):
        """VK-40: every public class and function has a docstring with a `>>>` example (presence), and every example in the package runs."""
        import doctest
        import pkgutil
        failed = 0
        for m in MODULES:
            root = importlib.import_module(f"vidkit.{m}")
            self.assertTrue(hasattr(root, "__all__"), f"vidkit.{m} declares no __all__ (code rules 5.3)")
            for name in root.__all__:
                obj = getattr(root, name)
                if not (inspect.isclass(obj) or inspect.isfunction(obj)) or not obj.__module__.startswith("vidkit"):
                    continue
                self.assertTrue(obj.__doc__ and ">>>" in obj.__doc__, f"vidkit.{m}.{name} has no docstring example")
            for info in pkgutil.walk_packages(root.__path__, f"vidkit.{m}."):
                failed += doctest.testmod(importlib.import_module(info.name)).failed
        self.assertEqual(failed, 0)


class TestLayout(unittest.TestCase):
    def test_layout_one_level_per_directory_and_size_limits(self):
        """VK-50: a module root holds only __init__.py; sub-folders are contracts, models or impl; no file is over 400 lines, no function over 40."""
        for m in MODULES:
            root = PKG / m
            self.assertEqual(sorted(p.name for p in root.glob("*.py")), ["__init__.py"], f"{m}: the module root must hold only __init__.py")
            subs = {p.name for p in root.iterdir() if p.is_dir() and p.name != "__pycache__"}
            self.assertTrue(subs <= set(LAYERS), f"{m}: unexpected folders {subs - set(LAYERS)}")
            for s in subs:
                self.assertTrue((root / s / "__init__.py").exists(), f"{m}/{s} has no __init__.py")
                self.assertTrue([f for f in py_files(root / s) if f.name != "__init__.py"], f"{m}/{s} is empty")
        for f in py_files(PKG):
            for node in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    self.assertLessEqual(node.end_lineno - node.lineno + 1, MAX_FUNCTION_LINES, f"{f}: {node.name} is too long")
        for base in (PKG, PKG.parent / "tests"):
            for f in py_files(base):
                self.assertLessEqual(len(f.read_text(encoding="utf-8").splitlines()), 400, f"{f} is over 400 lines")
        remotion_root = PKG.parent / "remotion"
        for sub in ("src", "scripts"):
            if (remotion_root / sub).is_dir():
                for f in sorted((remotion_root / sub).rglob("*")):
                    if f.is_file() and f.suffix in {".ts", ".tsx", ".mjs", ".js"}:
                        self.assertLessEqual(len(f.read_text(encoding="utf-8").splitlines()), 400, f"{f} is over 400 lines")


class TestPrivateImageAttributes(unittest.TestCase):
    def test_no_private_image_attributes_across_package(self):
        """EPIC-016E, CR-5, PRB-4: zero monkey-patched private attributes (_patch, _opaque, _ink_bounds, _shm_array) in vidkit."""
        forbidden = {"_patch", "_opaque", "_ink_bounds", "_shm_array"}
        violations = []
        for f in py_files(PKG):
            tree = ast.parse(f.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute) and node.attr in forbidden:
                    violations.append(f"{f.relative_to(PKG)}:{node.lineno} -> {node.attr}")
        self.assertEqual(violations, [], "Monkey-patched private attributes found in vidkit")
