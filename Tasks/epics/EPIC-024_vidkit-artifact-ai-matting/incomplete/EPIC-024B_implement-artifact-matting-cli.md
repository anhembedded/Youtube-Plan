# EPIC-024B — Cài đặt cổng tách nền `BiRefNet + pymatting` và lệnh CLI trong `vidkit`

**Status:** 📝 Draft — Chờ [EPIC-024A](EPIC-024A_design-artifact-ai-matting.md) khóa thiết kế `VK-93` & vị trí mô-đun
**Task type:** Execution
**Reasoning demand:** Medium — Cài đặt đúng theo hợp đồng mô-đun và kế hoạch test đã được `EPIC-024A` khóa sẵn.
**Readiness:** Draft — Chỉ nâng lên `Ready` sau khi `EPIC-024A` hoàn thành và điền đủ bảng `DoR-1..7`.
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
- [ ] 1. Lệnh CLI tách nền mới chạy được cả chế độ đơn lẻ và batch, báo lỗi rõ `ToolNotFound` nếu thiếu `[matting]` (chỉ dẫn đúng lệnh cài đặt) (`O2`, `C3`).
- [ ] 2. Bộ kiểm chứng tự động chứng minh pixel gốc trong lõi `alpha == 255` không đổi byte nào và phát hiện được ảnh hỏng/rỗng (`R-15`, `D-113`).
- [ ] 3. Toàn bộ test `unit`, `module`, `integration` và tài liệu `USAGE.md` / `check_docs.py` đều xanh (`AC3`, `D-069`).

## 4. Approach
Chờ `EPIC-024A` điền phương án kỹ thuật chi tiết (`DoR-4..DoR-7`) trước khi chuyển `Readiness` sang `Ready`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/pyproject.toml`, `vidkit/` & `tests/` | Cài đặt cổng tách nền, CLI và kiểm thử 4 tầng |
| `tools/vidkit/docs/USAGE.md` | Hướng dẫn sử dụng lệnh tách nền hiện vật |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–3 | Chạy CLI trên ảnh mẫu + `python tools/vidkit/run_tests.py` + `check_docs.py` | Toàn bộ PASS, 0 lỗi | Not done | Not done |

- **Independent review:** Chuyển cho [EPIC-024C](EPIC-024C_review-and-verify-matting.md).

## Notes (written when done)
Chưa thực hiện — chờ khóa thiết kế ở `EPIC-024A`.
