# Đặc tả ba clip bản đồ 3D (Earth Studio) — pilot video số 01

- **Version:** 0.1, 2026-11-03 | **Thuộc:** [Pilot brief](Pilot-Brief.md) PB-9, PB-10 và [S-3 §1](S3_pilot-map-visual.md) | **Task:** [EPIC-001C3](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C3_pilot-map-visual.md)
- **Tình trạng:** thiết kế, chưa ai chạy thử. **Cập nhật 2026-11-03 ([D-009](../../../Decisions/D-009_pilot-visuals-data-graphics-first.md)): owner chỉ làm CAM-1; CAM-2 và CAM-3 là tùy chọn, phần còn lại dùng [đồ họa dữ liệu](../../../Assets/Graphics/README.md).** Mọi tham số camera là **giá trị thiết kế**, không phải số đo. Toạ độ các điểm là **ước lượng suy ra từ ảnh bản đồ tuyến** (SRC-53) và cần kiểm lại bằng mắt và độ cao mặt đất.

## At a glance

| Mục | Nội dung |
| :--- | :--- |
| Mục đích | Cho owner một bản đủ chi tiết để dựng ba clip bản đồ mà không phải tự nghĩ góc máy |
| Không làm | Không tạo clip; không bảo đảm toạ độ chính xác |
| Giới hạn | Toạ độ CP có sai số khoảng 2 km (xem §2); chưa biết nút nào của giao diện tiếng Việt làm gì ngoài những nút trong ảnh chụp |
| Xong khi | Ba clip xuất bằng kết xuất đám mây, có logo và dòng ghi nguồn trong suốt clip, owner ghi số phút |
| Chờ | Owner làm; kiểm tra toạ độ bằng độ cao mặt đất |

## 1. Chung cho cả ba clip

| Mục | Giá trị | Ghi chú |
| :--- | :--- | :--- |
| Độ phân giải, nhịp hình | 1920x1080, 30 khung hình mỗi giây | Đề xuất ở S-3; chưa kiểm tra giao diện |
| Cách xuất | Kết xuất trên đám mây, H.264 (.mp4) | Owner đã thử một clip "Test" theo cách này, có logo Google |
| Ghi nguồn | Giữ logo Google và dòng ghi nguồn dữ liệu trong suốt clip | SRC-28, SRC-55; owner kiểm lại dòng ghi nguồn sau khi xuất |
| Mục đích sử dụng | Video giải trí hoặc giáo dục, không quảng bá sản phẩm | SRC-28 |
| Thời gian làm | Mục tiêu 45 phút cho cả ba (chưa đo) | Owner bấm giờ, ghi vào S-4 |
| Chuyển động | Mượt: bắt đầu và kết thúc chậm dần (ease in/out) | Thiết kế; tránh góc cua gấp |

## 2. Địa điểm và vị trí các điểm trên tuyến

**Điểm gốc (đã có nguồn):** thôn Long Loan, khoảng **36,894°B 104,321°Đ** (SRC-52; Plus Code `V8VC+F78`).

**Các điểm khác (Assumption A7):** mình đọc vị trí các điểm trên ảnh bản đồ tuyến (SRC-53), dùng thước 3 km trong ảnh để quy ra km, giả định **phía bắc ở trên** và điểm xuất phát nằm ở điểm gốc trên. Bảng cho độ lệch so với xuất phát và toạ độ suy ra. **Sai số khoảng 2 km**; dùng để bay tới đúng vùng rồi dò, không dùng làm toạ độ chính xác.

| Điểm | Km trên tuyến, độ cao (F-58) | Lệch (Đông, Bắc) km | Toạ độ suy ra |
| :--- | :--- | :--- | :--- |
| Xuất phát | 0 km, 1.595 m | (0,0; 0,0) | 36,894; 104,321 |
| CP1 và CP9 (cùng vị trí) | 13 km và 91,5 km, 1.589 m | (−3,5; +3,2) | 36,923; 104,282 |
| CP2 | 24 km, 1.347 m | (0,0; +10,4) | 36,988; 104,321 |
| **CP3** | **32,5 km, 2.230 m** | **(−4,4; +14,1)** | **37,021; 104,272** |
| CP4 | 38 km, 1.932 m | (−7,0; +16,9) | 37,046; 104,242 |
| Đích | 96,07 km, 1.358 m | (−0,9; +1,7) | 36,909; 104,311 |

**Điểm neo có nguồn (mới, 2026-11-03):** Wikipedia ghi toạ độ vụ việc là **36,995°B 104,2886°Đ** tại đồi Mễ Gia Sơn (F-60, SRC-44). Điểm này cách trung điểm đoạn CP2 đến CP3 (theo ước lượng ở bảng trên) khoảng **1,3 km**, và nằm giữa hai điểm đó đúng như bản đồ tuyến (đoạn "Accident"). Vậy ước lượng ở trên khớp một nguồn độc lập ở mức vài km, và hướng bắc ở trên là hợp lý. Vẫn chỉ là nguồn thứ cấp.

**Khi không có toạ độ chính xác, làm thế nào (xếp theo độ tin cậy):**
1. **Dùng điểm neo có nguồn làm tâm cho CAM-3** (36,995; 104,2886) thay vì ghim CP. Bay quanh vùng đó, vẫn đúng với đoạn CP2 đến CP3.
2. **Phủ ảnh bản đồ tuyến lên Google Earth Pro** (bản máy tính, miễn phí): Add, Image Overlay, chọn ảnh SRC-53, chỉnh độ mờ, kéo góc cho dòng sông xanh trên bản đồ trùng sông Hoàng Hà trong ảnh vệ tinh, rồi đặt dấu tại từng CP và đọc toạ độ. Cách này chính xác hơn bảng ước lượng, nhưng độ chính xác phụ thuộc cách bạn căn.
3. **Tìm theo độ cao:** CP3 là điểm cao 2.230 m, CP2 thấp 1.347 m ở mép sông (F-58). Google Earth Pro hiện độ cao tại con trỏ ở thanh dưới; di chuột quanh vùng ước lượng tới khi thấy đúng con số. Mình chưa kiểm cách đọc này trên bản của bạn.
4. **Tìm tệp GPX hoặc quỹ đạo của giải** (trên ứng dụng chạy bộ Trung Quốc hoặc kênh của ban tổ chức). Mình đã tìm bằng tiếng Trung và tiếng Anh và **không thấy**; nếu bạn có tài khoản các nền tảng đó thì thử tìm "黄河石林 百公里".
5. **Không cần toạ độ chính xác để làm video.** Câu chuyện cần "đoạn cao, trơ trọi giữa CP2 và CP3", không cần sai số dưới 200 m. Chữ CP, km và độ cao thêm bằng chữ trên màn hình lúc dựng (đặt bằng mắt, ghi "vị trí tương đối"), không ghim số hiệu CP vào bản đồ; lời đọc cũng không nêu toạ độ.

**Cách kiểm lại (bắt buộc trước khi dùng):**
1. Bay tới toạ độ CP2 và CP3 rồi nhìn địa hình. CP2 nằm **ở mép sông Hoàng Hà, thấp** (1.347 m); CP3 nằm **trên sườn hoặc đỉnh cao** (2.230 m). Nếu thấy ngược lại, hướng bắc trên bản đồ không phải trục chính, hãy dò lại.
2. Nếu Google Earth hay Earth Studio cho đọc độ cao mặt đất tại một điểm, độ cao phải gần 1.347 m và 2.230 m. Mình chưa biết giao diện có chỗ đọc này.
3. Sông Hoàng Hà phải chạy dọc phía đông của đoạn CP2 đến CP3 (đoạn "Accident" trên bản đồ nằm giữa sông và sườn núi).
4. Khoảng cách đường chim bay của các đoạn phải nhỏ hơn khoảng cách theo tuyến (đã kiểm tra bằng số: CP2 đến CP3 khoảng 5,8 km so với 8,5 km theo tuyến).

## 3. Ba clip

### CAM-1 — Bay xuống từ trên cao (20 giây)
- **Dùng ở:** Cold open, từ giây 0 đến khoảng giây 20 của lời đọc ("On the morning of May twenty-second…").
- **Việc cần cho người xem thấy:** nơi này là một khúc thung lũng sông ở tây bắc Trung Quốc; sau đó rơi xuống thôn Long Loan.
- **Tham số thiết kế (giá trị tham khảo, chỉnh theo cảm giác):**

| Thời điểm | Vị trí | Độ cao | Độ nghiêng | Hướng |
| :--- | :--- | :--- | :--- | :--- |
| 0 giây | 36,894; 104,321 | rất cao (ví dụ 50.000 m) | 0° (nhìn thẳng xuống) | 0° (bắc) |
| 12 giây | cùng vị trí | khoảng 6.000 m | khoảng 35° | khoảng 26° |
| 20 giây | cùng vị trí | khoảng 2.500 m | khoảng 60° | khoảng 26° |

### CAM-2 — Bám tuyến chạy (45 giây)
- **Dùng ở:** Act 1, khi lời đọc nói về tuyến và đoạn 14 km; chạy cùng đồ thị **mặt cắt độ cao** (F-58).
- **Việc cần cho người xem thấy:** tuyến đi từ xuất phát lên hướng bắc theo hẻm sông tới CP2, rồi tiếp tục tới vùng CP3.
- **Tham số thiết kế:**

| Thời điểm | Vị trí | Độ cao | Độ nghiêng | Hướng |
| :--- | :--- | :--- | :--- | :--- |
| 0 giây | xuất phát (36,894; 104,321) | khoảng 3.000 m | khoảng 55° | khoảng 313° (về phía CP1) |
| 15 giây | CP1 và CP9 (36,923; 104,282) | khoảng 3.300 m | khoảng 55° | khoảng 26° (về phía CP2) |
| 35 giây | CP2 (36,988; 104,321) | khoảng 2.800 m | khoảng 60° | khoảng 310° (về phía CP3) |
| 45 giây | trên CP2, kéo ra xa | khoảng 6.000 m | khoảng 45° | khoảng 310° |

- **Mặt cắt độ cao (làm trong DaVinci, không phải Earth Studio):** đường gấp khúc qua xuất phát 1.595 m, CP1 1.589 m (13 km), CP2 1.347 m (24 km), CP3 2.230 m (32,5 km), CP4 1.932 m (38 km), SP 2.285 m (45 km), CP5 1.852 m (54,5 km), CP6 1.679 m (62,4 km), CP7 1.861 m (75,5 km), CP8 1.886 m (82,5 km), đích 1.358 m (96,07 km). Điểm cao nhất của đoạn CP2 đến CP4 (2.230 m) phải được làm nổi bật và ghi "no supply point" (F-20).

### CAM-3 — Zoom đoạn CP2 đến CP3 (35 giây)
- **Dùng ở:** Act 2 (khoảng 2,7 đến 5,9 phút), Interlude và Act 3; có thể lặp hoặc chậm lại để phủ phần lời đọc dài.
- **Việc cần cho người xem thấy:** đoạn 8,5 km từ mép sông lên sườn cao, nơi báo cáo ghi các điểm đáng chú ý (F-41, F-43). Không chỉ vào điểm cụ thể; không đánh dấu vị trí người.
- **Tham số thiết kế:**

| Thời điểm | Vị trí | Độ cao | Độ nghiêng | Hướng |
| :--- | :--- | :--- | :--- | :--- |
| 0 giây | CP2 (36,988; 104,321) | khoảng 2.500 m | khoảng 55° | khoảng 310° |
| 20 giây | điểm neo có nguồn (36,995; 104,2886) | khoảng 3.000 m | khoảng 50° | khoảng 310° |
| 35 giây | CP3 (37,021; 104,272) | khoảng 3.200 m | khoảng 45° | khoảng 317° (nhìn tiếp về phía CP4) |

- **Gợi ý chồng chữ khi dựng:** mốc giờ lên màn hình theo bảng hình ảnh trong [Pilot brief §4](Pilot-Brief.md) (không đặt trong Earth Studio).

## 4. Các bước làm trong Earth Studio (chỉ những gì mình biết chắc)

1. Mở Earth Studio trên Chrome, tạo dự án mới.
2. Đặt thời lượng và tốc độ khung hình theo §1.
3. Ở nhóm "Vị trí máy ảnh" nhập kinh độ, vĩ độ, độ cao; ở nhóm "Xoay máy ảnh" nhập độ nghiêng (ảnh chụp của owner cho thấy các ô này). Nút hình thoi bên cạnh mỗi nhóm dùng để đặt keyframe (đoán theo giao diện, owner thử rồi báo lại).
4. Đặt keyframe theo bảng của từng clip; xem trước.
5. Gửi kết xuất trên đám mây; chờ hàng đợi; tải về.
6. Mở file, kiểm tra logo Google và dòng ghi nguồn có trong suốt clip.
- **Mình chưa biết:** ô nào trong "Xoay máy ảnh" là hướng (heading); độ cao trong ô tính từ mực nước biển hay từ mặt đất. Nếu ô độ cao tính từ mực nước biển, các giá trị ở §3 cần cộng thêm độ cao địa hình (khoảng 1.500–2.300 m ở khu vực này).

## 5. Kiểm sau khi xuất

| Kiểm | Đạt khi |
| :--- | :--- |
| Logo và dòng ghi nguồn | Có trong suốt clip |
| Không có tên người, ảnh người, chữ bịa | Trong khung hình không có |
| Địa điểm đúng | CP2 ở mép sông thấp, CP3 ở sườn cao |
| Thời lượng khớp phần lời đọc | CAM-1 khoảng 20 giây, CAM-2 khoảng 45 giây, CAM-3 khoảng 35 giây (có thể lặp) |
| Thời gian làm | Owner ghi số phút |

## 6. Bước tiếp theo
Owner dựng ba clip, kiểm toạ độ theo §2 và gửi lại: toạ độ chính xác của CP2 và CP3 (nếu khác), độ cao đã đọc, và số phút. Mình cập nhật bảng và gỡ phần ước lượng.
