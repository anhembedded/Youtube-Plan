#!/usr/bin/env python3
"""
init_niche.py - Khởi tạo thư mục ngách mới theo kiến trúc chuẩn 3 quy trình × 8 tầng.

Căn cứ:
- Quyết định D-141
- EPIC-017A

Cách dùng:
    python init_niche.py --target-dir Docs/Niches \
                         --id AMN-14 \
                         --slug Ancient-Crafts \
                         --title "Nghề thủ công cổ truyền Châu Á"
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
            # Nếu nằm bên trong _video-template thì giữ nguyên dạng template để dùng cho tương lai
            is_inside_video_template = "_video-template" in src_file.parts

            if is_inside_video_template:
                dest_filename = file
            else:
                dest_filename = file.replace(".template.md", ".md").replace(".template.json", ".json")

            dest_file = dest_sub_dir / dest_filename
            copy_and_render_file(src_file, dest_file, replacements)


def init_niche(
    target_dir: Path,
    niche_id: str,
    slug: str,
    title: str,
    template_dir: Path,
    force: bool = False,
):
    folder_name = f"{niche_id}_{slug}"
    niche_dir = target_dir / folder_name

    if niche_dir.exists() and not force:
        print(f"Lỗi: Thư mục ngách đã tồn tại tại {niche_dir}. Dùng --force nếu muốn ghi đè.", file=sys.stderr)
        sys.exit(1)

    today = datetime.date.today().isoformat()
    replacements = {
        "NICHE_ID": niche_id,
        "NICHE_SLUG": slug,
        "NICHE_TITLE": title,
        "DATE": today,
    }

    if not template_dir.exists():
        print(f"Lỗi: Không tìm thấy thư mục niche-template tại {template_dir}", file=sys.stderr)
        sys.exit(1)

    print(f"🚀 Bắt đầu khởi tạo thư mục ngách: {niche_dir}")
    niche_dir.mkdir(parents=True, exist_ok=True)
    copy_tree_with_render(template_dir, niche_dir, replacements)

    print(f"✅ Hoàn thành khởi tạo thư mục ngách tại: {niche_dir}")
    print(f"   Mã ngách: {niche_id}")
    print(f"   Tên ngách: {title}")
    return niche_dir


def main():
    parser = argparse.ArgumentParser(
        description="Khởi tạo thư mục ngách mới theo kiến trúc chuẩn 3 quy trình × 8 tầng"
    )
    parser.add_argument(
        "--target-dir",
        required=True,
        help="Đường dẫn thư mục cha chứa ngách (ví dụ: Docs/Niches)",
    )
    parser.add_argument(
        "--id",
        required=True,
        help="Mã định danh ngách (ví dụ: AMN-14)",
    )
    parser.add_argument(
        "--slug",
        required=True,
        help="Slug ngách (ví dụ: Ancient-Crafts)",
    )
    parser.add_argument(
        "--title",
        required=True,
        help="Tiêu đề ngách (ví dụ: 'Nghề thủ công cổ truyền Châu Á')",
    )
    parser.add_argument(
        "--template-dir",
        default="",
        help="Đường dẫn đến thư mục niche-template (nếu để trống sẽ tự tìm)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ghi đè nếu thư mục đích đã tồn tại",
    )

    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    if args.template_dir:
        tmpl_dir = Path(args.template_dir).resolve()
    else:
        tmpl_dir = script_dir.parent / "niche-template"

    target_dir = Path(args.target_dir).resolve()

    init_niche(
        target_dir=target_dir,
        niche_id=args.id,
        slug=args.slug,
        title=args.title,
        template_dir=tmpl_dir,
        force=args.force,
    )


if __name__ == "__main__":
    main()
