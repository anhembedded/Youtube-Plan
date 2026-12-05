# EPIC-042C — Dựng Static Screen Prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`) & xin Owner Visual Sign-off

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — Dựng bản mẫu tĩnh `1920×1080` và `Portrait` đúng chuẩn *Shared Presentation Design System* trước khi code hóa thành component
**Readiness:** Draft — Chờ `EPIC-042A` khóa *Shared Presentation Design System* và Owner duyệt Design System + tên kênh công khai (hoặc placeholder)
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md) §6 Bước 3–4)
**Risk:** 🔴 — Nếu Owner chưa duyệt trực quan các static screen prototypes, code template ở `EPIC-042E` có nguy cơ phải sửa hàng loạt
**Size:** M — Tạo static HTML/PNG prototypes cho `15` mẫu (`TPL-01..08`, `BK-01..06`, `PL-01`)
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042A](EPIC-042A_revise-channel-architecture-and-draft-design-system.md) & Owner duyệt Design System

---

## 1. Context and problem
### 1.1 Context
Theo Bước `3` và `4` của [PRO-015 v2.0 §6](../../../proposal/PRO-015.md#6-lộ-trình-triển-khai-10-bước-phối-hợp-pro-014--pro-015), trước khi viết component tái sử dụng, toàn bộ `TPL-01..08` (Video), `BK-01..06` (Booklet) và `PL-01` (Passive Listening) phải có bản mẫu tĩnh để Owner nghiệm thu cảm giác graphic novel in trên giấy, cỡ chữ điện thoại, và khoảng thở.

### 1.2 Scope & Deliverables
- Xuất `15` static screen prototypes (`1920×1080` cho `TPL-01..08` + `PL-01`, và `Portrait` cho `BK-01..06`), gồm cả `Learning Transition` trong `TPL-02` và 3 screen states của `TPL-04`.
- Không dùng nút tương tác giả ở `TPL-03`/`TPL-08`; không hardcode `AMN-15` làm tên công khai hay `5` mục ở `TPL-06`; nhãn `One natural reply` ở `TPL-05`.
- Trình Owner nghiệm thu (**Human Visual Sign-off**) trước khi mở `EPIC-042E`.

## 2. Evaluation criteria
*Draft — sẽ hoàn thiện đầy đủ DoR (`1.3–1.4`, `2`, `4–6`) khi `EPIC-042A` khóa Design System và chuyển task sang `Ready`.*

## 3. Acceptance criteria
- [ ] 1. Đủ static screen prototypes cho `TPL-01..08`, `BK-01..06` và `PL-01` tuân thủ *Shared Presentation Design System* (`D-214`, `AX-1..AX-7`, `C1`).
- [ ] 2. Kiểm tra đọc thử trên kích thước màn hình điện thoại đạt rõ nét, không rậm chi tiết (`R-44`, `AX-5`).
- [ ] 3. Có xác nhận **Visual Sign-off** từ Owner để mở `EPIC-042E` (`C7`, `D-214`).
