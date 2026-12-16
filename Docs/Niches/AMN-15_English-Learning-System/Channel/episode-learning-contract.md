# Hợp đồng Dữ liệu `episode-learning.json` (`AMN-15`, `D-214`)

> [Quy tắc biên tập AMN-15](../rules/01_EDITORIAL_RULES.md) · Nếu mục Notebook cần phân biệt cách dùng, dùng các trường hiện có `usage_note.register`, `when_to_use`, `watch_out` và `examples` để ghi cụm thông dụng, slang thân mật hay meme phụ thuộc ngữ cảnh. Ghi lời đáp mới cho POV Transfer và theo dõi lần tái xuất của cụm qua tập trong kế hoạch học.

> **Schema chính thức:** [episode-learning.schema.json](episode-learning.schema.json) (`schema: "amn15-episode-learning/1"`).
> **Nguyên tắc:** Một nguồn sự thật duy nhất (*Single Source of Truth*) cấp dữ liệu cho cả `3` sản phẩm từ [CH-8](README.md). Mọi trường hiển thị công khai không được chứa mã nội bộ (`AMN-15`, `CK-nn`, `MF-nn`, `PRO-nnn`).

## 1. Bảng ánh xạ sang `3` Sản phẩm

| Khối trường trong `episode-learning.json` | Main Video (`TPL-01..08`) | Booklet (`BK-01..06`) | Passive Listening (`PL-01`) |
| :--- | :--- | :--- | :--- |
| `publication` | `TPL-01` (Opening), `TPL-08` (End Screen) | `BK-01` (Cover), header/footer mọi trang, web index | Intro/Outro metadata |
| `story_recap` | `Story` → `TPL-02` Learning Transition (`polaroid_memories` / `page_reveal` / `panel_strip`) | `BK-02` (Condensed Comic Story) | — |
| `learning_items[]` *(động `>= 1` mục, không khóa `5`)* | `TPL-02` (`6` biến thể `note_variant`), `TPL-03` (`replay`), `TPL-04` (`recall` 3 trạng thái + `wait_sec` tùy cụm), `TPL-06` (Summary) | `BK-03` (Key Expressions), `BK-04` (Visual Notes), `BK-05` (`fill_blank`), `BK-06` (Answer Key) | `passive_listening` (`sentence_repeat` / `dialogue_repeat`, `pause_sec`, `repeat_count`, `lines[]`) |
| `your_turn` | `TPL-05` (`one_natural_reply`, `wait_sec`) | `BK-05` (`one_natural_reply`, `alternative_replies[]`, `roleplay_prompts[]`) | — |
| `passive_listening` | — | — | Cấu hình `Mode B` (`environment_image`, `speakers[]` trái/phải, `intro`, `outro`) |
| `closure` | `TPL-06` (`summary_title`/`takeaway`), `TPL-07` (Closure & CTA), `TPL-08` (`end_screen` chừa vùng thật) | `BK-06` (Back Cover & `series_preview_slot[]`) | — |

Khi Main Video dùng Story Replay, đặt một lượt truyện sạch sau Your Turn theo [CH-7](README.md#từ-pilot-01-sang-tập-tiếp-theo). Các trường replay cấp tư liệu cho các chế độ hiện tại. Danh sách bubble, mốc thoại ví dụ và cue chuyển Note thuộc timeline dựng từng tập.

## 2. Sáu biến thể trình bày `note_variant` (`TPL-02` & `BK-04`)

| `note_variant` | Trường bắt buộc đi kèm | Cách dùng |
| :--- | :--- | :--- |
| `visual_meaning` | `visual_example` *(có sẵn ở mọi mục)* | Minh họa trực quan + nghĩa `A2→B1` tiếng Anh |
| `before_after` | `before_after` | Đối chiếu thay đổi bối cảnh / lịch hẹn (`Fri 6 PM` → `Sat 10 AM`) |
| `mini_dialogue` | `mini_dialogue[]` | Cặp thoại ngắn `2+` lượt cho sắc thái giao tiếp |
| `context_comparison` | `context_comparison` | So sánh `2` lựa chọn/cách nói (`A` vs `B`) |
| `sentence_pattern` | `sentence_pattern` | Khung mẫu câu + `slots[]` + `examples[]` |
| `usage_note` | `usage_note` | Ngữ vực (`register`), khi nào dùng, lưu ý tự nhiên |
