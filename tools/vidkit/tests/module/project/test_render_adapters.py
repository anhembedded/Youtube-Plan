"""Tests for render adapter choices and fallback (EPIC-014E, D-116)."""
import argparse
import unittest
from unittest.mock import patch

from vidkit.core import CvFrameBlender, CvLanczosSampler, PaddedLanczosSampler, PillowFrameBlender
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
            self.assertIsInstance(sampler, CvLanczosSampler)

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
