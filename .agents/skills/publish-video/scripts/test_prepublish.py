#!/usr/bin/env python3
"""Tests of prepublish.py (EPIC-051D): PP-18 sizes, the manifest of the right format, the cut of a sibling worktree (D-173). Run: python3 -m unittest discover -s .agents/skills/publish-video/scripts -p "test_prepublish.py"."""
import importlib.util, json, os, struct, subprocess, sys, tempfile, unittest, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('prepublish', HERE / 'prepublish.py')
pp = importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)


def png(path, w, h):
    raw = b''.join(b'\x00' + b'\x00' * w for _ in range(h))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    Path(path).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))


def jpeg(path, w, h):
    """The smallest header a decoder-free reader needs: SOI, one APP0 segment to skip, SOF0 with the size."""
    app0 = b'\xff\xe0' + struct.pack('>H', 16) + b'JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
    sof = b'\xff\xc0' + struct.pack('>HBHHB', 11, 8, h, w, 1) + b'\x01\x11\x00'
    Path(path).write_bytes(b'\xff\xd8' + app0 + sof + b'\xff\xd9')


class TestDraftNames(unittest.TestCase):
    def test_draft_and_zone_files_are_never_taken_for_a_cut(self):
        for n in ('v_draft.mkv', 'v_draft1fps.mkv', 'v_draft_1fps.mkv', 'v_draft1fps_zones.mkv', 'v_zones.mkv', 'v_preview.mkv', 'v_SC-2_draft.mp4', 'v_draft_1fps_zones.mkv'):
            self.assertTrue(pp.DRAFT_NAME.search(n), n)
        for n in ('video.mkv', 'tanks-and-armored-vehicles-of-vietnam-war_short_en.mp4', 'video_draftsman.mkv'):
            self.assertFalse(pp.DRAFT_NAME.search(n), n)


class TestImageSize(unittest.TestCase):
    def test_png_and_jpeg_sizes_come_from_the_header_without_pillow(self):
        with tempfile.TemporaryDirectory() as t:
            png(Path(t) / 'a.png', 7, 5); jpeg(Path(t) / 'b.jpg', 1920, 1080)
            self.assertEqual(pp.image_size(Path(t) / 'a.png'), (7, 5))
            self.assertEqual(pp.image_size(Path(t) / 'b.jpg'), (1920, 1080))

    def test_a_file_that_is_neither_gives_none(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / 'c.jpg').write_bytes(b'not an image at all')
            self.assertIsNone(pp.image_size(Path(t) / 'c.jpg'))


class TestCoverCheck(unittest.TestCase):
    def check(self, w, h, minimum, ratio, cap=None):
        with tempfile.TemporaryDirectory() as t:
            jpeg(Path(t) / 'x.jpg', w, h); return pp.cover_check(Path(t) / 'x.jpg', minimum, ratio, cap)

    def test_1024x576_thumbnail_is_flagged(self):
        self.assertIn('1024x576', self.check(1024, 576, pp.THUMB_MIN, 16 / 9))

    def test_1920x1080_thumbnail_and_1080x1920_cover_pass(self):
        self.assertIsNone(self.check(1920, 1080, pp.THUMB_MIN, 16 / 9))
        self.assertIsNone(self.check(1080, 1920, pp.COVER_MIN, 9 / 16))

    def test_wrong_ratio_and_small_cover_are_flagged(self):
        self.assertIn('ratio', self.check(1920, 1200, pp.THUMB_MIN, 16 / 9))
        self.assertIn('720x1280', self.check(720, 1280, pp.COVER_MIN, 9 / 16))

    def test_a_thumbnail_over_the_size_cap_is_flagged(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / 'big.jpg'; jpeg(f, 1920, 1080); f.write_bytes(f.read_bytes() + b'\x00' * (3 * 2**20))
            self.assertIn('MiB', pp.cover_check(f, pp.THUMB_MIN, 16 / 9, pp.THUMB_MAX_MIB))


def make_video(root, manifests):
    """A video folder with produce/VP-nnn_en folders; `manifests` = [(folder, width, height, sha, name)]."""
    for folder, w, h, sha, name in manifests:
        d = Path(root) / 'produce' / folder; d.mkdir(parents=True)
        (d / 'project.json').write_text(json.dumps({'composition': {'width': w, 'height': h, 'fps': 30}}), encoding='utf-8')
        (d / 'build-manifest.json').write_text(json.dumps({'output': {'file_name': name, 'sha256_12': sha, 'size_bytes': 1}}), encoding='utf-8')


class TestProduceDirs(unittest.TestCase):
    def test_a_short_takes_the_portrait_project_and_a_long_the_landscape_one(self):
        with tempfile.TemporaryDirectory() as t:
            make_video(t, [('VP-001_en', 1080, 1920, 'aaa', 'v.mkv'), ('VP-002_en', 1920, 1080, 'bbb', 'v.mkv'), ('VP-003_vi', 1080, 1920, 'ccc', 'v.mkv')])
            self.assertEqual([Path(d).name for d in pp.produce_dirs(t, 'en', 'short')], ['VP-001_en'])
            self.assertEqual([Path(d).name for d in pp.produce_dirs(t, 'en', 'long')], ['VP-002_en'])

    def test_without_project_json_every_folder_of_the_language_stays(self):
        with tempfile.TemporaryDirectory() as t:
            for n in ('VP-001_en', 'VP-002_en'): (Path(t) / 'produce' / n).mkdir(parents=True)
            self.assertEqual(len(pp.produce_dirs(t, 'en', 'short')), 2)

    def test_a_folder_of_another_language_is_never_the_fallback(self):
        with tempfile.TemporaryDirectory() as t:
            make_video(t, [('VP-001_en', 1920, 1080, 'aaa', 'v.mkv')])
            self.assertEqual(pp.produce_dirs(t, 'vi', 'long'), [])

    def test_a_zero_height_header_is_unreadable_not_a_crash(self):
        with tempfile.TemporaryDirectory() as t:
            jpeg(Path(t) / 'z.jpg', 100, 0); self.assertIn('unreadable', pp.cover_check(Path(t) / 'z.jpg', pp.THUMB_MIN, 16 / 9))

    def test_without_git_the_sibling_lookup_gives_nothing_instead_of_crashing(self):
        old = os.environ['PATH']
        try:
            os.environ['PATH'] = ''
            with tempfile.TemporaryDirectory() as t: self.assertEqual(pp.worktree_roots(t), [])
        finally: os.environ['PATH'] = old


class TestEndToEnd(unittest.TestCase):
    def run_pp(self, d):
        return subprocess.run([sys.executable, str(HERE / 'prepublish.py'), str(d)], capture_output=True, text=True, encoding='utf-8')

    def video(self, t, fmt, size, w, h):
        v = Path(t) / 'vid'; var = v / fmt / 'en'; (var / 'publish').mkdir(parents=True)
        (v / 'Results.md').write_text('review of aaa111bbb222', encoding='utf-8'); (var / 'publish' / 'Publish-Pack.md').write_text('# pack\n', encoding='utf-8')
        make_video(v, [('VP-001_en', 1080, 1920, 'aaa111bbb222', 'v.mkv'), ('VP-002_en', 1920, 1080, 'ccc333ddd444', 'v.mkv')])
        name = 'cover_9x16.jpg' if fmt == 'short' else 'thumbnail_16x9.jpg'
        jpeg(var / 'publish' / name, w, h)
        return var

    def test_short_uses_its_own_manifest_and_pp18_passes_for_a_1080x1920_cover(self):
        with tempfile.TemporaryDirectory() as t:
            out = self.run_pp(self.video(t, 'short', 0, 1080, 1920)).stdout
            self.assertIn('aaa111bbb222', out); self.assertNotIn('ccc333ddd444', out)
            self.assertRegex(out, r'\| PP-18 \|[^\n]*\| PASS \|')

    def test_long_uses_the_landscape_manifest_and_pp18_flags_a_1024x576_thumbnail(self):
        with tempfile.TemporaryDirectory() as t:
            out = self.run_pp(self.video(t, 'long', 0, 1024, 576)).stdout
            self.assertIn('ccc333ddd444', out)
            self.assertRegex(out, r'\| PP-18 \|[^\n]*1024x576[^\n]*\| FLAG \|')

    def test_no_image_at_all_is_a_review_not_a_flag(self):
        with tempfile.TemporaryDirectory() as t:
            var = self.video(t, 'short', 0, 1080, 1920); (var / 'publish' / 'cover_9x16.jpg').unlink()
            self.assertRegex(self.run_pp(var).stdout, r'\| PP-18 \|[^\n]*\| REVIEW \|')

    def test_a_variant_with_no_manifest_of_its_shape_keeps_the_pack_rows_and_asks_a_person(self):
        with tempfile.TemporaryDirectory() as t:
            v = Path(t) / 'vid'; var = v / 'long' / 'en'; (var / 'publish').mkdir(parents=True)
            (v / 'Results.md').write_text('x', encoding='utf-8'); (var / 'publish' / 'Publish-Pack.md').write_text('# pack\n', encoding='utf-8')
            make_video(v, [('VP-001_en', 1080, 1920, 'aaa111bbb222', 'v.mkv')])      # only a portrait project: no manifest for a long
            out = self.run_pp(var).stdout
            self.assertRegex(out, r'\| PP-1 \|[^\n]*\| REVIEW \|'); self.assertNotIn('aaa111bbb222', out); self.assertIn('PP-5', out)


class TestSiblingWorktree(unittest.TestCase):
    def git(self, cwd, *args): subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True)

    def test_the_cut_is_found_in_a_sibling_worktree_only_when_its_sha_matches(self):
        with tempfile.TemporaryDirectory() as t:
            main = Path(t) / 'Youtube-Plan'; main.mkdir()
            self.git(main, 'init', '-q'); self.git(main, '-c', 'user.email=a@b', '-c', 'user.name=n', 'commit', '-q', '--allow-empty', '-m', 'x')
            rel = Path('Docs/video'); (main / rel).mkdir(parents=True)
            sib = Path(t) / 'Youtube-Plan-niche'; self.git(main, 'worktree', 'add', '-q', '-b', 'wip/niche', str(sib))
            build = sib / rel / 'produce' / 'VP-001_en' / 'build'; build.mkdir(parents=True); cut = build / 'v.mkv'; cut.write_bytes(b'frames')
            sha = pp.sha12(cut)
            self.assertEqual(Path(pp.sibling_cut(str(main / rel), 'VP-001_en', 'v.mkv', sha)), cut)
            self.assertIsNone(pp.sibling_cut(str(main / rel), 'VP-001_en', 'v.mkv', 'deadbeef0000'))
            self.assertEqual(pp.worktree_roots(str(main / rel)), [str(sib / rel)])

    def test_prepublish_reads_the_cut_in_the_sibling_worktree_when_main_holds_only_the_manifest(self):
        with tempfile.TemporaryDirectory() as t:
            main = Path(t) / 'Youtube-Plan'; main.mkdir()
            self.git(main, 'init', '-q'); self.git(main, '-c', 'user.email=a@b', '-c', 'user.name=n', 'commit', '-q', '--allow-empty', '-m', 'x')
            var_rel = Path('video/short/en'); var = main / var_rel; (var / 'publish').mkdir(parents=True)
            sib = Path(t) / 'Youtube-Plan-niche'; self.git(main, 'worktree', 'add', '-q', '-b', 'wip/niche', str(sib))
            cut_dir = sib / 'video' / 'produce' / 'VP-001_en' / 'build'; cut_dir.mkdir(parents=True); cut = cut_dir / 'v.mkv'; cut.write_bytes(b'frames')
            make_video(main / 'video', [('VP-001_en', 1080, 1920, pp.sha12(cut), 'v.mkv')])
            (var / 'publish' / 'Publish-Pack.md').write_text('# pack\n', encoding='utf-8'); (main / 'video' / 'Results.md').write_text('x', encoding='utf-8')
            out = subprocess.run([sys.executable, str(HERE / 'prepublish.py'), str(var)], capture_output=True, text=True, encoding='utf-8').stdout
            self.assertIn('found in worktree', out)

    def test_outside_a_git_checkout_there_is_no_sibling(self):
        with tempfile.TemporaryDirectory() as t: self.assertEqual(pp.worktree_roots(t), [])


if __name__ == '__main__':
    unittest.main()
