# vidkit — Khung demo cho các khóa bố cục mới (nhóm A và D của AMN-13 gulf-of-tonkin-1964)

**Thuật ngữ:** [Vocabulary §4](../../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Danh mục hiệu ứng:** [fx/README.md](../../../docs/fx/README.md). **Khóa trong `scenes.json`:** [USAGE](../../../docs/USAGE.md).

## At a glance
- **Việc:** bốn khung 960 × 540, mỗi khung một khóa mới của hiệu ứng đã cài; dựng bằng `make_gap_frames.py` từ ảnh của video `gulf-of-tonkin-1964` và giao diện của gói ngách AMN-13.
- **Không làm:** đây không phải khung của video, chữ trên khung là chữ giữ chỗ; không thay cho khung xem trước của video.
- **Giới hạn:** chạy bằng `PYTHONPATH=tools/vidkit python tools/vidkit/demos/fx/gaps/make_gap_frames.py` từ gốc repo; khung dựng trực tiếp từ lớp hiệu ứng, chưa qua `video-frame` của một dự án thật; chưa có ảnh vàng (các khóa có test ở mức đơn vị và mô-đun).
- **Xong khi:** owner dùng các khóa này trong `scenes.json` của video và xem khung thật.
- **Chờ:** việc của video (không thuộc bộ công cụ).
- **Tiếp theo:** dùng khóa trong các shot S04, S25, S51, S63, S72, S73 (nhóm A) và S02, S21, S59, S48 đến S51, S64 (nhóm D).

## 1. Danh sách khung
| Khung | Khóa | Nên nhìn gì |
| :--- | :--- | :--- |
| `columns_split_marks_sources.jpg` | `split-compare` `layout: "columns"`, `marks`, `labels`; dòng nguồn `source_column` và `source_y` | hai ảnh cạnh nhau, vạch chia dọc, khung và tô sáng `document-highlight` trong từng nửa, dòng nguồn riêng giữa mỗi nửa |
| `cards_left_right.jpg` | `info-card` `column: "left"` và `"right"` với thẻ giấy; `source_column` | hai thẻ đứng cạnh nhau, chữ giữ cỡ, mỗi thẻ một dòng nguồn riêng |
| `caption_near_object.jpg` | `object-caption` `at` | chú thích đặt cạnh vật thể, trong vùng an toàn, cỡ chữ đọc được |
| `source_line_below_page_text.jpg` | `source_y` | dòng nguồn ở chân trang, không đè dòng chữ đầu của trang tài liệu |
