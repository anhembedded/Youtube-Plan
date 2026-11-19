"""Tests for render adapter choices and fallback (EPIC-014E, D-116)."""
import argparse
import unittest
from unittest.mock import patch

from vidkit.core import CvCubicSampler, CvFrameBlender, PaddedLanczosSampler, PillowFrameBlender, VidkitError
from vidkit.project.impl.render_adapters import (
    add_acceleration_argument,
    has_opencv,
    make_blender,
    make_sampler,
)


class TestRenderAdapters(unittest.TestCase):
    def test_add_acceleration_argument_defaults_to_auto(self):
        parser = argparse.ArgumentParser()
        add_acceleration_argument(parser)
        args = parser.parse_args([])
        self.assertEqual(args.accel, "auto")

    def test_add_acceleration_argument_accepts_valid_choices(self):
        for choice in ("auto", "fast", "pillow"):
            parser = argparse.ArgumentParser()
            add_acceleration_argument(parser)
            args = parser.parse_args(["--accel", choice])
            self.assertEqual(args.accel, choice)

    def test_has_opencv_returns_bool(self):
        self.assertIsInstance(has_opencv(), bool)

    def test_make_sampler_respects_pillow_override(self):
        sampler = make_sampler("pillow", max_cached=4)
        self.assertIsInstance(sampler, PaddedLanczosSampler)

    def test_make_blender_respects_pillow_override(self):
        blender = make_blender("pillow")
        self.assertIsInstance(blender, PillowFrameBlender)

    def test_make_sampler_picks_cv_when_available(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=True):
            sampler = make_sampler("auto")
            self.assertIsInstance(sampler, CvCubicSampler)

    def test_final_quality_always_uses_reference_sampler(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=True):
            for accel in ("auto", "fast", "pillow"):
                self.assertIsInstance(make_sampler(accel, quality="final"), CvCubicSampler)

    def test_final_quality_raises_when_opencv_missing(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=False):
            for accel in ("auto", "fast", "pillow"):
                with self.assertRaises(VidkitError):
                    make_sampler(accel, quality="final")

    def test_sample_quality_respects_pillow_override_even_with_opencv(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=True):
            self.assertIsInstance(make_sampler("pillow", quality="sample"), PaddedLanczosSampler)
            self.assertIsInstance(make_sampler("fast", quality="sample"), CvCubicSampler)

    def test_make_sampler_falls_back_to_pillow_when_opencv_missing(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=False):
            sampler = make_sampler("auto")
            self.assertIsInstance(sampler, PaddedLanczosSampler)

    def test_make_blender_picks_cv_when_available(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=True):
            blender = make_blender("auto")
            self.assertIsInstance(blender, CvFrameBlender)

    def test_make_blender_falls_back_to_pillow_when_opencv_missing(self):
        with patch("vidkit.project.impl.render_adapters.has_opencv", return_value=False):
            blender = make_blender("auto")
            self.assertIsInstance(blender, PillowFrameBlender)
