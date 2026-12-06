"""VK-173 production regressions from Owner Review, 2026-12-05."""
from pathlib import Path
import json
import tempfile
import unittest

from tests.unit.niche.test_vk173_presentation_templates import _episode_two_items
from vidkit.niche import Amn15PresentationBuilder
from vidkit.core import VidkitError


class TestOwnerReview(unittest.TestCase):
    def test_vk173_rejects_oversized_question_and_reply_label(self):
        """VK-173 rejects unbounded content instead of clipping a paper card."""
        episode = _episode_two_items()
        with tempfile.TemporaryDirectory() as tmp:
            builder = Amn15PresentationBuilder(Path(tmp))
            episode['your_turn']['prompt'] = 'W' * 261
            with self.assertRaisesRegex(VidkitError, 'TPL-05 question'):
                builder.build_frames(episode, Path(tmp), 1920, 1080, False)
            episode['your_turn']['prompt'] = 'Want to come?'
            episode['your_turn']['one_natural_reply'] = {'label': 'W' * 49, 'text': 'Yes.'}
            with self.assertRaisesRegex(VidkitError, 'TPL-05 one_natural_reply'):
                builder.build_frames(episode, Path(tmp), 1920, 1080, False)

    def test_regression_reply_paper_sizes_to_content_with_safe_padding(self):
        """VK-173 Owner review 2026-12-05: reply text must stay inside torn paper."""
        episode = _episode_two_items()
        with tempfile.TemporaryDirectory() as tmp:
            frames = Amn15PresentationBuilder(Path(tmp)).build_frames(
                episode, Path(tmp), 1920, 1080, strict_production=False)
        html = next(f['html'] for f in frames if f['id'] == 'TPL-05_one_natural_reply')
        self.assertIn('width:max-content', html)
        self.assertIn('max-width:78%', html)
        self.assertIn('padding:70px 120px', html)
    def test_regression_production_rejects_missing_photo_and_sprite(self):
        """VK-173: EPIC-042E Owner Review must not silently omit production art."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'art.png').touch()
            assets = root/'presentation-assets'
            assets.mkdir()
            (assets/'strip.png').touch()
            (assets/'manifest.json').write_text(json.dumps({'assets': [
                {'id': 'paper-cream-strip-wide', 'file': 'strip.png'}]}))
            episode = _episode_two_items()
            episode['publication']['opening_bg_image'] = 'art.png'
            episode['closure'].update({key: 'art.png' for key in (
                'notebook_bg_image', 'summary_bg_image', 'end_screen_bg_image')})
            episode['booklet_pages'] = {'BK-01': 'art.png'}
            episode['your_turn']['context_image'] = 'art.png'
            episode['passive_listening']['environment_image'] = 'art.png'
            for speaker in episode['passive_listening']['speakers']:
                speaker['sprite_image'] = 'art.png'
            for item in episode['learning_items']:
                item['visual_example'] = {'image': 'art.png', 'caption': 'Weekend'}
            builder = Amn15PresentationBuilder(root)
            self.assertTrue(builder.build_frames(episode, root, 640, 360))
            episode['learning_items'][0]['visual_example']['image'] = 'missing.png'
            with self.assertRaisesRegex(VidkitError, 'visual_example.image'):
                builder.build_frames(episode, root, 640, 360)
            episode['learning_items'][0]['visual_example']['image'] = 'art.png'
            episode['passive_listening']['speakers'][0]['sprite_image'] = 'missing.png'
            with self.assertRaisesRegex(VidkitError, 'default_sprite'):
                builder.build_frames(episode, root, 640, 360)

    def test_regression_canonical_dialogue_is_not_a_dictionary(self):
        """VK-173, EPIC-042E Owner Review: canonical prompt/reply objects render public text."""
        episode = _episode_two_items()
        episode['your_turn'] = {
            'prompt': 'Want to come?', 'wait_sec': 7,
            'one_natural_reply': {'label': 'One natural reply',
                                  'text': "I'd love to, but something came up.\nCan I take a rain check?"},
        }
        with tempfile.TemporaryDirectory() as tmp:
            frames = Amn15PresentationBuilder(Path(tmp)).build_frames(
                episode, Path(tmp), 640, 360, strict_production=False)
        question = next(f['html'] for f in frames if f['id'] == 'TPL-05_question')
        reply = next(f['html'] for f in frames if f['id'] == 'TPL-05_one_natural_reply')
        self.assertIn('Want to come?', question)
        self.assertIn('Can I take a rain check?', reply)
        self.assertNotIn('&#x27;text&#x27;:', reply)
        self.assertIn('white-space:pre-line', reply)

    def test_regression_canonical_notebook_fields_render_as_text(self):
        """VK-173, EPIC-042E Owner Review: canonical notebook objects render text."""
        episode = _episode_two_items()
        episode['learning_items'][0].update({
            'visual_example': {'image': '', 'caption': 'Friday night', 'context_line': 'Another time?'},
            'character_note': 'Same friends. New plan!',
            'before_after': {'before_label': 'BEFORE', 'before_text': 'Fri 6 PM',
                             'after_label': 'AFTER', 'after_text': 'Sat 10 AM'},
        })
        with tempfile.TemporaryDirectory() as tmp:
            frames = Amn15PresentationBuilder(Path(tmp)).build_frames(
                episode, Path(tmp), 640, 360, strict_production=False)
        note = next(f['html'] for f in frames if f['id'] == 'TPL-02_01')
        self.assertIn('Fri 6 PM', note)
        self.assertIn('Same friends. New plan!', note)
        self.assertNotIn('&#x27;caption&#x27;:', note)


if __name__ == '__main__':
    unittest.main()
