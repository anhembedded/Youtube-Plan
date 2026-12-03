# TASK-018 — Tinh chỉnh craft hình và âm ở Tầng 6

**Status:** ✅ Done (2026-11-27)
**Task type:** Design
**Reasoning demand:** High — giữ tương thích mẫu, công cụ và ranh giới chứng cứ
**Readiness:** Ready — Owner đã chỉ định phạm vi và ca đối chiếu
**Priority:** P1
**Board:** Dùng mạch hình và âm theo ý đồ ngách, xác minh tài sản, preview và bàn giao.
**Source:** “WORKFLOW-06 VISUAL & SONIC CRAFT REFINEMENT”, 2026-11-27
**Risk:** 🟡 — khung đủ tệp vẫn cần đối chiếu nguồn và xem nội dung
**Size:** M — workflow, mẫu, công cụ và ca đối chiếu

## 1. Context and problem

Layer 6 cần theo ý đồ phim đã duyệt qua Tầng 3–5. Các quy tắc cũ bắt mọi bản đồ chuyển động, cấm dãy thẻ chữ và diễn giải ảnh tĩnh như lỗi thiếu giá trị. Một số mẫu coi số đỉnh giọng là phép kiểm độ rõ.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Phiên bản |
| :--- | :--- | :--- | :--- |
| Chỉ đạo Owner | Toàn văn | Authoritative | 2026-11-27 |
| [WORKFLOW_06](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md), D-165, D-167, D-168 | Kiến trúc và bàn giao | Authoritative | Trước thay đổi `6707c5a4` |
| Persian Art, Strategic Hamlet Program 1–3, Chạy rô-đai | Hiện vật, motif, điều tra và giải thích cơ chế | Reference | Hồ sơ trong repo |

### 1.4 Scope

- **In-scope:** Layer 6, mẫu, hướng dẫn, bộ sinh trang HTML, trình sàng lọc, `map-journey` và các điểm bàn giao phụ thuộc.
- **Out-of-scope:** Chỉnh kịch bản, video đã duyệt, album preview sản xuất hay bản đã đăng.
- **Invariants to preserve:** Mười trường, nhãn chức năng, T1–T7 và RED-04, mã tài sản, bốn lớp âm, mười tiêu chí QG-6, trang review và QG-6 → QG-7 → HG-2.

## 3. Acceptance criteria

- [x] 1. Mẫu và workflow thống nhất quyền sáng tạo, mục đích, tính liên tục, hình thức chữ/bản đồ và cách kiểm nguồn. (D-169)
- [x] 2. Thống nhất âm, timing, trạng thái phụ thuộc và bàn giao qua QG-6, QG-7 và HG-2. (D-165, D-168, D-169)
- [x] 3. Giữ định dạng parser, mã, danh mục và deliverable. Kiểm ca tấm bản đồ tĩnh có nội dung và tấm trống. (D-169, VK-28)
- [x] 4. Kiểm hồi quy tài liệu, khung và clip có sẵn, ghi rõ phạm vi xác minh thực tế. (D-169)

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | So workflow và template | Cùng 10 hàng tiêu chí, schema và mã quy tắc | Tất cả hàng giống nội dung, giữ T1–T7 và mười trường. | Pass |
| 2 | Ca thử HTML và tín hiệu craft | Mốc lời VI, khung không lời, phụ thuộc và thứ tự | Thử hai dạng FALLBACK, riêng nhãn fallback/placeholder, thiếu khung lỗi ở chế độ kiểm, ghép đúng ID khi có S03 và S30, hiển thị thứ tự theo thời gian. CR-11 chỉ cảnh báo để xem trong chặng. | Pass |
| 3 | `init_video.py`, lint và dựng tấm `map-journey` | Cùng hồ sơ sinh và mã lint. Tấm có mục đích qua lint, tấm trống vẫn bị bắt. | Sinh Long/Short với EN/VI. Dựng một hình `map-journey` tĩnh đủ tiêu đề và hai nhãn, xem trực tiếp. Ca hồi quy VK-28, kiểm ranh giới 3 giây cùng 50 phép kiểm tập trung kiểm qua vòng hai. | Pass |
| 4 | Sinh lại HTML ra thư mục tạm và đối chiếu file | Đọc bốn bộ hình đã có, ghi riêng dự án mới ở mức blueprint | 77 + 70 + 56 + 62 = 265 shot có tệp khung, 0 tệp nguồn đã khai bị thiếu trong bốn ca. Stock cũng cho 0 mã thiếu chưa khai. Đối chiếu khung chọn lọc và mẫu theo thời gian từ hai MP4. | Pass trong phạm vi bên dưới |

- **Independent review:** Agent đọc ngữ cảnh riêng kiểm phần Vidkit. Vòng 1 thấy lỗi truy vết hồi quy, tên vị trí rỗng và thiếu ca khóa nhánh subtitle. Đã bổ sung. Vòng 2 đạt 50 test tập trung và 11 ca đối chiếu trực tiếp. Không còn lỗi cần sửa trong phạm vi map lint.

### Đối chiếu ca sản xuất

| Ca | Kết quả đối chiếu | Phạm vi |
| :--- | :--- | :--- |
| Persian Art | S63–S66 đi từ ảnh tư liệu về mô hình đàn gỗ, sơ đồ bộ phận và thẻ `DEPICTED/SURVIVING` tới khung so sánh với phù điêu. Khuôn hình và khoảng giữ giúp xem cấu tạo. | Trang đủ 77/77. Các mẫu khung theo thứ tự lấy từ MP4 đo được 84,0 s, chỉ có luồng hình. Nhãn bản phục chế Meiji được cập nhật ở storyboard sau clip tham chiếu, nên clip chưa xác nhận nhãn mới. |
| Strategic Hamlet Program Ep. 1 | Hồ sơ mở và trở lại ruộng/hào. S01–S03 của trang kiểm hiện hiển thị cùng đồ họa minh họa cho việc quan sát đường ranh. Trạng thái hồ sơ về quyền ảnh không suy ra từ số khung. | 70/70 tệp khung. Chỉ kiểm storyboard và khung mẫu. |
| The Fence Around the Village | Cổng, người ở sau dây thép, đường giữa ruộng và trở lại ranh nhà/ruộng kết nối không gian và hệ quả. Có 19 shot mang khai báo spec. | 56/56 tệp khung. Chỉ kiểm storyboard và khung mẫu, không suy ra 19 phụ thuộc đã đóng. |
| Who Controlled the Village? | Từ cổng tới đối chiếu số liệu, cảnh đời sống minh họa, điểm giữ ở mắt lưới và tài liệu kết luận. Khung chọn lọc cho thấy nhãn minh họa và sự trở lại motif. | 62/62 tệp khung. MP4 đoạn điều tra đo 72,73 s, có audio. Cửa mở và kết xem ở khung riêng. |
| Chạy rô-đai | Blueprint đã duyệt nối sơ đồ piston, xéc-măng và bề mặt xi-lanh với từng quyết định sử dụng. Animation được chọn để làm rõ cơ chế. | Đối chiếu Blueprint, Beat Sheet và ảnh tham khảo. Storyboard còn ba hàng mẫu và chưa có preview. Chế độ kiểm khung báo đúng 0/3 và hai tên tệp mẫu thiếu. |

### Giới hạn

Đã xem khung chọn lọc và chuỗi mẫu trích theo thời gian. Chưa nghe bản phối, xác minh đồng bộ audio hoặc kiểm giao diện trên điện thoại thật. Các ca là tham chiếu tương thích của workflow, không phải cấp lại QG-6 hay kiểm bản đã đăng. Bản gốc sản xuất không thay đổi.

Bộ Vidkit đủ bốn mức đã chạy. Unit 293/294, module 624 đạt / 628 (2 lỗi, 2 bỏ qua theo bộ kiểm), integration 42/43, regression 43/46. Cả bảy ca đỏ tái hiện trên mã trước thay đổi với cùng kho tư liệu, gồm sampler, baseline phối nhạc/gói AMN-8, phụ đề cũ VP-021_en và ba ca ảnh chuẩn. Kiểm tài liệu toàn repo còn sáu dòng liên kết MP4 vắng ở ba hồ sơ cũ. Kiểm tài liệu thay đổi và 10 test kiểm tài liệu đạt.
