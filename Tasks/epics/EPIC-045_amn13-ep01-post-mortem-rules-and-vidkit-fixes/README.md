# EPIC-045 — Hậu kiểm `EP-01`: Cập nhật Rule `AMN-13`, Sửa Pickling `vidkit` & Đồng bộ `check_docs`

- **Status:** 🟡 Planned (`3` `Ready`, `1` `Blocked` chờ `EP-01 HG-3`)
- **Origin:** Owner trong chat (`2026-12-13`): *"và sau khi vidfeo làm xong, có cần update rule gì ko nhỉ?"* $\rightarrow$ *"oki lập epic, viẻt task đi, tui sẽ làm sao, viết epic đó vào haover vừa taok luôn nhé"*
- **North star:** [`HANDOVER.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/HANDOVER.md) · [`03_STYLE_GUIDE.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md) · [`USAGE.md`](../../../tools/vidkit/docs/USAGE.md)
- **Phases:** Charter: skipped — 4 lỗ hổng cơ chế đã xác định trực tiếp từ hậu kiểm bản dựng thật `VP-039_en` và chỉ thị của Owner · Discover: skipped — nguyên nhân gốc đã kiểm chứng trong `sheets`, `build-manifest.json` và mã nguồn `tools/vidkit` · De-risk: skipped — không phát sinh chi phí hay giả định rủi ro cao · Decisions: skipped — nằm trọn trong `D-141`, `D-185`, `D-215`, `D-216`
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Dependencies:** `EP-01 HG-3` (chỉ chặn riêng `EPIC-045B` khi đưa mẫu đã duyệt vào `Best-Practice-Visuals`)

---

## 1. Decisions already made
1. [`D-141`](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md) — Chuẩn quy trình 8 tầng và cấu trúc biến thể `long/<lang>/` · `short/<lang>/`.
2. [`D-185`](../../../Docs/Decisions/D-185_mkv-master-and-format-specific-subtitles.md) — Bản dài xuất `.mkv` kèm track `.srt` bật/tắt (không burn-in phụ đề thoại lên hình).
3. [`D-215`](../../../Docs/Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md) & [`D-216`](../../../Docs/Decisions/D-216_amn13-mandatory-archival-footage-discovery.md) — Series 10 tập `AMN-13` & footage lịch sử Tầng 2.

## 2. Goals — measurable
| Metric | Today (measured `2026-12-13`) | When the epic is done |
| :--- | :---: | :---: |
| Lỗi chính tả đọc âm TTS lọt vào `.srt` (`M-fourteen`, `P-P-Sh-forty-one`) | Xảy ra ở lần render đầu `VP-039_en` (sửa tay ở script build) | `0` câu đọc âm trong `.srt`; quy tắc & checklist ép kiểm trước `video-make` |
| Va chạm chữ `source_y` / cắt mép chữ / viền xám `dz < 0` trên plate biên tập | Phải soi thủ công và sửa lại 15 cảnh `VP-039_en` | Khóa thành quy tắc định lượng trong `03_STYLE_GUIDE.md` & lưu mẫu `EP-01` vào `Best-Practice-Visuals` (`0` cảnh lỗi tương tự ở `EP-02`) |
| Lỗi pickle `_mode.<locals>.<lambda>` & bỏ qua `--scene-cache` trên `vidkit` Windows | `5` cảnh `"out_cubic"` bỏ qua cache; bắt buộc `--workers 1` | `named_easings.py` pickle & hash cache sạch với mọi worker; `run_tests.py` pass `100%` |
| Trạng thái `check_docs.py` cho `Publish-Pack.md` ở `long/<lang>/publish/` | Phải tạo thêm file wrapper ở gốc tập video (`EP-01/Publish-Pack.md`) | `check_docs.py` nhận diện trực tiếp `long/<lang>/publish/Publish-Pack.md`, không cần file trùng ở gốc tập mới |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-045C](completed/EPIC-045C_vidkit-picklable-easings-and-raqm-check.md) | Sửa closure `_mode.<locals>.<lambda>` trong `vidkit` thành callable class pickle được (`workers > 1` & `--scene-cache`) + tài liệu cài `libraqm` (`ENV-3`) cho bản `vi/` (`Execution` · Reasoning: `Medium` · `Ready`) | None | 🟡 | ✅ Done (chưa chạy `--scene-cache on` và trên Windows) |
| [EPIC-045A](completed/EPIC-045A_amn13-subtitle-orthography-and-editorial-plate-rules.md) | Bổ sung quy chuẩn tách chữ TTS vs `.srt`, quy tắc plate `dz = 0` / `source_y = 0.955` và cấm `"source": "none"` vào `03_STYLE_GUIDE.md` & `WORKFLOW_08` (`Execution` · Reasoning: `Medium` · `Ready`) | None | 🟢 | ✅ Done |
| [EPIC-045D](completed/EPIC-045D_check-docs-8layer-publish-pack-path.md) | Cập nhật `.github/scripts/check_docs.py` nhận diện `long/<lang>/publish/Publish-Pack.md` giữ tương thích ngược ngách cũ (`Execution` · Reasoning: `Low` · `Ready`) | None | 🟢 | ✅ Done (xem Notes: kiểm trên video thật) |
| [EPIC-045B](incomplete/EPIC-045B_amn13-promote-ep01-visual-patterns-to-best-practice.md) | Ghi nhận các mẫu thị giác `VP-039_en` đã duyệt vào `AMN-13/Channel/Best-Practice-Visuals/` (`Execution` · Reasoning: `Low` · `Blocked`) | `EP-01 HG-3` | 🟢 | 🔵 Planned (`Blocked`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Rules & Workflow Sync | `EPIC-045A`, `EPIC-045D` hoàn tất, không phá tương thích ngách cũ | `python3 .github/scripts/check_docs.py` exit `0` trên toàn repo |
| Vidkit Mechanism Fix | `EPIC-045C` sửa xong `named_easings.py`, `workers > 1` & `--scene-cache on` chạy sạch | `python3 tools/vidkit/run_tests.py` exit `0` + log render thử `"out_cubic"` với `--workers 2` |
| Niche Pattern Lock | `EPIC-045B` cập nhật `BP-nn` trong `Best-Practice-Visuals/` sau khi Owner ký `EP-01 HG-3` | `EP-01 HG-3` ký xong + commit cập nhật `Channel/Best-Practice-Visuals/README.md` |

## 5. Out of scope
- Không sửa lại video `EP-01 long/en` (`VP-039_en`) vì các lỗi đã được xử lý xong trước khi xuất master `b4177f76`.
- Không khởi tạo nội dung cho `EP-02` hoặc `EP-01 short/en` trong epic này (việc đó theo dõi tại `AMN-13/HANDOVER.md`).

## Notes (newest first)
- **2026-12-13** — Khởi tạo `EPIC-045` và `4` task con (`A..D`) từ hậu kiểm `VP-039_en` theo yêu cầu Owner.
