"""Plans all sound cues (voice, music bed, scene music, SFX) and loudness (EPIC-016D, CR-5, AC3)."""
from __future__ import annotations

import dataclasses
from pathlib import Path

from vidkit.audio import BelowVoiceBedPlanner, LevelMeter, SceneSpan
from vidkit.core import Loudness, Reporter, SoundCue, VidkitError
from vidkit.qa import Finding

from ..contracts.audio_planner import AudioPlanner
from ..contracts.video_builder import MomentResolver
from ..models.niche_pack import NichePack
from ..models.scene_model import SceneFileSpec, SceneMusicSpec, SceneSpec, SfxSpec
from ..models.video_project import VideoProject
from .scene_file_guard import guarded
from .sound_ids import is_sound_path, logical_id

__all__ = ["ProjectAudioPlanner"]


class ProjectAudioPlanner(AudioPlanner):
    """Plans sound cues and loudness for a video project from a SceneFileSpec."""

    def __init__(self, meter: LevelMeter | None = None, pack: NichePack | None = None, reporter: Reporter | None = None) -> None:
        self._meter = meter
        self._pack = pack or NichePack("default")
        self._reporter = reporter
        self.boost_warnings: list[Finding] = []

    def plan_sounds(self, spec: SceneFileSpec, project: VideoProject, spans: dict[str, SceneSpan],
                    resolver: MomentResolver, file: str) -> tuple[SoundCue, ...]:
        self.boost_warnings = []
        levels = spec.sound_levels
        voice_db = spec.voice_mean_db if spec.voice_mean_db is not None else self._mean(project.voice, None, file)
        cues: list[SoundCue] = [SoundCue(project.voice, 0.0, 0.0, kind="voice"), *self._bed(project, spec, voice_db, file)]
        active_music: dict[str, int] = {}
        for s in spec.scenes:
            with guarded(file, s.name):
                fx_list = [getattr(l, "fx", "") for l in s.layers]
                sfx_ids = {logical_id(sfx.id) for sfx in s.sfx}
                if "FX-25" in fx_list and not any(sid in sfx_ids for sid in ("SFX-12", "SFX-13", "SFX-02", "SFX-19", "SFX-50")):
                    raise VidkitError("scene has FX-25 flash without synchronized audio SFX cue (LINT-SFX-SYNC)",
                                      file=file, scene=s.name, fix="add an SFX-12, SFX-13, SFX-19 or SFX-50 cue to `sfx`")
                if "FX-27" in fx_list and "SFX-16" not in sfx_ids:
                    raise VidkitError("scene has FX-27 sonar rings without synchronized sonar SFX cue (LINT-SFX-SYNC)",
                                      file=file, scene=s.name, fix="add an SFX-16 cue to `sfx`")
                active_music = self._scene_music(project, spec, s, spans, resolver, voice_db, file, cues, active_music)
                cues.extend(self._sfx_cue(project, levels, s, sfx, spans[s.name], resolver, voice_db, file, spec) for sfx in s.sfx)
        return tuple(cues)

    def plan_loudness(self, spec: SceneFileSpec) -> Loudness | None:
        if spec.loudness is None:
            return self._pack.loudness
        tp = [spec.loudness.true_peak_db] if spec.loudness.true_peak_db is not None else []
        return Loudness(spec.loudness.lufs, *tp)

    def _mean(self, path: Path, scene: str | None, file: str) -> float:
        if self._meter is None:
            raise VidkitError(f"the level of {path.name} is not in the scene file and there is no meter to measure it", file=file, scene=scene,
                              fix="write `[offset, file_mean_db]` in `sound_levels` or build with the level meter")
        return self._meter.mean_db(path)

    def _bed(self, project: VideoProject, spec: SceneFileSpec, voice_db: float, file: str) -> list[SoundCue]:
        if project.music is None:
            return []
        planner = BelowVoiceBedPlanner(*self._pack.bed_below_db)
        below = spec.music_below_db if spec.music_below_db is not None else self._pack.bed_default_db
        return [dataclasses.replace(planner.cue(project.music, voice_db, self._mean(project.music, None, file), below), kind="bgm")]

    def _cap_sfx_boost(self, raw_db: float, offset: float, mean: float, sfx_id: str, wav_path: Path, scene_name: str, at: float) -> float:
        cap = float(self._pack.sfx_max_gain_db)
        if raw_db <= cap:
            return raw_db
        msg = (f"sound effect {sfx_id} ({wav_path.name}) raw boost {raw_db:+.1f} dB "
               f"(offset={offset:g}, file_mean={mean:.1f} dB) exceeds cap {cap:+.1f} dB; clamped to {cap:+.1f} dB")
        finding = Finding(
            "LINT-SFX-BOOST", msg, scene_name, at, "warning", file=str(wav_path),
            fix="lower offset, use a hotter/trimmed SFX recording, or adjust pack sfx_max_gain_db",
        )
        self.boost_warnings.append(finding)
        if self._reporter is not None:
            self._reporter.warn(f"LINT-SFX-BOOST {scene_name} {at:.1f} s: {msg}")
            self._reporter.record_finding("LINT-SFX-BOOST", "warning", msg, scene_name, at, str(wav_path), finding.fix)
        return cap

    def _sfx_mean(self, path: Path, scene: str, file: str) -> float:
        if self._meter is not None and hasattr(self._meter, "active_mean_db"):
            return self._meter.active_mean_db(path)
        return self._mean(path, scene, file)

    def _sfx_level(self, sfx: SfxSpec, lvl, wav_path: Path, scene_name: str, file: str) -> tuple[str, float, float]:
        mode = getattr(sfx, "gain_mode", "relative")
        if mode not in ("relative", "absolute"):
            raise VidkitError(f"sound effect {sfx.id} has invalid gain_mode {mode!r}", file=file, scene=scene_name, fix='use "relative" or "absolute"')
        offset = lvl.offset_db
        mean = 0.0 if mode == "absolute" else (lvl.file_mean_db if lvl.file_mean_db is not None else self._sfx_mean(wav_path, scene_name, file))
        max_off = self._pack.lint.sound_max_offset_db.get(logical_id(sfx.id))
        if mode == "relative" and max_off is not None and offset > max_off:
            raise VidkitError(f"sound effect {sfx.id} offset {offset:g} dB exceeds ceiling {max_off:g} dB (LINT-SFX-CEILING)",
                              file=file, scene=scene_name, fix=f"lower {sfx.id} in sound_levels to <= {max_off:g}")
        return mode, offset, mean

    def _sfx_cue(self, project: VideoProject, levels: dict, scene: SceneSpec, sfx: SfxSpec,
                 span: SceneSpan, resolver: MomentResolver, voice_db: float, file: str,
                 spec: SceneFileSpec | None = None) -> SoundCue:
        if sfx.id not in levels:
            raise VidkitError(f"sound effect {sfx.id} has no entry in sound_levels", file=file, scene=scene.name,
                              fix=f"add {sfx.id} to `sound_levels` in the scene file")
        files = [Path(sfx.id)] if is_sound_path(sfx.id) and Path(sfx.id).is_file() else sorted(Path(project.sounds).glob(f"{sfx.id}_*.mp3"))
        if not files:
            raise VidkitError(f"sound file {sfx.id} not found", scene=scene.name, file=str(project.sounds),
                              fix="point `sounds` at the folder of the SFX files")
        mode, offset, mean = self._sfx_level(sfx, levels[sfx.id], files[0], scene.name, file)
        at = span.start + resolver.at(scene.name, sfx.at)
        if at < 0:
            raise VidkitError(f"sound {sfx.id} would start before the video", file=file, scene=scene.name, second=at, fix="move its `at` later")
        raw_target_db = offset if mode == "absolute" else (voice_db + offset - mean + self._pack.sfx_gain_db)
        target_db = self._cap_sfx_boost(raw_target_db, offset, mean, sfx.id, files[0], scene.name, at)
        if project.music is not None and spec is not None:
            below = spec.music_below_db if spec.music_below_db is not None else self._pack.bed_default_db
            bed_db = voice_db - below
            if target_db < bed_db - 18.0:
                raise VidkitError(
                    f"sound effect {sfx.id} ({target_db:.1f} dB) is {bed_db - target_db:.1f} dB below music bed ({bed_db:.1f} dB), outside 18 dB audible limit (LINT-SFX-LEVEL)",
                    file=file, scene=scene.name, fix="raise offset in sound_levels, pack sfx_gain_db, or pack sfx_max_gain_db (if clamped by LINT-SFX-BOOST)"
                )
        seconds = sfx.seconds if sfx.seconds is not None else (span.start + resolver.at(scene.name, sfx.until) - at) if sfx.until is not None else None
        if seconds is not None and seconds <= 0:
            raise VidkitError(f"sound {sfx.id} would play for {seconds:g} s", file=file, scene=scene.name, fix="make `until` later than `at`, or `seconds` above 0")
        try:
            return SoundCue(files[0], at, target_db, sfx.loop, seconds=seconds, fade_in=sfx.fade[0], fade_out=sfx.fade[1], kind="sfx")
        except ValueError as e:
            raise VidkitError(f"sound {sfx.id}: {e}", file=file, scene=scene.name, fix="give the sound `until` or `seconds` when it fades, and keep the fades shorter than it") from e

    def _music_end(self, spec: SceneFileSpec, scene: SceneSpec, m: SceneMusicSpec,
                   spans: dict[str, SceneSpan], resolver: MomentResolver, file: str) -> tuple[float, bool]:
        if isinstance(m.until_moment, dict) and "scene" in m.until_moment:
            target = str(m.until_moment["scene"])
            if target not in spans:
                raise VidkitError(f"music `until` references unknown scene {target!r}", file=file, scene=scene.name,
                                  fix="use an existing scene name in `until.scene`")
            at = m.until_moment.get("at", "end")
            return spans[target].start + resolver.at(target, at), target == spec.scenes[-1].name
        return spans[scene.name].start + resolver.at(scene.name, m.until_moment), scene is spec.scenes[-1]

    def _scene_music(self, project: VideoProject, spec: SceneFileSpec, scene: SceneSpec, spans: dict[str, SceneSpan],
                     resolver: MomentResolver, voice_db: float, file: str, cues: list[SoundCue],
                     active_music: dict[str, int]) -> dict[str, int]:
        if not scene.music:
            return {}
        scene_cues: list[SoundCue] = []
        next_active: dict[str, int] = {}
        for m in scene.music:
            if m.continue_prev:
                if m.id not in active_music:
                    raise VidkitError(f"music {m.id} has continue=true in {scene.name} without an active {m.id} in the previous scene",
                                      file=file, scene=scene.name, fix="start the track in an earlier scene or remove `continue`")
                end, is_last = self._music_end(spec, scene, m, spans, resolver, file)
                idx = active_music[m.id]
                prev = cues[idx]
                new_sec = max(prev.seconds or 0.0, (end + (0.0 if is_last else m.fade[1])) - prev.start)
                cues[idx] = dataclasses.replace(prev, seconds=new_sec, fade_out=m.fade[1])
                next_active[m.id] = idx
                continue
            cue = self._one_music(project, spec, scene, m, spans, resolver, voice_db, file)
            scene_cues.append(cue)
            cues.append(cue)
            next_active[m.id] = len(cues) - 1
        for a, b in zip(scene_cues, scene_cues[1:]):
            if b.start < a.start + (a.seconds or 0) - (0.0 if scene is spec.scenes[-1] else a.fade_out) - 1e-6:
                raise VidkitError(f"two music entries of {scene.name} overlap: {b.path.name} starts at {b.start:.2f} s, before {a.path.name} ends",
                                  scene=scene.name, file=file, fix="make `from` of an entry later than `until` of the one before it")
        return next_active

    def _one_music(self, project: VideoProject, spec: SceneFileSpec, scene: SceneSpec, m: SceneMusicSpec,
                   spans: dict[str, SceneSpan], resolver: MomentResolver, voice_db: float, file: str) -> SoundCue:
        folder = project.music_dir
        files = [Path(m.id)] if is_sound_path(m.id) and Path(m.id).is_file() else sorted(Path(folder).glob(f"{m.id}_*.mp3")) if folder is not None else []
        if not files:
            raise VidkitError(f"music file {m.id} not found", scene=scene.name, file=str(folder) if folder else file,
                              fix="set `music_dir` in the inputs of project.json to the folder of the BGM files")
        below = m.below_db if m.below_db is not None else (spec.music_below_db if spec.music_below_db is not None else self._pack.bed_default_db)
        cue = BelowVoiceBedPlanner(*self._pack.bed_below_db).cue(files[0], voice_db, self._mean(files[0], scene.name, file), below)
        start = spans[scene.name].start + resolver.at(scene.name, m.from_moment)
        end, is_last = self._music_end(spec, scene, m, spans, resolver, file)
        if end <= start:
            raise VidkitError(f"the music of {scene.name} would play for {end - start:g} s", file=file, scene=scene.name, fix="make `until` later than `from`")
        try:
            return dataclasses.replace(cue, start=start, seconds=end - start + (0.0 if is_last else m.fade[1]), fade_in=m.fade[0], fade_out=m.fade[1], kind="bgm")
        except ValueError as e:
            raise VidkitError(f"the music of {scene.name}: {e}", file=file, scene=scene.name, fix="shorten `fade` or lengthen the scene") from e
