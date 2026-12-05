# D-214 — Chấp nhận PRO-014, PRO-015 (v2.0), PRO-016 và PRO-017: Khởi động Hệ sinh thái 3 Sản phẩm Hoàn chỉnh cho `AMN-15` trên `Pilot 01`

**Scope:** [EPIC-042](../../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/README.md), [EPIC-038](../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md), `AMN-15`
**Date:** 2026-12-05
**Status:** Accepted
**Decided by:** The owner (*"Okay, I want to kick off 4 proposal."* — chat `2026-12-05`)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🟢 Owner decision | decided by the owner; quoted, then translated |

---

## 1. Context
- ✅ **Fact:** `Pilot 01` (`pilot01-weekend-plans`) đã có bản dựng 4 pha (`152.0 s` / `VP-026_en` `162.93 s`), nhưng chưa có phần mở tập nhận diện thương hiệu, ghi chú *The Corner Notebook*, phần nghe lại có chủ đích, màn hình tổng kết lưu giữ, `End Screen` hoàn chỉnh, bản sổ tay đồng hành (`PNG/PDF`), và bản nghe thụ động `Mode B`.
- 🟢 **Owner decision:** *"video không chỉnh chu là không có nói gì hết, cái này phải làm, không thỏa hiệp"* và *"Okay, I want to kick off 4 proposal."* (chấp nhận triển khai đồng bộ cả `4` đề xuất [PRO-014](../../Tasks/proposal/PRO-014.md), [PRO-015 v2.0](../../Tasks/proposal/PRO-015.md), [PRO-016](../../Tasks/proposal/PRO-016.md) và [PRO-017](../../Tasks/proposal/PRO-017.md)).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A — Chỉ hoàn thiện `Pilot 01` 4 pha hiện tại | Sớm đóng `EPIC-038B` | Thiếu bản sắc *The Corner Notebook*, thiếu sổ tay & nghe thụ động | `EPIC-038B` |
| B — Khởi động cả 4 đề xuất `PRO-014..017` qua `EPIC-042`, dùng chung `episode-learning.json` & *Shared Presentation Design System* *(Đã chọn)* | Hoàn thiện trải nghiệm 3 sản phẩm trên `Pilot 01` với template dùng chung toàn kênh; không thỏa hiệp chất lượng | Tăng phạm vi thiết kế ban đầu; kiểm soát bằng `10` bước có cổng duyệt Design System & Static Prototypes của Owner | `PRO-014..017` (`2026-12-05`) |

## 3. Decision
Chấp nhận **Phương án B** và mở [EPIC-042](../../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/README.md) để thực thi tuần tự:
1. Khóa kiến trúc `2` Visual Production Modes (**Mode A Cinematic Comic** & **Mode B Sprite Dialogue**, chọn được Hybrid) + **Shared Presentation System (`TPL-01..08`, `BK-01..06`, `PL-01`)** + dữ liệu chung `episode-learning.json`.
2. Xây **Shared Presentation Design System** & **Static Screen Prototypes** trình Owner duyệt trước khi cài đặt code template.
3. Thực thi `Workstream A` (`PRO-014` comic panel transitions & 4 manga FX) + `Workstream B` (`PRO-015/016/017` templates + `Mode B Starter Pack` cho `Gemma + Cap`), đồng bộ lên `Pilot 01`, chạy đầy đủ QC & Human Gates.

## 4. Consequences
- Không thay đổi các tài liệu upstream đã duyệt trước khi `EPIC-042A` thực hiện cập nhật có kiểm soát `Channel/README.md`.
- Hai điểm cần Owner chốt khi tới đúng bước trong `EPIC-042`: (1) tên kênh công khai / public GitHub repository cho thư viện *The Corner Notebook*, và (2) duyệt *Shared Presentation Design System* + *Static Screen Prototypes* trước khi viết code template.
