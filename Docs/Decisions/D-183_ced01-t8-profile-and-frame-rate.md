# D-183 — Duyệt T8, binding profile riêng và 24 fps cho CED-01

**Scope:** EPIC-032B, [thiết kế v0.1](../Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md) §2–4, PRO-012 §5.
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** The owner: *“Duyệt gói A”*, trả lời Q-040 trong chat ngày 2026-11-29.
**Answers:** Q-040
**Extends:** [D-181](D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), [D-182](D-182_ced01-production-method-epic-scope.md).

## At a glance

Duyệt OPT-A của bản thiết kế: T8 là minh họa nghệ thuật không làm bằng chứng; giữ cấm T7/RED-03, profile riêng với Short/Long và 24 fps chỉ cho CED-01. Đây là quyền triển khai định nghĩa cụ thể, không phải nghiệm thu scene/phim hoặc ký human gate.

## 1. Context and options

Audit/review độc lập xác nhận taxonomy T1–T6, parser T1–T7 và một số template không khớp CED-01; workflow08 còn cố định 30 fps. Lựa chọn đã trình: OPT-A duyệt gói cụ thể; OPT-B giữ quy định cũ và chưa mở production T8. Owner chọn OPT-A, giải quyết Q-040.

## 2. Decision

1. Chấp thuận định nghĩa `T8-STYLIZED-ILLUSTRATION`, grounding, disclosure, mixed-shot provenance và negative cases trong thiết kế §2. Nhãn VI “Minh họa nghệ thuật”, EN “Artistic illustration” chỉ khi track cho phép. Tranh không tự chứng minh claim; không dùng nhãn để lách T7, bịa sự kiện hoặc tâm lý.
2. Bind profile/version riêng, giữ các biến format Short/Long và L0–L4 hiện có; không thêm bộ enum M0–M4.
3. CED-01 dùng 1920×1080 @ 24 fps theo D-181. Mặc định 30 fps ở profile khác giữ nguyên. Project/motion request/export phải khớp; không transcode để lách checklist.
4. H đồng bộ workflow/template/guide/validator theo impact map đã kiểm. Việc duyệt định nghĩa không chứng minh code đã hỗ trợ hoặc asset đã sẵn sàng.

## 3. Consequences and trace

C5, R-6, R-8, R-33 giữ nguyên hàng rào, không đóng rủi ro. O2/AC3 cần mẫu thật và số đo; O3/AC4 có căn cứ quyết định, không dùng policy approval làm measurement. C2/C3, G4 và human gates giữ nguyên. Các O1/O4/O5, AC1/AC2/AC5/AC6 và G1–G3/G5–G9 không đổi. Sổ giả định không có trạng thái được chứng minh mới.

Thiết kế §2–4 được accepted về định nghĩa; các phương pháp và profile calibration khác vẫn phải kiểm qua pilot. Không sửa quyết định cũ. Q-040 đóng; C/D được tiếp tục thiết kế, E/F/H chỉ mở theo contract và dependency đã duyệt.

**Next:** Hoàn thiện C/D, rồi scene thử; giữ HG-2 trước final production và HG-3 trước publish. Không chi mới hoặc thêm engine từ quyết định này.
