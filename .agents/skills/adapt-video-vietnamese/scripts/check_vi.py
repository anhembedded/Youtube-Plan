#!/usr/bin/env python3
"""Mechanical checks of a Vietnamese video script (vi/S2_script_vi.md): spelling form, leftovers, names, length.

Usage: check_vi.py VI_SCRIPT.md [--en S2_facts-and-script.md] [--rate 4.5] [--max-syll 70]
The script has the same section 2 table as the English one (| SC | seconds | voice-over | picture | F |) and a
section "Bảng tên riêng" (| Gốc | Dạng trong lời đọc | Dạng trên hình | Cơ sở | Ghi chú |).
It checks what a program can: Unicode form, tone-mark style, digits and typographic marks, tokens that cannot be
Vietnamese syllables, name table use, syllables per scene and estimated seconds. Meaning, register, names and
facts stay with a person (references/vi-rules.md). Output: Markdown table of PASS / FLAG / REVIEW rows.
"""
import argparse, re, sys, unicodedata

NEW_STYLE = re.compile(r'(?<![qQ])(?:[oO][àáảãạ]|[oO][èéẻẽẹ]|[uU][ỳýỷỹỵ])\b', re.U)   # hoà, khoẻ, thuý (open syllables only)
OLD_STYLE = re.compile(r'(?<![qQ])(?:[òóỏõọ][aA]|[òóỏõọ][eE]|[ùúủũụ][yY])\b', re.U)  # hòa, khỏe, thúy (open syllables only)
# an ASCII-only token that cannot be a Vietnamese syllable: letters f j w z, an initial or final no Vietnamese syllable has
INIT = r'(?:ngh|ng|nh|gh|gi|ch|th|tr|ph|kh|qu|[bcdghklmnpqrstvx])?'
SYLL = re.compile(r'^' + INIT + r'[aeiouy]{1,3}(?:ch|ng|nh|[cmnpt])?$', re.I)
VOWEL_DIA = re.compile(r'[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]', re.I)

def table_rows(text, heading):
    m = re.search(r'\n#{2,3} (?:[\da-z.]+\s+)?' + heading + r'[^\n]*\n', text)
    if not m: return None
    body = text[m.end():].split('\n## ', 1)[0].split('\n### ', 1)[0]
    rows = []
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 3 and not set(line.strip()) <= set('|:- ') and not c[0].lower().startswith(('gốc', 'id')): rows.append(c)
    return rows

def scenes(text):
    m = re.search(r'\n## 2\. [^\n]*\n', text)
    if not m: return {}
    body = text[m.end():].split('\n## ', 1)[0]; out = {}
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        mm = re.match(r'SC-(\d+)', c[0]) if c else None
        if mm and len(c) >= 4: out[int(mm.group(1))] = (c[1], re.sub(r'\s*\[[^\]]*\]\s*', ' ', c[2]).strip(), c[3])
    return out

def seconds(cell):
    m = re.match(r'(\d+(?:[.,]\d+)?)\s*[–-]\s*(\d+(?:[.,]\d+)?)', cell)
    return (float(m.group(2).replace(',', '.')) - float(m.group(1).replace(',', '.'))) if m else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('vi'); ap.add_argument('--en')
    ap.add_argument('--rate', type=float, default=4.5, help='syllables per second of the voice (e.g.; measure it from the first Vietnamese voice file)')
    ap.add_argument('--max-syll', type=int, default=70, help='syllables per scene (e.g.; one idea per scene, AX-5)')
    a = ap.parse_args(); raw = open(a.vi, encoding='utf-8').read(); R = []
    def row(i, c, v, ok, flag='FLAG'): R.append((i, c, v, 'PASS' if ok else flag))
    n_nfc = sum(1 for l in raw.splitlines() if unicodedata.normalize('NFC', l) != l)
    row('VI-1', 'Unicode NFC on every line (one form of each accented letter)', 'lines not NFC: %d' % n_nfc, n_nfc == 0)
    new, old = len(NEW_STYLE.findall(raw)), len(OLD_STYLE.findall(raw))
    row('VI-2', 'One tone-mark style (hòa or hoà), not both', 'kiểu cũ (òa, úy) %d, kiểu mới (oà, uý) %d' % (old, new), not (new and old))
    sc = scenes(raw)
    row('VI-3', 'Section 2 has scenes with a voice-over', '%d scenes' % len(sc), bool(sc))
    names = table_rows(raw, 'Bảng tên riêng')
    row('VI-4', 'Name table exists (section "Bảng tên riêng")', 'none' if names is None else '%d rows' % len(names), names is not None)
    allowed = set(); keep = []
    for r in names or []:
        for cell in r[1:3]:
            for tok in re.findall(r"[^\W\d_]+", cell): allowed.add(tok.lower())
    bad = {}; digits = []; marks = []; over = []; est = {}; ratio = []
    for n, (secs, vo, pic) in sc.items():
        toks = re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", vo)
        for t in toks:
            if t.isdigit(): continue
            if re.search(r'[fjwzFJWZ]', t) and t.lower() not in allowed: bad.setdefault(n, []).append(t)
            elif t.isascii() and t.isalpha() and len(t) >= 3 and not SYLL.match(t) and t.lower() not in allowed: bad.setdefault(n, []).append(t)
        if re.search(r'\d', vo): digits.append(n)
        if '...' in vo or re.search(r'[“”‘’]', vo): marks.append(n)
        syl = len(re.findall(r"[^\W_]+", vo)); est[n] = syl / a.rate
        if syl > a.max_syll: over.append((n, syl))
    row('VI-5', 'No token that cannot be a Vietnamese syllable (English or foreign word left in the voice-over, unless in the name table)', str({k: sorted(set(v))[:6] for k, v in bad.items()}) or 'none', not bad, 'REVIEW')
    row('VI-6', 'No digits in the voice-over (numbers spelled out for the voice)', 'scenes with digits: %s' % (digits or 'none'), not digits, 'REVIEW')
    row('VI-7', 'Straight quotes, ellipsis as one character (…) (SRC-298)', 'scenes: %s' % (marks or 'none'), not marks, 'REVIEW')
    row('VI-8', 'Syllables per scene <= %d (e.g.; AX-5)' % a.max_syll, str(over) if over else 'none', not over, 'REVIEW')
    if a.en:
        en = scenes(open(a.en, encoding='utf-8').read())
        for n in sc:
            if n in en:
                es = seconds(en[n][0]); 
                if es and est[n] > 1.3 * es: ratio.append((n, round(est[n], 1), round(es, 1)))
        row('VI-9', 'INFO only (D-055): scenes estimated over 1.3 x the English seconds (rate %.1f syllables/s); the Vietnamese voice times the cut, so give the scene seconds before cutting words' % a.rate, str(ratio) if ratio else 'none', not ratio, 'INFO')
    print('# Check of %s\n' % a.vi); print('| ID | Check | Measured | Verdict |\n| :--- | :--- | :--- | :--- |')
    for i, c, v, vd in R: print('| %s | %s | %s | %s |' % (i, c, v.replace('|', '/'), vd))
    print('\nEstimated seconds per scene: ' + ', '.join('SC-%d %.1f' % (n, s) for n, s in sorted(est.items())))
    print('FLAG = fix before review; REVIEW = a person decides; INFO = no action required. Names, Hán-Việt choices, register, facts: references/vi-rules.md.')

if __name__ == '__main__':
    main()
