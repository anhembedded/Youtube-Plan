# D-176 — `vidkit`: một hồ sơ dựng cho `preview`, pha dựng chuyển động riêng, đệm theo dung lượng, `angle` chỉ tự bật cho bản nháp

**Scope:** [EPIC-025](../../Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** trợ lý, trong phạm vi epic đã duyệt; the owner asked for 480p at 10 fps and allowed a redesign (chat, 2026-11-29) Owner duyệt ngày 2026-11-29: *"Duyệt và push"* ([SRC-520](../README.md#7-source-register)).

## 1. Context
Epic giả định 116 ms mỗi khung của `VP-022_en` là chi phí ghép hình, và đề xuất giới hạn đệm theo số mục cùng `gl="angle"` mặc định. Đo ngày 2026-11-29 trên máy owner (RTX 3060, 12 luồng, 15,4 GiB RAM) cho thấy khác:
- ✅ Fact: 28 chuỗi Remotion dựng trong lần dựng 1.712 giây cộng lại 1.118 giây theo `render-metrics.json` (chưa gồm khởi động `node`), dựng lười và lần lượt bên trong vòng khung.
- ✅ Fact: `build/motion_cache` có 64 mục, 39,7 GiB; một chuỗi 1080p từ vài trăm MiB.
- ✅ Fact: ghép một khung 1080p đơn luồng gồm đọc PNG khoảng 33 ms, lấy mẫu 1:1 khoảng 26 ms (cho ra đúng byte nguồn), ghi canvas và đổi RGB khoảng 16 ms.
- ✅ Fact: `angle` so với `null` (30 đến 45 khung, mỗi loại đo hai lần trở xuống): `ArtifactHeroShowcase` và `TwoObjectComparison` nhanh hơn khoảng 21 đến 25% ở thời gian dựng (hai lần đo); `HistoricalMap` dao động hai chiều; người cài đặt đo một khung mỗi thành phần ở ba thành phần: khoảng 60% đến 63% điểm ảnh khác nhau, dưới 0,4% khác quá 8 mức; người rà độc lập đo năm khung: 72% đến 87% khác nhau, tới 0,69% khác quá 8 mức, lệch lớn nhất 91 mức. Hai cách đo chọn khung khác nhau; cả hai cho thấy `angle` đổi điểm ảnh.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Làm đúng chữ của epic (đệm `max(64, 2×số clip)`, `angle` mặc định mọi mức, tối ưu compositor là trọng tâm) | Ít thay đổi | Đệm có thể vượt 40 GiB; `final` đổi điểm ảnh, trái bất biến của chính epic | Số đo ở §1 |
| B. Thiết kế lại theo số đo | Giữ `final` không đổi, đệm có trần, thời gian từng pha nhìn thấy được | Nhiều tệp hơn | Số đo ở §1 |

## 3. Decision
Chọn B:
1. `RenderProfile` là nơi duy nhất đổi `--quality` và `--draft-scale` thành khổ, fps, hậu tố và quyền ghi manifest.
2. Pha `motion render` riêng, lần lượt, trước khi mở tiến trình dựng khung.
3. Đệm dọn một lần theo dung lượng (mặc định 20 GiB), chỉ do `video-build` cả video `sample`/`final`, ghim chuỗi đang dùng và giữ chuỗi dùng trong một giờ gần nhất; bỏ giới hạn theo số mục. Khi `angle` lỗi, khung `null` được lưu dưới khóa `null`.
4. `--gl auto`: `angle` chỉ cho `preview` trên Windows và macOS; `sample` và `final` giữ `null`. Muốn nhanh hơn ở `final` thì đặt `--gl angle`. Đổi mặc định này là việc owner quyết sau khi xem ảnh.
5. Đường tắt FX-17 chỉ khi đúng byte; không viết lại compositor.
6. Va chạm nhãn bản đồ là `warning` vì hộp bao là ước lượng.

## 3a. Phạm vi và hoàn tác
Không đổi điểm ảnh của `final`, không đổi nội dung `AMN-8`; hai lớp giá trị mới được thêm vào danh sách ngoại lệ `VK-49`, owner đã đồng ý ([SRC-520](../README.md#7-source-register)). Không tốn tiền, không đăng gì, không dùng tư liệu mới; hoàn tác bằng git.

## 4. Consequences
Thêm `VK-94` đến `VK-97` vào [SPEC](../../tools/vidkit/docs/SPEC.md). Khóa đệm chuyển động đổi nên lần dựng đầu sau thay đổi dựng lại mọi chuỗi.
