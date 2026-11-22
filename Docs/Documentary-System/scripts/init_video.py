#!/usr/bin/env python3
"""
init_video.py - Khởi tạo thư mục video mới theo kiến trúc 3 quy trình × 8 tầng.

Căn cứ:
- Quyết định D-141 (3 quy trình × 8 tầng, phân cấp Đề tài -> Định dạng -> Ngôn ngữ)
- EPIC-017A & EPIC-017B

Cách dùng:
    python init_video.py --target-dir Docs/Niches/AMN-xx_Niche-Slug/videos \
                         --slug sample-slug-2026 \
                         --title "Tiêu đề tập phim" \
                         --formats long,short \
                         --langs en,vi
"""

import argparse
import datetime
import os
import re
import shutil
import sys
from pathlib import Path

# Đảm bảo stdout không bị crash trên Windows console non-UTF8
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TEXT_EXTENSIONS = {".md", ".json", ".txt", ".yaml", ".yml", ".csv", ".tsv"}


def render_content(content: str, replacements: dict) -> str:
    rendered = content
    for k, v in replacements.items():
        rendered = rendered.replace(f"{{{{{k}}}}}", v)
    return rendered


def copy_and_render_file(src_file: Path, dst_file: Path, replacements: dict):
    dst_file.parent.mkdir(parents=True, exist_ok=True)
    suffix = src_file.suffix.lower()

    if suffix in TEXT_EXTENSIONS:
        try:
            with open(src_file, "r", encoding="utf-8") as f:
                content = f.read()
            rendered = render_content(content, replacements)
            with open(dst_file, "w", encoding="utf-8", newline="\n") as f:
                f.write(rendered)
        except UnicodeDecodeError:
            shutil.copy2(src_file, dst_file)
    else:
        shutil.copy2(src_file, dst_file)


def copy_tree_with_render(src_dir: Path, dst_dir: Path, replacements: dict):
    if not src_dir.exists():
        raise FileNotFoundError(f"Thư mục mẫu không tồn tại: {src_dir}")

    for root, dirs, files in os.walk(src_dir):
        rel_path = Path(root).relative_to(src_dir)
        dest_sub_dir = dst_dir / rel_path
        dest_sub_dir.mkdir(parents=True, exist_ok=True)

        for file in files:
            src_file = Path(root) / file
            dest_filename = file.replace(".template.md", ".md").replace(".template.json", ".json")
            dest_file = dest_sub_dir / dest_filename
            copy_and_render_file(src_file, dest_file, replacements)


ARTIFACT_LEVELS = {
    "root": ["01_EDITORIAL_DIRECTION", "02_SOURCE_DOSSIER", "DECISIONS", "Results", "TRACKING"],
    "format": ["03_DIRECTOR_BLUEPRINT", "04_STORY_ARCHITECTURE", "06_VISUAL_STORYBOARD", "06b_AUDIO_DESIGN", "07_REVIEW_REPORT"],
    "lang": ["05_SCRIPT", "05b_VOICE_PRODUCTION", "08_FINAL_QC"],
}


def overlay_artifacts(artifact_dir: Path, level: str, dst_dir: Path, replacements: dict):
    """Write the document templates of one level from common/artifact-templates, the single source of those templates."""
    for name in ARTIFACT_LEVELS[level]:
        src = artifact_dir / f"{name}.template.md"
        if not src.exists():
            raise FileNotFoundError(f"Mẫu hồ sơ không tồn tại: {src}")
        copy_and_render_file(src, dst_dir / f"{name}.md", replacements)
    if level == "lang":
        pub = artifact_dir / "Publish-Pack.template.md"
        if pub.exists():
            copy_and_render_file(pub, dst_dir / "publish" / "Publish-Pack.md", replacements)


def check_unresolved_placeholders(target_dir: Path) -> list:
    placeholder_pattern = re.compile(r"\{\{[A-Z0-9_]+\}\}")
    unresolved = []
    for p in target_dir.rglob("*.md"):
        try:
            content = p.read_text(encoding="utf-8")
            matches = placeholder_pattern.findall(content)
            if matches:
                unresolved.append((str(p.relative_to(target_dir)), list(set(matches))))
        except Exception:
            pass
    return unresolved


def init_video(
    target_dir: Path,
    slug: str,
    title: str,
    niche_name: str,
    formats: list,
    langs: list,
    template_dir: Path,
    force: bool = False,
):
    video_dir = target_dir / slug
    if video_dir.exists():
        if force:
            print(f"[CẢNH BÁO] Thư mục {video_dir} đã tồn tại. Đang ghi đè theo --force...")
            shutil.rmtree(video_dir)
        else:
            print(f"[LỖI] Thư mục video đã tồn tại tại {video_dir}. Dùng --force nếu muốn ghi đè.", file=sys.stderr)
            sys.exit(1)

    niche_dir = target_dir.parent
    rules_dir = niche_dir / "rules"
    rules_link = ""
    if rules_dir.is_dir():
        relative_rules = Path(os.path.relpath(rules_dir, video_dir)).as_posix()
        rules_link = f"- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)]({relative_rules}/)."
    notes_template = niche_dir / "Channel" / "Episode-Research-Notes.template.md"

    today = datetime.date.today().isoformat()
    base_replacements = {
        "VIDEO_SLUG": slug,
        "VIDEO_TITLE": title,
        "NICHE_NAME": niche_name,
        "DATE": today,
        "STATUS": "🟡 Draft",
        "NICHE_RULES_LINK": rules_link,
    }

    artifact_dir = template_dir.parent.parent.parent / "common" / "artifact-templates"
    root_template = template_dir / "_root-files"
    format_template = template_dir / "_format-template"
    lang_template = template_dir / "_lang-template"

    if not root_template.exists():
        print(f"[LỖI] Không tìm thấy thư mục mẫu gốc tại {root_template}", file=sys.stderr)
        sys.exit(1)
    if not format_template.exists():
        print(f"[LỖI] Không tìm thấy thư mục mẫu định dạng tại {format_template}", file=sys.stderr)
        sys.exit(1)
    if not lang_template.exists():
        print(f"[LỖI] Không tìm thấy thư mục mẫu ngôn ngữ tại {lang_template}", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Bắt đầu khởi tạo thư mục video: {video_dir}")

    # 1. Tạo cấp gốc đề tài (Root files & dirs)
    video_dir.mkdir(parents=True, exist_ok=True)
    copy_tree_with_render(root_template, video_dir, base_replacements)
    overlay_artifacts(artifact_dir, "root", video_dir, base_replacements)

    # 2. Tạo cấp định dạng (long, short)
    format_names = {
        "long": "Bản dài tài liệu (16:9)",
        "short": "Bản ngắn Shorts/Reels (9:16)",
    }
    lang_names = {
        "en": "Tiếng Anh (English)",
        "vi": "Tiếng Việt (Vietnamese)",
    }

    for fmt in formats:
        fmt_dir = video_dir / fmt
        fmt_dir.mkdir(parents=True, exist_ok=True)
        fmt_replacements = dict(base_replacements)
        fmt_replacements["FORMAT"] = format_names.get(fmt, fmt)
        fmt_replacements["LANG_ROLE"] = "Ngôn ngữ chuẩn của video (xem TRACKING.md)"

        # Sao chép các tệp cấp định dạng (03, 04, 06, 06b, 07, storyboard/)
        copy_tree_with_render(format_template, fmt_dir, fmt_replacements)
        overlay_artifacts(artifact_dir, "format", fmt_dir, fmt_replacements)

        # 3. Tạo cấp ngôn ngữ bên trong mỗi định dạng (en, vi)
        for lng in langs:
            lng_dir = fmt_dir / lng
            lng_dir.mkdir(parents=True, exist_ok=True)
            lng_replacements = dict(fmt_replacements)
            lng_replacements["LANG"] = lang_names.get(lng, lng)
            lng_replacements["LANG_ROLE"] = "Ngôn ngữ nguồn (Source Language)" if lng == langs[0] else "Ngôn ngữ chuyển thể theo D-127"

            # Sao chép các tệp cấp ngôn ngữ (05, 05b, 08, clips/, produce/, publish/)
            copy_tree_with_render(lang_template, lng_dir, lng_replacements)
            overlay_artifacts(artifact_dir, "lang", lng_dir, lng_replacements)
            if notes_template.is_file():
                notes_file = lng_dir / "publish" / "Episode-Research-Notes.md"
                copy_and_render_file(notes_template, notes_file, lng_replacements)

    # Kiểm tra placeholder sót lại
    unresolved = check_unresolved_placeholders(video_dir)
    if unresolved:
        print(f"[CẢNH BÁO] Phát hiện {len(unresolved)} tệp còn sót placeholder chưa render:")
        for rel_file, pl_list in unresolved:
            print(f"  - {rel_file}: {', '.join(pl_list)}")
    else:
        print("[OK] Toàn bộ placeholder đã được render chuẩn xác 100%.")

    print(f"[THÀNH CÔNG] Hoàn tất khởi tạo thư mục video tại: {video_dir}")
    print(f"  Định dạng: {', '.join(formats)}")
    print(f"  Ngôn ngữ: {', '.join(langs)}")
    return video_dir


def main():
    parser = argparse.ArgumentParser(
        description="Khởi tạo thư mục video mới theo kiến trúc 3 quy trình × 8 tầng"
    )
    parser.add_argument(
        "--target-dir",
        required=True,
        help="Đường dẫn thư mục chứa video (ví dụ: Docs/Niches/AMN-xx_Niche-Slug/videos)",
    )
    parser.add_argument(
        "--slug",
        required=True,
        help="Định danh slug của video (ví dụ: sample-slug-2026)",
    )
    parser.add_argument(
        "--title",
        required=True,
        help="Tiêu đề tập phim",
    )
    parser.add_argument(
        "--niche-name",
        default="",
        help="Tên ngách (nếu để trống sẽ tự động nhận diện từ thư mục cha)",
    )
    parser.add_argument(
        "--formats",
        default="long,short",
        help="Danh sách định dạng cần tạo (mặc định: long,short)",
    )
    parser.add_argument(
        "--langs",
        default="en,vi",
        help="Danh sách ngôn ngữ cần tạo (mặc định: en,vi)",
    )
    parser.add_argument(
        "--template-dir",
        default="",
        help="Đường dẫn đến thư mục _video-template (nếu để trống sẽ tự tìm)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ghi đè hoàn toàn nếu thư mục đích đã tồn tại",
    )

    args = parser.parse_args()

    # Tìm template_dir
    script_dir = Path(__file__).resolve().parent
    if args.template_dir:
        tmpl_dir = Path(args.template_dir).resolve()
    else:
        tmpl_dir = script_dir.parent / "niche-template" / "videos" / "_video-template"

    target_dir = Path(args.target_dir).resolve()

    # Nhận diện niche_name nếu chưa có
    niche_name = args.niche_name
    if not niche_name:
        if target_dir.name.lower() == "videos":
            niche_name = target_dir.parent.name
        else:
            niche_name = target_dir.name

    valid_formats = {"long", "short"}
    valid_langs = {"en", "vi"}

    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    langs = [l.strip().lower() for l in args.langs.split(",") if l.strip()]

    invalid_fmts = set(formats) - valid_formats
    if invalid_fmts:
        print(f"[LỖI] Định dạng không hợp lệ: {', '.join(invalid_fmts)}. Chỉ chấp nhận: long, short", file=sys.stderr)
        sys.exit(1)

    invalid_lngs = set(langs) - valid_langs
    if invalid_lngs:
        print(f"[LỖI] Ngôn ngữ không hợp lệ: {', '.join(invalid_lngs)}. Chỉ chấp nhận: en, vi", file=sys.stderr)
        sys.exit(1)

    init_video(
        target_dir=target_dir,
        slug=args.slug,
        title=args.title,
        niche_name=niche_name,
        formats=formats,
        langs=langs,
        template_dir=tmpl_dir,
        force=args.force,
    )


if __name__ == "__main__":
    main()
