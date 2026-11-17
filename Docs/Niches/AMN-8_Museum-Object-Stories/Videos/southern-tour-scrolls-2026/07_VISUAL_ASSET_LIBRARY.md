# 07 — Visual Asset Library — Cuộn tranh Nam tuần, video dài 16:9 (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-17) |
| Status | **Nháp để owner duyệt.** Bước 3 của quy trình bảy bước (nghiên cứu hình). Căn cứ: [vi/S2_script_vi.md](vi/S2_script_vi.md) bản 1.3 đã khóa và [Director-Blueprint.md](Director-Blueprint.md) 0.3. Chưa có storyboard; mọi vai trò hình ở mục D là đề xuất cho storyboard |
| Cách làm | Tra API của Met, Cleveland, Art Institute of Chicago và Smithsonian (`collectionapi.metmuseum.org`, ngày 2026-11-17) cho từng hiện vật, đo kích thước từng ảnh gốc qua tiêu đề HTTP hoặc tệp, xem ảnh thu nhỏ bằng mắt; chỉ nhập vào `images/` những ảnh Met có `isPublicDomain: true` (D-014, D-047, D-113). Không lấy ảnh từ nguồn khác |
| Bốn từ trạng thái | **Đã xác minh** = có đủ ba thứ: giấy phép đọc từ bản ghi nguồn, kích thước đo được, nội dung đã xem. **Giới hạn** = dùng được nhưng có hạn chế nêu rõ (độ phân giải, phạm vi giấy phép). **Cần dựng** = tự làm từ ảnh đã xác minh. **Thiếu** = chưa có hình |

## At a glance
| | |
| :--- | :--- |
| Kết luận | Blueprint **làm được phần lớn** bằng ảnh đã xác minh. Ba chỗ rủi ro thật: (1) ảnh **toàn cuộn bốn** không tồn tại ở Met, phải ghép từ chín đoạn; (2) chiếc lọng ở cuộn sáu (`VA-12`) **rất nhỏ**, khung ba chiếc lọng cùng tỷ lệ chỉ làm được bằng cách phóng và đánh dấu, không bằng cắt gọn; (3) ~~Thái Sơn ngày nay (`VA-26`)~~: đã quyết bỏ khỏi video dài ([D-136](../../../../Decisions/D-136_amn8-long-video-no-modern-taishan-photo.md)) |
| Phát hiện mới | Met có ảnh **Thái Sơn độ phân giải cao hơn** (`VA-30`, 4000 px thay cho 3001 px), **dải tổng quan** của cuộn ba và cuộn sáu (`VA-31` đến `VA-34`) và một cảnh **phố có sân khấu** của cuộn sáu (`VA-35`, 3849 × 2431 px) |
| Đã làm | Nhập mười một ảnh mới (`VA-30` đến `VA-40`, khoảng 33 MB) vào `images/`: chín của Met và hai của Cleveland (CC0); đăng ký vào sổ tài nguyên và vào [Sources.md](Sources.md) (SRC-426 đến SRC-428). Mở rộng nguồn ngày 2026-11-17: Met (mười chín truy vấn), Cleveland, Art Institute of Chicago, Smithsonian; Wikimedia Commons chưa tìm được (bị giới hạn truy cập) |
| Chờ | Owner duyệt thư viện; storyboard (bước 4) |

## A. Visual Requirements
Yêu cầu tìm kiếm rút từ Blueprint; **không** khẳng định hình nào cũng có. Cột "Cảnh" là mã của kịch bản khóa.

| VR | Cần hình | Cảnh | Mục đích | Mục Blueprint |
| :--- | :--- | :--- | :--- | :--- |
| VR-01 | Chiếc lọng vàng, cận cảnh, trong cuộn Khang Hy | `SC-1` đến `SC-3`, `SC-29` | Hình chủ đạo, tạo tò mò | 4.1, 4.12 |
| VR-02 | Toàn cuộn ba, đủ dài để thấy là một dải | `SC-4`, `SC-8`, `SC-10`, `SC-32` | Thiết lập quy mô, lia dọc cuộn | 4.2, 4.3 |
| VR-03 | Bản đồ cả chuyến đi và đoạn ba mươi dặm | `SC-6` đến `SC-8`, `SC-29` | Nghịch lý hai nghìn dặm và ba mươi dặm | 4.2 |
| VR-04 | Trang đề chữ Hán ở đầu cuộn | `SC-9` | Điểm bắt đầu khi mở cuộn từ mép phải | 4.3 |
| VR-05 | Tường thành Tế Nam: cổng thành, cầu đá, đoàn kỵ mã | `SC-2`, `SC-9`, `SC-26` | Gieo ba thứ sẽ quay lại | 4.3, 4.10 |
| VR-06 | Làng mạc, ruộng đồng, cầu bắc qua sông trong cuộn ba | `SC-10` | Trải nghiệm mở cuộn | 4.3 |
| VR-07 | Thái Sơn trong tranh (phần kết của cuộn), chất lượng cao | `SC-11` đến `SC-14`, `SC-29` | Đích đến, câu hỏi về nghi lễ | 4.4, 4.5 |
| VR-08 | ~~Thái Sơn ngày nay~~ **Bỏ** ([D-136](../../../../Decisions/D-136_amn8-long-video-no-modern-taishan-photo.md), owner 2026-11-17) | `SC-13` | Màn hình chia đôi: không còn | 4.4 |
| VR-09 | Tác phẩm khác của Vương Huy | `SC-15`, `SC-16` | Giới thiệu người vẽ | 4.6 |
| VR-10 | Nét bút, màu khoáng, mặt lụa | `SC-17` đến `SC-19` | "Màu sắc đến sau sự đồng ý" | 4.7 |
| VR-11 | Quy trình bản nháp, duyệt, lụa (tự dựng) | `SC-18` | Bằng chứng của kiểm soát | 4.7 |
| VR-12 | Hộp sơn mài đựng cuộn, bóng tối | `SC-21` đến `SC-24` | Kho cất giữ, không dựng cảnh giả | 4.8 |
| VR-13 | Ba dải cuộn cạnh nhau (Khang Hy, Càn Long cuộn bốn và sáu) | `SC-24` | Đổi quy mô từ một vật sang ba | 4.9 |
| VR-14 | Chiếc lọng vàng trong cuộn Càn Long (cuộn bốn) | `SC-25`, `SC-27` | Motif quay lại | 4.10, 4.11 |
| VR-15 | Cổng thành, cầu đá, đoàn kỵ mã trong cuộn sáu | `SC-26`, `SC-27` | Khoảnh khắc nhận diện | 4.10 |
| VR-16 | Ba chiếc lọng cùng tỷ lệ khung (cuộn ba, bốn, sáu) | `SC-27` | Motif thành luận điểm | 4.11 |
| VR-17 | Thang thời gian (1698, 1770; 1689, 1751, 1764–1770) | `SC-24` | Khoảng cách giữa hai bộ tranh | 4.9 |
| VR-18 | Mép lụa, viền cuộn, khung tối cuối phim | `SC-31`, `SC-32` | Hình của câu hỏi cuối | 4.12 |

## B. Asset Inventory
Mỗi bản ghi lưu cả trang nguồn và giấy phép. "Giấy phép" lấy từ trường `isPublicDomain` của API Met ngày 2026-11-17 (bản ghi lưu ở [evidence/](evidence/)); trang chính sách Open Access của Met chưa đọc lại trong lượt này. URL ảnh gốc đều ở `https://images.metmuseum.org/CRDImages/as/original/`.

### B.1. Cuộn ba của Khang Hy — Met `1979.5a–d` ([trang hiện vật](https://www.metmuseum.org/art/collection/search/49156), Vương Huy, mực và màu trên lụa)
| Asset | VR, tệp | Ảnh gốc | Kỹ thuật và giấy phép | Xác minh và ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-001 | VR-02, `VA-01` toàn cuộn | `DP-18552-021.jpg` | Gốc 56.250 × 2.858 px (123 MB, vượt 50 MiB của D-028, không vào repo); bản trong repo 28.125 × 1.429 px; ngang; miền công cộng | **Đã xác minh**; đủ cho cú lia, **không đủ** để phóng sâu (dùng các ảnh chi tiết) |
| AS-002 | VR-07, `VA-02` Thái Sơn | `DP105303_CRD.jpg` (ảnh chính của bản ghi) | 3.001 × 1.372 px; ngang; miền công cộng | **Đã xác minh** (xem 2026-11-15 và 2026-11-17); thay bằng AS-003 khi cần độ nét |
| AS-003 | VR-07, `VA-30` Thái Sơn, độ nét cao | `DP-18552-020.jpg` | 4.000 × 2.167 px; ngang; miền công cộng; **có viền đen và thang màu ở đáy ảnh, cần cắt** | **Đã xác minh** (xem 2026-11-17: núi, chùa, cổng nhiều lớp, người ở chân núi); nhập 2026-11-17 |
| AS-004 | VR-01, VR-05, `VA-03` tường thành Tế Nam, lọng vàng | `DP-18552-019.jpg` (khớp từng điểm ảnh) | 4.000 × 3.000 px; ngang; miền công cộng | **Đã xác minh**; hero của `SC-1`; F-52 |
| AS-005 | VR-12, `VA-04` cuộn lại cạnh hộp sơn mài | `DP162094.jpg` | 4.000 × 3.001 px; ngang; miền công cộng | **Đã xác minh** |
| AS-006 | VR-04, chưa nhập | `DP-18552-002.jpg` | 4.000 × 3.000 px; ngang; miền công cộng | Đã xem: trang đề chữ Hán đầu cuộn, nét nền sạch, **độ nét cao hơn** `VA-01`; chữ Hán không dịch (F-54); **chưa nhập**, nhập khi storyboard cần |
| AS-007 | VR-05, VR-06, `VA-41`, `VA-42`, `VA-43` đã nhập; 13 ảnh còn lại chưa | `DP-18552-003` đến `DP-18552-018` (16 ảnh; đã nhập `-008`, `-009`, `-012`) | Mỗi ảnh 4.000 × 3.000 px; ngang; miền công cộng | Đã xem ảnh thu nhỏ: các ảnh chi tiết **nối tiếp nhau dọc cuộn** (làng, đồng, cầu đá vòm ở `-009`, cổng thành và cầu ở `-004`, núi ở `-005`, `-006`, `-013` đến `-015`, trống ở mép trái `-018`). Là nguồn cho `SC-10`; **chưa nhập**; mô tả sơ bộ từ ảnh thu nhỏ |
| AS-008 | VR-02, `VA-31` dải tổng quan cuộn ba | `DP-18552-001.jpg` | 4.000 × 203 px; ngang; miền công cộng | **Đã xác minh**; chỉ để làm hình thước đo, quá hẹp để phóng; nhập 2026-11-17 |
| AS-009 | VR-10, `VA-07`, `VA-14` | Cắt từ ảnh chi tiết của cuộn ba | 1.600 × 900 px mỗi tệp | `VA-07` cắt từ `VA-03` (theo sổ tài nguyên); **`VA-14` (mặt lụa) chưa xác định ảnh Met nào**: ghi chú ở mục E |

### B.2. Cuộn bốn của Càn Long — Met `1984.16a–c` ([trang hiện vật](https://www.metmuseum.org/art/collection/search/49251), Từ Dương, dated 1770, có hộp sơn mài)
| Asset | VR, tệp | Ảnh gốc | Kỹ thuật và giấy phép | Xác minh và ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-010 | VR-14, `VA-09` lọng vàng bên mép nước | `DP161918.jpg` | 4.000 × 3.001 px; ngang; miền công cộng | **Đã xác minh**; hero của `SC-25`; F-56 |
| AS-011 | VR-14, `VA-13` sông và thuyền buồm | `DP105279_CRD.jpg` (ảnh chính) | 3.725 × 1.741 px; ngang; miền công cộng | **Đã xác minh**; F-57 |
| AS-012 | VR-13, chưa nhập | `DP105278` đến `DP105286` (9 ảnh) | 5 ảnh rộng 3.725 px, 4 ảnh rộng 1.863 px; cao khoảng 910 đến 1.823 px; miền công cộng | Đã xem: chín **đoạn nối tiếp** của cả cuộn (đầu cuộn có chữ và ba con dấu ở `-278`, mép trống ở `-286`). Met **không có ảnh toàn cuộn bốn**; muốn có dải toàn cuộn phải ghép chín đoạn này, **chưa kiểm độ chồng mép** (mục E) |

### B.3. Cuộn sáu của Càn Long — Met `1988.350a–d` ([trang hiện vật](https://www.metmuseum.org/art/collection/search/41493), Từ Dương, dated 1770)
| Asset | VR, tệp | Ảnh gốc | Kỹ thuật và giấy phép | Xác minh và ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-013 | VR-15, `VA-10` thuyền dài có mái che | `DP-19447-024.jpg` | 4.000 × 1.710 px; ngang; miền công cộng | **Đã xác minh**; F-59; không nhận diện thuyền là thuyền ngự (F-32) |
| AS-014 | VR-15, VR-16, `VA-12` cổng thành, cầu đá, đoàn kỵ mã | `DP-19447-025.jpg` | 4.000 × 1.924 px; ngang; miền công cộng | **Đã xác minh**; F-58; **chiếc lọng trong ảnh rất nhỏ** (mục E) |
| AS-015 | VR-15, `VA-35` phố, sân khấu nhiều màu, cầu đá | `DT296216.jpg` | 3.849 × 2.431 px; ngang; miền công cộng | **Đã xác minh** (xem 2026-11-17: dãy mái ngói, cổng chào đỏ, công trình nhiều màu, cầu đá, đoàn người, tháp xa); nhập 2026-11-17; không có chiếc lọng lớn |
| AS-016 | VR-13, chưa nhập | `DP105239` đến `DP105253` (15 ảnh) | Mỗi ảnh khoảng 2.000 × 970 px; miền công cộng | Đã xem: mười lăm **đoạn nối tiếp** của cả cuộn, **độ nét thấp** (F-51). Muốn có dải toàn cuộn sáu thì ghép; chưa kiểm độ chồng mép |
| AS-017 | VR-13, `VA-32`, `VA-33`, `VA-34` dải tổng quan | `DP-19447-001`, `-026`, `-027` | 4.000 × 404, 4.000 × 620, 4.000 × 472 px; miền công cộng | **Đã xác minh**: ba dải rất hẹp cho thấy cả cuộn sáu hoặc từng phần dài; hợp làm dải xếp cạnh cuộn ba (`SC-24`), **không đủ nét để phóng**; nhập 2026-11-17 |

### B.4. Hình bổ trợ về Vương Huy, quy trình và bối cảnh (Met, miền công cộng, đã có trong `images/` từ trước)
| Asset | VR, tệp | Nguồn và ảnh gốc | Kỹ thuật | Xác minh và ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-018 | VR-09, `VA-11` | `2000.665.2a–p` Vương Huy, *Landscapes after old masters*, 1692 ([trang](https://www.metmuseum.org/art/collection/search/65075)); `ASA300.jpg` | 900 × 830 px; ngang | **Giới hạn**: dùng nhỏ; **không phải chân dung Vương Huy** (không tìm thấy chân dung ông ở Met, mục E) |
| AS-019 | VR-11, `VA-15` | `42.141.2` *Portrait of Kangxi Emperor (1662–1722)*, thế kỷ 18 ([trang](https://www.metmuseum.org/art/collection/search/53526)); `DP-44720-002.jpg` | 2.556 × 4.000 px; dọc | **Đã xác minh**; chỉ làm phần của sơ đồ quy trình |
| AS-020 | VR-11, `VA-16`, `VA-17` | `2002.328` *Horsemanship Competition for the Shunzhi Emperor*, 1662 ([trang](https://www.metmuseum.org/art/collection/search/65013)); `DP104395.jpg`, `DP104396.jpg` | 4.000 × 2.907 và 4.000 × 2.509 px; ngang | **Đã xác minh**; hình minh họa, không dùng để nói về cuộn |
| AS-021 | VR-10, `VA-18`, `VA-19` | `2006.272a, b` *Ten Thousand Miles along the Yellow River* ([trang](https://www.metmuseum.org/art/collection/search/73299)); `DP163346.jpg`, `DP163344.jpg` | 3.921 × 1.362 và 3.909 × 1.556 px; ngang | **Đã xác minh**; minh họa màu khoáng, dùng khi storyboard cần |
| AS-022 | VR-11, `VA-20`, `VA-21`, `VA-22`, `VA-23` | `2025.373` ([trang](https://www.metmuseum.org/art/collection/search/911852)), `2015.500.6.20` ([trang](https://www.metmuseum.org/art/collection/search/39865)), `1981.120.1a–c` ([trang](https://www.metmuseum.org/art/collection/search/41867)), `1989.142a–l` ([trang](https://www.metmuseum.org/art/collection/search/39931)); `DP-41277-001`, `DP353635`, `DT9333`, `DP160517` | từ 1.482 × 1.890 tới 3.919 × 2.940 px | **Đã xác minh**; hình minh họa cho sơ đồ ba bước |

### B.5. Hình hiện nay (Wikimedia Commons)
| Asset | VR, tệp | Nguồn | Giấy phép | Xác minh và hạn chế |
| :--- | :--- | :--- | :--- | :--- |
| AS-023 | VR-08 (bỏ), `VA-26` Thái Sơn có cáp treo, 2.048 × 1.360 px | [File:Taishan - cablecars.jpg](https://commons.wikimedia.org/wiki/File:Taishan_-_cablecars.jpg), Nat Krause, 2004 | Miền công cộng do người tải lên tự dành (mẫu PD-self) | **Không dùng trong video dài** ([D-136](../../../../Decisions/D-136_amn8-long-video-no-modern-taishan-photo.md)); vẫn dùng cho bản Short theo D-122 |
| AS-024 | Không có cảnh trong kịch bản khóa, `VA-25` cổng Nam hồ Đại Minh | [File:大明湖南門.jpg](https://commons.wikimedia.org/wiki/File:%E5%A4%A7%E6%98%8E%E6%B9%96%E5%8D%97%E9%96%80.jpg), Vitsuha, 2024 | CC0 | **Không dùng** trong video dài (kịch bản khóa không có cảnh Tế Nam ngày nay) |

### B.6. Hình tự làm từ tài nguyên đã xác minh (`Original graphic`)
| Asset | VR, tệp | Làm từ | Trạng thái | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-025 | VR-03, `VA-05` bản đồ tám bước | Natural Earth (miền công cộng, D-022) | **Đã xác minh** | Đã có; thiếu lớp "đoạn ba mươi dặm sáng lên" và lớp "chỗ trống người vẽ" (mục E) |
| AS-026 | VR-11, `VA-06` sơ đồ ba bước | `VA-23`, `VA-15`, `VA-07` | **Đã xác minh** | Đã có |
| AS-027 | VR-17, `VA-08a`, `VA-08b` thang thời gian | Số liệu của Met (F-01, F-02, F-03, F-30, F-31) | **Đã xác minh** | Đã có; `VA-08b` ghi 1689, 1751, "62 năm" và 1764–1770, **không** ghi 1698, 1770, "72 năm", nên **không dùng ở `SC-24`** (độc lập kiểm 2026-11-17); muốn thang 1698 và 1770 phải dựng bản mới |
| AS-028 | VR-02, `VA-24` toàn cảnh cuộn ba xếp dải | `VA-01` | **Giới hạn** | Khung Thái Sơn đo thô (tương quan 0,72), chưa kiểm bằng mắt từng nét; không dùng làm bản đồ chính xác |
| AS-029 | VR-02, VR-13, chưa có | Số đo Met (13,9 m; F-01) | **Cần dựng** | Thước 13,9 m; dải cuộn ba, bốn, sáu đúng tỷ lệ dài (cuộn bốn khoảng 11 m, cuộn sáu khoảng 20 m, F-02, F-03) |

### B.7. Nguồn mở rộng, nhập ngày 2026-11-17 (SRC-426, SRC-427)
| Asset | VR, tệp | Nguồn và ảnh gốc | Kỹ thuật và giấy phép | Xác minh và ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| AS-030 | VR-03, `VA-36` | Met `2003.417` *Map of the Grand Canal from Beijing to the Yangzi River* ([trang](https://www.metmuseum.org/art/collection/search/72326)); `DP142632.jpg` | 3.871 × 3.013 px; ngang; miền công cộng. Gốc là cuộn dài khoảng 9,3 m với 20 ảnh | **Đã xác minh** (xem: sông Hoàng Hà màu nâu, kênh, thành và núi); là **bản đồ thật của một người Thanh** cho tuyến đại vận hà; **ghi niên đại "thế kỷ 18 muộn hoặc đầu 19"**, tức sau chuyến 1689, không được nói là bản đồ thời Khang Hy |
| AS-031 | VR-09, `VA-37` | Met `2003.132` Từ Dương, *Palaces of the Immortals*, 1753 ([trang](https://www.metmuseum.org/art/collection/search/65385)); `DP104399.jpg` | 4.000 × 2.654 px; ngang; miền công cộng; có thang màu ở đáy | **Đã xác minh**; nét của chính họa sư Từ Dương (người chỉ đạo bộ Càn Long, F-31), dùng ở thẻ `XU YANG` của `SC-24` nếu cần |
| AS-032 | Dự phòng, `VA-38` | Cleveland `1969.31` Castiglione, *Portraits of the Qianlong Emperor and His Twelve Consorts* ([trang](https://clevelandart.org/art/1969.31)); `1969.31_print.jpg` | 3.400 × 2.300 px; ngang; CC0 | **Đã xác minh** (xem: chân dung Càn Long thời trẻ, chữ đề, áo long bào). **Kịch bản khóa chưa có cảnh cần nó**; giữ làm dự phòng nếu storyboard muốn một khuôn mặt cho Càn Long |
| AS-033 | VR-09, `VA-39` | Met `1989.363.144` Vương Huy, *Mountains after Rain*, 1695 ([trang](https://www.metmuseum.org/art/collection/search/49154)); `DP153889.jpg` | 3.676 × 1.790 px; ngang; miền công cộng | **Đã xác minh**; tranh của Vương Huy gần niên đại cuộn ba (1698), thay thế tốt hơn cho `VA-11` nhỏ |
| AS-034 | VR-09, `VA-40` | Cleveland `1971.17` Vương Huy, *Portrait of An Qi*, 1715 ([trang](https://clevelandart.org/art/1971.17)); `1971.17_print.jpg` | 1.728 × 3.400 px; dọc; CC0 | **Đã xác minh** (xem). **Là chân dung do Vương Huy vẽ, không phải chân dung Vương Huy**; không được gắn nhãn sai |

**Đã tìm thấy, chưa nhập (đủ giấy phép, chưa cần):** Met `13.220.134` đến `13.220.137` (bốn tấm kesi *Scenic Sites in the Qianlong Emperor's Southern Inspection Tour*, thế kỷ 19, dọc 1.164 đến 1.392 × 4.000 px), `2025.437` bản đồ đế quốc Thanh (18th century, 4.000 × 2.114 px), `42.141.8` chân dung Càn Long (ghi thế kỷ 19, bản sao muộn), các tranh Vương Huy `1978.423`, `1979.458.2`, `13.220.33`, `55.211.2`, `1989.363.141`; Cleveland `1969.32` hộp sơn mài đựng cuộn thời Càn Long, `1997.106`, `1953.629`; Art Institute of Chicago `84767` Vương Huy, *The Bamboo Slope*, 1710. Hiện vật `47.18.1` (*Spring Festival on the River*) chỉ có ảnh chính 884 × 376 px: quá nhỏ, không dùng.

## C. Visual Coverage Matrix
Cho biết Blueprint làm được đến đâu bằng tài nguyên thực tế. ✅ đã xác minh, 🟡 giới hạn, 🔧 cần dựng, ❌ thiếu.

| Chương và cảnh | Hình cần (VR) | Tài nguyên | Trạng thái | Khoảng trống |
| :--- | :--- | :--- | :--- | :--- |
| Kinh ngạc, `SC-1` đến `SC-3` | VR-01 | AS-004 (`VA-03`) | ✅ | Không |
| Kinh ngạc, `SC-4`, `SC-5` | VR-02, VR-19 (thước) | AS-001, AS-008, AS-029 | 🔧 | Thước và dải phải dựng; ảnh nguồn đủ |
| Khám phá, `SC-6` đến `SC-8` | VR-03 | AS-025 (`VA-05`), AS-030 (`VA-36`) | 🟡 | Thiếu lớp "ba mươi dặm sáng"; có thêm bản đồ thật của người Thanh (`VA-36`) để đặt cạnh, ghi đúng niên đại |
| Khám phá, `SC-9` | VR-04, VR-05 | AS-001, AS-006 | ✅ | `VA-01` đủ; AS-006 nét hơn nếu cần |
| Khám phá, `SC-10` | VR-06 | AS-001, AS-007 | ✅ | AS-007 chưa nhập |
| Khám phá, `SC-11` đến `SC-14` | VR-07 | AS-003 (`VA-30`), AS-002 | ✅ | Cắt bỏ viền và thang màu của `VA-30` |
| Khám phá, `SC-13` | VR-08 (bỏ) | AS-003 (`VA-30`) | ✅ | Không còn màn hình chia đôi; `SC-13` dùng Thái Sơn trong tranh |
| Nghi ngờ, `SC-15` đến `SC-17` | VR-09 | AS-018, AS-033 (`VA-39`), AS-034 (`VA-40`) | 🟡 | Vẫn không có chân dung **của** Vương Huy ở Met, Cleveland hay Art Institute; có thêm tranh của ông nét hơn (`VA-39`) |
| Nghi ngờ, `SC-16`, `SC-17` | VR-03 (lớp trống) | AS-025 | 🔧 | Thêm lớp "chỗ trống" tự vẽ |
| Nghi ngờ, `SC-17` đến `SC-19` | VR-10, VR-11 | AS-009, AS-019, AS-021, AS-022, AS-026 | ✅ | Chỉ gồm hình minh họa; `VA-14` chưa rõ nguồn |
| Nghi ngờ, `SC-21` đến `SC-23` | VR-12 | AS-005 (`VA-04`) | ✅ | Không có ảnh kho; chỉ dùng hộp sơn mài và bóng tối |
| Tái diễn giải, `SC-24` | VR-13, VR-17 | AS-001, AS-010, AS-012, AS-016, AS-017, AS-027, AS-029 | 🟡 | Không có ảnh toàn cuộn bốn; dải sáu có ảnh tổng quan nhưng hẹp |
| Tái diễn giải, `SC-25` | VR-14 | AS-010 (`VA-09`) | ✅ | Không |
| Tái diễn giải, `SC-26` | VR-15, VR-05 | AS-014 (`VA-12`), AS-015 (`VA-35`), AS-004 | ✅ | Không |
| Tái diễn giải, `SC-27` | VR-16 | AS-004, AS-010, AS-014 | 🟡 | Lọng của cuộn sáu rất nhỏ; cần phóng và đánh dấu |
| Vỡ ra, `SC-28` đến `SC-30` | VR-07, VR-03, VR-01 | AS-003, AS-025, AS-004 | ✅ | Dùng lại các hình đã có |
| Vỡ ra, `SC-31`, `SC-32` | VR-18 | AS-001 | 🔧 | Mép lụa: cắt từ đầu hoặc cuối `VA-01`; khung tối tự làm |

**Tóm tắt (theo 17 yêu cầu VR còn lại sau khi bỏ VR-08):** 11 ✅ trọn vẹn (VR-01, 04, 05, 06, 07, 10, 11, 12, 14, 15, 17); 4 🟡 giới hạn (VR-03 bản đồ thiếu lớp, VR-09 Vương Huy, VR-13 ba dải cuộn, VR-16 ba chiếc lọng); 2 🔧 cần dựng (VR-02 thước và dải tỷ lệ, VR-18 mép lụa). **Không yêu cầu nào ❌ thiếu hoàn toàn.** Cảnh có rủi ro thật là `SC-27` (ba chiếc lọng).

## D. Asset Selection
Vai trò đề xuất; storyboard có quyền đổi. Một hình có thể đổi vai trò giữa phim: người xem lúc cuối đã có thêm kiến thức để đọc nó.

| Asset | Vai trò mở đầu | Vai trò về sau |
| :--- | :--- | :--- |
| AS-004 `VA-03` (lọng ở Tế Nam) | **Hero** ở `SC-1` đến `SC-3` | **Comparison/Meaning** ở `SC-26` (cắt nhanh) và `SC-27`, `SC-29`: cùng chiếc lọng, nay mang nghĩa mô thức |
| AS-010 `VA-09` (lọng bên mép nước) | **Detail** ở `SC-25` | **Comparison** ở `SC-27` |
| AS-014 `VA-12` | **Detail** ở `SC-26` | **Comparison** ở `SC-27` (lọng nhỏ được khoanh) |
| AS-001 `VA-01` toàn cuộn | **Hero** ở `SC-4` (quy mô) | **Contextual** ở `SC-10`; **Meaning** ở `SC-31`, `SC-32` (mép lụa) |
| AS-003 `VA-30` Thái Sơn | **Detail** ở `SC-11` đến `SC-14` | **Comparison/Meaning** ở `SC-29` (ngọn núi được chọn) |
| AS-025 `VA-05` bản đồ | **Contextual** ở `SC-6` đến `SC-8` | **Comparison** ở `SC-16`, `SC-17` (người vẽ vắng mặt) và `SC-29` |
| AS-005 `VA-04` (hộp sơn mài) | **Supporting** ở `SC-21` đến `SC-24` | **Supporting** ở `SC-24` (chuyển sang ba cuộn) |
| AS-015 `VA-35` | **Supporting** (bối cảnh phố của cuộn sáu) | Dùng nếu `SC-26` cần thêm một hình |
| AS-017 `VA-32` đến `VA-34` | **Comparison** ở `SC-24` (dải tổng quan) | Không |
| AS-018 `VA-11` | **Supporting** ở `SC-16` (Vương Huy) | Không |
| AS-029 (thước, dải tỷ lệ) | **Contextual** ở `SC-4`, `SC-24` | Không |
| AS-023 `VA-26` | **Comparison** ở `SC-13` (chờ duyệt) | Không |
| **Placeholder** | Chân dung Vương Huy; ảnh toàn cuộn bốn; ảnh kho lưu trữ | Xem mục E |

## E. Missing Assets & Production Risks
1. **Không có ảnh toàn cuộn bốn.** Met chỉ có chín đoạn nối tiếp (AS-012) và không có ảnh tổng quan. **Đã thử ghép ngày 2026-11-17: không ghép tự động được** (so khớp mép ở cùng độ phân giải không cho phần chồng mép đáng tin, độ liền mép cũng không đạt; bốn đoạn có độ phân giải một nửa so với các đoạn còn lại). Cách thay: dùng ba đến bốn đoạn liền nhau làm "một khúc", ghi `đoạn` trên hình, không giả làm toàn cuộn; muốn ghép thật phải làm tay.
2. **Cuộn sáu có dải tổng quan nhưng quá hẹp** (404 đến 620 px cao). Dùng được cho hình xếp cạnh cuộn ba ở `SC-24`; không phóng được. Mười lăm đoạn chi tiết (AS-016) chỉ khoảng 2.000 px rộng (F-51).
3. **Chiếc lọng ở cuộn sáu (`VA-12`) rất nhỏ**: đã đo ngày 2026-11-17, khoảng 145 × 64 px trên ảnh 4.000 px (canopy, vị trí khoảng x 1865 đến 2010, y 663 đến 727). Lọng trong `VA-03` cũng nhỏ (khoảng 70 đến 100 px, đo bằng mắt trên lưới), lọng trong `VA-09` lớn (khoảng 500 px, ước tính). Khoảnh khắc ba chiếc lọng (`SC-27`) vì thế **không cùng tỷ lệ**: cuộn ba và bốn là lọng lớn, cuộn sáu là lọng nhỏ. Cách thay trung thực: phóng lọng nhỏ và khoanh, hoặc nói thẳng bằng hình rằng nó nhỏ hơn; không cắt gọn để trông bằng nhau.
4. **Thái Sơn ngày nay (`VA-26`): đã quyết bỏ** ([D-136](../../../../Decisions/D-136_amn8-long-video-no-modern-taishan-photo.md), owner chọn phương án b). `SC-13` dùng `VA-30`; kịch bản khóa nâng 1.4 (chỉ cột hình).
5. **Không có chân dung Vương Huy** ở Met, Cleveland và Art Institute (đã tìm thêm ngày 2026-11-17). Có tranh của ông: `VA-39` (1695, nét hơn `VA-11`) và `VA-40` (chân dung An Qi do ông vẽ, 1715, không phải chân dung ông). Cách thay: để `VA-39` hoặc `VA-11` nhỏ cạnh bản đồ ở `SC-16`, hoặc bỏ hình người vẽ và để bản đồ trống làm hình chính (đúng ý "người vắng mặt").
6. **Không có ảnh kho lưu trữ.** Tài nguyên chỉ có hộp sơn mài (`VA-04`). Không dựng cảnh giả; dùng hộp và bóng tối (Blueprint 4.8).
7. **`VA-14` (mặt lụa) chưa xác định ảnh Met gốc**: sổ tài nguyên chỉ ghi "cắt từ ảnh cuộn ba". Cần truy vết trước khi dùng; nếu không truy được, thay bằng một vùng lụa cắt từ `VA-30` hoặc `AS-006`.
8. **Ảnh chi tiết của Met có viền đen và thang màu** (ví dụ `VA-30`): cần cắt. Ảnh không bị nén thêm, cắt theo khung 16:9 vẫn còn khoảng 4.000 × 2.000 px.
9. **`VA-01` chỉ là nửa độ phân giải** vì gốc quá lớn (123 MB). Cú lia ở 1080p vẫn ổn; **phóng sâu vào chi tiết phải dùng ảnh 4.000 px** (AS-004, AS-006, AS-007), không phóng `VA-01`.
10. **Sổ tài nguyên của kịch bản khóa thiếu `VA-24` đến `VA-28`** (chúng nằm trong sổ của kịch bản Short) dù kịch bản dài dùng `VA-26`. Đã bổ sung hàng trỏ về sổ Short cho `VA-24`, `VA-26` và đăng ký `VA-30` đến `VA-40`; đây là sổ đăng ký, không đổi lời đọc và không mở khóa kịch bản.
11. **Điểm xem chưa làm:** tôi chưa xem lại bằng mắt `VA-15` đến `VA-23` và `VA-24` trong lượt này; trạng thái "đã xác minh" của chúng dựa vào sổ đã có, kích thước đo từ tệp và khớp kích thước với ảnh gốc của Met.
12. **Chưa nhập:** AS-006, AS-007, AS-012, AS-016 (tổng cộng khoảng 70 MB). Nhập khi storyboard chọn dùng, mỗi tệp dưới 50 MiB (D-028).

**Nguyên tắc nhập hình:** chỉ từ bảo tàng đã xác minh miền công cộng; mỗi tệp có số `VA` và hàng trong sổ tài nguyên trước khi dùng; không dùng ảnh từ tìm kiếm chung trên Internet; ảnh có giấy phép chưa rõ dừng lại chờ owner quyết.

## F. Việc tiếp theo
Owner duyệt thư viện và quyết mục E4 → storyboard (bước 4, Cổng 2) dùng thư viện này và Blueprint.

## G. Phạm vi tìm nguồn và chỗ chưa tìm
| Nguồn | Đã làm | Kết quả |
| :--- | :--- | :--- |
| Met API v1.1 | Mười chín truy vấn, 521 đối tượng, lọc tay | Nhập `VA-30` đến `VA-37`, `VA-39`, `VA-41` đến `VA-43`; ứng viên ở B.7 (SRC-426) |
| Cleveland Open Access | Mười truy vấn, chỉ CC0 | Nhập `VA-38`, `VA-40`; ứng viên ở B.7 (SRC-427) |
| Art Institute of Chicago | Bảy truy vấn, chỉ miền công cộng | Một tranh Vương Huy chưa nhập (SRC-428) |
| Smithsonian Open Access | Bốn truy vấn | Không có ảnh CC0 liên quan (SRC-428) |
| Rijksmuseum | Một truy vấn "Kangxi", 68 kết quả | **Chưa duyệt** (SRC-428) |
| Wikimedia Commons | Bị giới hạn truy cập (429) | **Chưa tìm được**; nơi có thể có ảnh các cuộn khác của bộ Nam tuần, Thái Sơn hiện nay, chân dung Vương Huy |
| Bảo tàng Cố cung Bắc Kinh, Guimet, Alberta (nơi giữ các cuộn khác, F-35) | Chưa | Chưa kiểm giấy phép; không dùng cho tới khi có nguồn có ngày (F-35) |

Nguyên tắc giữ nguyên: chỉ nhập từ nguồn có trường giấy phép máy đọc được (CC0 hoặc miền công cộng); mọi nguồn mới ghi vào [Sources.md](Sources.md) trước khi dùng.
