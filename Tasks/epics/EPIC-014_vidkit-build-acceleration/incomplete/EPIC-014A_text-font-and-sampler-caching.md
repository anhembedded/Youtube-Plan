# EPIC-014A — Đệm phông chữ, lớp chữ tĩnh, hộp bao làm mờ `GaussianBlur` và mở rộng bộ đệm `PaddedLanczosSampler`

**Status:** 🔵 Planned
**Source:** Owner, chat 2026-11-15: *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🟢 — chỉ thêm bộ nhớ đệm cho các phép tính thuần và thu hẹp vùng làm mờ về hộp bao chữ; chặn bằng các ảnh vàng hiện có
**Size:** M — mã trong `assets`, `core`, `fx` cùng test bốn tầng và cập nhật tài liệu mô-đun
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Trong một cảnh video 30 khung/giây, dòng ghi nguồn (`SourceLineLayer`), tiêu đề (`TextLayer`) và từng câu phụ đề (`SubtitleLayer`) giữ nguyên nội dung chữ qua hàng chục đến hàng trăm khung hình liên tiếp. Hiện tại, ở mỗi khung hình `t`:
- `FileFontSource.load` (`tools/vidkit/vidkit/assets/impl/file_font_source.py`) quét lại đường dẫn trên đĩa và đọc lại tệp `.ttf` để tạo mới đối tượng phông chữ.
- `SourceLineLayer._ink`, `TextLayer._ink` và `SubtitleLayer._render` tạo mới các ảnh RGBA toàn khung `1080 × 1920`, đo lại dòng và chạy bộ lọc làm mờ bóng chữ trên toàn bộ hơn 2 triệu điểm ảnh của khung (`tools/vidkit/vidkit/core/impl/pillow_text.py`), dù vùng chữ chỉ chiếm một dải nhỏ.
- `PaddedLanczosSampler` (`tools/vidkit/vidkit/core/impl/padded_lanczos_sampler.py`) đặt `max_cached = 4`, nên khi một cảnh có từ hai ảnh trở lên (`FX-06`, `FX-16`), các bản đệm `flat`, `reduced`, `padded` tự đẩy nhau ra khỏi bộ đệm ngay trong cùng một khung hình.

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), `tools/vidkit/docs/SPEC.md`, `tools/vidkit/docs/SAD.md`, `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phông chữ bị đọc lại từ đĩa và khởi tạo mới ở mọi khung hình và mọi lớp chữ | Bộ nạp phông không giữ lại các cỡ chữ đã nạp trong phiên dựng | C3, O3, D-116 |
| PRB-2 | Các lớp chữ không đổi nội dung và bóng mờ chữ bị vẽ lại và làm mờ trên toàn bộ diện tích khung hình ở mỗi khung `t` | Chưa tách phần ảnh chữ tĩnh khỏi độ mờ theo thời gian và chưa giới hạn vùng làm mờ quanh hộp chữ | C3, O3, D-116 |
| PRB-3 | Bộ đệm ảnh trung gian của bộ lấy mẫu bị tràn khi cảnh có nhiều hơn một bức ảnh | Giới hạn bốn mục đệm không đủ cho cả bản làm phẳng, bản thu nhỏ và bản đệm viền của hai ảnh cùng lúc | C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bảo toàn tuyệt đối kết quả hình ảnh | 0 điểm ảnh khác trên các ảnh vàng hiện có và bài kiểm hồi quy VK-30 | PRB-1, PRB-2, PRB-3 |
| CR-2 | Giảm thời gian dựng một khung hình có chữ, thẻ và hai ảnh | Thời gian trung bình mỗi khung hình (`ms/frame`) giảm đo được trên cả Linux và Windows mà không cần GPU rời | PRB-1, PRB-2, PRB-3 |

## 3. Acceptance criteria
- [ ] 1. `FileFontSource.load(size, bold)` giữ lại phông chữ đã nạp theo khóa `(size, bold)` trong thể hiện của nó để không đọc lại tệp `.ttf` ở mỗi khung hình; có test chứng minh cùng một khóa trả về phông đã nạp (VK-18). (C3, O3, D-116)
- [ ] 2. `SourceLineLayer`, `TextLayer` và `SubtitleLayer` không vẽ lại mặt chữ và bóng mờ ở mỗi khung hình khi nội dung chữ và kích thước khung không đổi; phép làm mờ bóng chữ chỉ tính trên vùng hộp chữ (cộng lề bán kính làm mờ) thay vì cả khung `1080 × 1920`, nhưng kết quả ghép lên khung trùng khít từng điểm ảnh (VK-01, VK-05). (C3, O3, D-116)
- [ ] 3. `PaddedLanczosSampler` nâng mặc định `max_cached` lên ít nhất `16` để một cảnh hai ảnh (`FX-06`, `FX-16`) giữ đủ các bản `flat`, `reduced` và `padded` suốt cảnh mà không phải tạo lại ở mỗi khung hình (VK-01, VK-07). (C3, O3, D-116)
- [ ] 4. Bốn tầng test của `tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` chạy xanh; tài liệu mô-đun (`assets.md`, `core.md`, `fx.md`) cập nhật cùng commit (D-075). (C3, O3, D-116)

## 4. Approach
Thực hiện thuần bằng thư viện chuẩn và `Pillow` hiện có (Tầng 1 của [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)), đảm bảo chạy giống hệt nhau trên Linux và Windows không cần card đồ họa rời. Giữ mọi trạng thái đệm bên trong thể hiện của lớp (không tạo biến toàn cục cấp mô-đun để tuân thủ `VK-44`).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/assets/impl/file_font_source.py` | Đệm đối tượng phông chữ theo `(size, bold)` |
| `tools/vidkit/vidkit/core/impl/pillow_text.py`, `tools/vidkit/vidkit/fx/impl/` | Làm mờ trên vùng hộp bao và đệm lớp chữ tĩnh |
| `tools/vidkit/vidkit/core/impl/padded_lanczos_sampler.py` | Mở rộng `max_cached` |
| `tools/vidkit/tests/`, `tools/vidkit/docs/modules/` | Test đơn vị/mô-đun và cập nhật tài liệu thiết kế |

## 6. Verification
Chạy `python3 tools/vidkit/run_tests.py` (bốn tầng test xanh, ảnh vàng không đổi) và `python3 .github/scripts/check_docs.py`; đo thời gian dựng trước và sau trên cảnh mẫu. Not done.

## Resume
Chưa bắt đầu. Việc đầu: đọc `assets.md`, `core.md`, `fx.md`, viết test cho bộ đệm phông và bộ đệm chữ/sampler, rồi cài đặt.
