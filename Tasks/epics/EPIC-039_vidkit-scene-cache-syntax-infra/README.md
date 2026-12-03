# EPIC-039 — `vidkit` dựng lại chỉ cảnh đã đổi, có cú pháp cảnh dễ cho AI viết, và lớp nền tốt hơn ở chỗ đang chậm

- **Status:** 🔵 Planned
- **Origin:** Owner, chat 2026-12-03 ([SRC-547](../../../Docs/README.md#7-source-register)): *"C. va cac de xuat "Các lớp nền vidkit đang dùng (đọc từ mã) và hướng thay" tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*. Nghĩa là: làm cả dựng lại theo cảnh lẫn sửa cú pháp cảnh (lựa chọn C), mở việc nâng lớp nền, được thiết kế lại khi thêm tính năng, không viết đề xuất PRO riêng.
- **North star:** [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) (năm nguyên tắc AI-first, module `intent`) và [D-200](../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) (số đo chi phí); bản thiết kế của epic là bản thiết kế của EPIC-039A, do EPIC-039A viết.
- **Phases:** Charter: bỏ, owner duyệt phạm vi trong chat (SRC-547) và nói không cần đề xuất · Discover: bỏ, dữ kiện là mã hiện có (soát 2026-12-03 ở §2) · De-risk: viết, EPIC-039C đo lớp nền thay thế trước khi thêm gói
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** chưa có; EPIC-039A viết bản thiết kế của EPIC-039A.
- **Dependencies:** [EPIC-036](../EPIC-036_vidkit-compositing-and-motion/README.md) (đã đóng 2026-12-02, D-201).

---

## 1. Decisions already made
1. **Làm cả hai:** dựng lại chỉ cảnh đã đổi, và sửa cú pháp cảnh cho AI (owner chọn C, SRC-547).
2. **Giữ JSON và giản đồ;** sửa bộ từ khóa, không đổi cú pháp: hiệu ứng có tên, một hệ đơn vị, mặc định ở gói, mốc theo lời đọc, `shots` mặc định, trường `note`.
3. **Không bỏ vidkit sang framework khác.** Giữ ffmpeg, Remotion (PRO-009), `multiprocessing`, OpenCV Lucas-Kanade; thử thay ở chỗ chậm: Skia hoặc numpy/OpenCV cho vẽ và lọc, mô hình tách nền khác trong rembg, đọc âm thanh bằng numpy.
4. **Thêm gói vào đường dựng chính cần owner duyệt** sau khi có số đo của EPIC-039C; tới lúc đó Pillow là mặc định.
5. **Được thiết kế lại** khi thêm tính năng (owner), với hai điều kiện: dựng từng phần ra cùng khung như dựng toàn bộ; chuyển video cũ không đổi hình (so khung).
6. **Thứ tự:** D trước (không đổi tệp cảnh nào), rồi E, F, G; H sau C và câu trả lời của owner.

## 2. Goals — measurable
| Metric | Today (soát mã 2026-12-03) | When the epic is done |
| :--- | :-: | :-: |
| Sửa 1 cảnh thì vẽ lại | Cả video | Chỉ cảnh đổi; khung giống dựng toàn bộ |
| Thời gian dựng lại khi sửa 1 trong 5 cảnh | Chưa đo (A đo mốc trên VP-025_vi) | Ví dụ dưới 30% dựng toàn bộ (A đặt) |
| Hiệu ứng gọi được bằng tên | 0 trên 32 | 32 trên 32 |
| Hệ đơn vị vị trí trong một tệp cảnh | 2 (pixel và tỉ lệ) | 1 |
| Mốc thời gian gắn vào lời đọc | Không | Có |
| Video thật viết bằng `shots` | 0 tệp (1734 chỗ `"fx": "FX-nn"`) | Mọi video đang làm, hình không đổi |
| Nhóm kèm adjust / glow / adjust blur (ms/khung, 1080p) | 53 / 73 / 119 (D-200) | C đo; đích theo lựa chọn của owner |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-039A](incomplete/EPIC-039A_design-cache-syntax-infra.md) | Bản thiết kế bản thiết kế của EPIC-039A cho cả ba phần (`Design` · Reasoning: `High`) | None | 🔴 | 🔵 Planned (`Ready`) |
| [EPIC-039D](incomplete/EPIC-039D_scene-cache.md) | Dựng lại chỉ cảnh đã đổi (`Execution` · Reasoning: `High`) | A, B | 🔴 | 🔵 Planned (`Draft`) |
| [EPIC-039G](incomplete/EPIC-039G_shots-default-and-migration.md) | `shots` mặc định và lệnh chuyển cảnh cũ (`Execution` · Reasoning: `High`) | E, F | 🔴 | 🔵 Planned (`Draft`) |
| [EPIC-039B](incomplete/EPIC-039B_review-design.md) | Rà độc lập bản thiết kế của EPIC-039A (`Review` · Reasoning: `Medium`) | A | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-039C](incomplete/EPIC-039C_spike-infrastructure.md) | Đo lớp nền thay thế (`Research` · Reasoning: `High`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-039E](incomplete/EPIC-039E_names-units-defaults.md) | Hiệu ứng có tên, một hệ đơn vị, `note`, mặc định ở gói (`Execution` · Reasoning: `Medium`) | A, B | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-039F](incomplete/EPIC-039F_narration-time-anchors.md) | Mốc thời gian gắn vào lời đọc (`Execution` · Reasoning: `High`) | A, B, D | 🟡 | 🔵 Planned (`Draft`) |
| [EPIC-039H](incomplete/EPIC-039H_adopt-infrastructure.md) | Đưa lớp nền đã chọn vào vidkit (`Execution` · Reasoning: `High`) | C, owner | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-039I](incomplete/EPIC-039I_review-and-remeasure.md) | Rà độc lập D đến H, đo lại mục tiêu (`Review` · Reasoning: `Medium`) | D đến H | 🟡 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | bản thiết kế của EPIC-039A Accepted, rà không còn lỗi chặn; DoR của D đến G điền đủ | bản thiết kế của EPIC-039A, nhật ký rà của B |
| Đo lớp nền | Bảng ms/khung và ảnh so; owner trả lời câu hỏi gói | S1 của EPIC-039, Q-nnn đóng |
| Cài đặt | D đến H xong, guard xanh, video đang làm chuyển xong và so khung giống | Notes của từng task |
| Đóng | Rà độc lập, đo lại §2, owner duyệt đóng | Notes của I |

## 5. Out of scope
- Đổi vidkit sang framework khác (Remotion, Motion Canvas, MoviePy).
- Vẽ bằng GPU (moderngl, shader) và bám chuyển động bằng mô hình nặng (CoTracker, SAM 2).
- Chuyển video đã đăng; chỉ làm khi owner bảo.

## Notes (newest first)
- **2026-12-03** — Lập epic theo SRC-547; 9 task, A và C sẵn sàng chạy.
