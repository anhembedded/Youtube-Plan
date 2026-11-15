import argparse
import unittest
from unittest import mock

from vidkit.media import EncodeProfile, EncoderChooser
from vidkit.project.impl.encoder_choice import add_encoder_argument, make_encoder


class FakeChooser(EncoderChooser):
    def __init__(self, answer: str = "h264_nvenc") -> None:
        self.answer = answer
        self.asked: list[str] = []

    def choose(self, preference: str) -> str:
        self.asked.append(preference)
        return self.answer


class TestEncoderChoice(unittest.TestCase):
    def test_add_encoder_argument_defaults_to_auto(self):
        """EPIC-014D: default argument value is auto."""
        parser = argparse.ArgumentParser()
        add_encoder_argument(parser)
        args = parser.parse_args([])
        self.assertEqual(args.encoder, "auto")

    def test_make_encoder_uses_chooser_and_sets_builder_codec(self):
        """EPIC-014D: make_encoder delegates to chooser and passes chosen codec to command builder."""
        chooser = FakeChooser("h264_nvenc")
        args = argparse.Namespace(encoder="auto")
        with mock.patch("builtins.print"):
            encoder = make_encoder(args, EncodeProfile.sample(), chooser=chooser)
        self.assertEqual(chooser.asked, ["auto"])
        self.assertEqual(encoder._builder._codec, "h264_nvenc")
