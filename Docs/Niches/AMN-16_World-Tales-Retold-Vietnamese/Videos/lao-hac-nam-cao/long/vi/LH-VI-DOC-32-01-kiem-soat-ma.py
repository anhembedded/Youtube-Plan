#!/usr/bin/env python3
"""LH-VI-DOC-32-01 — Quet tu dong ma so kiem soat (PA2, LH-MA-31/LH-MA-32).

Dung:
  python3 LH-VI-DOC-32-01-kiem-soat-ma.py <thu-muc> [--manifest file.json]
      [--scenes 94] [--work LH] [--lang VI] [--strict] [--json]

Kiem:
  E01 file khong co ma trong ten (ma PA2 hoac ma cu legacy)
  E02 ma trung (cung ma, khac file) — tru cap N/D, P01-12
  E03 loai (TYPE) ngoai danh sach dong kin
  E04 thieu cap canh ngang/doc (khi co --scenes)
  E05 file tren dia khong co trong manifest / manifest ghi file khong ton tai
  E06 byte/SHA-256 khong khop manifest
  E07 ma da xoa (tombstone XOA) xuat hien lai tren dia
  W01 ten file co dau tieng Viet / khoang trang
  W02 ma cu legacy (chua co -VI-/-JA-/-EN-) — chi canh bao, --strict thanh loi

Thoat 0 = sach, 1 = co loi, 2 = loi dung lenh.
Chi dung thu vien chuan, khong sua/xoa file nao.
"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path

TYPES = {"SCRIPT","MP3","GIONG","NEO","NV","HINH","INSET","BADGE","VIDEO",
         "SHORT","THUMB","SUB","QC","RA","DIFF","LOG","MA","DOC","RULE",
         "SETUP","GOI","XOA"}
LANGS = {"VI","JA","EN"}
# PA2: LH-VI-HINH-28-SC08-N-...  | legacy: LH-HINH-28-SC08-N-...
PA2 = re.compile(r"^([A-Z]{2,4})-(VI|JA|EN)-([A-Z]+)-(\d{2,3})(?:-(\d{2}))?(?:-SC(\d{2,3}))?"
                 r"(?:-(N|D))?(?:-(TEST|FINAL))?(?:-P(\d{2})-(\d{2}))?(?:-|$)")
LEG = re.compile(r"^([A-Z]{2,4})-([A-Z]+)-(\d{2,3})(?:-(\d{2}))?(?:-SC(\d{2,3}))?"
                 r"(?:-(N|D))?(?:-(TEST|FINAL))?(?:-P(\d{2})-(\d{2}))?(?:-|$)")
# segment trong so: LH-GIONG-28-SC01-VO-001 (chi trong manifest, khong bat ten file)
SEG = re.compile(r"^([A-Z]{2,4})-(?:(VI|JA|EN)-)?([A-Z]+)-(\d{2,3})-SC(\d{2,3})-VO-(\d{3})$")

def parse_code(name):
    stem = Path(name).stem.upper()
    m = PA2.match(stem)
    if m:
        return dict(work=m[1], lang=m[2], typ=m[3], num=int(m[4]), sub=m[5],
                    scene=int(m[6]) if m[6] else None, orient=m[7],
                    state=m[8], part=m[9], legacy=False,
                    code="-".join(x for x in [m[1], m[2], m[3], m[4], m[5],
                        f"SC{m[6]}" if m[6] else None, m[7], m[8]] if x))
    m = LEG.match(stem)
    if m and m[2] in TYPES:
        return dict(work=m[1], lang=None, typ=m[2], num=int(m[3]), sub=m[4],
                    scene=int(m[5]) if m[5] else None, orient=m[6],
                    state=m[7], part=m[8], legacy=True,
                    code="-".join(x for x in [m[1], m[2], m[3], m[4],
                        f"SC{m[5]}" if m[5] else None, m[6], m[7]] if x))
    return None

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root")
    ap.add_argument("--manifest")
    ap.add_argument("--scenes", type=int, default=0, help="so canh can du cap N/D, vd 94")
    ap.add_argument("--work", default="", help="chi kiem tien to tac pham nay, vd LH")
    ap.add_argument("--strict", action="store_true", help="ma legacy tinh la loi")
    ap.add_argument("--hash", action="store_true", help="kiem SHA-256 (cham voi file lon)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    if not root.is_dir():
        print(f"Khong thay thu muc: {root}", file=sys.stderr); return 2

    errors, warns = [], []
    files = sorted(p for p in root.rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts)
    by_code, scene_orient = {}, {}
    for p in files:
        rel = str(p.relative_to(root))
        if any(unicodedata.combining(c) or ord(c) > 127 for c in p.name) or " " in p.name:
            warns.append(f"W01 ten co dau/khoang trang: {rel}")
        info = parse_code(p.name)
        if not info:
            errors.append(f"E01 khong ma: {rel}"); continue
        if a.work and info["work"] != a.work:
            continue
        if info["typ"] not in TYPES:
            errors.append(f"E03 loai ngoai danh sach: {rel} ({info['typ']})")
        if info["legacy"]:
            (errors if a.strict else warns).append(f"W02 ma legacy chua co ngon ngu: {rel}")
        key = info["code"] + (f"-P{info['part']}" if info["part"] else "")
        by_code.setdefault(key, []).append(rel)
        if info["typ"] == "HINH" and info["scene"] and info["orient"]:
            scene_orient.setdefault(info["scene"], set()).add(info["orient"])
    for code, paths in sorted(by_code.items()):
        if len(paths) > 1:
            errors.append(f"E02 ma trung {code}: {'; '.join(paths)}")
    if a.scenes:
        for sc in range(1, a.scenes + 1):
            got = scene_orient.get(sc, set())
            if got != {"N", "D"}:
                errors.append(f"E04 SC{sc:02d} thieu cap ngang/doc (co: {sorted(got) or 'khong'})")

    if a.manifest:
        man = json.loads(Path(a.manifest).read_text(encoding="utf-8"))
        entries = man.get("files", man if isinstance(man, list) else [])
        on_disk = {str(p.relative_to(root)) for p in files}
        tomb = {e["code"] for e in entries if e.get("status") in ("da-xoa", "deleted")}
        seen = set()
        for e in entries:
            code, path = e.get("code", ""), e.get("path", "")
            if code in seen:
                errors.append(f"E02 ma trung trong manifest: {code}")
            seen.add(code)
            if e.get("status") in ("da-xoa", "deleted"):
                if path and path in on_disk:
                    errors.append(f"E07 ma da xoa con tren dia: {code} {path}")
                continue
            if path and path not in on_disk:
                errors.append(f"E05 manifest ghi file khong ton tai: {code} {path}"); continue
            if path and e.get("bytes") is not None and (root / path).stat().st_size != e["bytes"]:
                errors.append(f"E06 byte khong khop: {code} {path}")
            if a.hash and path and e.get("sha256") and sha256(root / path) != e["sha256"]:
                errors.append(f"E06 SHA-256 khong khop: {code} {path}")
        man_paths = {e.get("path") for e in entries}
        for rel in sorted(on_disk - man_paths):
            # file segment/trung gian duoc dang ky bang ma trong so, van phai co path
            errors.append(f"E05 file tren dia chua vao manifest: {rel}")

    report = dict(root=str(root), files=len(files), codes=len(by_code),
                  errors=errors, warnings=warns,
                  ok=not errors)
    if a.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print(f"Quet {root}: {len(files)} file, {len(by_code)} ma")
        for w in warns: print(" ", w)
        for e in errors: print(" ", e)
        print("KET QUA:", "SACH" if not errors else f"{len(errors)} loi, {len(warns)} canh bao")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
