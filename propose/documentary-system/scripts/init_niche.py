#!/usr/bin/env python3
"""
init_niche.py - Khởi tạo thư mục ngách mới theo kiến trúc chuẩn 3 quy trình × 8 tầng.

Căn cứ:
- Quyết định D-141
- EPIC-017A & EPIC-017B

Cách dùng:
    python init_niche.py --target-dir Docs/Niches \
                         --id AMN-xx \
                         --slug Niche-Slug \
                         --title "Tiêu đề ngách phim tài liệu"
"""

import argparse
import datetime
import json
import os
import shutil
import sys
from pathlib import Path

# Đảm bảo stdout không bị crash trên Windows console non-UTF8
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TEXT_EXTENSIONS = {".md", ".json", ".txt", ".yaml", ".yml"}


def render_content(content: str, replacements: dict) -> str:
    rendered = content
    for k, v in replacements.items():
        rendered = rendered.replace(f"{{{{{k}}}}}", v)
    return rendered


def copy_and_render_file(src_file: Path, dst_file: Path, replacements: dict):
    dst_file.parent.mkdir(parents=True, exist_ok=True)
    suffix = src_file.suffix.lower()

    # Xử lý đặc biệt cho pack.template.json để không bao giờ bị lỗi JSON escaping
    if src_file.name == "pack.template.json":
        try:
            with open(src_file, "r", encoding="utf-8") as f:
                pack_data = json.load(f)
            pack_data["niche_id"] = replacements.get("NICHE_ID", pack_data.get("niche_id", ""))
            pack_data["niche_slug"] = replacements.get("NICHE_SLUG", pack_data.get("niche_slug", ""))
            pack_data["niche_title"] = replacements.get("NICHE_TITLE", pack_data.get("niche_title", ""))
            with open(dst_file, "w", encoding="utf-8", newline="\n") as f:
                json.dump(pack_data, f, indent=2, ensure_ascii=False)
                f.write("\n")
            return
        except Exception:
            pass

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

    if niche_dir.exists():
        if force:
            print(f"[CẢNH BÁO] Thư mục ngách {niche_dir} đã tồn tại. Đang ghi đè theo --force...")
            shutil.rmtree(niche_dir)
        else:
            print(f"[LỖI] Thư mục ngách đã tồn tại tại {niche_dir}. Dùng --force nếu muốn ghi đè.", file=sys.stderr)
            sys.exit(1)

    today = datetime.date.today().isoformat()
    replacements = {
        "NICHE_ID": niche_id,
        "NICHE_SLUG": slug,
        "NICHE_TITLE": title,
        "DATE": today,
    }

    if not template_dir.exists():
        print(f"[LỖI] Không tìm thấy thư mục niche-template tại {template_dir}", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Bắt đầu khởi tạo thư mục ngách: {niche_dir}")
    niche_dir.mkdir(parents=True, exist_ok=True)

    # 1. Duyệt và render các thư mục thông thường (rules, channel, topic-pool, research, root)
    for root, dirs, files in os.walk(template_dir):
        rel_path = Path(root).relative_to(template_dir)

        # Bỏ qua duyệt đệ quy vào _video-template vì nó sẽ được sao chép nguyên trạng ở bước 2
        if "_video-template" in rel_path.parts:
            continue

        dest_sub_dir = niche_dir / rel_path
        dest_sub_dir.mkdir(parents=True, exist_ok=True)

        for file in files:
            src_file = Path(root) / file
            dest_filename = file.replace(".template.md", ".md").replace(".template.json", ".json")
            dest_file = dest_sub_dir / dest_filename
            copy_and_render_file(src_file, dest_file, replacements)

    # 2. Sao chép nguyên trạng _video-template/ vào videos/ (KHÔNG render để giữ trọn vẹn placeholder cho các video tương lai)
    src_video_template = template_dir / "videos" / "_video-template"
    dst_video_template = niche_dir / "videos" / "_video-template"
    if src_video_template.exists():
        if dst_video_template.exists():
            shutil.rmtree(dst_video_template)
        shutil.copytree(src_video_template, dst_video_template)
        print("[OK] Đã sao chép nguyên trạng _video-template/ vào videos/_video-template/")

    print(f"[THÀNH CÔNG] Hoàn tất khởi tạo thư mục ngách tại: {niche_dir}")
    print(f"  Mã ngách: {niche_id}")
    print(f"  Tên ngách: {title}")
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
        help="Mã định danh ngách (ví dụ: AMN-xx)",
    )
    parser.add_argument(
        "--slug",
        required=True,
        help="Slug ngách (ví dụ: Space-Exploration)",
    )
    parser.add_argument(
        "--title",
        required=True,
        help="Tiêu đề ngách (ví dụ: 'Khám phá Không gian & Vũ trụ')",
    )
    parser.add_argument(
        "--template-dir",
        default="",
        help="Đường dẫn đến thư mục niche-template (nếu để trống sẽ tự tìm)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ghi đè hoàn toàn nếu thư mục đích đã tồn tại",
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
