#!/usr/bin/env python3
"""Agent 3/10: timeline 65 khoi (64 canh + show meme) + ASS karaoke ngang/doc.
Nguon: giong-15-phut/timing.json (onset/dur tung dong do that) + lines.json.
Word-level timing KHONG co trong timing.json -> karaoke theo tu uoc luong
ti le do dai tu trong duration dong da do (ghi ro gioi han, khong bia la do that).
Bo cuc: 03-bo-cuc-chuan-safe-zone.md (test ngang 1280x720, doc 720x1280).
"""
import hashlib, json, pathlib, re
from PIL import ImageFont

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac"
OUT = ROOT / "video-15-phut"
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

timing = json.loads((ROOT / "giong-15-phut/timing.json").read_text(encoding="utf-8"))
lines_src = json.loads((ROOT / "giong-15-phut/lines.json").read_text(encoding="utf-8"))
VO = timing["lines"]
assert len(VO) == 145 and len(lines_src) == 145
for a, b in zip(VO, lines_src):  # check cheo lines <-> timing
    assert a["scene"] == b["scene"] and a["speaker"] == b["speaker"] and a["text"] == b["text"], a["code"]

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def rel(p): return "../" + str(pathlib.Path(p).relative_to(ROOT))

# ---- mau theo nguoi noi (co dinh theo ten; ASS luu ABGR) ----
# Primary = mau da hat (karaoke fill), Secondary = trang chua hat (chuan test v4 owner ok)
SPEAKERS = [
    # style, nhan speaker khop, RGB hex, mo ta
    ("ong-giao-dan", ["Ông giáo (dẫn)", "Ông giáo (dẫn, trên nhạc)", "Ông giáo (dẫn, rất nhẹ)"], "FFD54F", "vàng (giữ từ test v4)"),
    ("lao-hac", ["Lão Hạc"], "7FDBFF", "xanh nhạt (giữ từ test v4)"),
    ("ong-giao", ["Ông giáo"], "8CE99A", "xanh lá"),
    ("vo-ong-giao", ["Vợ ông giáo"], "FF8FAB", "hồng"),
    ("binh-tu", ["Binh Tư"], "FFA94D", "cam"),
    ("hang-xom", ["Hàng xóm"], "C5A3FF", "tím nhạt"),
]
def ass_abgr(rgb):  # RRGGBB -> &HAABBGGRR
    r, g, b = rgb[0:2], rgb[2:4], rgb[4:6]
    return f"&H00{b}{g}{r}"
STYLE_OF = {s: st for st, labels, rgb, _ in SPEAKERS for s in labels}
assert set(STYLE_OF) == {l["speaker"] for l in VO}, set(l["speaker"] for l in VO) ^ set(STYLE_OF)

# ---- asset theo canh ----
ngang_imgs = sorted((ROOT / "canh-ngang-64").glob("SC*.jpg"))
doc_imgs = sorted((ROOT / "canh-doc-64").glob("canh-*-doc-1080x1920.jpg"))
assert len(ngang_imgs) == 64 and len(doc_imgs) == 64
NG = {int(re.match(r"SC(\d+)", p.name).group(1)): p for p in ngang_imgs}
DC = {int(re.match(r"canh-(\d+)", p.name).group(1)): p for p in doc_imgs}
assert sorted(NG) == list(range(1, 65)) and sorted(DC) == list(range(1, 65))
SHOW_NG = ROOT / "meme-cau-vang/show-meme-cau-vang-phep-thuat.mp4"          # 1280x720, chua final (agent 2)
SHOW_DC = ROOT / "meme-cau-vang/show-meme-cau-vang-phep-thuat-doc-1080x1920.mp4"

# ---- inset/badge: khoa theo dong thoai minh hoa (checklist inset) ----
INSET = {  # ma -> (file, [(scene, vo_code, giay_toi_da|None)])
    "IN01": ("inset/raw/01-c05-hai-suat-com.jpg", [(5, "VO-006", None)]),
    "IN02": ("inset/raw/02-c08-tui-tien-giay-vuon.jpg", [(8, "VO-019", None), (24, "VO-049", None)]),
    "IN03": ("inset/raw/03-c21-bat-chao-chia-doi.jpg", [(21, "VO-046", None)]),
    "IN04": ("inset/raw/04-c22-tui-tien-voi-dan.jpg", [(22, "VO-047", None)]),
    "IN05": ("inset/raw/05-c28-den-dau-tinh-dem.jpg", [(28, "VO-063", None)]),
    "IN06": ("inset/raw/06-c32-day-dat-trong.jpg", [(32, "VO-070", None)]),
    "IN07": ("inset/raw/07-c33-bat-an-trong.jpg", [(33, "VO-071", None), (58, "VO-139", None)]),
    "IN08": ("inset/raw/08-c40-hai-tui-tien-rieng.jpg", [(40, "VO-086", None)]),
    "IN09": ("inset/raw/09-c42-it-lua-xin.jpg", [(42, "VO-091", None)]),
    "IN10": ("inset/raw/10-c45-trao-tui-tien-giay-vuon.jpg", [(45, "VO-104", None), (46, "VO-108", None)]),
    "IN11": ("inset/raw/11-c50-goi-khan-kin.jpg", [(50, "VO-126", None), (51, "VO-127", None)]),
    "IN12": ("inset/raw/12-c59-tui-tien-trong-hom.jpg", [(59, "VO-140", None)]),
    "IN13": ("inset/raw/13-c63-ky-uc-cau-vang-ben-lao.jpg", [(63, "VO-144", 8.0)]),  # CTA dai 19,8s: chi 8s dau
}
# badge: (ma, file, scene, vo, phan doan [tu,den] theo ti le dong) - chi nua dau, cat han tu 45
BADGE = [
    ("BADGE01", "inset/badge/badge-01-vibe-chu-tich.png", 1, "VO-001", (0.45, 1.0)),
    ("BADGE04", "inset/badge/badge-04-ho-khau-tinh-cam.png", 4, "VO-004", (0.0, 0.45)),
    ("BADGE01", "inset/badge/badge-01-vibe-chu-tich.png", 4, "VO-004", (0.55, 1.0)),
    ("BADGE02", "inset/badge/badge-02-suat-cua-cau-vang.png", 5, "VO-006", (0.0, 1.0)),
    ("BADGE03", "inset/badge/badge-03-0-dong-dang-yeu.png", 5, "VO-008", (0.0, 1.0)),
    ("BADGE03", "inset/badge/badge-03-0-dong-dang-yeu.png", 13, "VO-031", (0.0, 1.0)),
]
VO_BY = {l["code"]: l for l in VO}
overlays_by_scene = {}
for code, (f, uses) in INSET.items():
    assert (ROOT / f).exists(), f
    for scene, voc, cap in uses:
        l = VO_BY[voc]; assert l["scene"] == scene, (code, voc)
        end = l["end_s"] if cap is None else min(l["end_s"], l["onset_s"] + cap)
        overlays_by_scene.setdefault(scene, []).append(dict(
            kind="inset", code=code, file="../" + f, vo_code=voc,
            start_s=round(l["onset_s"], 3), end_s=round(end, 3),
            position_ngang="goc duoi-phai trong card anh, cach mep 14px (1x), khong che mat (mat nua tren card)",
            position_doc="goc duoi-trai trong card anh (ne rail phai), cach mep 14px (1x); dung inset raw, CAM the card hinh-doc-1080x1920/inset/*"))
for code, f, scene, voc, (a, b) in BADGE:
    assert (ROOT / f).exists() and scene < 45
    l = VO_BY[voc]; assert l["scene"] == scene
    overlays_by_scene.setdefault(scene, []).append(dict(
        kind="badge", code=code, file="../" + f, vo_code=voc,
        start_s=round(l["onset_s"] + a * l["dur_s"], 3),
        end_s=round(l["onset_s"] + b * l["dur_s"], 3),
        position_ngang="goc duoi-trai trong card (doi dien inset duoi-phai de khong chong)",
        position_doc="goc duoi-phai TRONG card (x<=612, rail TikTok nam ngoai card), doi dien inset duoi-trai"))

# ---- 65 khoi hinh ----
SHOW_START, SHOW_END, TOTAL = 364.084, 376.684, timing["duration_s"]
assert timing["show_meme"]["window_start_s"] == SHOW_START and timing["show_meme"]["window_end_s"] == SHOW_END
scene_lines = {}
for l in VO:
    if isinstance(l["scene"], int):
        scene_lines.setdefault(l["scene"], []).append(l)
assert sorted(scene_lines) == list(range(1, 65))
onset = {s: ls[0]["onset_s"] for s, ls in scene_lines.items()}

blocks = []
order = list(range(1, 28)) + ["SHOW"] + list(range(28, 65))
for i, item in enumerate(order):
    if item == "SHOW":
        start, end = SHOW_START, SHOW_END
        blocks.append(dict(index=i + 1, id="SHOW-MEME", scene="27-show-meme", type="video-show",
                           start_s=start, end_s=end, dur_s=round(end - start, 3),
                           voice_codes=["VO-062"], speakers=["Ông giáo (dẫn, trên nhạc)"],
                           asset_ngang=rel(SHOW_NG), asset_doc=rel(SHOW_DC),
                           asset_note="ngang 1280x720 (du test, CHUA final 1920x1080 - agent 2); doc 1080x1920 dat; TAT tieng clip show (nhac+giong da trong MP3 chinh, duck san)",
                           zoom=None, transition_in="hard-cut (nhac mo dung 364.084, khong xfade de khong an 1,2s nhac mo)",
                           overlays=[]))
        continue
    s = item
    start = onset[s]
    if s == 27: end = SHOW_START
    elif s == 64: end = TOTAL
    else: end = onset[s + 1] if s + 1 != 28 else SHOW_END
    ls = scene_lines[s]
    blocks.append(dict(index=i + 1, id=f"SC{s:02d}", scene=s, type="still",
                       start_s=round(start, 3), end_s=round(end, 3), dur_s=round(end - start, 3),
                       voice_codes=[l["code"] for l in ls],
                       speakers=sorted({l["speaker"] for l in ls}),
                       asset_ngang=rel(NG[s]), asset_doc=rel(DC[s]),
                       asset_note="ngang 2560x1440 / doc 1080x1920 full-frame rieng tung canh" + ("; LOI chu gia thu phap chay trong tranh - sua truoc final doc (agent 2)" if s == 35 else ""),
                       zoom=dict(direction="in" if i % 2 == 0 else "out", amount_pct=3.2 if s < 45 else 2.2,
                                 note="zoom cham mot chieu toan khoi; doan bi tu canh 45 giam 2,2%"),
                       transition_in="none (khoi dau)" if i == 0 else "xfade 0.30s ket thuc dung moc start_s (nam trong khoang lang doi canh, hinh on dinh khi giong vao)",
                       overlays=sorted(overlays_by_scene.get(s, []), key=lambda o: o["start_s"])))
# render_dur: xfade chain 1-27 / SHOW rieng / 28-64; khoi cuoi moi chain khong +0.3
for b in blocks:
    last_of_chain = b["id"] in ("SC27", "SHOW-MEME", "SC64")
    b["render_dur_s"] = round(b["dur_s"] + (0 if last_of_chain else 0.30), 3)
    b["xfade_to_next"] = None if last_of_chain else dict(
        duration_s=0.30, offset_s=round(b["end_s"] - 0.30, 3),
        note="offset = end_s - 0.30; tong thoi luong sau xfade van dung 915.370s")
    b["frames_30fps"] = round(b["dur_s"] * 30)
assert len(blocks) == 65 and blocks[0]["start_s"] == 0 and blocks[-1]["end_s"] == TOTAL
for a, b in zip(blocks, blocks[1:]):
    assert abs(a["end_s"] - b["start_s"]) < 0.0015, (a["id"], b["id"])

# ---- phu de karaoke ----
ORIENT = {
    "ngang": dict(W=1280, H=720, final="1920x1080 (nhan 1,5)", fontsize=38, header_size=24,
                  margin_l=36, margin_r=36, margin_v=62, max_line_px=1160, max_cue_chars=68, ass="phu-de-ngang.ass",
                  layout=dict(header_y=[0, 52], subtitle_y=[60, 164], divider_y=168,
                              image_card=dict(x=[40, 1240], y=[176, 680]), bottom_empty_y=[680, 720])),
    "doc": dict(W=720, H=1280, final="1080x1920 (nhan 1,5)", fontsize=40, header_size=28,
                margin_l=30, margin_r=118, margin_v=100, max_line_px=540, max_cue_chars=40, ass="phu-de-doc.ass",
                layout=dict(header_y=[24, 84], subtitle_y=[92, 252], divider_y=256,
                            image_card=dict(x=[36, 612], y=[264, 1008]), bottom_empty_y=[1020, 1280])),
}
def word_weight(w):
    bonus = 3.0 if re.search(r"[.!?…]$", w) else 1.5 if re.search(r"[,;:]$", w) else 0.0
    return len(w) + 1 + bonus

def make_cues(cfg):
    font = ImageFont.truetype(FONT, cfg["fontsize"])
    cues = []
    def wrap2(ws):
        # can 2 dong theo be rong do that; None neu khong vua 2 dong
        if font.getlength(" ".join(ws)) <= cfg["max_line_px"]:
            return [ws]
        best = None
        for i in range(1, len(ws)):
            a, b = " ".join(ws[:i]), " ".join(ws[i:])
            wa, wb = font.getlength(a), font.getlength(b)
            if wa <= cfg["max_line_px"] and wb <= cfg["max_line_px"]:
                score = max(wa, wb)
                if best is None or score < best[0]: best = (score, [ws[:i], ws[i:]])
        return best[1] if best else None
    for l in VO:
        words = l["text"].split()
        # chia cue theo tran ky tu, uu tien dut cau; cue cuoi cut thi gop neu van vua 2 dong
        cue_words, cur = [], []
        for w in words:
            if cur and len(" ".join(cur + [w])) > cfg["max_cue_chars"]:
                cue_words.append(cur); cur = [w]
            else:
                cur.append(w)
            if re.search(r"[.!?…]$", w) and len(" ".join(cur)) >= cfg["max_cue_chars"] * 0.55:
                cue_words.append(cur); cur = []
        if cur: cue_words.append(cur)
        if len(cue_words) > 1 and len(" ".join(cue_words[-1])) < cfg["max_cue_chars"] * 0.30:
            merged = cue_words[-2] + cue_words[-1]
            if wrap2(merged):
                cue_words = cue_words[:-2] + [merged]
            else:  # can lai 2 cue cuoi ~65/35 de khong con cue cut <0,8s
                total = len(" ".join(merged)); cut, acc = 1, 0
                for i, w in enumerate(merged[:-1]):
                    acc += len(w) + 1
                    if acc >= total * 0.62: cut = i + 1; break
                if wrap2(merged[:cut]) and wrap2(merged[cut:]):
                    cue_words = cue_words[:-2] + [merged[:cut], merged[cut:]]
        groups = []
        stack = list(cue_words)
        while stack:
            cw = stack.pop(0); g = wrap2(cw)
            if g: groups.append(g)
            else:  # tu rong bat thuong: tach doi cue, van giu thu tu
                h = len(cw) // 2; stack = [cw[:h], cw[h:]] + stack
        weights = [sum(word_weight(w) for ln in g for w in ln) for g in groups]
        t = l["onset_s"]
        for gi, (g, gw) in enumerate(zip(groups, weights)):
            dur = l["dur_s"] * gw / sum(weights)
            end = l["end_s"] if gi == len(groups) - 1 else t + dur
            flat = [w for ln in g for w in ln]
            ww = [word_weight(w) for w in flat]
            # \k centigiay: tong = dur cue, toi thieu 5cs/tu
            total_cs = max(len(flat) * 5, round((end - t) * 100))
            ks = [max(5, round(total_cs * x / sum(ww))) for x in ww]
            ks[-1] += total_cs - sum(ks)
            if ks[-1] < 5:  # lay bu tu tu dai nhat
                j = max(range(len(ks) - 1), key=lambda i: ks[i]); ks[j] -= (5 - ks[-1]); ks[-1] = 5
            wt, word_objs, idx = t, [], 0
            for ln in g:
                for w in ln:
                    word_objs.append(dict(word=w, start_s=round(wt, 3),
                                          end_s=round(wt + ks[idx] / 100, 3), k_cs=ks[idx]))
                    wt += ks[idx] / 100; idx += 1
            cues.append(dict(cue_id=f"{l['code']}-{gi+1:02d}", vo_code=l["code"], scene=l["scene"],
                             speaker=l["speaker"], style=STYLE_OF[l["speaker"]],
                             start_s=round(t, 3), end_s=round(end, 3),
                             lines=[" ".join(ln) for ln in g], words=word_objs))
            t = end
    return cues

def ass_time(s):
    return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"

def write_ass(cfg, cues, path):
    out = ["[Script Info]", "; Lao Hac (Nam Cao) ban 15 phut - phu de karaoke vung tren, mau theo nguoi noi",
           "; Agent 3/10; word timing uoc luong ti le trong duration dong do that (timing.json khong co word onset)",
           "ScriptType: v4.00+", f"PlayResX: {cfg['W']}", f"PlayResY: {cfg['H']}",
           "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding"]
    for style, labels, rgb, _ in SPEAKERS:
        out.append(f"Style: {style},Noto Sans,{cfg['fontsize']},{ass_abgr(rgb)},&H00FFFFFF,"
                   f"&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,3,10,0,8,"
                   f"{cfg['margin_l']},{cfg['margin_r']},{cfg['margin_v']},1")
    out.append(f"Style: header,Noto Sans,{cfg['header_size']},&H00FFFFFF,&H00FFFFFF,"
               f"&H00000000,&HA0000000,-1,0,0,0,100,100,2,0,3,8,0,7,28,28,22,1")
    out += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
            f"Dialogue: 0,{ass_time(0)},{ass_time(TOTAL)},header,,0,0,0,,LÃO HẠC — NAM CAO"]
    for i, c in enumerate(cues):
        # ket thuc som 0.02s truoc cue ke trong cung dong (tranh 2 lop phu de 1 frame)
        end = c["end_s"]
        if i + 1 < len(cues) and cues[i + 1]["vo_code"] == c["vo_code"]:
            end = round(end - 0.02, 3)
        parts, idx = [], 0
        for ln in c["lines"]:
            seg = []
            for w in ln.split():
                seg.append("{\\k%d}%s" % (c["words"][idx]["k_cs"], w)); idx += 1
            parts.append(" ".join(seg))
        out.append(f"Dialogue: 1,{ass_time(c['start_s'])},{ass_time(end)},{c['style']},,0,0,0,,"
                   + "\\N".join(parts))
    path.write_text("\n".join(out) + "\n", encoding="utf-8")

all_cues, stats = {}, {}
for name, cfg in ORIENT.items():
    cues = make_cues(cfg)
    all_cues[name] = cues
    write_ass(cfg, cues, OUT / cfg["ass"])
    # kiem tra: ghep lai dung text goc, khong chong, trong dong, <=2 dong, be rong
    font = ImageFont.truetype(FONT, cfg["fontsize"])
    assert " ".join(w["word"] for c in cues for w in c["words"]) == " ".join(l["text"] for l in VO)
    for a, b in zip(cues, cues[1:]):
        assert a["end_s"] <= b["start_s"] + 0.0015
    maxw = 0
    for c in cues:
        l = VO_BY[c["vo_code"]]
        assert l["onset_s"] - 0.0015 <= c["start_s"] and c["end_s"] <= l["end_s"] + 0.0015
        assert 1 <= len(c["lines"]) <= 2
        maxw = max(maxw, max(font.getlength(x) for x in c["lines"]))
        assert abs(sum(w["k_cs"] for w in c["words"]) - (c["end_s"] - c["start_s"]) * 100) <= 2
    durs = [c["end_s"] - c["start_s"] for c in cues]
    stats[name] = dict(cue_count=len(cues), cue_dur_min_s=round(min(durs), 3),
                       cue_dur_max_s=round(max(durs), 3), cue_dur_median_s=round(sorted(durs)[len(durs)//2], 3),
                       max_line_width_px=round(maxw), max_line_px_limit=cfg["max_line_px"])

timeline = dict(
    work="Lão Hạc (Nam Cao) — bản 15 phút ảnh tĩnh", agent="3/10 tuần tự — timeline + phụ đề karaoke",
    date="2026-12-23", status="TEST ngang 1280x720 + dọc 720x1280 (chưa final, xem blockers_for_final)",
    duration_s=TOTAL, fps=30,
    sources=dict(
        timing="../giong-15-phut/timing.json", timing_sha256=sha(ROOT / "giong-15-phut/timing.json"),
        lines="../giong-15-phut/lines.json", lines_sha256=sha(ROOT / "giong-15-phut/lines.json"),
        script="../05-brief-script-v3-15-phut.md", layout="../03-bo-cuc-chuan-safe-zone.md",
        agent1_log="agent-log/01-script-check.md", agent2_log="agent-log/02-asset-check.md"),
    audio=dict(file="../giong-15-phut/Lao-Hac-giong-15-phut.mp3", duration_s=TOTAL,
               note="giọng + nhạc show meme (duck sẵn ở VO-062) đã trong MP3, -14,0 LUFS theo meta; "
                    "TẮT tiếng clip show khi ghép để không nhân đôi nhạc/giọng; chưa có nhạc nền toàn tập"),
    cross_check=dict(
        agent1="PASS: 64 cảnh + show sau 27 = 65 khối; cửa sổ show 364.084-376.684 khóa theo đây (không phải onset giọng 365.284); meme cắt từ 33/45; nhạy cảm 0",
        agent2="FAIL final / PASS ghép test: thiếu thumbnail ngang+dọc; cảnh dọc 35 chữ giả thư pháp; show ngang 1280x720 chưa 1920x1080 — timeline dùng bộ asset hiện có, 3 điểm này giữ nguyên là blocker final",
        lines_vs_timing="145/145 dòng khớp scene/speaker/text (kiểm máy trong build-timeline.py)"),
    karaoke_method=dict(
        line_timing="onset/end từng dòng VO lấy nguyên timing.json (đo thật)",
        word_timing="ƯỚC LƯỢNG tỉ lệ độ dài từ + thưởng ngắt câu trong duration dòng — timing.json KHÔNG có word onset đo thật; "
                    "karaoke test dùng được, final nên cân nhắc forced-alignment nếu QC thấy lệch nhịp từ",
        cue_split="chia cue theo bề rộng chữ đo bằng NotoSans-Bold thật, tối đa 2 dòng/cue, vùng trên dưới header, nền tối BorderStyle 3 (chuẩn test v4)",
        color_rule="PrimaryColour = màu người nói khi đã hát, SecondaryColour = trắng chưa hát; màu cố định theo tên người nói, ASS lưu ABGR (đã kiểm chuyển đổi)"),
    speaker_colors=[dict(style=st, speakers=labels, rgb_hex="#" + rgb, ass_primary_abgr=ass_abgr(rgb),
                         ass_secondary_abgr="&H00FFFFFF", note=note) for st, labels, rgb, note in SPEAKERS],
    orientations={name: dict(test_resolution=f"{c['W']}x{c['H']}", final_resolution=c["final"],
                             ass_file=c["ass"], subtitle=dict(font="Noto Sans Bold (bắt buộc, WrapStyle 2 không tự xuống dòng)",
                             fontsize=c["fontsize"], header_fontsize=c["header_size"], alignment="8 (trên-giữa)",
                             margin_l=c["margin_l"], margin_r=c["margin_r"], margin_v=c["margin_v"],
                             max_line_px=c["max_line_px"]), layout_zones_px=c["layout"])
                  for name, c in ORIENT.items()},
    blocks=blocks,
    subtitle_cues=all_cues,
    subtitle_stats=stats,
    checks=dict(block_count=len(blocks), contiguous=True, show_window=[SHOW_START, SHOW_END],
                longest_blocks=sorted((dict(id=b["id"], dur_s=b["dur_s"]) for b in blocks),
                                      key=lambda x: -x["dur_s"])[:5],
                overlay_count=sum(len(b["overlays"]) for b in blocks),
                badge_scenes_ge_45=[b["scene"] for b in blocks if isinstance(b["scene"], int) and b["scene"] >= 45
                                    and any(o["kind"] == "badge" for o in b["overlays"])]),
    blockers_for_final=[
        "Thiếu thumbnail ngang + bìa dọc (agent 2) — chặn đóng gói/đăng, không chặn ghép test",
        "canh-doc-64/canh-35-doc-1080x1920.jpg chữ giả thư pháp cháy trong tranh — sửa trước final dọc",
        "Show meme ngang 1280x720 — render lại 1920x1080 trước final ngang (dọc đã 1080x1920)",
        "Karaoke theo từ là ước lượng tỉ lệ (chưa có word onset đo thật)",
        "Chưa nhạc nền toàn tập; chưa QC nghe tai người; trạng thái duyệt script/MP3 của owner cần xác nhận chính thức (ghi chú agent 1)",
        "Credits cảnh 64: nền trống sẵn, chữ credits 2 cột + tên giọng tổng hợp thật do agent ghép/owner chốt (không tự bịa tên)"],
    assembler_notes=[
        "Chỉ lấy SC*.jpg / canh-*-doc-1080x1920.jpg / inset/raw/*.jpg / badge PNG / show phép thuật; loại contact sheet, bảng inset, thẻ hinh-doc-1080x1920/*, media-generation-*, show quay-bar/preview (agent 2)",
        "Ảnh đặt trong card dưới band phụ đề theo layout_zones_px; nền blur cùng tranh lấp phần thừa contain, không cắt mặt; đáy khung trống tuyệt đối",
        "Segment still render render_dur_s rồi xfade theo xfade_to_next; 3 chain: SC01-SC27, SHOW (hard cut 2 đầu), SC28-SC64; tổng sau ghép đúng 915.370s, kiểm duration stream tiếng sau mux",
        "Inset dọc dùng inset raw overlay (không dùng thẻ card dọc); inset/badge không che mặt, không lấn band phụ đề",
        "Meme 18 ảnh chỉ nằm trong clip show (đã cháy sẵn), không overlay lại từng cảnh để tránh trùng/che hình; badge meme chỉ cảnh 1-13",
        "Encode test/final H.264 High yuv420p tv range faststart 30fps (chuẩn Windows trong AGENTS.md); final render từ asset gốc, không upscale bản test"],
)
(OUT / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(stats, ensure_ascii=False))
print("blocks", len(blocks), "overlays", timeline["checks"]["overlay_count"],
      "longest", timeline["checks"]["longest_blocks"])
for f in ("timeline.json", "phu-de-ngang.ass", "phu-de-doc.ass"):
    p = OUT / f; print(f, p.stat().st_size, sha(p))
