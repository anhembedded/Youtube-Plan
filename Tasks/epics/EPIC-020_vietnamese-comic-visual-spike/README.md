# EPIC-020 — Spike chuyển thể Short "Two Readings, One Report" (`gulf-of-tonkin-1964`) sang tiếng Việt theo phong cách đồ họa 2D Comic (Ligne-Claire) dựa trên tư liệu thật

- **Status:** 🟡 Phase 3 in progress (Spike `.mp4` đã dựng xong; chờ Owner chọn `OPT-A/B/C` & kiểm tra điện thoại)
- **Origin:** Owner, chat 2026-11-24: *"Video này `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en` tui muốn làm bản tiếng Việt, nhưng thay đổi phong cách đồ họa, tui muốn dùng AI gen tất cả đồ họa của bản tiếng Việt, nhưng phải dựa trên các ảnh và tư liệu có thật để AI gen ảnh tham khảo… cái này chỉ là spike video. Phải tận dụng bản tiếng Anh có sẵn nhé, vì tui sẽ làm 1 kênh tiếng Việt nhưng với phong cách đồ họa này á. Hầu như sẽ theo bản tiếng Anh luôn, nên chỉ lo phần đồ họa thui."* (Dịch: chuyển thể bản Short tiếng Anh `gulf-of-tonkin-1964/short/en` sang tiếng Việt làm spike thử nghiệm phong cách đồ họa 2D comic do AI tạo dựa trên ảnh/tư liệu thật có sẵn, kế thừa nguyên cấu trúc và âm thanh của bản tiếng Anh, chi phí 0 USD).
- **North star:** [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md), [`short/en/06_VISUAL_STORYBOARD.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD.md) và [`produce/VP-011_en/README.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/README.md)
- **Phases:** Charter: skipped — phạm vi spike đã được Owner khóa qua phiên `/grill-me` 5 câu hỏi ngày 2026-11-24 · Discover: skipped — tận dụng 100% hồ sơ bằng chứng `F-39`..`F-41` và kho ảnh `images/` đã kiểm chứng của `gulf-of-tonkin-1964` · De-risk: written — bản thân epic này là một De-risk visual spike (đo độ đồng bộ phong cách 2D comic, độ chính xác lịch sử theo ảnh tham khảo thật, 3 phương án bản đồ/tem ngày A–B–C và số giờ sản xuất theo `PB-14`, `C3`)
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** [D-097](../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md), [D-110](../../../Docs/Decisions/D-110_amn13-visual-and-technical-pack-properties.md), [D-127](../../../Docs/Decisions/D-127_harmonize-video-production-process-rules.md), [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
- **Dependencies:** [EPIC-012](../EPIC-012_derisk-vietnam-war-vietnamese-eyes/README.md) (hồ sơ nguồn và ảnh `gulf-of-tonkin-1964`), [EPIC-018](../EPIC-018_war-documentary-vidkit-effects/README.md) (bộ công cụ `vidkit` và hiệu ứng `map-journey`, `document-highlight`)

---

## 1. Decisions already made
1. [D-097](../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md) & [`CH-8`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md) — Cấm dùng công cụ tạo sinh để giả dạng ảnh chụp tư liệu lịch sử; tranh minh họa 2D comic (*ligne-claire*) nhìn rõ là tranh vẽ kết hợp ghim thẻ tài liệu thật (Hybrid Polaroid/Document Card) để bảo toàn chứng cứ gốc.
2. [D-127](../../../Docs/Decisions/D-127_harmonize-video-production-process-rules.md) — Bản tiếng Việt chuyển thể trực tiếp từ kịch bản và storyboard bản tiếng Anh đã duyệt (`short/en/05_SCRIPT.md` bản 0.3 và `short/en/06_VISUAL_STORYBOARD.md` bản 3.1).
3. **Kết quả khóa giả định `/grill-me` (Owner, chat 2026-11-24):**
   - **Ghim bằng chứng thật (Câu 1):** Dùng mô hình **Hybrid** (nền là tranh vẽ AI 2D comic dựa trên ảnh thật; các cảnh bằng chứng `VA-05b/c/d`, `VA-67`, `VA-68` ghim thẻ ảnh/tài liệu thật dạng Polaroid/hồ sơ đè lên trên).
   - **Chi phí & Nguồn ảnh (Câu 2):** **0 USD** — chỉ dùng công cụ có sẵn trong máy (`image-generator`, Python/Pillow, `vidkit`); ưu tiên lấy ảnh tham khảo (`reference`) từ kho ảnh có sẵn của tất cả các video trong dự án (`Docs/Niches/.../Videos/*/images/`), thiếu mới tải ảnh CC0/Public Domain trên internet.
   - **Thông số kỹ thuật (Câu 3):** Kế thừa 100% properties của video tiếng Anh gốc (`short/en` → dọc `9:16`, `1080×1920`, `30 fps`, 6 cảnh `SC-1`..`SC-6`, tái sử dụng toàn bộ 25 SFX và 2 BGM của `produce/VP-011_en`).
   - **Bản đồ & Tem ngày tháng (Câu 4):** Xuất đủ **3 bản Proposal (OPT-A, OPT-B, OPT-C)** để Owner xem trực quan và chọn.
   - **Giọng đọc (Câu 5):** Dùng giọng AI tiếng Việt cho 6 cảnh `SC-1`..`SC-6`.

## 2. Goals — measurable
| Metric | Today (measured 2026-11-24) | When the epic is done |
| :--- | :-: | :-: |
| Kịch bản & Lời đọc tiếng Việt (`short/vi/05_SCRIPT.md`) | Mới chỉ là khung mẫu trống (`[Số từ]`, `[Tên beat]`) | Hoàn chỉnh 6 beat (`B01`..`B06`) khớp 100% dữ kiện `F-39`..`F-41` từ `short/en/05_SCRIPT.md` (3 phương án lời dẫn `OPT-A/B/C`) + tệp giọng AI tiếng Việt & `.srt` |
| Bộ tranh AI 2D Comic (`9:16`, `1080×1920`) dựa trên ảnh thật | 0 khung 2D comic (chỉ có 14 ảnh chiaroscuro 16:9 `VA-81`..`VA-94` của bản dài) | 10 khung tranh 2D comic (`VA-101`..`VA-110`) bám sát ảnh thật trong `images/` (3 phương án bảng màu/nét vẽ `OPT-A/B/C` kiểm thử trên 3 khung xương sống trước khi gen toàn bộ) |
| Thẻ bằng chứng tài liệu thật đính trên nền comic (`SC-3`, `SC-5`) | Các trang `VA-05c`, `VA-67`, `VA-05d`, `VA-68` mới đứng độc lập trên nền than | Ghép hoàn chỉnh thẻ tài liệu Hanyok thật (3 phương án trình bày `OPT-A/B/C`: thẻ Polaroid đính băng dính, chia 2 ô comic trên/dưới, hoặc multi-layer `vidkit`) đọc rõ trên điện thoại |
| 3 Bản Proposal Bản đồ & Tem ngày tháng (`SC-2`, `SC-4`) | Bản EN chỉ có 1 kiểu bản đồ kỹ thuật nền tối `map-journey` | Trang xem duyệt `short/vi/06_VISUAL_STORYBOARD_review.html` (đối chiếu với bản EN [`short/en/06_VISUAL_STORYBOARD_review.html`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD_review.html)) đặt cạnh nhau đủ 3 Proposal (`OPT-A` 100% Comic Map + tem chữ vẽ tay gạch đỏ; `OPT-B` Hybrid `map-journey` Dark; `OPT-C` Hybrid `map-journey` Warm Paper) |
| Bản dựng video Spike tiếng Việt (`produce/VP-017_vi`) & số đo giờ làm | Chưa có dự án Short VI (thư mục `VP-005_vi` là bản dài cũ) | `VP-017_vi` vượt qua `python -m vidkit video-check`, xuất `.mp4` `1080×1920` hoàn chỉnh và ghi số giờ thực hiện từng bước (`PB-14`, `C3`) |

## 3. Child tasks, ordered by risk
<!-- This table is the epic's Kanban: it is rendered in chat before any child starts or resumes. Refresh each status from evidence. -->
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-020B](incomplete/EPIC-020B_comic-style-bible-and-reference-mapping.md) | Thiết lập Style Bible 2D Comic, ghép cặp ảnh tham khảo thật (`Reference Pack`) và sinh bộ tranh nền `VA-101`..`VA-110` (3 phương án phong cách `OPT-A/B/C`) | None | 🟡 | 🟡 In progress (8/10 AI + 2 fallback) |
| [EPIC-020D](completed/EPIC-020D_map-and-date-stamp-three-proposals.md) | Dựng 3 bản Proposal Bản đồ & Tem ngày tháng (`OPT-A` 100% Comic, `OPT-B` `map-journey` Dark, `OPT-C` `map-journey` Paper) và xuất trang HTML so sánh trực quan | EPIC-020B | 🟡 | ✅ Done (2026-11-24) |
| [EPIC-020C](completed/EPIC-020C_evidence-card-and-polaroid-compositing.md) | Ghim thẻ bằng chứng tài liệu thật (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`) lên nền tranh 2D Comic cho `SC-3` & `SC-5` (3 phương án bố cục `OPT-A/B/C`) | EPIC-020B | 🟢 | ✅ Done (2026-11-24) |
| [EPIC-020A](completed/EPIC-020A_vietnamese-script-and-voice-adaptation.md) | Chuyển thể kịch bản `short/vi/05_SCRIPT.md` từ bản EN đã duyệt và tạo giọng AI tiếng Việt + phụ đề `.srt` (3 phương án lời dẫn `OPT-A/B/C` & 3 phương án giọng `OPT-V1/V2/V3`) | None | 🟢 | ✅ Done (2026-11-24) |
| [EPIC-020E](incomplete/EPIC-020E_vidkit-assembly-and-spike-evaluation.md) | Đóng gói dự án `produce/VP-017_vi`, lắp âm thanh `SFX/BGM` từ `VP-011_en`, dựng video Spike `.mp4` (3 phương án chuyển động `OPT-A/B/C`) và ghi số đo giờ làm | EPIC-020A, EPIC-020B, EPIC-020C, EPIC-020D | 🟢 | 🟡 In progress (chờ Owner xem `.mp4`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Kịch bản VI & Kiểm thử 3 khung xương sống (`EPIC-020A`, `EPIC-020B`) | `short/vi/05_SCRIPT.md` điền đủ 6 beat; 3 khung thử đại diện (`SC-1` phòng điện tín, `SC-2` tàu khu trục Vịnh Bắc Bộ, `SC-4` bàn bản đồ Washington) đạt độ đồng bộ nét vẽ 2D comic và đúng khí tài 1964 trước khi gen đủ 10 khung | Tệp `short/vi/05_SCRIPT.md`, 10 tệp ảnh `VA-101`..`VA-110` trong `images/` và Owner chọn phương án ở `EPIC-020A`, `EPIC-020B` |
| 2. Ghép thẻ bằng chứng & Trang so sánh 3 Proposal A/B/C (`EPIC-020C`, `EPIC-020D`) | Các cảnh bằng chứng (`SC-3`, `SC-5`) đọc rõ chữ tài liệu Hanyok gốc trên nền comic; trang `short/vi/06_VISUAL_STORYBOARD_review.html` hiển thị song song 3 Proposal Bản đồ & Tem ngày (`OPT-A`, `OPT-B`, `OPT-C`) | Owner mở `short/vi/06_VISUAL_STORYBOARD_review.html`, xem và chốt Proposal A, B hoặc C |
| 3. Dựng video Spike `VP-017_vi` & Đánh giá (`EPIC-020E`) | Dự án `produce/VP-017_vi` chạy `video-check` và `video-make` xanh; ghi nhận tổng thời gian làm đồ họa và kết luận có áp dụng cho kênh tiếng Việt hay không | Bản dựng `.mp4` `1080×1920`, bảng đo giờ làm trong `short/vi/08_FINAL_QC.md` và `check_docs.py` xanh |

## 5. Out of scope
- Không sửa kịch bản, cấu trúc beat hay bất kỳ dữ kiện nào của bản tiếng Anh gốc [`short/en/05_SCRIPT.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/05_SCRIPT.md).
- Không sửa dự án bản dài tiếng Việt cũ [`produce/VP-005_vi`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-005_vi/README.md) hay bản Short tiếng Anh [`produce/VP-011_en`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/produce/VP-011_en/README.md).
- Không mua hoặc đăng ký bất kỳ công cụ trả phí nào bên ngoài (ràng buộc ngân sách 0 USD); chưa tạo kênh YouTube tiếng Việt mới hay đăng công khai khi chưa có phê duyệt của Owner.

## Notes (newest first)
- **2026-11-24** — Khởi tạo `EPIC-020` sau phiên `/grill-me` 5 câu hỏi với Owner; chia thành 5 task con (`EPIC-020A` đến `EPIC-020E`) viết chi tiết từng bước, từng lệnh và bảng prompt/reference kèm 3 phương án (`OPT-A`, `OPT-B`, `OPT-C`) ở mỗi task để một trợ lý AI nhẹ hơn có thể thực thi chính xác và trình Owner lựa chọn.
