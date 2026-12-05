# EPIC-042A — Khóa kiến trúc `Mode A/B/Hybrid` + `8` phần trong `Channel/README.md` & soạn *Shared Presentation Design System*

**Status:** ✅ Done (2026-12-05) — *Owner Review approved foundation for Visual Prototyping; token freeze remains pending `EPIC-042C`.*
**Task type:** Design
**Reasoning demand:** High — Chuẩn hóa đồng thời `2` Visual Production Modes, kiến trúc tập hoàn chỉnh `8` phần, hệ `3` sản phẩm và `12` hạng mục Design System dùng chung cho cả Video (`16:9`) và Booklet (`Portrait`)
**Readiness:** Ready — Đã đủ đầu vào từ [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [PRO-015 v2.0](../../../proposal/PRO-015.md), [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md)
**Source:** Owner (`2026-12-05`, [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md))
**Risk:** 🟡 — Nếu Design System không đủ chi tiết hoặc thiếu chuẩn mobile readability, toàn bộ prototype `TPL-01..08` và `BK-01..06` ở `EPIC-042C` sẽ phải làm lại
**Size:** M — Cập nhật `Channel/README.md` (`CH-7 v0.2`, `CH-8`) và viết tài liệu `Shared-Presentation-Design-System.md`
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md)

---

## 1. Context and problem

### 1.1 Context
[D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md) đã chấp nhận triển khai `PRO-014..017` theo lộ trình `10` bước của [PRO-015 v2.0 §6](../../../proposal/PRO-015.md#6-lộ-trình-triển-khai-10-bước-phối-hợp-pro-014--pro-015). Bước `1` và `2` yêu cầu khóa lại kiến trúc kênh chính thức và xây dựng *Shared Presentation Design System* trình Owner duyệt trước khi dựng static prototypes.

### 1.2 Core problems (`PRB-1`, `PRB-2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `Channel/README.md` (`CH-7`) mới mô tả cấu trúc `4` pha `Trial v0.1`, chưa phản ánh kiến trúc `Mode A/B/Hybrid`, `8` phần và hệ `3` sản phẩm | Dễ gây hiểu nhầm giữa Visual Production Mode và lớp Presentation System | `PRO-015` §1, `PRO-017` |
| PRB-2 | Chưa có tài liệu *Shared Presentation Design System* thống nhất token màu, font, safe area, giấy in và audio identity | Nếu dựng code template ngay sẽ lệch thẩm mỹ giữa Video (`TPL-01..08`), Booklet (`BK-01..06`) và Passive Listening (`PL-01`) | `PRO-015` §2, `PRO-016` §1 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Channel/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) | `CH-1..CH-7`, `AX-1..AX-7` | Authoritative | `v1.0` (`Docs/README.md` §2) |
| [PRO-015 v2.0](../../../proposal/PRO-015.md) | §1–§4 (Visual Modes, `12` Design System items, `TPL-01..08`) | Authoritative | `Accepted` (`D-214`) |
| [PRO-016](../../../proposal/PRO-016.md) | §1 & §3 (`BK-01..06` portrait rules) | Authoritative | `Accepted` (`D-214`) |
| [PRO-017](../../../proposal/PRO-017.md) | §3 (`PL-01` Sprite Dialogue rules) | Authoritative | `Accepted` (`D-214`) |
| [visual-references/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/README.md) | `BP-29..BP-43` | Reference | `2026-12-05` |

### 1.4 Scope
- **In-scope:** (1) Cập nhật [Channel/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md): nâng `CH-7` lên `v0.2` (2 Visual Modes `Mode A` & `Mode B` + `Hybrid`, kiến trúc `8` phần linh hoạt, và Shared Presentation System) + bổ sung `CH-8` (hệ sinh thái `3` sản phẩm: *Main Video*, *Companion Booklet*, *Passive Listening*); (2) Tạo `Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md` phủ đủ `12` hạng mục của `PRO-015` §2 cho cả `16:9` lẫn `Portrait`.
- **Out-of-scope:** Chưa dựng ảnh prototype PNG (`EPIC-042C`), chưa sửa mã nguồn `vidkit` (`EPIC-042D/E`), chưa sửa `04/05/06` của `Pilot 01`.
- **Invariants to preserve:** Không loại bỏ `Mode B Sprite Dialogue`; không dùng skeletal animation; không mặc định `AMN-15` là tên kênh công khai; giữ nguyên `No Vietnamese Narration` (`CH-2`) và `Master-Frame-First` / `ZUP-01` canon.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kiến trúc kênh rõ ràng | `Channel/README.md` phân biệt rõ `Mode A`, `Mode B`, `Hybrid` và `Shared Presentation System` (`TPL`, `BK`, `PL`) | PRB-1 |
| CR-2 | Đủ `12/12` hạng mục Design System | `Shared-Presentation-Design-System.md` định nghĩa tường minh đủ `12` mục (`Color tokens` -> `Mobile readability`) kèm thông số định lượng (`px`, `pt`, ratio, hex) | PRB-2 |

## 3. Acceptance criteria
- [x] 1. `Docs/Niches/AMN-15_English-Learning-System/Channel/README.md` cập nhật `CH-7` & `CH-8` khớp `PRO-015 v2.0` §1, `PRO-016` và `PRO-017`.
- [x] 2. `Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md` hoàn chỉnh `12/12` hạng mục với thông số đo được cho cả `1920×1080` và `Portrait`, dẫn chiếu `BP-29..BP-43`.
- [x] 3. Chạy `python .github/scripts/check_docs.py --diff` đạt `0` lỗi mới; trình Owner duyệt `Shared-Presentation-Design-System.md` để mở khóa `EPIC-042C`.

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** Chuẩn hóa kiến trúc `3` tầng trong `Channel/README.md` và lập đặc tả `Shared-Presentation-Design-System.md` dựa trên bảng màu khởi điểm (`#F3E9D9`, `#29242D`, `#AC557E`, `#9580A9`, `#70849E`, `#C7A057`) và art direction `BP-29..BP-43`.
- **Rationale:** Đóng băng quy chuẩn thị giác trước khi vẽ prototype giúp tránh sửa đi sửa lại ở `TPL-01..08`, `BK-01..06` và `PL-01`.
- **Decision / authority reference:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [PRO-015 v2.0](../../../proposal/PRO-015.md) §1–§2.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Niches/AMN-15_English-Learning-System/Channel/README.md` | Cập nhật `CH-7` (Mode A/B/Hybrid + `8` phần) và thêm `CH-8` (3 sản phẩm) | Kênh có chuẩn kiến trúc chính thức |
| 2 | `Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md` | Viết đặc tả đủ `12` hạng mục (Color, Type, Safe Area, Layout, Borders, Paper/Halftone, Highlight, Icons, Bubbles, Transitions, Audio ID, Mobile Readability) | Tài liệu Design System sẵn sàng trình Owner |
| 3 | `check_docs.py` & Owner sign-off | Kiểm tra liên kết tài liệu và xin Owner duyệt Design System | Mở khóa `EPIC-042C` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu Owner chưa chốt tên kênh công khai, dùng placeholder `<PUBLIC_CHANNEL_NAME>` và Series Identity `The Corner Stories` / `The Corner Notebook`.
- **Stop conditions:** Phát hiện mâu thuẫn giữa quy chuẩn mobile readability và mật độ chữ trong mockup `BP-29..BP-43` → giảm mật độ chữ trên màn hình video và ghi rõ giới hạn chữ vào Design System.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/README.md` | Cập nhật `CH-7` & `CH-8` |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md` | Tài liệu mới định nghĩa `12` hạng mục Design System |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc đối chiếu `Channel/README.md` với `PRO-015 v2.0` §1 | Đủ Mode A, Mode B, Hybrid, Shared Presentation System, 3 sản phẩm | [Channel/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) (`CH-7 v0.2`, `CH-8`) | Pass |
| 2 | Đếm đủ `12/12` mục trong `Shared-Presentation-Design-System.md` | Có thông số hex, font, safe-area, mobile size | [Shared-Presentation-Design-System.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md) | Pass |
| 3 | `python .github/scripts/check_docs.py --diff` | `0` lỗi mới | `OK: 1469 Markdown files checked` (`2026-12-05`) + Owner *APPROVED FOR VISUAL PROTOTYPING* (`v0.2.1`) | Pass |

- **Independent review:** Owner review trực tiếp tại cổng Bước 2 của `PRO-015 v2.0` §6 (*APPROVED FOR VISUAL PROTOTYPING*, `2026-12-05`).

## Notes
- **2026-12-05:** Hoàn tất `Channel/README.md` (`CH-7 v0.2`, `CH-8`), lưu `BP-44..BP-52`, nâng cấp `Shared-Presentation-Design-System.md` lên `v0.2.1` theo đủ `8` điểm review + regression audit, đóng `EPIC-042A` và mở khóa `EPIC-042C` (`Wave 1` Visual Prototyping).
