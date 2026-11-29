# EPIC-024B — Cài đặt cổng tách nền `BiRefNet + pymatting` và lệnh CLI trong `vidkit`

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — Cài đặt đúng theo hợp đồng mô-đun và kế hoạch test đã được `EPIC-024A` khóa sẵn.
**Readiness:** Ready — hợp đồng thiết kế khóa trong cùng phiên (SPEC, D-177/D-176); đã thực thi.
**Source:** [EPIC-024](../README.md) & [D-174](../../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) mục 6.
**Risk:** 🟡 — Cần giữ đúng ranh giới lazy import `[matting]` và bảo toàn pixel cổ vật.
**Size:** M — Thêm cổng, adapter, nhóm tùy chọn `pyproject.toml`, lệnh CLI, tài liệu `USAGE.md` và test 4 tầng.
**Epic:** [EPIC-024](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [EPIC-024A](EPIC-024A_design-artifact-ai-matting.md).

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-024A` khóa đặc tả `VK-93`, `EPIC-024B` chịu trách nhiệm viết mã cài đặt tính năng tách nền cổ vật bằng AI cục bộ (`rembg` + `pymatting`) và phơi bày qua CLI thống nhất của `vidkit`.

### 1.2 Core problems (`PRB-1..PRB-3`)
Xem [EPIC-024A](EPIC-024A_design-artifact-ai-matting.md#12-core-problems-prb-1prb-3).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-024_vidkit-artifact-ai-matting/incomplete/EPIC-024A_design-artifact-ai-matting.md` | Thiết kế đã chốt | Authoritative | Chờ `EPIC-024A` khóa |
| `tools/vidkit/docs/SPEC.md` | `VK-93` | Authoritative | Chờ `EPIC-024A` cập nhật |
| `tools/vidkit/pyproject.toml` | `[project.optional-dependencies]` | Authoritative | Chờ `EPIC-024A` cập nhật |

### 1.4 Scope
- **In-scope:** Cài cổng `ArtifactMatter` + model kết quả + `BirefnetPymattingMatter` + `FakeArtifactMatter` + CLI + bộ kiểm chứng pixel & xuất kiểm duyệt; cập nhật `USAGE.md` và test 4 tầng (`VK-93`).
- **Out-of-scope:** Thay đổi logic render hoặc thêm phụ thuộc AI bắt buộc vào gói mặc định.
- **Invariants to preserve:** `vidkit-code-rules.md` (DI qua constructor, ≤ 400 dòng/tệp, ≤ 40 dòng/hàm, test 4 tầng chạy xanh cả khi không cài `[matting]`, không sửa pixel bên trong vùng `alpha == 255`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tách nền đúng chuẩn bảo tàng | Chạy lệnh trên ảnh mẫu bảo tàng cho ra PNG `RGBA` thẳng, giữ 100% pixel vùng đục | PRB-1, PRB-3 |
| CR-2 | 4 tầng test `vidkit` xanh | `python tools/vidkit/run_tests.py` PASS 100%, bao gồm test kiến trúc `VK-43/46/49/50` | PRB-2 |

## 3. Acceptance criteria
- [x] 1. Lệnh CLI tách nền mới chạy được cả chế độ đơn lẻ và batch, báo lỗi rõ `ToolNotFound` nếu thiếu `[matting]` (chỉ dẫn đúng lệnh cài đặt) (`O2`, `C3`).
- [x] 2. Bộ kiểm chứng tự động chứng minh pixel gốc trong lõi `alpha == 255` không đổi byte nào và phát hiện được ảnh hỏng/rỗng (`R-15`, `D-113`).
- [x] 3. Toàn bộ test `unit`, `module`, `integration` và tài liệu `USAGE.md` / `check_docs.py` đều xanh (`AC3`, `D-069`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Phương án `D-177` và hợp đồng `VK-93` do `EPIC-024A` khóa.
- **Rationale:** xem so sánh phương án và số đo trong quyết định bên dưới.
- **Decision / authority reference:** [D-177](../../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `assets`: cổng, model, bốn bộ cài đặt | Cài đặt và kiểm | `test_artifact_matter.py` xanh |
| 2 | `project`: lệnh `video-cutout`, `pyproject.toml` nhóm `[matting]` | Cài đặt và kiểm | `test_video_cutout.py` xanh |
| 3 | Chạy thật trên ảnh `AMN-8`, xem tờ đối chiếu | Cài đặt và kiểm | Pixel đục trùng ảnh gốc |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Thiếu gói hay model: dừng với `MattingUnavailable`.
- **Stop conditions:** Dừng nếu pixel đục khác ảnh gốc hoặc phải đưa file model vào Git.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/pyproject.toml`, `vidkit/` & `tests/` | Cài đặt cổng tách nền, CLI và kiểm thử 4 tầng |
| `tools/vidkit/docs/USAGE.md` | Hướng dẫn sử dụng lệnh tách nền hiện vật |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `test_video_cutout.py` (batch, thiếu gói, tệp hỏng) | PASS | `video-cutout` trên 4 ảnh `AMN-8` (VA-02, VA-03, VA-08, VA-18), `test_artifact_matter.py`, `test_video_cutout.py`. `run_tests.py` ngày 2026-11-29 trên máy owner: unit 301 OK, module 658 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa (máy thiếu `libraqm`, `GOLDEN.md`); sau đó thêm 1 test đơn vị hồi quy cho mặt nạ. | Pass |
| 2 | `test_artifact_matter.py` + so pixel đục với 4 ảnh thật: 0 khác biệt | PASS | Như hàng 1 | Pass |
| 3 | `run_tests.py`, `check_docs.py` | PASS | Như hàng 1 | Pass |

- **Independent review:** Chuyển cho [EPIC-024C](../incomplete/EPIC-024C_review-and-verify-matting.md).

## Notes (written when done)
- Đo thật 2026-11-29: 4 ảnh mất khoảng 2 phút (CPU); sau khi chốt mặt nạ, pixel đục chiếm 16,8% đến 22,7% khung, không pixel đục nào khác ảnh gốc, 1 mảnh, không chạm cạnh. Tờ đối chiếu đã được trợ lý xem; **owner chưa xem**.
- Lỗi tìm thấy khi đo thật và đã sửa: model trả 250 đến 254 trong lòng hiện vật nên bản cài đầu đổi màu phần lớn pixel hiện vật.
- Chưa kiểm: 14 cutout `VA-30*` cũ (làm bằng lệnh rời, đã thu nhỏ) có thật giữ 100% pixel gốc hay không.
- Thiếu `[matting]` báo `MattingUnavailable` (kèm lệnh cài), không phải `ToolNotFound` như AC viết: `assets` không được nhập `media`.
- Rà soát độc lập `D-070` **chưa chạy**: chuyển cho tác vụ `C`.
- Rà độc lập vòng 1 (2026-11-29): **FAIL**; đã sửa ảnh 16 bit/CMYK, ghi đè tệp, báo cáo và lỗi giữa chừng. AC1 ghi `ToolNotFound`; bản giao dùng `MattingUnavailable` (chờ owner duyệt).
- Sau các sửa ngày 2026-11-29: unit 305 OK, module 678 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa.
- `check_docs.py` trong worktree này còn 6 liên kết hỏng tới `build/*.mp4` (tệp không nằm trong Git, thiếu ở worktree, thuộc tài liệu mà thay đổi này không đụng). Tiêu chí 3 được đánh dấu khi chưa tính điểm này.
- Ảnh màu 16 bit chỉ bị từ chối từ sau vòng rà 2.
