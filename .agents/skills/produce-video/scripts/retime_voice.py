#!/usr/bin/env python3
"""Re-time the pauses of a voice file: cut it into sentences and join them again with chosen pauses (owner request, video 07).

The words, voice and delivery of every sentence stay as generated; only the silence between sentences changes. The sentence limits
come from make_srt.py (the pauses of the audio matched to the sentences of the script), so the script and the voice must agree.

Usage: python3 retime_voice.py <video folder> <voice in> <voice out.mp3> [--sentence-gap=0.45] [--scene-gap=0.85] [--before-last=1.1] [--lead=0.15] [--drop=15,16,17]
  --sentence-gap  pause between two sentences of one scene (seconds)
  --scene-gap     pause between two scenes
  --before-last   pause before the last scene (the closing line of the channel)
  --lead          silence kept at the start
  --drop          sentences to leave out, by their number in the script (1-based, comma separated); run it with the script that still holds them,
                  then edit the script (owner, video 07: the channel's tagline lines were cut from the end)
The input is never changed. Run make_srt.py (or build.py) again on the new file: its timings are new.
"""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    folder, vin, vout = sys.argv[1:4]
    raw = {a[2:].split('=')[0]: a.split('=')[1] for a in sys.argv[4:] if a.startswith('--') and '=' in a}
    drop = {int(x) for x in raw.pop('drop', '').split(',') if x}; opt = {k: float(v) for k, v in raw.items()}
    g_sent, g_scene, g_last, lead = opt.get('sentence-gap', 0.45), opt.get('scene-gap', 0.85), opt.get('before-last', 1.1), opt.get('lead', 0.15)
    tmp = tempfile.mkdtemp(prefix='retime_')
    out = subprocess.run([sys.executable, os.path.join(HERE, 'make_srt.py'), folder, vin, os.path.join(tmp, 't.srt'), '--accept=yes'],
                         capture_output=True, text=True)
    spans = [(int(m.group(1)), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'^SC-(\d+)\s+([\d.]+)-\s*([\d.]+)s', out.stdout, re.M)]
    if not spans: sys.exit('could not read the sentence limits from make_srt.py:\n' + out.stdout[-600:] + out.stderr[-600:])
    spans = [sp for i_, sp in enumerate(spans, 1) if i_ not in drop]
    last_sc = spans[-1][0]; parts, lst = [], []
    def silence(sec, name):
        p = os.path.join(tmp, name); run(['ffmpeg', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', f'{sec:.3f}', '-c:a', 'pcm_s16le', p]); return p
    lst.append(silence(lead, 's_lead.wav'))
    for i, (sc, a, b) in enumerate(spans):
        t0 = max(0.0, a - 0.04); t1 = b + 0.05
        if i > 0: t0 = max(t0, (spans[i - 1][2] + a) / 2 if a - spans[i - 1][2] < 0.09 else t0)
        if i + 1 < len(spans): t1 = min(t1, (b + spans[i + 1][1]) / 2)
        p = os.path.join(tmp, f'c{i:02d}.wav')
        run(['ffmpeg', '-y', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', vin, '-af', f'afade=t=in:d=0.012,afade=t=out:st={max(0.0, t1 - t0 - 0.02):.3f}:d=0.02',
             '-ar', '44100', '-ac', '1', '-c:a', 'pcm_s16le', p])
        lst.append(p)
        if i + 1 < len(spans):
            nxt = spans[i + 1][0]
            gap = g_sent if nxt == sc else (g_last if nxt == last_sc else g_scene)
            lst.append(silence(gap, f's{i:02d}.wav')); print(f'SC-{sc} -> SC-{nxt}: pause {gap:.2f}s')
    lst.append(silence(0.4, 's_end.wav'))
    cat = os.path.join(tmp, 'list.txt'); open(cat, 'w').write(''.join(f"file '{p}'\n" for p in lst))
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', cat, '-c:a', 'libmp3lame', '-q:a', '2', '-ar', '44100', '-ac', '1', vout])
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vout], capture_output=True, text=True).stdout)
    print(f'wrote {vout}: {len(spans)} sentences, {d:.2f}s')

if __name__ == '__main__':
    main()
