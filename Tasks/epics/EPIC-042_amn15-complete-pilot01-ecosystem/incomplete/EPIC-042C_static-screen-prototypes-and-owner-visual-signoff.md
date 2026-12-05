# EPIC-042C — Dựng Static Screen Prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`) & xin Owner Visual Sign-off

**Status:** 🟡 In progress (`Wave 1 Owner Review: Technical direction accepted, Visual acceptance pending — cần Organic UI Asset Pack & Font Pack trước khi re-render Wave 1 v2 + Wave 2`)
**Task type:** Execution
**Reasoning demand:** Medium — Dựng bản mẫu tĩnh `1920×1080` và `Portrait` đúng chuẩn *Shared Presentation Design System* trước khi code hóa thành component
**Readiness:** Ready — `EPIC-042A` đã xong (`Shared-Presentation-Design-System.md v0.2.1` được duyệt cho Visual Prototyping)
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md) §6 Bước 3–4, *Owner Review Design System v0.2* §6)
**Risk:** 🔴 — Nếu Owner chưa duyệt trực quan các static screen prototypes, code template ở `EPIC-042E` có nguy cơ phải sửa hàng loạt
**Size:** M — Tạo static HTML/PNG prototypes cho `15` mẫu (`TPL-01..08`, `BK-01..06`, `PL-01`)
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042A](../completed/EPIC-042A_revise-channel-architecture-and-draft-design-system.md) & Owner duyệt Design System

---

## 1. Context and problem
### 1.1 Context
Theo Bước `3` và `4` của [PRO-015 v2.0 §6](../../../proposal/PRO-015.md#6-lộ-trình-triển-khai-10-bước-phối-hợp-pro-014--pro-015) và chỉ đạo *Move from specification to demonstration* (`2026-12-05`), toàn bộ `TPL-01..08`, `BK-01..06` và `PL-01` được render thử bằng HTML/CSS/SVG + headless Chrome theo `2` đợt: **Wave 1** (`TPL-02`, `BK-03`, `PL-01`, `TPL-06`) trình Owner kiểm tra trước, rồi đến **Wave 2** (các mẫu còn lại).

### 1.2 Core problems (`PRB-1`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cỡ chữ và mật độ thông tin cần được kiểm chứng thực tế trên portrait-fit, landscape và mobile booklet | Chỉ nhìn thông số trên giấy dễ dẫn tới chữ nhỏ khó đọc hoặc bố cục rậm trên điện thoại | `R-44`, `AX-5`, `HG-3` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Shared-Presentation-Design-System.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md) | §1–§8 (`v0.2.1`) | Authoritative | `v0.2.1` (`2026-12-05`) |
| [Zodiac-Universe_Character-Bible.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Zodiac-Universe_Character-Bible.md) | `CHR-01..CHR-06` (*Character Authorship*) | Authoritative | `Official Canon v1.0` |
| [visual-references/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/README.md) | `BP-29..BP-52` | Reference | `2026-12-05` |

### 1.4 Scope
- **In-scope:** Dựng và xuất ảnh PNG prototype từ HTML/CSS/SVG cho **Wave 1** (`TPL-02`, `BK-03`, `PL-01`, `TPL-06`) và **Wave 2** (`TPL-01, 03, 04, 05, 07, 08` & `BK-01, 02, 04, 05, 06`) tại `Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/prototypes/`.
- **Out-of-scope:** Chưa viết component sản xuất tích hợp `vidkit` (`EPIC-042E`), chưa khóa vĩnh viễn font tokens trước Owner Visual Acceptance.
- **Invariants to preserve:** Không dùng nút tương tác giả ở `TPL-03`/`TPL-08`; không dùng mã `AMN-15` làm tên công khai; không hardcode `5` mục ở `TPL-06`; nhãn `One natural reply` ở `TPL-05`; `PL-01` không giảm alpha sprite; `0` chữ học tập gen cứng vào ảnh AI.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đọc rõ trên điện thoại | Xem được ở `portrait-fit`, `landscape` và `mobile booklet` không bị rậm chữ | PRB-1, `R-44` |
| CR-2 | Đúng tinh thần *Character Authorship* | Mang cá tính nhân vật từ `Zodiac-Universe_Character-Bible.md`, không giống sách giáo khoa | `CH-9`, `D-214` |

## 3. Acceptance criteria
- [ ] 1. Đủ static screen prototypes cho `TPL-01..08`, `BK-01..06` và `PL-01` tuân thủ *Shared Presentation Design System* (`D-214`, `AX-1..AX-7`, `C1`).
- [ ] 2. Kiểm tra đọc thử trên kích thước màn hình điện thoại đạt rõ nét, không rậm chi tiết (`R-44`, `AX-5`).
- [ ] 3. Có xác nhận **Visual Sign-off** từ Owner để mở `EPIC-042E` (`C7`, `D-214`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** Render tĩnh bằng HTML/CSS/SVG + headless Chrome đúng công nghệ dự kiến (`1920×1080` cho Video/Passive Listening và `1200×1700` cho Booklet), chia `2` đợt (Wave 1 ưu tiên `4` mẫu, Wave 2 hoàn thiện phần còn lại).
- **Rationale:** Kiểm chứng trực quan nhanh, dễ chỉnh sửa token trước khi viết code component.
- **Decision / authority reference:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), *Owner Review Design System v0.2* §6.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `prototypes/wave1_*.png` | Render `TPL-02`, `BK-03`, `PL-01`, `TPL-06` bằng headless Chrome và kiểm ảnh | `4` mẫu Wave 1 sẵn sàng trình Owner |
| 2 | `prototypes/wave2_*.png` | Sau phản hồi Wave 1, dựng nốt `TPL-01,03,04,05,07,08` & `BK-01,02,04,05,06` | Đủ `15/15` mẫu |
| 3 | Owner Visual Acceptance | Trình Owner duyệt trên điện thoại & chốt font/token trước `EPIC-042E` | Có ký duyệt mở `EPIC-042E` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Trong Wave 1 `PL-01`, dùng tạm khung cắt từ `MF-01B`/`MF-03B` để minh họa bố cục `Sprite Dialogue` trước khi dựng `Mode B Starter Pack` RGBA ở `EPIC-042E`.
- **Stop conditions:** Chữ không đọc được ở chế độ `portrait-fit` hoặc Owner yêu cầu đổi hướng nghệ thuật → dừng chỉnh lại Design System trước khi sang Wave 2.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/prototypes/wave1_*.png` | `4` static prototypes Wave 1 (`TPL-02`, `BK-03`, `PL-01`, `TPL-06`) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `Get-ChildItem Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/prototypes/*.png` và mở kiểm `read_file` từng ảnh | Đủ `15/15` mẫu đúng token `v0.2.1` | Wave 1 (`4/4` đã render `2026-12-05`); Wave 2 chờ sau duyệt Wave 1 | In progress |
| 2 | Chạy `python .github/scripts/check_docs.py --diff` & kiểm ảnh trên kích thước điện thoại | `0` lỗi tài liệu, chữ đọc rõ, không tràn safe area | `4` ảnh PNG Wave 1 (`1080p` & `1200×1700`) đã kiểm | Pending Wave 2 & phone check |
| 3 | Kiểm mục `Owner Visual Sign-off` trong `EPIC-042C` / chat | Owner xác nhận duyệt | Chờ Owner duyệt Wave 1 | Pending |

- **Independent review:** Owner nghiệm thu trực tiếp từng đợt Wave 1 & Wave 2.

## Resume
- **Last verified result (`2026-12-05`):** Đã tách xong `27` RGBA assets Pilot 01 ([contact-sheet-pilot01.png](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/presentation-assets/contact-sheet-pilot01.png)), nạp `4` bộ font (`Kalam Bold`, `Caveat`, `Nunito Sans`, `Fraunces`), và cập nhật quy chuẩn **`Complete Artwork First — Selective Asset Separation`** (`Approach A/B/C`) + bảng rà soát Wave 1 & Wave 2 trong [Shared-Presentation-Design-System.md §9](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/Shared-Presentation-Design-System.md#9-rà-soát-phương-thức-sản-xuất-approach-abc-cho-wave-1--wave-2) và `.agents/skills/write-storyboard/SKILL.md`.
- **Unchecked criteria:** `AC 1` (dựng & trình mẫu Wave 1 v2 theo đúng `Approach A/B/C` + Wave 2), `AC 2` (Owner kiểm đọc trên điện thoại), `AC 3` (Owner Visual Sign-off).
- **Blocker:** Dừng sản xuất hàng loạt asset trang trí; chờ Owner chốt: (1) dùng `27` asset vừa tách cho các màn cần chuyển động/chữ động (`PL-01`, `TPL-02`), và (2) phương án `Complete Artwork` cho các trang tĩnh (`BK-03`, `TPL-06`).
- **Next action:** Dựng thử **`PL-01` v2** (Sprite `ZUP-01` + `cafe_table_foreground` + `pl01_dialogue_strip` + `Nunito Sans`) & **`TPL-02` v2** (dùng `Approach B/C` gọn nhẹ), đồng thời giữ `BK-01..06` & `TPL-06` theo hướng `Complete Artwork` (`ImageGen` + `QG-BK-1`).
