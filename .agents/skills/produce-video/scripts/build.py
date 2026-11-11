#!/usr/bin/env python3
"""Local build of one video in one language (D-056): inputs in the repository, the .mp4 outside Git, a small manifest in Git.

Usage (from the repository root):
  python3 .agents/skills/produce-video/scripts/build.py <video dir> --lang en|vi --segments <segments.py>
      [--voice FILE] [--tail 4] [--out DIR] [--manifest-dir DIR] [--accept-srt] [--check-only] [--no-probe] [--scenes N ..]
Stages: 1 preflight (tools, fonts, effects, inputs) - 2 subtitle file from the voice (make_srt.py) - 3 segments.py check
        4 render the final cut - 5 measure and probe - 6 write build-manifest[_vi].json.
The cut goes to <script dir>/build/ (ignored by Git); the manifest (hashes of the inputs, measured numbers, probe verdicts) is
committed: it locks the version that was reviewed without the video file in the repository. Send the .mp4 to the owner in the chat
or build it again with the same command. A different machine or ffmpeg gives other bytes, so the manifest locks the inputs
(voice text, voice file, subtitles, segments.py, render_lib.py) and the measured numbers, not the byte hash alone.
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time

ROOT = os.getcwd()
SKILL = os.path.join(ROOT, '.agents', 'skills')
SFX_FILES = ['SFX-01_whoosh-soft', 'SFX-02_chime-spotlight', 'SFX-03_sea-waves', 'SFX-04_tick-card', 'SFX-05_card-close',
             'SFX-06_ceramic-resonance', 'SFX-07_wistful-linger', 'SFX-08_singing-bowl']

def sha(path, n=12):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
    return h.hexdigest()[:n]

def voice_text_sha(script_md):
    """Same algorithm as check_docs.py (guard 7e): the voice-over text of section 2, tags removed, per SC row."""
    t = open(script_md, encoding='utf-8').read()
    m = re.search(r'\n## 2\. [^\n]*\n', t)
    body = t[m.end():].split('\n## ', 1)[0] if m else ''
    out = []
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        mm = re.match(r'SC-(\d+)', c[0]) if c else None
        if mm and len(c) >= 4:
            out.append('SC-%s:%s' % (mm.group(1), re.sub(r'\s+', ' ', re.sub(r'\s*\[[^\]]*\]\s*', ' ', c[2])).strip()))
    return hashlib.sha256('\n'.join(out).encode('utf-8')).hexdigest()[:12]

def run(cmd, env=None, quiet=False):
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if not quiet and r.stdout.strip(): print(r.stdout.rstrip())
    if r.returncode: sys.stderr.write((r.stderr or '')[-1500:] + '\n')
    return r

def die(msg, code=2):
    print('BUILD STOPPED: ' + msg); sys.exit(code)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video_dir'); ap.add_argument('--lang', choices=['en', 'vi'], required=True); ap.add_argument('--segments', required=True)
    ap.add_argument('--voice'); ap.add_argument('--tail', default='4'); ap.add_argument('--out'); ap.add_argument('--manifest-dir')
    ap.add_argument('--bgm', help='BGM ID (e.g. BGM-01) or file path from common audio library')
    ap.add_argument('--accept-srt', action='store_true', help='accept the sentences make_srt.py flags (listen to them first)')
    ap.add_argument('--check-only', action='store_true'); ap.add_argument('--no-probe', action='store_true'); ap.add_argument('--scenes', nargs='*', default=[])
    a = ap.parse_args()
    vdir = a.video_dir.rstrip('/'); sdir = os.path.join(vdir, 'vi') if a.lang == 'vi' else vdir
    topic = os.path.basename(vdir)
    # 1. preflight
    miss = []
    if not shutil.which('ffmpeg'): miss.append('ffmpeg not on PATH')
    try: import PIL  # noqa
    except ImportError: miss.append('Pillow is not installed (pip install pillow)')
    fonts = os.environ.get('FONTS') or next((d for d in (os.path.join(ROOT, 'Docs', 'Resources', 'Fonts'), os.path.expanduser('~/.local/share/fonts'), '/usr/share/fonts/truetype/be-vietnam-pro') if os.path.exists(os.path.join(d, 'BeVietnamPro-Bold.ttf'))), '')
    if not fonts or not os.path.exists(os.path.join(fonts, 'BeVietnamPro-Bold.ttf')) or not os.path.exists(os.path.join(fonts, 'BeVietnamPro-Regular.ttf')):
        miss.append('Be Vietnam Pro Bold and Regular not found: set FONTS=<folder> (Google Fonts, OFL)')
    sfx = os.path.join(ROOT, 'Docs', 'Resources', 'Audio', 'SFX')
    miss += ['sound effect missing: %s.mp3' % f for f in SFX_FILES if not os.path.exists(os.path.join(sfx, f + '.mp3'))]
    scripts = sorted(glob.glob(os.path.join(sdir, 'S*_*.md')))
    if len(scripts) != 1: miss.append('expected one script S<n>_*.md in %s, found %s' % (sdir, [os.path.basename(s) for s in scripts]))
    voice = a.voice or next(iter(sorted(glob.glob(os.path.join(sdir, 'clips', 'VA-*_voice*.mp3')))), '')
    if not voice or not os.path.exists(voice): miss.append('voice file not found (clips/VA-nn_voice*.mp3); pass --voice')
    if not os.path.exists(a.segments): miss.append('segments file not found: ' + a.segments)
    if miss: die('preflight failed:\n  - ' + '\n  - '.join(miss))
    script = scripts[0]; vts = voice_text_sha(script)
    srt = os.path.join(sdir, 'clips', os.path.basename(voice).replace('_voice', '_subtitles').rsplit('.', 1)[0] + '.srt')
    env = dict(os.environ, FONTS=fonts, **({'VI': '1'} if a.lang == 'vi' else {}))
    print('1/6 preflight OK: script %s, voice %s, fonts %s' % (os.path.relpath(script, ROOT), os.path.basename(voice), fonts))
    # 2. subtitles
    if not os.path.exists(srt) or os.path.getmtime(srt) <= max(os.path.getmtime(voice), os.path.getmtime(script)):    # make it again when the voice or the script is newer
        if os.path.exists(srt): os.remove(srt)
        cmd = [sys.executable, os.path.join(SKILL, 'produce-video', 'scripts', 'make_srt.py'), sdir, voice, srt] + (['--accept=yes'] if a.accept_srt else [])
        r = run(cmd)
        if r.returncode or not os.path.exists(srt): die('subtitle file not made; listen to the flagged sentences, then repeat with --accept-srt')
    print('2/6 subtitles: %s (%d bytes)' % (os.path.relpath(srt, ROOT), os.path.getsize(srt)))
    # 3. check
    scratch = tempfile.mkdtemp(prefix='amn-build-check-')
    r = run([sys.executable, a.segments, scratch, 'check'], env=env, quiet=True); shutil.rmtree(scratch, ignore_errors=True)
    print('3/6 check: ' + (r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'no output'))
    if r.returncode: print(r.stdout[-1500:]); die('segments.py check failed: fix the text position or the camera box', 1)
    if a.check_only: print('check-only: stopped before rendering'); return
    # 4. render
    out = a.out or os.path.join(sdir, 'build'); os.makedirs(out, exist_ok=True)
    name = '%s_%s.mp4' % (topic, a.lang); t0 = time.time()
    cmd = [sys.executable, a.segments, out] + a.scenes + ['full', 'srt=' + srt, 'voice=' + voice, 'final=' + name, 'tail=' + a.tail]
    if a.bgm: cmd.append('bgm=' + a.bgm)
    r = run(cmd, env=env, quiet=True)
    if r.returncode or not os.path.exists(os.path.join(out, name)): print(r.stdout[-1500:]); die('render failed', 1)
    cut = os.path.join(out, name); print('4/6 render done in %.0f s: %s' % (time.time() - t0, os.path.relpath(cut, ROOT)))
    # 5. measure and probe
    dur = 0.0
    if shutil.which('ffprobe'):
        dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', cut], quiet=True).stdout.strip() or 0)
    if not dur:
        r_dur = run(['ffmpeg', '-i', cut], quiet=True)
        m_dur = re.search(r'Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)', r_dur.stderr)
        if m_dur: dur = float(m_dur.group(1)) * 3600 + float(m_dur.group(2)) * 60 + float(m_dur.group(3))
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', cut, '-af', 'ebur128=peak=true', '-f', 'null', '-'], quiet=True).stderr
    lufs = re.findall(r'\bI:\s+(-?[\d.]+) LUFS', err); tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', err)
    c2pa = open(cut, 'rb').read().count(b'c2pa')
    probe = {'flag': None, 'review': None, 'report': None}
    if not a.no_probe:
        pr = run([sys.executable, os.path.join(SKILL, 'review-video', 'scripts', 'probe.py'), cut, '--srt', srt, '--out', os.path.join(out, 'probe')], quiet=True)
        rep = os.path.join(out, 'probe-report.md'); open(rep, 'w', encoding='utf-8').write(pr.stdout)
        rows = re.findall(r'^\| ([A-Z]{2}-\d+) \|.*\| (PASS|FLAG|REVIEW|INFO) \|$', pr.stdout, re.M)
        probe = {'flag': sorted(i for i, v in rows if v == 'FLAG'), 'review': sorted(i for i, v in rows if v == 'REVIEW'), 'report': (os.path.relpath(rep, ROOT) if os.path.abspath(rep).startswith(ROOT + os.sep) else os.path.basename(rep))}
    print('5/6 measured: %.2f s, %.1f MiB, %s LUFS, true peak %s, c2pa %d; probe FLAG %s REVIEW %s' % (
        dur, os.path.getsize(cut) / 2**20, lufs[-1] if lufs else '?', tp[-1] if tp else '?', c2pa, probe['flag'], probe['review']))
    # 6. manifest
    ver = re.search(r'^\|\s*Version\s*\|\s*([0-9.]+)', open(script, encoding='utf-8').read(), re.M)
    ffv = (run(['ffmpeg', '-version'], quiet=True).stdout.splitlines() or ['?'])[0]
    import PIL
    man = {'schema': 1, 'decision': 'D-056', 'lang': a.lang, 'built_at': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
           'script_file': os.path.relpath(script, ROOT).replace(os.sep, '/'), 'script_version': ver.group(1) if ver else None, 'voice_text_sha256_12': vts,
           'inputs': {'voice': {'file': os.path.relpath(voice, ROOT).replace(os.sep, '/'), 'sha256_12': sha(voice)}, 'subtitles': {'file': os.path.relpath(srt, ROOT).replace(os.sep, '/'), 'sha256_12': sha(srt)},
                      'segments': {'file': os.path.relpath(a.segments, ROOT).replace(os.sep, '/'), 'sha256_12': sha(a.segments)},
                      'render_lib': {'file': '.agents/skills/produce-video/scripts/render_lib.py', 'sha256_12': sha(os.path.join(SKILL, 'produce-video', 'scripts', 'render_lib.py'))}},
           'output': {'file_name': name, 'kept_in_repo': False, 'sha256_12': sha(cut), 'size_bytes': os.path.getsize(cut), 'duration_s': round(dur, 2),
                      'integrated_lufs': float(lufs[-1]) if lufs else None, 'true_peak_db': float(tp[-1]) if tp else None, 'c2pa_count': c2pa},
           'probe': probe, 'tools': {'ffmpeg': ffv, 'python': sys.version.split()[0], 'pillow': PIL.__version__}}
    mdir = a.manifest_dir or sdir; mp = os.path.join(mdir, 'build-manifest.json' if a.lang == 'en' else 'build-manifest_vi.json')
    json.dump(man, open(mp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); open(mp, 'a').write('\n')
    print('6/6 manifest: %s' % os.path.relpath(mp, ROOT))
    print('\nNext: commit the manifest and the inputs, not the .mp4; send %s to the owner in the chat; log the review row in Results.md with sha256 %s.' % (os.path.relpath(cut, ROOT), man['output']['sha256_12']))

if __name__ == '__main__': main()
