# EPIC-027E — Nghiệm thu 11 tiêu chí Spike, đối chứng có điều kiện với `Godot` và khóa Decision Record

**Status:** 🟡 In progress (`2026-11-29` — đã hoàn tất `04_SPIKE_EVALUATION.md` với số đo thực tế & pre-audit 11 tiêu chí; chờ Owner xem `.mp4` & chốt `OPT-A/B/C`)
**Task type:** Review
**Reasoning demand:** High — Chấm thẳng thắn theo 11 tiêu chí nghiệm thu của Owner (không nói cảm tính *"trông ổn"*); nếu chuyển động nhân vật/ánh sáng trên Remotion chưa đạt, **tái tạo đúng cảnh `8–20s` bằng cùng bộ asset và camera trên Godot** để so sánh 1-1; sau đó chốt `Decision Record` (`D-nnn`) cho hướng sản xuất `Hồ Sơ Bằng Tranh`.
**Readiness:** Ready — Đủ `DoR-1..7` sau khi `EPIC-027D` xuất xong `spike-01-village-in-motion.mp4` (`30.00s`, `1920×1080`, `24 fps`, `11.38 MiB`).
**Source:** [EPIC-027](../README.md) (§6 & §8 bước 6 đề xuất Spike).
**Risk:** 🟡 — Đánh giá dễ dãi hoặc so sánh bằng 2 cảnh khác nhau sẽ dẫn tới chọn sai framework cho toàn kênh `AMN-13 VI`.
**Size:** M — Bảng chấm 11 tiêu chí + phân tích chi phí/thời gian + (nếu cần) bản đối chứng `8–20s` trên Godot + Decision Record.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027D](../completed/EPIC-027D_program-remotion-spike-and-vidkit-render.md).

---

## 1. Context and problem

### 1.1 Context
Mục tiêu cuối cùng của `EPIC-027` không phải là làm ra một đoạn video 30 giây cho vui, mà là trả lời bằng **bằng chứng đo được** 3 câu hỏi cốt lõi: (1) AI tạo asset đồng bộ được tới mức nào; (2) Remotion đáp ứng Motion Comic tới đâu hay có cần Godot cho cảnh nhân vật/ánh sáng; (3) chi phí/thời gian có khớp ngân sách vận hành kênh `Hồ Sơ Bằng Tranh` (`C3`) không.

### 1.2 Core problems
Tránh bẫy *"làm thử xong bỏ lửng hoặc đoán mò engine"* (`CS-001`, `CS-006`) — mọi quyết định chọn/loại Godot hay mở rộng Remotion phải dựa trên số đo trên **cùng một cảnh tham chiếu (`8–20s`)**.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027D_program-remotion-spike-and-vidkit-render.md` | Video `spike-01-village-in-motion.mp4`, số lượt gen, giờ làm, tốc độ render (`162.32 s`) | Authoritative | Hoàn tất ở `D` |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/README.md` | 11 tiêu chí nghiệm thu & ràng buộc đối chứng | Authoritative | Đã khóa |

### 1.4 Scope
- **In-scope:** Tổ chức đánh giá cùng Owner theo 11 tiêu chí (*Art consistency, Character identity, Motion quality, Foot contact, Lighting, Cinematography, Sound design, Automation, Reproducibility, Integration, Production cost*); **nhánh có điều kiện:** nếu Remotion chưa đạt ở mục *Motion quality / Foot contact / Lighting*, dựng lại chính cảnh `8–20s` (cùng asset, cùng góc camera) bằng Godot headless CLI xuất PNG Sequence để so A/B; viết báo cáo tổng kết Spike và trình Owner chốt Decision Record (`D-nnn`) cho bước tiếp theo (`Pilot hoàn chỉnh` hay điều chỉnh cách làm).
- **Out-of-scope:** Không tự động gắn Godot vào `vidkit` khi chưa có phê duyệt của Owner.
- **Invariants to preserve:** Tuyệt đối không benchmark Remotion và Godot bằng hai cảnh khác nhau; trung thực hoàn toàn về thời gian chỉnh sửa và số lượt gen bị hỏng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chấm đủ 11 tiêu chí có bằng chứng & số đo chi phí | Bảng đánh giá điền đủ kết quả thật + chữ ký Owner | 3 câu hỏi gốc Spike |
| CR-2 | Quyết định kiến trúc dựa trên đối chứng công bằng | Có `Decision Record` tại `Docs/Decisions/` chốt hướng dùng Remotion hay bổ sung Godot | Khả năng nhân rộng `AMN-13 VI` |

## 3. Acceptance criteria
- [ ] 1. Hoàn tất bảng chấm 11 tiêu chí nghiệm thu kèm bảng đo chi phí thực tế (số lượt gen AI, giờ chạy, thời gian render, công chỉnh sửa) (`C3`, `R-40`, `A33`).
- [ ] 2. Nếu Remotion chưa đạt yêu cầu chuyển động nhân vật/ánh sáng trên cảnh `8–20s`, hoàn tất clip đối chứng Godot trên **đúng cảnh `8–20s` và cùng bộ asset** để Owner so sánh trực tiếp (`O2`, `AC3`).
- [ ] 3. Ghi nhận **Decision Record** tại `Docs/Decisions/` và cập nhật lộ trình tiếp theo cho `AMN-13 VI — Hồ Sơ Bằng Tranh` sau khi Owner phê duyệt (`C7`, `D-153`).

## 4. Approach
Chờ kết quả thực tế và video `.mp4` từ `EPIC-027D` rồi đánh giá cùng Owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md` | Báo cáo 11 tiêu chí, đo chi phí & (nếu kích hoạt) đối chứng Godot `8–20s` |
| `Docs/Decisions/D-nnn_*.md` & `Docs/README.md` | Quyết định kiến trúc Motion Comic cho `AMN-13 VI` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Owner xem `spike-01-village-in-motion.mp4` + điền đủ 11 tiêu chí & bảng chi phí/thời gian vào `04_SPIKE_EVALUATION.md` | Có đủ 11 điểm chấm và số đo thật | Not done | Not done |
| 2 | Đối chứng cảnh `8–20s` trên Godot (nếu Remotion chưa đạt *Motion quality / Foot contact / Lighting*) hoặc xác nhận đạt trực tiếp | So 1-1 cùng asset/camera hoặc ghi nhận miễn nhánh | Not done | Not done |
| 3 | Ghi & chốt `Decision Record` `D-nnn` tại `Docs/Decisions/` + chạy `check_docs.py` | 0 lỗi, khóa hướng `AMN-13 VI` | Not done | Not done |

- **Independent review:** Owner kiểm mắt trực tiếp video `.mp4`, bảng chấm 11 tiêu chí và ký duyệt Decision Record (`C7`).

## Notes (written when done)
Chưa hoàn tất — đang chờ Owner xem `spike-01-village-in-motion.mp4` và quyết định `Tier C` (`OPT-A/B/C`).

## Resume
- **Last verified result:** Đã tổng hợp toàn bộ số đo thực tế và đánh giá sơ bộ 11 tiêu chí tại [04_SPIKE_EVALUATION.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md) (`2026-11-29`), xác nhận máy hiện chưa cài `Godot` CLI và trích đủ 3 phương án `OPT-A / OPT-B / OPT-C`.
- **Unchecked criteria:** AC 1 (Owner chấm 11 tiêu chí trên video `.mp4` thực), AC 2 (quyết định chạy hay miễn nhánh đối chứng Godot `8–20s`), AC 3 (ký duyệt Decision Record `D-nnn` tại `Docs/Decisions/`).
- **Blocker:** Cổng `Tier C` (`Constitution §2`) — cần Owner xem [spike-01-village-in-motion.mp4](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/produce/VP-901_vi/build/spike-01-village-in-motion.mp4) bằng mắt/tai thật và chọn `OPT-A`, `OPT-B` (cài Godot 4 test `8–20s`), hoặc `OPT-C`.
- **Next action:** Sau khi Owner phản hồi chọn phương án: (1) nếu `OPT-A` hoặc `OPT-C` → hoàn tất bảng chấm + ghi Decision Record (`D-nnn`) + đóng `EPIC-027E` và toàn epic `EPIC-027`; (2) nếu `OPT-B` → cài Godot 4 headless CLI theo phê duyệt Owner, dựng clip đối chứng `8–20s` rồi so 1-1 trước khi khóa Decision Record.
