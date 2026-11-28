# D-171 — Phê duyệt có điều kiện `PRO-009`: Bổ sung Remotion Motion Graphics Engine vào `vidkit` qua cầu nối PNG Sequence RGBA và triển khai Phase 1A

**Scope:** Toàn dự án ([Clarify `C1`, `C3`, `C5`, `C7`, `O2`, `O3`, `AC3`, `AC4`](../Project-Management/Initiation-phase/Clarify/Clarify.md), [Approach `R-14`, `R-18`, `R-35`, `R-40`](../Project-Management/Initiation-phase/Approach.md#7-risk-register), [SAD §2–§4](../../tools/vidkit/docs/SAD.md), [SPEC `VK-91`, `VK-92`](../../tools/vidkit/docs/SPEC.md)), [AMN-8](../Niches/AMN-8_Museum-Object-Stories/Niche.md), [AMN-13](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md), [AMN-14](../Niches/AMN-14_Everything-Explained/Niche.md)
**Date:** 2026-11-28
**Status:** Accepted (Conditionally approved — thực thi Phase 1A trước)
**Decided by:** The owner (`Nathan Tran`) qua `OWNER APPROVAL — PRO-009` trong chat ngày `2026-11-28`
**Relates to / Extends:** [D-067](D-067_video-toolkit-vidkit-python.md), [D-076](D-076_vidkit-no-hard-assumptions.md), [D-077](D-077_vidkit-niche-packs.md), [D-116](D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-141](D-141_three-process-8-layer-documentary-system.md), [D-154](D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md), [D-155](D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md), [D-170](D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md), [PRO-009](../../Tasks/proposal/PRO-009.md)

---

## 1. Bối cảnh & Vấn đề

Qua thực tế dựng bản đồ Con đường Tơ lụa của `VP-022_en` (`AMN-8`) và rà soát độc lập ngày `2026-11-28`, bộ vẽ raster `PIL.ImageDraw` + OpenCV trong `vidkit` bộc lộ trần kỹ thuật rõ rệt khi thể hiện bản đồ lịch sử giàu chi tiết và đồ họa giải thích: thiếu khử răng cưa vector sub-pixel, không có bộ lọc ánh sáng/quầng chuyển sắc đa tầng, không uốn chữ cong dọc sông/biển, thiếu lớp thủy văn/địa hình DEM thật, và tốn nhiều công lập trình thủ công cho từng bố cục mới. Đồng thời, đường nạp `FX-17` hiện hữu cắt `.mp4` sang `.jpg` (`RGB`) làm suy hao nét chữ mảnh và mất kênh `RGBA`.

---

## 2. Các phương án đã cân nhắc

| Phương án | Tóm tắt | Đánh giá đối chiếu `Clarify` & `Approach` |
| :--- | :--- | :--- |
| **OPT-A — Chỉ vá thêm DEM + Cairo/Skia trong Python** | Giữ thuần Python, thay Pillow bằng `pycairo`/`skia-python` cho bản đồ. | Khắc phục được răng cưa nhưng không có môi trường xem trực tiếp theo timeline, thiếu hệ sinh thái bản đồ D3-geo/WebGL và tốn giờ code thủ công (`R-18`, `R-40`). |
| **OPT-B — Tách Remotion thành dự án độc lập ngoài `vidkit`** | Dựng clip rời bên ngoài rồi chép tay vào thư mục từng video. | Gây phân mảnh quy trình, nhân đôi cấu hình màu/font ngoài `pack.json`, làm mù bộ kiểm tĩnh `qa` của `vidkit` và khó lặp lại (`AC3`). |
| **OPT-C — Tích hợp Remotion làm Infrastructure Adapter bổ trợ bên trong `vidkit` qua cầu nối `PNG Sequence RGBA` *(Được chọn)*** | Giữ nguyên 100% đường ống `vidkit` (voice, `-14 LUFS`, SRT, `qa` lint, `pack.json`); nhúng `tools/vidkit/remotion/` sau cổng trừu tượng độc lập renderer, xuất chuỗi `PNG` không suy hao có cache định danh nội dung, kiểm chứng từng giai đoạn nhỏ bắt đầu từ **Phase 1A (`AMN-8 SC-2`)**. | Thỏa mãn đồng thời chất lượng thị giác cao, một nguồn sự thật `pack.json` (`D-077`), kiểm lỗi tĩnh `qa`, giấy phép miễn phí hợp lệ ([SRC-513](../README.md#7-source-register)) và nguyên tắc *Smallest end-to-end first*. |

---

## 3. Quyết định Chính thức của Owner (`2026-11-28`)

Owner phê duyệt có điều kiện [PRO-009](../../Tasks/proposal/PRO-009.md) với nguyên văn các yêu cầu ràng buộc:
1. **Phạm vi phê duyệt:** Chấp thuận có điều kiện Remotion (React + TypeScript + SVG/CSS + D3-geo, ghim cứng phiên bản trên Node.js cục bộ) làm bộ dựng đồ họa động bổ trợ bên trong `vidkit` (mở rộng danh sách công cụ ngoài của [SAD.md §2–§3](../../tools/vidkit/docs/SAD.md) bên cạnh `ffmpeg`/`ffprobe` và Playwright ở `D-155`). **Không thay thế pipeline sản xuất 8 tầng (`D-141`), không di chuyển ồ ạt các `FX-nn` cũ, không mở lại các video đã hoàn thành.**
2. **Mười yêu cầu kỹ thuật bắt buộc:** (1) Chuỗi `PNG Sequence` làm định dạng trung gian không suy hao mặc định; (2) Bảo toàn `RGBA` và ghép alpha chuẩn xuyên suốt `vidkit`; (3) Hợp đồng cầu nối độc lập với renderer (`fps`, độ phân giải, chỉ số khung, thời lượng, `alpha`, không gian màu, tài sản); (4) Giữ tương thích ngược 100% cho `FX-17` hiện có; (5) `pack.json` là nguồn sự thật duy nhất cho token thiết kế; (6) Nạp phông và tài sản cục bộ ngoại tuyến; (7) Kiểm tra lược đồ đầu vào tường minh, dừng sớm khi dữ liệu lỗi; (8) Bảo toàn siêu dữ liệu `map` và xuất hộp bao thực tế (`layout_boxes`) cho `qa` lint; (9) Bộ nhớ đệm định danh theo nội dung kèm phiên bản component và dọn cache; (10) Hỗ trợ xem nhanh 1 khung tĩnh (`still`) và bản nháp (`draft`) trước khi dựng `1080p`.
3. **Lộ trình phân kỳ nghiêm ngặt:** Thực thi ngay **Phase 1A** (`Minimal Remotion Core` + cầu nối `PNG Sequence` + `HistoricalMap` + dựng lại & cải tiến `AMN-8 SC-2`). Chỉ mở **Phase 1B** (`AMN-13`), **Phase 1C** (`AMN-14`) và **Phase 2** (`MapLibre GL`, `Three.js`) sau khi nghiệm thu bằng số đo thực tế; tuyệt đối không cài sớm thư viện của Phase 2 hay các bộ dựng tương lai (`Blender`, `Motion Canvas`).
4. **Kiểm chứng điều kiện nền trước khi cài đặt:**
   - **Ngân sách thời gian (`Clarify C3`):** Đã đối chiếu [D-170](D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md) (`35 giờ/tuần` tổng công suất toàn các kênh); Phase 1A phải đo thời gian dựng và công bảo trì thực tế để không làm tăng rủi ro `R-18`, `R-35`, `R-40` và giả định `A33`.
   - **Giấy phép (`Clarify C2`, `C7`):** Remotion Free License ([SRC-513](../README.md#7-source-register), kiểm tra `2026-11-28`) miễn phí 100% cho cá nhân và tổ chức `≤ 3` người kể cả kênh YouTube thương mại bật kiếm tiền, không watermark; `React` (MIT), `d3-geo` (ISC), `TypeScript` (Apache-2.0) và dữ liệu `Natural Earth` (Public Domain) đều miễn phí và hợp lệ.
   - **Tương thích máy cục bộ (`SRC-418`):** Đã xác nhận `Node.js v26.13.1`, `npm.cmd 11.20.0`, Windows 16 GB RAM, RTX 3060 12 GB VRAM, FFmpeg 9.0.2 (`h264_nvenc`).

---

## 4. Đánh giá lại Rủi ro & Giả định (`Post-Decision Re-evaluation`)

- **`Clarify.md` (`C1, C2, C3, C5, C7, O2, O3, AC3, AC4`):** Không đổi phạm vi hay tiêu chí nghiệm thu dự án; củng cố `O2`/`AC3` (quy trình lặp lại bằng dữ liệu JSON) và `C1`/`C5` (mọi cảnh PoC dùng tư liệu thật đã xác minh và giữ dòng nguồn/nhãn bản đồ theo luật ngách).
- **`Approach.md` (`R-14`, `R-18`, `R-35`, `R-40`) & `A33`:** Giảm rủi ro `R-14` (video giống trình chiếu tĩnh) nhờ đồ họa chuyển động tất định giàu thông tin; kiểm soát `R-18`, `R-35`, `R-40` và `A33` bằng cơ chế cache định danh nội dung + tái sử dụng component liên ngách + đo giờ thật ngay ở Phase 1A.
