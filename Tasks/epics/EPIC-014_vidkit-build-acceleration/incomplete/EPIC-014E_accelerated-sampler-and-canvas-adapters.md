# EPIC-014E — Bộ thích ứng lấy mẫu và ghép lớp tăng tốc (`numpy` / `opencv-python-headless` / GPU) kèm đường lùi tự động về `Pillow`

**Status:** 🔵 Planned
**Source:** Owner, chat 2026-11-15: *"tui bỏ ràng buộc này luôn 'ràng buộc kiến trúc (chỉ dùng Python chuẩn + Pillow + FFmpeg, không cài gói bên thứ ba)'"*, *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🔴 — thay đổi cách tính nội suy điểm ảnh và pha trộn khung có thể tạo sai lệch làm tròn 1–2 mức màu (trên 255) so với `Pillow`; chặn bằng bộ test hợp đồng (`VK-47`), dung sai ảnh vàng (`VK-12`, `VK-29`) và giữ nguyên bộ cài đặt `Pillow` làm đường lùi
**Size:** L — cài đặt bộ thích ứng mới trong `core`, nối dây tại `project`, kiểm thử hợp đồng bốn tầng và cập nhật tài liệu
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-014A](../completed/EPIC-014A_text-font-and-sampler-caching.md), [EPIC-014C](../completed/EPIC-014C_shared-memory-and-worker-sizing.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi owner gỡ bỏ giới hạn không dùng gói bên thứ ba ([D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)), các phép toán tốn nhiều thời gian CPU nhất trong mỗi khung hình `1080 × 1920` (hoặc `1920 × 1080`) là:
1. Cắt và phóng to ảnh nguồn độ phân giải cao theo tọa độ thực (`ImageSampler.sample`).
2. Pha trộn hai khung hình trong chuyển cảnh (`FrameBlender.blend`, `Wipe`, `SoftOpen`, `Crossfade`).
3. Ghép lớp có độ trong suốt (`Canvas.composite`) và tạo mặt nạ làm tối ngoài vùng chọn (`Spotlight`, `Loupe`).

Máy của owner đã cài sẵn `numpy 2.5.4` và có cả CPU AVX2 lẫn GPU RTX 3060 12 GB VRAM. Nhờ thiết kế cổng trừu tượng (`ImageSampler`, `FrameBlender`, `Canvas`) tiêm từ gốc ghép nối `project` ([D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md)), ta có thể bổ sung các bộ cài đặt (`impl/`) tăng tốc bằng thư viện bên thứ ba mà không chạm tới logic của `scene` hay `niche`, đồng thời **tự động lùi về `PaddedLanczosSampler`, `PillowFrameBlender`, `PillowCanvas`** nếu máy chưa cài thư viện tùy chọn hoặc chạy ở chế độ chuẩn.

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), `tools/vidkit/docs/modules/core.md`, `tools/vidkit/docs/CONTRACTS.md`, `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phép cắt phóng ảnh độ phân giải cao và pha trộn hai khung hình toàn màn hình chạy chậm khi chỉ dùng bộ cài đặt đơn luồng mặc định | Chưa có bộ thích ứng khai thác tính toán mảng vector hóa / SIMD đa luồng hoặc GPU cho các cổng của `core` | C3, O3, D-116 |
| PRB-2 | Phụ thuộc cứng vào thư viện đồ họa ngoài hoặc GPU sẽ làm bộ công cụ không chạy được trên môi trường tối giản | Thiếu cơ chế phát hiện thư viện lúc khởi tạo ở gốc ghép nối để lùi về bộ cài đặt `Pillow` | C1, C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Mọi bộ cài đặt mới thỏa mãn đầy đủ hợp đồng Liskov (`VK-47`) và tính tất định (`VK-01`) | Tự động được tìm thấy và vượt qua toàn bộ các bài test hợp đồng của `ImageSampler`, `FrameBlender`, `Canvas` với sai số màu trung bình trong ngưỡng dung sai (`VK-12`) | PRB-1 |
| CR-2 | Chạy được trên cả môi trường có và không có thư viện mở rộng / GPU | Khi thư viện tùy chọn vắng mặt (giả lập trong test), gốc ghép nối `project` tự chọn bộ cài đặt `Pillow` và chạy xanh toàn bộ bốn tầng test | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Có bộ cài đặt tăng tốc cho ít nhất `ImageSampler` và `FrameBlender` (dùng mảng vector hóa `numpy` / `opencv-python-headless` hoặc GPU khi có sẵn), giữ nguyên tính tất định (`VK-01`: cùng đầu vào luôn cho ra cùng điểm ảnh) và vượt qua bộ test hợp đồng tự động (`VK-47`). (C3, O3, D-116)
- [ ] 2. Chỉ mô-đun `project` (hoặc bộ khởi tạo được tiêm từ `project`) chọn giữa bộ cài đặt tăng tốc và bộ cài đặt `Pillow` thuần chuẩn; khi môi trường không có gói tùy chọn hoặc không có card đồ họa rời, hệ thống **tự động lùi về `PaddedLanczosSampler` và `PillowFrameBlender`** mà không lỗi (VK-44). (C1, C3, O3, D-116)
- [ ] 3. Bốn tầng test của `tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` chạy xanh; cập nhật `core.md`, `project.md`, `SPEC.md` và `Vocabulary` (nếu có tên lớp mới) cùng commit. (C3, O3, D-116)

## 4. Approach
Viết các lớp `impl/` mới bên cạnh các lớp `Pillow` hiện có (không xóa `PaddedLanczosSampler`, `PillowFrameBlender`, `PillowCanvas` để luôn giữ đường lùi chuẩn và giữ nguyên ảnh vàng khi cần). Kiểm tra sự có mặt của thư viện tùy chọn tại `project` và cung cấp hàm chọn bộ thích ứng có kiểm thử đơn vị cho cả hai nhánh (có và không có thư viện/GPU).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/impl/` | Các lớp cài đặt tăng tốc cho `ImageSampler` / `FrameBlender` |
| `tools/vidkit/vidkit/project/impl/` | Chọn bộ thích ứng tăng tốc kèm đường lùi tự động về `Pillow` |
| `tools/vidkit/tests/`, `tools/vidkit/docs/` | Test hợp đồng, test đường lùi và cập nhật tài liệu thiết kế |

## 6. Verification
Chạy `python3 tools/vidkit/run_tests.py` (kiểm tra cả nhánh tăng tốc và nhánh lùi về `Pillow`) và `python3 .github/scripts/check_docs.py`. Not done.

## Resume
Chưa bắt đầu. Phụ thuộc `EPIC-014A` và `EPIC-014C`. Việc đầu: đọc `core.md`, viết test hợp đồng và test đường lùi, rồi cài đặt.
