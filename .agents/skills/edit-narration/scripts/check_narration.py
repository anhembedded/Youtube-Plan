#!/usr/bin/env python3
"""Machine screening of a narration for the ear (edit-narration, D-055), English or Vietnamese.

Reads the voice text of a script file (the quoted narration lines of every beat in the 05_SCRIPT layout, or the first ```text block under a '## 4' heading in the older layout) and prints
a Markdown table of PASS / REVIEW rows: parallel runs, fragment runs, dates per sentence, long
sentences, formula transitions, question count, repeated openers, passive and noun-stack signals.
It screens patterns only: it cannot hear and does not judge taste; every REVIEW is answered by a
person or the reviewing session in the script's section 10 (references/vi.md, references/en.md).

Usage: check_narration.py <script.md> [<script.md> ...] [--lang en|vi]
"""
import argparse, re, sys, unicodedata
from collections import Counter

VI_MARKS = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]', re.I)
TAG = re.compile(r'\[[^\]]*\]')
IPA = re.compile(r'/[^/\n]+/')
SPLIT = re.compile(r'(?<=[.!?…])\s+')
YEAR = {
    'en': re.compile(r'\b(1[0-9]{3}|20[0-9]{2})\b|\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)[ -](hundred|oh|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b', re.I),
    'vi': re.compile(r'\b(1[0-9]{3}|20[0-9]{2})\b|năm (một|hai) (nghìn|ngàn|chín|tám|bảy|sáu|không)', re.I),
}
FORMULA = {
    'en': ["doesn't end there", 'does not end there', "here's where", 'here is where', 'what makes this even more',
           "here's the thing", 'but wait', 'little did', 'it turns out', 'the answer may surprise'],
    'vi': ['không dừng lại ở đó', 'chưa phải là tất cả', 'điều thú vị là', 'điều đáng nói là', 'bất ngờ hơn nữa',
           'câu trả lời có thể khiến', 'hóa ra', 'hoá ra'],
}
AI_OPENER = {
    'en': ['look closely at', 'if you look closely', 'have you ever wondered'],
    'vi': ['nhìn kỹ vào', 'hãy nhìn kỹ', 'bạn có bao giờ tự hỏi'],
}
SHORT = {'en': 5, 'vi': 7}      # words or syllables: a fragment-like sentence (e.g.)
LONG = {'en': 25, 'vi': 35}     # Long 16:9 ceiling: a sentence a listener may not hold in one hearing
LONG_SHORT_FMT = {'en': 18, 'vi': 25}  # Short 9:16 ceiling (RULE-05-ORAL-SYNTAX / Format Profile A)
BUCKET_S = {'en': 7, 'vi': 9}   # S/M/L rhythm buckets: S <= BUCKET_S, M <= BUCKET_M, L > BUCKET_M
BUCKET_M = {'en': 15, 'vi': 20}

NARRATION = re.compile(r'^[ \t]*-[ \t]*\*\*(?:Lời dẫn|Narration)[^\n]*\n((?:[ \t]*>[^\n]*(?:\n|$))+)', re.M)

def voice_text(path):
    """The voice text of a script file: the quoted lines under every `- **Narration:**` or `- **Lời dẫn (Narration):**` of a beat (the 05_SCRIPT layout);
    else the first ```text block under a '## 4' heading (the older layout); else the whole file."""
    text = open(path, encoding='utf-8').read()
    beats = NARRATION.findall(text)
    if beats:
        lines = [re.sub(r'^[ \t]*>[ \t]?', '', l).strip().strip('"\u201c\u201d') for b in beats for l in b.split('\n')]
        return '\n'.join(l for l in lines if l).strip()
    m = re.search(r'^## 4[^\n]*\n(.*?)(?=^## )', text, re.S | re.M)
    block = m.group(1) if m else text
    b = re.search(r'```text\n(.*?)```', block, re.S)
    return (b.group(1) if b else block).strip()

def sentences(text):
    clean = IPA.sub('X', TAG.sub(' ', unicodedata.normalize('NFC', text)))
    out = []
    for para in [p for p in clean.split('\n') if p.strip()]:
        out += [s.strip() for s in SPLIT.split(para.strip()) if s.strip()]
    return out

def words(s):
    return re.findall(r"[\w'’-]+", s)

def check(path, lang):
    text = voice_text(path)
    parts = re.split(r'[\/]', str(path))
    lang = lang or next((x for x in reversed(parts) if x in ('en', 'vi')), None) or ('vi' if len(VI_MARKS.findall(text)) > 20 else 'en')
    S = sentences(text); W = [words(s) for s in S]; n = len(S) or 1
    R = []
    def row(i, c, hits, ok=None):
        ok = (not hits) if ok is None else ok
        R.append((i, c, '; '.join(hits) if hits else 'none', 'PASS' if ok else 'REVIEW'))
    first = [w[0].lower() if w else '' for w in W]
    par = []
    for i in range(len(S) - 2):
        if first[i] and first[i] == first[i + 1] == first[i + 2]:
            par.append('"%s…" x3 from sentence %d' % (W[i][0], i + 1))
    row('NR-1', 'No run of 3 sentences opening with the same word (parallel triplet, trailer rhythm)', par)
    short = [len(w) <= SHORT[lang] for w in W]
    frag = ['sentences %d-%d' % (i + 1, i + 2) for i in range(len(S) - 1) if short[i] and short[i + 1]]
    row('NR-2', 'No two fragment-like sentences in a row (<= %d %s each)' % (SHORT[lang], 'words' if lang == 'en' else 'syllables'), frag)
    share = sum(short) / n
    row('NR-3', 'Short sentences are at most half of all (rhythm varies; measured %d of %d)' % (sum(short), len(S)), [] if share <= .5 else ['%.0f%% short' % (share * 100)])
    dates = ['sentence %d: %d dates' % (i + 1, len(YEAR[lang].findall(s))) for i, s in enumerate(S) if len(YEAR[lang].findall(s)) >= 2]
    row('NR-4', 'At most one date per sentence (listening load)', dates)
    is_short_fmt = 'short' in [x.lower() for x in parts]
    max_len = LONG_SHORT_FMT[lang] if is_short_fmt else LONG[lang]
    long_ = ['sentence %d: %d' % (i + 1, len(w)) for i, w in enumerate(W) if len(w) > max_len]
    row('NR-5', 'No sentence over %d %s (%s profile ceiling)' % (max_len, 'words' if lang == 'en' else 'syllables', 'Short 9:16' if is_short_fmt else 'Long 16:9'), long_)
    low = text.lower()
    row('NR-6', 'No formula transition', [f for f in FORMULA[lang] if f in low])
    q = sum(1 for s in S if s.endswith('?'))
    row('NR-7', 'At most two questions (hook and comment question, CH-12); measured %d' % q, [] if q <= 2 else ['%d questions' % q])
    op = Counter(' '.join(w[:2]).lower() for w in W if len(w) >= 2)
    row('NR-8', 'No two-word opener used 3 times or more', ['"%s" x%d' % (k, v) for k, v in op.items() if v >= 3])
    if lang == 'vi':
        sig = ['sentence %d' % (i + 1) for i, s in enumerate(S) if re.search(r'\bđược\b[^.?!]*\bbởi\b', s, re.I)]
        row('NR-9', 'No "được … bởi" passive (English calque)', sig)
    else:
        sig = ['sentence %d' % (i + 1) for i, s in enumerate(S) if re.search(r'\b\w+(tion|ment|ance|ence)s? of the\b', s, re.I)]
        row('NR-9', 'No nominalisation "…tion of the" (prefer a verb)', sig)
    op_hits = [f for f in AI_OPENER[lang] if f in low]
    if lang == 'en' and S and re.match(r'^look\s+at\b', S[0], re.I):
        op_hits.append('starts with "Look at..."')
    row('NR-10', 'No AI-cliché opener ("Look closely at…", "Look at…", "Have you ever wondered…")', op_hits)
    buckets = [('S' if len(w) <= BUCKET_S[lang] else ('M' if len(w) <= BUCKET_M[lang] else 'L')) for w in W]
    mono = []
    i = 0
    while i < len(buckets):
        j = i
        while j + 1 < len(buckets) and buckets[j + 1] == buckets[i]:
            j += 1
        if buckets[i] in ('M', 'L') and (j - i + 1) > 3:
            mono.append('sentences %d-%d (%s x%d)' % (i + 1, j + 1, buckets[i], j - i + 1))
        i = j + 1
    row('NR-11', 'No >3 consecutive sentences in same M or L length bucket (S/M/L rhythm contrast, QG5-CRIT-9)', mono)
    print('# Narration screening of %s (%s, %d sentences)\n' % (path, lang, len(S)))
    print('| ID | Check | Found | Verdict |\n| :--- | :--- | :--- | :--- |')
    for i, c, v, vd in R:
        print('| %s | %s | %s | %s |' % (i, c, v.replace('|', '/'), vd))
    print('\nSentence lengths: ' + ' '.join(str(len(w)) for w in W))
    print('Rhythm buckets (S/M/L): ' + ' '.join('%s(%d)' % (b, len(w)) for b, w in zip(buckets, W)))
    print('REVIEW = a person or the reviewing session answers it in section 10; a pattern can be right where it earns its place.\n')
    return sum(1 for r in R if r[3] == 'REVIEW')

def main():
    a = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    a.add_argument('scripts', nargs='+'); a.add_argument('--lang', choices=['en', 'vi'])
    args = a.parse_args()
    total = sum(check(p, args.lang) for p in args.scripts)
    print('Total REVIEW rows: %d' % total)

if __name__ == '__main__':
    main()
