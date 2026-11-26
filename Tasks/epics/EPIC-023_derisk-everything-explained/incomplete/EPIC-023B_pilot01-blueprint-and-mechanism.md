# EPIC-023B — Quy trình 2 (QG-3 / HG-1 → QG-6): Mechanism Modeling, Cấu trúc, Kịch bản & Storyboard

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — Thiết kế mô hình cơ chế trực quan mức lớp 9 (`Mechanism Modeling`) và chuyển thể thành kịch bản + phân cảnh đồ họa `PRO-007` + quay Hybrid
**Readiness:** Ready — Đã xong [EPIC-023A](../completed/EPIC-023A_pilot01-editorial-and-evidence.md) (`01_EDITORIAL_DIRECTION.md` `v0.3` & `02_SOURCE_DOSSIER.md` `QG-2 PASS`)
**Source:** Owner, 2026-11-26 ([D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md))
**Risk:** 🔴 — Rủi ro thiết kế đồ họa quá phức tạp làm vượt trần `14 giờ/tuần` (`R-40`, `A33`)
**Size:** L — Bao gồm Tầng 3 (`HG-1`), Tầng 4, Tầng 5 và Tầng 6 cho `16:9` + `9:16` phễu
**Epic:** [EPIC-023](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-023A](../completed/EPIC-023A_pilot01-editorial-and-evidence.md) (Done)

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-023A` khóa bằng chứng ở `QG-2`, Quy trình 2 chuyển hóa dữ kiện kỹ thuật thành mô hình cơ chế (`Mechanism Modeling`), cấu trúc nhịp kể (`QG-4`), kịch bản nói tự nhiên không học thuật (`QG-5`), và storyboard kết hợp cảnh quay Hybrid + sơ đồ động `PRO-007` (`QG-6`).

### 1.2 Core problems
Xem `PRB-4`, `PRB-5` tại [Discover AMN-14 §2](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md#2-problems) (`R-40`, `A33`, `C1`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [01_EDITORIAL_DIRECTION.md](../../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md) | Toàn bộ `QG-1` (`v0.4`) | Authoritative | 2026-11-26 |
| [02_SOURCE_DOSSIER.md](../../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/02_SOURCE_DOSSIER.md) | Toàn bộ `QG-2` (`SRC-486..503`, `26` mệnh đề, `VA-01..28`) | Authoritative | 2026-11-26 |
| [rules/01 & 03 AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/rules/01_EDITORIAL_RULES.md) | §5 (`Mechanism Modeling`) & `03_STYLE_GUIDE.md` | Authoritative | 2026-11-26 |

### 1.4 Scope
- **In-scope:** Hoàn tất Tầng 3 (`03_DIRECTOR_BLUEPRINT.md` + `Mechanism Modeling`, trình `HG-1`), Tầng 4 (`04_STORY_ARCHITECTURE.md`), Tầng 5 (`05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`), và Tầng 6 (`06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`).
- **Out-of-scope:** Phản biện Tầng 7, render cuối & kiểm định Tầng 8 (`EPIC-023C`).
- **Invariants to preserve:** Không qua Tầng 5 nếu chưa vẽ xong mô hình cơ chế (`01_EDITORIAL_RULES.md` §5); giữ ranh giới `Confirmed / Inferred / Unknown` trong lời dẫn; mọi hình minh họa dùng `Mức B` (`C1`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ 8 câu hỏi Mechanism Modeling & `HG-1` | Owner duyệt `HG-1` trước khi sang Tầng 4 | `A37`, `R-38` |
| CR-2 | Gói tiền kỳ `16:9` + `9:16` khớp `A33` | Dự toán thời lượng dựng trong giới hạn có thể kiểm ở `EPIC-023C` | `R-40`, `A33`, `C3` |

## 3. Acceptance criteria
- [ ] 1. Hoàn tất `03_DIRECTOR_BLUEPRINT.md` kèm mô hình cơ chế 8 câu hỏi và được Owner duyệt `🔴 HG-1` (`C7`, `O4`).
- [ ] 2. Hoàn tất Tầng 4 (`04_STORY_ARCHITECTURE.md`), Tầng 5 (`05_SCRIPT.md` chuẩn lớp 9, không học thuật) và Tầng 6 (`06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`) cho biến thể `long/vi` và `short/vi` (`A34`, `A35`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thiết kế mô hình cơ chế với component đồ họa tái sử dụng được (`PRO-007`) để giảm công dựng cho các tập sau (`R-40`).
- **Rationale:** Bảo toàn thời gian sản xuất trong trần `14 giờ/tuần` (`C3`).
- **Decision / authority reference:** [D-158](../../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), [D-155](../../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/` & `short/` | Hồ sơ Tầng 3 đến Tầng 6 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm `HG-1` trong `TRACKING.md` & `03_DIRECTOR_BLUEPRINT.md` | Owner duyệt `HG-1` | Not done | Not done |
| 2 | Chạy công cụ kiểm tra storyboard/stock & `check_docs.py` | 0 lỗi thiếu tệp hoặc sai nguồn | Not done | Not done |

- **Independent review:** Chạy ở `EPIC-023C` (Tầng 7, `review-preproduction`).

## Resume
- **Last verified (2026-11-26):** Hoàn tất cập nhật theo trục **Action-First → Mechanism-to-Decision** (`VD-10`, `SRC-507`) và bản viết lại **chuẩn lớp 9 không ngầm định kiến thức cơ khí** (`VD-12`, `SRC-509`): `long/03_DIRECTOR_BLUEPRINT.md` `v0.3` (`🟢 HG-1`), `long/04_STORY_ARCHITECTURE.md` `v0.3` (`17` beats = `540 s`, `QG-4 PASS`), `long/vi/05_SCRIPT.md` `v0.3` (`1.492` từ, `83` câu, `~10:22`, `check_narration.py` `0 REVIEW`) và `05b_VOICE_PRODUCTION.md` `v0.3` (`strip_voice_tags.py` `removed 0 tag(s)`).
- **Unchecked:** Tiêu chí 1 (`long/vi` đã qua `🔴 HG-1`; `short/vi` `03_DIRECTOR_BLUEPRINT.md` chưa làm), Tiêu chí 2 (`long/vi` còn Tầng 6 `06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`; `short/vi` Tầng 4–6).
- **Blocker:** Không có blocker cho `long/vi` (đã mở khóa Tầng 6 `write-storyboard`; song song Owner đọc thử `05b_VOICE_PRODUCTION.md` `v0.3`).
- **Next action:** Chạy `write-storyboard` (Tầng 6) cho `long/06_VISUAL_STORYBOARD.md` và `long/06b_AUDIO_DESIGN.md`, hoặc chỉnh sửa câu chữ nếu Owner đọc to `05b_VOICE_PRODUCTION.md` `v0.3` thấy cần sửa.
