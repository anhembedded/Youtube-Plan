#!/usr/bin/env python3
"""
init_video.py - Khởi tạo thư mục video mới theo kiến trúc 3 quy trình × 8 tầng.

Căn cứ:
- Quyết định D-141 (3 quy trình × 8 tầng, phân cấp Đề tài -> Định dạng -> Ngôn ngữ)
- EPIC-017A

Cách dùng:
    python init_video.py --target-dir Docs/Niches/AMN-8_Museum-Object-Stories/Videos \
                         --slug southern-tour-scrolls-2026 \
                         --title "Cuộn tranh Nam tuần của vua Càn Long" \
                         --formats long,short \
                         --langs en,vi
"""

import argparse
import datetime
import os
import shutil
import sys
from pathlib import Path


def render_content(content: str, replacements: dict) -> str:
    rendered = content
    for k, v in replacements.items():
        rendered = rendered.replace(f"{{{{{k}}}}}", v)
    return rendered


def copy_and_render_file(src_file: Path, dst_file: Path, replacements: dict):
    with open(src_file, "r", encoding="utf-8") as f:
        content = f.read()
    rendered = render_content(content, replacements)
    dst_file.parent.mkdir(parents=True, exist_ok=True)
    with open(dst_file, "w", encoding="utf-8") as f:
        f.write(rendered)


def copy_tree_with_render(src_dir: Path, dst_dir: Path, replacements: dict):
    for root, dirs, files in os.walk(src_dir):
        rel_path = Path(root).relative_to(src_dir)
        dest_sub_dir = dst_dir / rel_path
        dest_sub_dir.mkdir(parents=True, exist_ok=True)

        for file in files:
            src_file = Path(root) / file
            # Bỏ đuôi .template.md -> .md
            dest_filename = file.replace(".template.md", ".md").replace(".template.json", ".json")
            dest_file = dest_sub_dir / dest_filename
            copy_and_render_file(src_file, dest_file, replacements)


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
    if video_dir.exists() and not force:
        print(f"Lỗi: Thư mục video đã tồn tại tại {video_dir}. Dùng --force nếu muốn ghi đè.", file=sys.stderr)
        sys.exit(1)

    today = datetime.date.today().isoformat()
    base_replacements = {
        "VIDEO_SLUG": slug,
        "VIDEO_TITLE": title,
        "NICHE_NAME": niche_name,
        "DATE": today,
    }

    root_template = template_dir / "_root-files"
    format_template = template_dir / "_format-template"
    lang_template = template_dir / "_lang-template"

    if not root_template.exists():
        print(f"Lỗi: Không tìm thấy thư mục mẫu gốc tại {root_template}", file=sys.stderr)
        sys.exit(1)

    print(f"🚀 Bắt đầu khởi tạo thư mục video: {video_dir}")

    # 1. Tạo cấp gốc đề tài (Root files & dirs)
    video_dir.mkdir(parents=True, exist_ok=True)
    copy_tree_with_render(root_template, video_dir, base_replacements)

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

        # Sao chép các tệp cấp định dạng (03, 04, 06, 06b, 07, 08, storyboard/)
        copy_tree_with_render(format_template, fmt_dir, fmt_replacements)

        # 3. Tạo cấp ngôn ngữ bên trong mỗi định dạng (en, vi)
        for lng in langs:
            lng_dir = fmt_dir / lng
            lng_dir.mkdir(parents=True, exist_ok=True)
            lng_replacements = dict(fmt_replacements)
            lng_replacements["LANG"] = lang_names.get(lng, lng)

            # Sao chép các tệp cấp ngôn ngữ (05, 05b, clips/, produce/, publish/)
            copy_tree_with_render(lang_template, lng_dir, lng_replacements)

    print(f"✅ Hoàn thành khởi tạo thư mục video tại: {video_dir}")
    print(f"   Định dạng: {', '.join(formats)}")
    print(f"   Ngôn ngữ: {', '.join(langs)}")
    return video_dir


def main():
    parser = argparse.ArgumentParser(
        description="Khởi tạo thư mục video mới theo kiến trúc 3 quy trình × 8 tầng"
    )
    parser.add_argument(
        "--target-dir",
        required=True,
        help="Đường dẫn thư mục chứa video (ví dụ: Docs/Niches/AMN-8_Museum-Object-Stories/Videos)",
    )
    parser.add_argument(
        "--slug",
        required=True,
        help="Định danh slug của video (ví dụ: southern-tour-scrolls-2026)",
    )
    parser.add_argument(
        "--title",
        required=True,
        help="Tiêu đề tập phim (ví dụ: 'Cuộn tranh Nam tuần')",
    )
    parser.add_argument(
        "--niche-name",
        default="",
        help="Tên ngách (nếu không điền sẽ tự động nhận diện từ thư mục cha)",
    )
    parser.add_argument(
        "--formats",
        default="long,short",
        help="Danh sách định dạng cần tạo, cách nhau bằng dấu phẩy (mặc định: long,short)",
    )
    parser.add_argument(
        "--langs",
        default="en,vi",
        help="Danh sách ngôn ngữ cần tạo, cách nhau bằng dấu phẩy (mặc định: en,vi)",
    )
    parser.add_argument(
        "--template-dir",
        default="",
        help="Đường dẫn đến thư mục _video-template (nếu để trống sẽ tự tìm)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ghi đè nếu thư mục đích đã tồn tại",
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

    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    langs = [l.strip().lower() for l in args.langs.split(",") if l.strip()]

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
