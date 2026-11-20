# Cấu trúc Mẫu Thư mục Video (_video-template)

Thư mục mẫu dùng để khởi tạo một thư mục video mới theo chuẩn 3 quy trình × 8 tầng ([D-141](../../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)).

Các mẫu hồ sơ `01` đến `08`, `DECISIONS`, `Results`, `TRACKING` và `Publish-Pack` KHÔNG nằm ở đây: `init_video.py` lấy chúng từ `Docs/Documentary-System/common/artifact-templates/` (nguồn duy nhất, tránh hai bản lệch nhau). Thư mục này chỉ giữ khung thư mục rỗng (`assets/`, `clips/`, `produce/`, `storyboard/`...).

## 1. Ba khối mẫu thành phần:
- `_root-files/`: Các tệp và thư mục dùng chung ở cấp đề tài (`01_EDITORIAL_DIRECTION`, `02_SOURCE_DOSSIER`, `TRACKING.md`, `DECISIONS.md`, `Results.md`, `assets/`, `owner-review/`, `proposals/`).
- `_format-template/`: Các tệp mẫu ở cấp định dạng (được nhân bản thành `long/` và `short/`), bao gồm `03_DIRECTOR_BLUEPRINT`, `04_STORY_ARCHITECTURE`, `06_VISUAL_STORYBOARD`, `06b_AUDIO_DESIGN`, `07_REVIEW_REPORT`, `08_FINAL_QC` và thư mục `storyboard/`.
- `_lang-template/`: Các tệp mẫu ở cấp ngôn ngữ (được nhân bản thành `en/` và `vi/` bên trong mỗi định dạng), bao gồm `05_SCRIPT`, `05b_VOICE_PRODUCTION`, các thư mục dựng `clips/`, `produce/` và gói xuất bản `publish/Publish-Pack.md`.

## 2. Cách khởi tạo tự động bằng kịch bản:
Sử dụng công cụ `init_video.py` tại `Docs/Documentary-System/scripts/init_video.py`:
```bash
python Docs/Documentary-System/scripts/init_video.py \
    --target-dir Docs/Niches/AMN-8_Museum-Object-Stories/Videos \
    --slug [video-slug] \
    --title "[Tên video]" \
    --formats long,short \
    --langs en,vi
```
Kịch bản sẽ tự động sao chép các tệp mẫu và thay thế các biến giữ chỗ (`{{VIDEO_SLUG}}`, `{{VIDEO_TITLE}}`, `{{NICHE_NAME}}`, `{{FORMAT}}`, `{{LANG}}`, `{{DATE}}`) thành thông tin thực tế.
