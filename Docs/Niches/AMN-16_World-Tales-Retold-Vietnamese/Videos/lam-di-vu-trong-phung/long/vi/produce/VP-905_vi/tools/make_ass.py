#!/usr/bin/env python3
"""ASS subtitles on paper strip from VP-905 voice clips; long cues split into
<=2-line chunks timed proportionally so text never covers the panel."""
import json, subprocess, os, textwrap
ROOT = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open(f"{ROOT}/VP-905_vi/timeline.json"))
voice = next(t for t in tl['tracks'] if t['name']=='voice')['clips']
def dur(p):
    r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())
cues = []
for i, c in enumerate(voice):
    end = c['start'] + dur(os.path.join(ROOT, 'VP-905_vi', c['audio']))
    if i + 1 < len(voice): end = min(end, voice[i+1]['start'] - 0.05)
    words, chunks, cur = c['text'].split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > 104 and cur: chunks.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: chunks.append(cur)
    total = sum(len(x) for x in chunks) or 1; t = c['start']
    for ch in chunks:
        d = (end - c['start']) * len(ch) / total
        cues.append((t, t + d, ch)); t += d
def ts(s):
    return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
def make_ass(path, start, end):
    lines = ["[Script Info]","ScriptType: v4.00+","PlayResX: 854","PlayResY: 480","WrapStyle: 0","",
     "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
     "Style: Paper,Noto Sans,16,&H001A1E26,&H001A1E26,&H00E6EAF3,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,70,70,7,1","",
     "[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for s, e, text in cues:
        if e <= start or s >= end: continue
        wrapped = "\\N".join(textwrap.wrap(text, width=56)[:2])
        lines.append(f"Dialogue: 0,{ts(max(s,start)-start)},{ts(min(e,end)-start)},Paper,,0,0,0,,{wrapped}")
    open(path, "w").write("\n".join(lines))
bounds = [0,322.49,1182.42,1876.464,2263.564,2645.125,2866.875]
os.makedirs(f"{ROOT}/chunks", exist_ok=True)
for i in range(6): make_ass(f"{ROOT}/chunks/chunk{i}.ass", bounds[i], bounds[i+1])
print('subtitle chunks', len(cues))
