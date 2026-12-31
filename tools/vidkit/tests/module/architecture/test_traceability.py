"""VK-46: every requirement of the SPEC marked B or N is named in at least one test.

A requirement that no test names yet must be listed in PENDING with the epic that will build it. The list may only shrink: a requirement that
has a test but is still listed fails (remove it), and so does a requirement that has no test and is not listed. Adding to PENDING needs the owner.
"""
import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TESTS = ROOT / "tests"
SPEC = ROOT / "docs" / "SPEC.md"

# requirement -> epic that will add its test (set at EPIC-009M, 2026-11-12)
PENDING = {}


def required() -> dict[str, str]:
    """`VK-nn -> milestone` for each requirement the SPEC marks B or N."""
    out = {}
    for line in SPEC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (VK-\d+) \|.*\| (M\d) · ([BNS])", line)
        if m and m[3] in "BN":
            out[m[1]] = m[2]
    return out


def named_in_tests() -> set[str]:
    """Requirement ids found in the name or docstring of a test function or test class (comments and data do not count)."""
    found: set[str] = set()
    for path in TESTS.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ClassDef) or (isinstance(node, ast.FunctionDef) and node.name.startswith("test")):
                found |= set(re.findall(r"VK-\d+", node.name + " " + (ast.get_docstring(node) or "")))
    return found


class TestTraceability(unittest.TestCase):
    def test_every_required_requirement_has_a_test_or_a_pending_entry(self):
        """VK-46: a requirement of the SPEC with no test that is not in PENDING fails, and so does a PENDING entry that already has a test."""
        req, named = required(), named_in_tests()
        untested = sorted(k for k in req if k not in named and k not in PENDING)
        self.assertEqual(untested, [], "requirements with no test: write one that names the id, or list it in PENDING with its epic (owner approval)")
        done = sorted(k for k in PENDING if k in named)
        self.assertEqual(done, [], "these have a test now: remove them from PENDING (the list only shrinks)")
        gone = sorted(k for k in PENDING if k not in req)
        self.assertEqual(gone, [], "PENDING names requirements that are not B or N in the SPEC")

    def test_the_finder_sees_a_known_test(self):
        """VK-46: the scanner is not blind: an id that other test files name is found, and ids that sit only in this file's data are not."""
        named = named_in_tests()
        self.assertIn("VK-" + "05", named)
        self.assertNotIn("VK-" + "33", named)


# VK-48: the known defects of video 07 (code rules section 4). A defect maps to its regression test, or to the epic that will add it (None as test).
KNOWN_DEFECTS = {
    "overlapping timeline plates were decoded again even when the sampler still held their prepared pixels (VP-905 review)": ("test_regression_samplers_reuse_prepared_pixels_after_source_cache_eviction", None),
    "VP-905 exhausted memory when the timeline inflated every picture before rendering and transported raster data to workers": ("test_regression_timeline_workers_draw_the_same_pixels_without_preloading", None),
    "a Matroska file of 1 frame a second was read as 2 fps and every `--draft-fps 1` build failed its own FACT-FPS check (EPIC-051C, 2026-12-16)": ("test_regression_probe_fps_mkv_1fps", None),
    "a polygon outline drawn on a tile cut in x as well as y differed by a pixel from Pillow's whole-frame outline (EPIC-052A review, 2026-12-18)": ("test_regression_polygon_outline_shifted_in_x_differs_in_pillow", None),
    "one VA photo stayed on screen 17 s of an EP-06 Short and no lint saw it (EP-06 VD-13, D-234, 2026-12-16)": ("test_regression_vk178_one_photo_held_for_17_seconds", None),
    "a photo cut by the cover fit and again by a deep zoom lost the whole scene, unseen by lint (EP-06 MO-13, D-234, 2026-12-16)": ("test_regression_vk178_a_photo_cut_twice", None),
    "a header badge was drawn into a zooming picture and drifted with the camera, unseen by lint (EP-06 VD-14, D-234, 2026-12-16)": ("test_regression_vk178_a_label_that_drifts_with_the_camera", None),
    "nearly every picture clip of an EP-06 Short zoomed in, unseen by lint (EP-06 VD-15, D-234, 2026-12-16)": ("test_regression_vk178_every_picture_zooms_in", None),
    "every join of an EP-06 video was the same crossfade, unseen by lint (D-234, 2026-12-16)": ("test_regression_vk178_one_transition_for_every_join", None),
    "the music bed sat 15.5 dB under the voice, outside the channel's 8 to 15 dB, unseen by lint (D-234, 2026-12-16)": ("test_regression_vk178_music_too_quiet_under_the_voice", None),
    "the panel-local cover crop had a box offset of -1e-13 from float rounding and a mid-slide inset frame failed to render (EPIC-044E clean-checkout build, 2026-12-09)": ("test_regression_vk175_cover_crop_never_has_a_negative_box_offset", None),
    "reply text touched the torn paper edge and paper width was fixed (EPIC-042E Owner Review 2026-12-05)": ("test_regression_reply_paper_sizes_to_content_with_safe_padding", None),
    "PDF page tree references were one object too high and Poppler could not render the booklet (EPIC-042E Owner Review, 2026-12-05)": ("test_regression_pdf_kids_resolve_to_pages_and_images", None),
    "production art disappeared silently when a photo or sprite was missing (EPIC-042E Owner Review, 2026-12-05)": ("test_regression_production_rejects_missing_photo_and_sprite", None),
    "canonical media paths were rejected as public learning text (EPIC-042E Owner Review, 2026-12-05)": ("test_regression_media_paths_are_not_public_learning_text", None),
    "canonical prompt/reply objects were printed as dictionaries (EPIC-042E Owner Review, 2026-12-05)": ("test_regression_canonical_dialogue_is_not_a_dictionary", None),
    "canonical notebook objects lost captions and calendar text (EPIC-042E Owner Review, 2026-12-05)": ("test_regression_canonical_notebook_fields_render_as_text", None),
    "a timeline wrote `sound_levels` as `[offset]` and the scene reader failed with an index error (EPIC-041E build of Pilot 01, 2026-12-04)": ("test_regression_sound_level_list_of_one_value", None),
    "a failed voice mix left a `.hash` stamp beside a partial track, so a later build reused the corrupt track (independent review of EPIC-041 B..E, 2026-12-04)": ("test_regression_a_failed_voice_mix_leaves_no_stamp", None),
    "a timeline whose lines had no subtitle left the caption file of an earlier build beside the new video (independent review of EPIC-041 B..E, 2026-12-04)": ("test_regression_no_caption_removes_the_old_file", None),
    "a sound named by an `.mp3` path was not matched by `video-sound` and skipped the SFX lints (independent review of EPIC-041 B..E, 2026-12-04)": ("test_regression_a_sound_by_path_keeps_its_lint_id", None),
    "Lint rules never read the layers inside a GroupLayer because items() stopped at the group (D-200 review B1, 2026-12-02)": ("test_regression_lint_rules_see_layers_inside_a_group", None),
    "AnimatedLayer cut its tile at bounds and dropped ink drawn outside the box (D-200 review B2, 2026-12-02)": ("test_regression_an_animated_layer_keeps_ink_past_its_bounds", None),
    "AnimatedLayer scaled and turned a whole-frame sheet about the frame centre, so a corner label drifted and a scaled label cost 60 ms a frame (D-200 section 2, 2026-12-02)": ("test_regression_a_scaled_small_layer_grows_about_its_own_centre", None),
    "a shorter alpha PNG export left the frames of the earlier longer export in the folder (independent review of EPIC-036 C..P, 2026-12-02)": ("test_regression_a_shorter_png_export_leaves_no_old_frames", None),
    "AnimatedLayer with a scale other than 1 used `canvas.width`, which does not exist, so `react` and scaled `keys` crashed when a frame was drawn (independent review of EPIC-036 C..P, 2026-12-02)": ("test_regression_scaled_animation_draws_a_real_frame", None),
    "an `adjust`, `effect` or `warp` layer with `enter`, `keys`, `depth` or other wrapper keys read a clear canvas and turned the picture black with no error (independent review of EPIC-036 C..P, 2026-12-02)": ("test_regression_a_layer_that_reads_below_rejects_wrapper_keys", None),
    "a wrapping layer (animation, mask, depth) drew its inner layer on an opaque black surface, so a layer smaller than the frame hid everything under it (found while building EPIC-036O, 2026-12-02)": ("test_regression_a_wrapped_small_layer_keeps_what_lies_under_it", None),
    "`freeze: 0` was dropped because 0 == False, so a clip meant to hold its first frame played on (independent review of EPIC-036 C..K, 2026-12-02)": ("test_regression_freeze_zero_is_a_freeze", None),
    "an untrimmed anchored circle changed from a 4 px ellipse to a 72-segment line (independent review of EPIC-036 C..K, 2026-12-02)": ("test_regression_untrimmed_anchored_shape_matches_the_old_ellipse", None),
    "an adjust layer was marked Done with no test that the layers above stay unchanged and the span limits it (independent review of EPIC-036 C..K, 2026-12-02)": ("test_regression_adjust_changes_only_what_is_below_and_only_inside_its_span", None),
    "bad numbers in warp, effect, particles and parent_offset ended as raw Python errors with no fix (independent review of EPIC-036 C..K, 2026-12-02)": ("test_regression_marks_that_cannot_be_trimmed_say_so_and_bad_numbers_name_the_scene", None),
    "the five light effects had no regression level (independent review of EPIC-036 C..K, 2026-12-02)": ("test_regression_light_effects_keep_their_measured_look", None),
    "a subtitle file that could not be replaced after a full build left the old record, so a new sound accepted stale burned words (D-070 review of TASK-021, 2026-11-30)": ("test_regression_a_locked_subtitle_file_leaves_no_record_of_the_old_picture", None),
    "a new sound muxed with `-shortest` and a copied track lost the last subtitle cue (design test of D-186, 2026-11-29)": ("test_regression_a_new_sound_keeps_the_last_cue_and_the_flags", None),
    "a test copied the build folder of a real project into Temp, tens of gigabytes a run (owner's report, 2026-11-29)": ("test_regression_tests_never_copy_the_build_folder_of_a_project", None),
    "a scenes.json holding a list stopped every command with a raw AttributeError (D-070 review of EPIC-033B, 2026-11-29)": ("test_regression_a_scene_file_that_is_a_list_is_a_reported_error", None),
    "a grey photograph lost its colour profile when cut out (second D-070 review of EPIC-024, 2026-11-29)": ("test_regression_a_grey_photograph_keeps_its_colour_profile", None),
    "474 unknown-key warnings on documented keys hid a real one (scan of 21 projects, D-178, 2026-11-29)": ("test_regression_real_projects_have_only_the_known_warnings", None),
    "a wrong value type stopped the reader with a raw ValueError (D-178 review, 2026-11-29)": ("test_regression_a_wrong_type_is_a_reported_error_not_a_traceback", None),
    "16-bit colour was read as 8-bit and cut out without a word (second D-070 review, 2026-11-29)": ("test_regression_sixteen_bit_colour_is_refused", None),
    "a contact sheet path equal to a cut-out destroyed it and two photographs shared one cut-out in the report (second D-070 review, 2026-11-29)": ("test_regression_outputs_never_replace_each_other_and_a_replaced_cutout_loses_its_old_row", None),
    "an unreadable earlier photograph stopped the cut-out report being written (second D-070 review, 2026-11-29)": ("test_regression_a_bad_earlier_photograph_does_not_cost_the_report", None),
    "a second build trimmed motion sequences a running build was drawing from (D-070 review, 2026-11-29)": ("test_regression_a_sequence_another_build_used_just_now_is_kept", None),
    "frames of the null GL fallback were cached as angle frames (D-070 review, 2026-11-29)": ("test_regression_fallback_frames_are_never_filed_under_the_failed_backend", None),
    "video-cutout turned a 16-bit scan white and shifted CMYK with exit 0 (D-070 review, 2026-11-29)": ("test_regression_pictures_whose_pixels_would_change_are_refused", None),
    "video-cutout emptied its report on a rerun and could replace a photograph (D-070 review, 2026-11-29)": ("test_regression_no_photograph_is_ever_overwritten_and_the_report_keeps_earlier_runs", None),
    "a matting model error ended the batch with a traceback and no report (D-070 review, 2026-11-29)": ("test_regression_a_failing_model_or_save_is_reported_and_leaves_no_part_file", None),
    "the test suite and a build after the run-time estimate hung: frame workers were forked from a process that had used OpenCV threads (EPIC-034, 2026-12-01; TASK-024)": ("test_regression_render_workers_never_fork_a_process_that_has_used_threads", None),
    "DL-3 flagged every build: reading the track back shifted each cue by the 21 ms AAC priming offset (EPIC-034 review, 2026-12-01)": ("test_regression_the_track_read_back_keeps_its_times_when_the_audio_starts_before_zero", None),
    "MasterFrame string paths and cutout alpha edges failed ReflectiveFingerprinter VK-145 and alpha preservation (EPIC-040B review B-1, 2026-12-03)": ("test_regression_comic_master_frame_preserves_alpha_and_fingerprint", None),
    "a mask of 250 to 254 inside the object let the edge clean-up recolour the artifact (video-cutout trial on AMN-8 photographs, 2026-11-29)": ("test_regression_a_nearly_opaque_interior_keeps_the_pixels_of_the_photograph", None),
    "video-make --draft-scale deleted the build manifest of the delivery build (EPIC-025, 2026-11-29)": ("test_regression_a_preview_or_draft_make_keeps_the_manifest_of_the_delivery_build", None),
    "the motion cache count cap could prune a sequence the running build needed (VP-022, 2026-11-29)": ("test_regression_a_build_never_loses_its_own_sequences_to_the_trim", None),
    "a map stop label could cover the map's own title and lint stayed silent (VP-022 SC-21, 2026-11-29)": ("test_regression_a_stop_label_over_the_map_title_is_reported_by_lint", None),
    "an unreadable stored scene segment was never deleted and the next build failed again (independent review of EPIC-039 D, 2026-12-03)": ("test_regression_unreadable_segment_is_deleted_and_the_next_build_draws_it", None),
    "the scene-cache key ignored edits to the class code, so a changed layer served an old picture (independent review of EPIC-039 D, 2026-12-03)": ("test_regression_vk147_editing_a_layer_changes_the_digest", None),
    "the scene cache was pruned only after the loop, so an encoder that stopped early left the store over its limit (independent review of EPIC-039 D, M4, 2026-12-03)": ("test_regression_the_store_is_pruned_even_when_the_encoder_stops_early", None),
    "--scene-cache-gb 0 emptied the cache after every build and a negative value meant no limit (independent review of EPIC-039 D, M3, 2026-12-03)": ("test_regression_zero_negative_and_words_are_refused", None),
    "titled static orientation map with location labels was flagged as empty (D-169)": ("test_regression_static_orientation_map_has_context", None),
    "the land fill covered FX-08 coordinate lines": ("test_regression_vk_72_grid_crosses_land_and_sea", None),
    "split credits containing separators lost one source": ("test_regression_split_source_separator_vk16", None),
    "night grade extinguished automatic picture credits": ("test_regression_night_grade_source_vk81", None),
    "flash disclaimer and invalid cell grid passed validation": ("test_regression_invalid_flash_and_grid_vk81", None),
    "filled glass lost tilt during descent": ("test_regression_glass_descent_vk72", None),
    "S74 zone timing and S42 horizontal cursor missing": ("test_regression_timed_zone_and_horizontal_cursor_vk72_vk81", None),
    "column credits and caption rules escaped their layout": ("test_regression_text_bounds_vk16_vk74", None),
    "the source line sat at the top of the frame with no option, so it covered the first text row of a document page (gulf-of-tonkin-1964 long/en preview frames S48 to S51 and S64, 2026-11-21)": ("test_regression_source_line_can_be_placed_below_the_first_text_row_of_a_page", None),
    "Vietnamese finding stopped video-make when its output was redirected on Windows (video 06, 2026-11-13)": ("test_regression_vietnamese_findings_print_when_output_is_redirected_on_windows", None),
    "split compare labels ran into one blot while both halves pushed in toward the divider (video 06 VP-006 SC-7, owner's review, 2026-11-16)": ("test_regression_split_compare_labels_stay_on_their_side_of_the_divider_while_the_halves_push_in", None),
    "split compare painted the grey background first, so the frame was empty grey while the halves slid in (video 06 VP-006 SC-7, owner's review, 2026-11-16)": ("test_regression_split_compare_shows_the_layer_below_while_the_halves_slide_in", None),
    "a camera with several keys slowed to a stop at each key, so a long pan stuttered (video 06 VP-006, owner's review, 2026-11-16)": ("test_regression_a_long_pan_through_several_keys_does_not_stop_at_each_key", None),
    "a pan froze in the half second join into the next scene and set off again, at every scene change of a long pan (video 06 VP-006, 49 to 52 s, owner's review, 2026-11-16)": ("test_regression_a_pan_does_not_freeze_in_the_join_into_the_next_scene", None),
    "caption shown while the voice was still silent, before its words (video 06, 2026-11-13)": ("test_regression_a_caption_does_not_show_during_the_pause_before_its_words", None),
    "camera keys written in the voice's order came out of time order and the camera went back and forth (video 06, 2026-11-13)": ("test_regression_camera_keys_that_come_out_of_time_order_are_an_error_not_a_back_and_forth", None),
    "caption left with no time when two boundaries moved to the end of one pause (independent review, 2026-11-13)": ("test_regression_pauses_close_together_never_leave_a_caption_with_no_time", None),
    "a long dash glued two words into one and a phrase of the scene file was not found (video 06 English, 2026-11-13)": ("test_regression_a_long_dash_between_words_does_not_hide_the_phrase_before_it", None),
    "sub-pixel jitter": ("test_regression_camera_subpixel_push_has_no_jitter", None),
    "hole under translucent text": ("test_regression_translucent_text_leaves_no_hole", None),
    "font not found": ("test_regression_font_found_from_other_working_directory", None),
    "zoom-out shake over the padded margin": ("test_regression_zoom_out_of_the_wide_view_does_not_shake", None),
    "any change of the video 07 output (golden frames)": ("test_regression_golden_mid_and_last_frame", None),
    "video cut short by a shorter audio, silently (review 2026-11-12)": ("test_regression_short_audio_does_not_silently_cut_the_video", None),
    "half-written file after a frame-source error (review 2026-11-12)": ("test_regression_frame_source_error_after_ffmpeg_started_leaves_no_file", None),
    "still picture under subtitles never reported by the stillness lint (review 2026-11-12)": ("test_regression_a_still_picture_under_subtitles_is_still_reported", None),
    "SRT milliseconds read as a count, not a fraction (review 2026-11-12)": ("test_regression_srt_milliseconds_are_a_fraction_not_a_count", None),
    "escaped pipe and glued tag cut the voice-over of a scene (review 2026-11-12)": ("test_regression_an_escaped_pipe_and_a_glued_tag_keep_the_voice_over_whole", None),
    "second without a frame aborted the whole video review (review 2026-11-12)": ("test_regression_a_second_without_a_frame_is_skipped_and_listed_not_fatal", None),
    "lower-case no. taken for the abbreviation No. and two sentences joined (review 2026-11-12)": ("test_regression_lower_case_no_is_a_word_not_an_abbreviation", None),
    "pack value of the wrong kind (a string for a list) switched the map ban off silently (review 2026-11-12)": ("test_regression_a_string_for_a_list_or_a_number_for_text_or_a_bool_for_a_number_is_refused", None),
    "empty or blank cue with word highlight raised IndexError (review 2026-11-12)": ("test_regression_an_empty_or_blank_cue_with_highlight_draws_without_error", None),
    "odd `$lang` objects left in the data or raised TypeError (review 2026-11-12)": ("test_regression_odd_lang_objects_are_errors_naming_where_they_are", None),
    "spotlight offset": ("test_regression_spotlight_stays_on_its_box_while_the_camera_moves", None),
    "near-black frames": ("test_regression_a_soft_open_join_never_shows_a_near_black_frame", None),
    "silent chunk after cutting": (None, "EPIC-009S"),
    "stale subtitles": (None, "EPIC-009S"),
    "backslash paths in a manifest": (None, "EPIC-009U"),
    "source line hidden under subtitles": ("test_regression_the_source_line_and_the_subtitles_are_never_in_the_same_place", None),
    "letter-spaced capitals drawn from the top of each glyph's own ink: accents and the full stop off the baseline (EPIC-013G trial, 2026-11-15)": ("test_regression_letter_spaced_capitals_share_one_baseline", None),
    "ruler timeline caption of a silence drawn over the footer on a landscape frame (EPIC-013G trial, 2026-11-15)": ("test_regression_ruler_caption_of_a_silence_never_sits_on_the_footer", None),
    "map plate in a landscape frame: title cut, coast past the neatline, window stretched, city labels on one another (EPIC-013G trial, 2026-11-15)": ("test_regression_map_plate_in_a_landscape_frame_keeps_text_and_land_inside", None),
    "plate map in a real scene had no land: the factory never gave `MapPlate` a map source (EPIC-013G review, 2026-11-15)": ("test_regression_the_plate_map_gets_its_land_from_the_map_source_of_the_build", None),
    "long dateline ran past the right edge of a vertical frame (EPIC-013G review, 2026-11-15)": ("test_regression_a_long_dateline_stays_inside_a_vertical_frame", None),
    "last note of the ruler timeline cut by the frame edge (EPIC-013G review, 2026-11-15)": ("test_regression_the_last_note_of_a_ruler_timeline_stays_inside_the_plate", None),
    "video-review --niche stopped with NameError: name '_repo_root' is not defined when --repo was not given (incident 2026-11-17, PRB-1)": ("test_regression_video_review_niche_without_repo_finds_root", None),
    "--accel was dropped by video-make and video-scene, and video-frame lacked the option (incident 2026-11-17, PRB-2)": ("test_regression_accel_argument_forwarded_to_compose_video", None),
    "plate map of the US east coast printed `-80°E` on its longitude axis: every degree label was hard-coded east and north (video gulf-of-tonkin-1964 short/en S09, QG-7 ERR-06, 2026-11-19)": ("test_regression_a_western_longitude_is_labelled_west_on_a_paper_plate", None),
    "OpenCV alpha edges and non-divisible or extreme shrinking needed coverage (EPIC-039I, 2026-12-03)": ("test_regression_vk155_translucent_edge_keeps_white_rgb_when_shrunk", None),
    "OpenCV non-divisible and extreme shrinking needed coverage (EPIC-039I, 2026-12-03)": ("test_regression_vk155_non_divisible_shrink_keeps_the_last_source_pixels", None),
    "OpenCV padding on a thin source needed a bounded regression (EPIC-039I, 2026-12-03)": ("test_regression_vk155_extreme_shrink_padding_is_bounded_by_the_source", None),
    "extracted paper bubble re-fitted integer font sizes on scaled pop-in frames (AMN-15 cafe replay, 2026-12-12)": ("test_regression_extracted_bubble_pop_scales_rendered_text_without_refit", None),
    "extracted paper bubble highlight snapped back to black before bubble exit when hold_highlight was needed (AMN-15 cafe replay, 2026-12-12)": ("test_regression_extracted_bubble_hold_highlight_keeps_colour_to_end", None),
    "extracted paper bubble double-penalized margins and had no max_font_ratio cap across split turns (AMN-15 cafe replay, 2026-12-12)": ("test_regression_extracted_bubble_clean_margin_and_max_font_ratio", None),
    "extracted paper bubble stored unpicklable re.Match blocking parallel workers on Windows (VP-034 video-build, 2026-12-12)": ("test_regression_extracted_bubble_pickles_for_parallel_workers", None),
    "the `t` of a layer's `keys` was read as scene seconds while every other time in a layer counts from its clip, so an overlay that starts late in a scene began its motion early (independent review of the vidkit docs, 2026-12-14)": ("test_regression_layer_keys_count_from_the_clip_start", None),
    "a named `look` or pack `ease` was refused on the timeline path because only `particle_presets` of the niche pack reached the scene reader (independent review of the vidkit docs, 2026-12-14)": ("test_regression_a_timeline_uses_the_pack_look_ease_and_default", None),
    "the fix of an unknown layer key named `video-keys`, a command that does not exist (independent review of the vidkit docs, 2026-12-14)": ("test_regression_unknown_layer_key_fix_names_a_command_that_exists", None),
    "setting scene-level `source: \"none\"` skipped lint yet `_frame_layers` rendered literal \"none\" onto frames (video AMN-13 EP-06 preview review, 2026-12-16)": ("test_regression_scene_source_none_not_rendered", None),
    "depth_stack parallax reset per clip with no parallax_from/parallax_to chaining across same-master clips (incident 2026-12-30)": ("test_regression_parallax_from_to_chaining_and_hero_exit", None),
    "depth_stack parallax reset across clips and snapped to 0 when exiting hero 2.5D to a flat clip (incident 2026-12-30)": ("test_regression_depth_stack_continuity_and_hero_exit", None),
    "LINT-CAM-CONT only emitted a warning and allowed continuity/hero-exit jumps to pass video-build and --lint-only (incident 2026-12-30)": ("test_regression_lint_cam_cont_fails_build_as_error", None),
    "only linear easing held final frame through dissolves (incident 2026-12-30, RF-04)": ("test_regression_easing_hold_frame_unified", None),
    "depth_stack scale jump exiting hero to flat was unchecked (incident 2026-12-30, RF-12)": ("test_regression_depth_scale_jump_exiting_hero", None),
    "camera and comic sine phase reset across split beats and clamp warnings were silent (incident 2026-12-30, RF-01/RF-05/RF-23)": ("test_regression_continuous_shot_span_offset_and_comic_phase", None),
    "MaskSubjectRule and LookDriftRule swapped Finding positional args causing AttributeError (incident 2026-12-30, RF-21)": ("test_regression_mask_and_look_drift_finding_arg_order", None),
    "omitted transition silently inserted default pack dissolve instead of hard cut (incident 2026-12-30, RF-17)": ("test_regression_omitted_transition_is_hard_cut", None),
    "_depth_layers pinned resolved RGBA plates outside BoundedPictureCache and ImageStore copied RGBA causing MemoryError on large timelines (incident 2026-12-31)": ("test_regression_depth_plates_stay_lazy_and_avoid_rgba_copy", None),
    "_try_decode_wav_fast ignored chunk window [f0, f1] and decoded entire 57-minute WAV per chunk causing MemoryError (incident 2026-12-31)": ("test_regression_cue_decoder_windowed_wav_read", None),
}


def regression_test_names() -> dict[str, str]:
    """`test name -> docstring` of every `test_regression_*` function in the tests."""
    out = {}
    for path in TESTS.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_regression_"):
                out[node.name] = ast.get_docstring(node) or ""
    return out


class TestKnownDefects(unittest.TestCase):
    def test_each_known_defect_has_a_regression_test_that_names_its_incident(self):
        """VK-48: a known defect with a test points at a real `test_regression_*` whose docstring names the incident; one without is pending an epic,
        and a pending entry whose test already exists must be turned into a link (the list only shrinks)."""
        tests = regression_test_names()
        for defect, (name, epic) in KNOWN_DEFECTS.items():
            with self.subTest(defect):
                if name:
                    self.assertIn(name, tests)
                    self.assertTrue(re.search(r"video|incident|D-0|owner|20\d\d", tests[name], re.I), "the docstring must cite the incident")
                else:
                    self.assertTrue(epic)
        linked = {n for n, _ in KNOWN_DEFECTS.values() if n}
        self.assertEqual(sorted(set(tests) - linked), [], "a regression test not listed in KNOWN_DEFECTS: add its defect")
