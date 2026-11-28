# EPIC-024A — Thiết kế và khóa hợp đồng tính năng tách nền hiện vật bảo tàng bằng AI cục bộ (`VK-93`)

**Status:** ✅ Done (2026-11-29)
**Task type:** Design
**Reasoning demand:** High — Cần khóa đúng ranh giới mô-đun SOLID/DI trong `vidkit` (`test_dependencies.py`), cô lập nhóm thư viện AI nặng (`[matting]`) không làm hỏng môi trường chạy nhẹ/offline, và định nghĩa rõ quy chuẩn giữ nguyên 100% pixel gốc bảo tàng.
**Readiness:** Ready — hợp đồng thiết kế khóa trong cùng phiên (SPEC, D-175/D-176); đã thực thi.
**Source:** Owner chat ngày `2026-11-29` (*"cái tách nền bằng AI cổ vật, cũng nên là 1 tính năng trong vidkid"*, *"PRO-012 , PRO-013 nên là epic luôn ko cần proposal"*).
**Risk:** 🟡 — Nếu đặt cổng inference sai tầng (`core`/`fx` hoặc gài cứng `import rembg` ở module gốc), kiểm định kiến trúc `test_dependencies.py` hoặc test trên máy sạch sẽ vỡ.
**Size:** M — Thiết kế đặc tả `VK-93`, cập nhật `SPEC.md`/`CONTRACTS.md`/`modules/`/`VOCABULARY §4`, thiết kế CLI + lược đồ kiểm chứng mặt nạ, và điền trọn bảng `DoR-1..7` cho `EPIC-024B`.
**Epic:** [EPIC-024](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-174](../../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md).

---

## 1. Context and problem

### 1.1 Context
Khi dựng `VP-022_en` (*silk-road-persia-tang-nara-2026*), việc tách nền 14 ảnh bảo tàng `VA-30a..p` bằng phương pháp đổ màu flood-fill để lại viền răng cưa (`VA-30f`), không đục được lỗ quai bình (`VA-30b`) và khoảng trống dưới tay tượng (`VA-30g`), đồng thời giữ lại bóng phản chiếu trên mặt kính (`VA-30f`, `VA-30b`) và bệ vải bảo tàng (`VA-30n`). Khi chuyển sang mô hình cục bộ `rembg[cpu]` (`birefnet-general`) kết hợp `pymatting` (`estimate_foreground_ml`), tất cả 14 hiện vật đều tách sạch nền, giữ nguyên 100% pixel cổ vật gốc. Hiện quy trình này mới nằm ở lệnh ad-hoc bên ngoài `vidkit`.

### 1.2 Core problems (`PRB-1..PRB-3`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người dựng không có lệnh chuẩn trong `vidkit` để tách nền hàng loạt và tái lập kết quả | Mới chạy script tay ngoài `tools/vidkit/`, thiếu CLI & cổng trừu tượng | Quy trình `Tầng 6` / `use-vidkit` |
| PRB-2 | Gài trực tiếp `rembg` / `onnxruntime` / `pymatting` vào lõi sẽ làm vỡ `pyproject.toml` tối giản & test offline | Trọng số `BiRefNet` nặng hàng trăm MB và cần `onnxruntime` | `VK-41`, `VK-45`, `D-069` |
| PRB-3 | Cổ vật đứng trên bệ kính/vải trùng sáng hoặc bị cắt mất chi tiết mảnh dễ hỏng nếu chạy mù không đo kiểm | Thiếu chỉ số QC (phần trăm vùng đục/bán trong suốt, thành phần rời, cảnh báo trimap/bệ) & chế độ đối chiếu ảnh trước/sau | Chất lượng `BP-10`, `D-113` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/SPEC.md` | `#3.5..#5` (`#L81-L174`) | Authoritative | `v0.5` (tới `VK-92`) |
| `tools/vidkit/docs/SAD.md` | Chiều phụ thuộc mô-đun (`#0..#4`) | Authoritative | Hiện hành (`EPIC-009`) |
| `tools/vidkit/pyproject.toml` | `[project]` dependencies (`#L1-L8`) | Authoritative | `dependencies = ["Pillow"]` |
| `.agents/rules/vidkit-code-rules.md` | Quy tắc SOLID/DI & 4 tầng test | Authoritative | `D-069`, `D-072` |
| `Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md` | Mục 6 (`BiRefNet` + `pymatting`) (`#L18`) | Authoritative | Accepted `2026-11-29` |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/visual-references/README.md` | `BP-10` bài học tách nền (`#L17`) | Reference | Cập nhật `2026-11-29` |

### 1.4 Scope
- **In-scope:** Thiết kế và khóa mã `VK-93` trong `SPEC.md` + `VOCABULARY/README.md`; xác định mô-đun đặt cổng `ArtifactMatter` (`contracts/`) và bộ thực thi `RembgPymattingMatter` (`impl/`) tuân thủ chiều nhập `test_dependencies.py`; thiết kế cấu trúc gói tùy chọn `[project.optional-dependencies] matting` trong `pyproject.toml`; thiết kế CLI (tên lệnh `video-cutout`, cờ `--batch`, `--model`, `--erode`/`--defringe`, `--crop-margin`, `--contact-sheet` kiểm tra trước/sau) và định dạng báo cáo chất lượng mặt nạ; hoàn thiện `EPIC-024B` lên trạng thái `Ready`.
- **Out-of-scope:** Viết mã Python cài đặt thuật toán tách nền (thuộc `EPIC-024B`), tải hoặc lưu file `.onnx` vào kho Git.
- **Invariants to preserve:** `core`, `scene`, `fx` thuần túy không I/O; mọi file ≤ 400 dòng, mọi hàm ≤ 40 dòng; chạy `python tools/vidkit/run_tests.py` vẫn xanh 100% ngay cả khi máy **chưa** cài `[matting]` (`FakeArtifactMatter`); không bao giờ sinh điểm ảnh mới đè lên vùng cổ vật gốc (`RGB` vùng `alpha == 255` bảo toàn nguyên vẹn).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kiến trúc DI & phụ thuộc `[matting]` sạch sẽ | Cổng + model dữ liệu hợp chuẩn `VK-49/50`, `pyproject.toml` tách riêng `[matting]`, không rò I/O vào `core`/`fx` | PRB-1, PRB-2 |
| CR-2 | Bảo toàn pixel & khả năng nghiệm thu nhanh mặt nạ | Hợp đồng quy định rõ kiểm chứng `RGB` nguyên gốc, thông số defringe (`pymatting`) và xuất ảnh đối chiếu trên nền kiểm tra | PRB-3 |
| CR-3 | Sẵn sàng thực thi cho `EPIC-024B` | `EPIC-024B` đủ `DoR-1..DoR-7` và chuyển `Readiness: Ready` không lỗi `check_docs.py` | PRB-1..PRB-3 |

## 3. Acceptance criteria
- [x] 1. Bổ sung và khóa `VK-93` vào `tools/vidkit/docs/SPEC.md` và `Docs/VOCABULARY/README.md` §4 (R-14, D-069, D-174).
- [x] 2. Cập nhật thiết kế & sơ đồ mô-đun liên quan trong `tools/vidkit/docs/` (xác định rõ `contracts/`, `models/`, `impl/`, tham số CLI, cách xử lý ngoại lệ khi thiếu `[matting]` và kế hoạch 4 tầng test `FakeArtifactMatter`) (D-069, D-075).
- [x] 3. Ghi quyết định thiết kế (nếu cần chốt giao diện mới) và điền đầy đủ bảng `DoR-1..DoR-7` cho `EPIC-024B`, nâng `EPIC-024B` lên `Readiness: Ready` (D-069).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thiết kế mô hình Ports & Adapters: (1) khai báo cổng trừu tượng `ArtifactMatter` và `CutoutReport` trong tầng biên phù hợp theo `SAD §4` (`assets` hoặc `media` — kiểm chứng chéo bằng `tests/unit/test_architecture.py` / `test_dependencies.py` ngay trong bước thiết kế); (2) cài bộ chuyển đổi `BirefnetPymattingMatter` thực hiện 2 pha tất định: ước lượng mặt nạ thô bằng mô hình cục bộ (`birefnet-general` mặc định) -> tính foreground sạch & khử ám màu viền bằng `pymatting.estimate_foreground_ml`, rồi ghi đè giữ nguyên `RGB` gốc tại vùng lõi có `alpha == 255` để bảo đảm tính toàn vẹn tư liệu bảo tàng; (3) đóng gói `rembg`, `onnxruntime`, `pymatting`, `numpy` trong `[project.optional-dependencies] matting` (lazy import kèm `ToolNotFound` / `VidkitError` hướng dẫn lệnh `pip install` cụ thể nếu thiếu); (4) cung cấp CLI `vidkit video-cutout` xuất ảnh `RGBA` thẳng + ảnh kiểm tra nền ca-rô / nền `BG-03` giúp người dùng phát hiện ngay bệ thừa hoặc lỗ khuyết trước khi vào `video-build`.
- **Rationale:** Tuân thủ tuyệt đối triết lý `Vidkit`: một nguồn quy chuẩn, tái sử dụng qua DI, thử nghiệm ngoại tuyến được mọi lúc không phụ thuộc mạng hay model ONNX.
- **Decision / authority reference:** [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-113](../../../../Docs/Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md), [D-174](../../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/SAD.md`, `tests/unit/` architecture tests | Kiểm ranh giới nhập giữa `assets`/`media`/`project` để chọn đúng vị trí cổng `ArtifactMatter` | Không phát sinh chu trình hay vi phạm hướng phụ thuộc |
| 2 | `tools/vidkit/docs/SPEC.md`, `CONTRACTS.md`, `modules/*.md`, `Docs/VOCABULARY/README.md` | Khóa đặc tả `VK-93`, cấu trúc `[matting]`, CLI `video-cutout` và kế hoạch test 4 tầng | Tài liệu thiết kế và từ điển đồng bộ |
| 3 | `Docs/Decisions/` (nếu cần chốt giao diện CLI/cấu hình) & `Docs/README.md` | Ghi quyết định thiết kế nếu có lựa chọn kiến trúc mới ngoài `D-174` | Quyết định truy vết đầy đủ |
| 4 | `EPIC-024B` (`incomplete/EPIC-024B_*.md`) & `EPIC-024/README.md`, `TRACKING.md` | Điền chi tiết `Required inputs`, từng bước, dòng kiểm tra và nâng `EPIC-024B` lên `Readiness: Ready` | `check_docs.py` xanh, `B` chạy thẳng không phải đoán |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu cấu trúc phụ thuộc hiện tại của `assets` không cho phép gọi thư viện ngoài tương tự `media`, đặt `BirefnetPymattingMatter` ở `media/impl/` (theo đúng quy tắc `SAD`: `media` là nơi bọc công cụ ngoài) và nối dây tại `project`.
- **Stop conditions:** Dừng ngay nếu phát hiện bước tiền xử lý hoặc hậu xử lý làm biến dạng pixel bên trong cổ vật (`delta_rgb != 0` tại lõi `alpha == 255`) hoặc đòi đưa file nhị phân trọng số model vào repo Git (`> 50 MiB`, `D-028`).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/SPEC.md`, `CONTRACTS.md`, `modules/*.md`, `Docs/VOCABULARY/README.md` | Thêm `VK-93` & đặc tả kỹ thuật tách nền AI |
| `Tasks/epics/EPIC-024_vidkit-artifact-ai-matting/incomplete/EPIC-024B_*.md` | Hợp đồng `Execution` đạt chuẩn `Ready` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm `VK-93` trong `SPEC.md` và `Docs/VOCABULARY/README.md` + chạy `python3 .github/scripts/check_docs.py --diff --skip-tests` | 0 lỗi trùng ID, 0 lỗi liên kết | `VK-93` trong SPEC, VOCABULARY §4, D-175, thiết kế `assets`; `check_docs.py` khi đóng | Pass |
| 2 | Đối chiếu vị trí `contracts/`, `models/`, `impl/` và test kiến trúc `vidkit` | Hợp lệ theo `VK-43`, `VK-49`, `VK-50` | `VK-93` trong SPEC, VOCABULARY §4, D-175, thiết kế `assets`; `check_docs.py` khi đóng | Pass |
| 3 | `python3 .github/scripts/status_page.py && python3 .github/scripts/check_docs.py --skip-tests` | `EPIC-024B` đạt `Readiness: Ready`, exit 0 | `VK-93` trong SPEC, VOCABULARY §4, D-175, thiết kế `assets`; `check_docs.py` khi đóng | Pass |

- **Independent review:** Không bắt buộc rà riêng thiết kế trước `B`; toàn bộ `EPIC-024` sẽ được rà soát độc lập `D-070` ở `EPIC-024C`.

## Notes (written when done)
- Thiết kế và cài đặt làm trong cùng một phiên theo yêu cầu owner (*"Làm epic ... ko ngại redesign đâu"*), nên `B` không có lần bàn giao riêng.
- Tên cổng chốt khác đề xuất ban đầu: `ArtifactMatter` ghép từ `AlphaPredictor` và `ForegroundEstimator`, đặt ở `assets` (D-175).
