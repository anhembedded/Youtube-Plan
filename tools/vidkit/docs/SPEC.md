# vidkit — Đặc tả yêu cầu (SPEC)

**Trạng thái:** v0.5 (thêm VK-51 theo D-073); v0.4 (thêm VK-49, VK-50 theo D-072); v0.3, owner đã duyệt v0.1 (2026-11-11); v0.2 thêm VK-43; v0.3 thêm VK-44 đến VK-48 theo [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md). **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md). **Kiến trúc:** [SAD](SAD.md). **Quyết định gốc:** [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md).

## At a glance
- **Vấn đề:** mỗi video tự viết `segments.py` và dùng chung một `render_lib.py` không có test; dựng video 07 lộ nhiều lỗi mã (rung hình, chữ đục nền, rọi sáng lệch, khung gần đen, phụ đề cũ, đường dẫn Windows).
- **Mục tiêu:** một bộ công cụ Python dựng video (khổ, fps, độ dài bất kỳ) dùng được cho mọi ngách và mọi nền tảng; bộ công cụ chỉ dựng, mọi giả định của một kênh là tham số hoặc quy tắc của mô-đun kiểm định (D-076); mỗi hiệu ứng là một class có tài liệu và test; thay `render_lib.py` sau mốc 5.
- **Không làm:** giao diện đồ họa, tạo ảnh hay giọng bằng AI, đăng bài, thêm gói bên thứ ba, C++ (xem §5).
- **Giới hạn:** chạy được trên Windows của owner và trên Linux; chỉ Pillow và ffmpeg như hiện nay; mọi giá trị tốc độ và dung sai đo ở mốc 1 rồi mới chốt.
- **Xong khi:** mốc 1 dựng lại video 07 bằng vidkit thành một video đủ cảnh, phụ đề, giọng và tiếng động, kèm báo cáo khả thi (VK-30, D-081); các mốc sau theo §4.
- **Chờ:** owner duyệt đặc tả này.
- **Tiếp theo:** thiết kế mỏng `DESIGN.md` (một trang), rồi mốc 1.

## 1. Cách đọc đặc tả
Mỗi yêu cầu `VK-nn` nêu một kết quả kiểm được, nguồn của nó (lỗi đã gặp, quy tắc của kênh hoặc công cụ khác) và cách kiểm. Đặc tả không nêu lớp hay hàm nào (đó là việc của thiết kế). Hiệu ứng `FX-nn` và mục `CK-nn` lấy từ [CH-15](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Visual-Effects-Checklist.md); đặc tả này chỉ trỏ tới, không chép lại.

## 2. Đối chiếu với công cụ dựng video khác
Năm công cụ được xem để tìm tính năng cơ bản mà danh sách của D-067 còn thiếu. Kết quả tìm được chủ yếu là tóm tắt thứ cấp, tôi chưa mở tài liệu chính thức của từng công cụ, nên bảng chỉ dùng làm danh sách tính năng cần cân nhắc, không phải đánh giá chất lượng (xem dữ liệu ở SRC-333 đến SRC-337 trong [`Docs/README.md`](../../../Docs/README.md) §7).

| Công cụ | Điều đáng học | Không lấy | Sinh ra | Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| Remotion | Khung hình là hàm của số khung (CSS animation không chạy khi dựng); khai báo khổ khung, fps, thời lượng ở một chỗ; Sequence đặt theo thời gian, có tải trước; `interpolate` có kẹp và `spring`; dựng một ảnh tĩnh; tham số mặc định cho dữ liệu | Nền React và trình duyệt | VK-01, 02, 03, 08, 09, 34 | SRC-333 |
| Editly | Mô tả dựng bằng dữ liệu (clip gồm các lớp xếp chồng); chuyển cảnh theo thư viện; tự đưa mọi clip về một khổ và fps | Chuyển cảnh GPU (khó cài ở một số máy) | VK-10, 36 | SRC-334 |
| Manim | Cảnh chia đoạn; giá trị cập nhật theo thời gian; bộ nhớ đệm khi dựng lại; mức chất lượng nháp đến cao; hệ thống plugin | Mô hình đối tượng toán học | VK-11, 32, 33 | SRC-335 |
| OpenTimelineIO | Mô hình dòng thời gian trung gian: track, clip, khoảng trống, chuyển cảnh, marker, metadata; tệp gốc chỉ được tham chiếu, không nhúng | Bộ chuyển đổi định dạng; hiệu ứng chưa được hỗ trợ | VK-35 | SRC-336 |
| MoviePy 2 | Hiệu ứng là class áp bằng `with_effects`; mô-đun ghép lớp; hiệu ứng âm thanh (âm lượng, mờ dần) | Hiệu năng chậm khi phức tạp, tự viết lại nhiều thứ | VK-14, 24 | SRC-337 |

## 3. Yêu cầu
Cột Mốc ghi mốc đầu tiên cần yêu cầu đó (M1 đến M5, theo D-067) và mức: **B** bắt buộc, **N** nên có, **S** sau (chỉ chừa chỗ, làm khi có trường hợp thật).

### 3.1. Lõi dựng hình (`core`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-01 | Mỗi khung là hàm thuần của thời gian `t` và dữ liệu đầu vào; không giữ trạng thái chung giữa các khung. Dựng riêng khung `t` cho đúng từng byte như khung `t` trong lần dựng cả video | Remotion (SRC-333); `render_lib.py` đang giữ trạng thái chung `_PROT`, `_CTX` | Test: dựng khung 100 riêng và trong chuỗi, so byte | M1 · B |
| VK-02 | Dựng được một khung hoặc một đoạn giây mà không dựng cả video (phục vụ xem từng giây, ảnh vàng) | Remotion ảnh tĩnh (SRC-333); owner cần xem từng giây | Lệnh dựng khung `t`; test chạy dưới vài giây | M1 · B |
| VK-03 | Khổ khung, fps, thời lượng khai báo một chỗ (`Composition`; kênh hiện nay dùng 1080 × 1920, 30 fps, chỉ là giá trị của hồ sơ, không có trong lõi, D-076); mọi lớp lấy từ đó, kể cả vị trí và cỡ chữ | Remotion composition (SRC-333) | Test: đổi khai báo, mọi lớp đổi theo | M1 · B |
| VK-04 | Di chuyển, phóng, xoay dùng phép biến đổi affine với tham số số thực; không làm tròn vị trí giữa các khung | Hình rung ở cảnh 7 video 07 (D-067 §1) | Test: ảnh trôi 0,1 điểm ảnh mỗi khung, sai số vị trí tâm giữa hai khung liền nhau dưới dung sai (đo ở M1) | M1 · B |
| VK-05 | Lớp có độ trong suốt (chữ, thẻ, bóng) vẽ trên lớp trong suốt riêng rồi mới ghép; ghép lên nền đục không để lỗ | Chữ "2,000+" mờ bóng; chữ nửa trong suốt đục nền (D-067 §1) | Test: ghép chữ lên nền đục, alpha kết quả là 255 mọi nơi, điểm ảnh ngoài chữ không đổi | M1 · B |
| VK-06 | Một camera (các khóa thời gian) dùng chung cho mọi lớp cần thẳng hàng (ảnh, rọi sáng, chú thích) | Rọi sáng lệch vị trí (D-067 §1) | Test: vùng sáng luôn chứa hộp mục tiêu ở mọi khung | M1 · B |
| VK-07 | Khoảng đệm quanh ảnh lấy đúng màu nền của ảnh hiện vật (xám của ảnh màu, trắng của ảnh đen trắng) | Owner, video 07: *"sao ko chọn màu nền giống màu nền hiện vật"* | Test: điểm ảnh khoảng đệm bằng màu nền ghi cho ảnh | M1 · B |
| VK-08 | Vùng an toàn và dải phụ đề khai báo một chỗ (hiện `SAFE_L`, `SAFE_R`, `SUB_BOTTOM`, `SUB_SIZE` trong `render_lib.py`); lúc lint báo lớp chữ, dòng nguồn, thẻ chồng lên nhau hoặc lên phụ đề | Dòng nguồn bị phụ đề che ở cảnh 7; `TX-7` | Test: hai hộp chữ chồng nhau bị báo kèm tên cảnh và giây | M1 · B |
| VK-09 | Có thư viện làm mượt và nội suy: easing, nội suy có kẹp giá trị, và chuyển động kiểu lò xo | Remotion `interpolate` và `spring` (SRC-333); hiện `ease` và `lerp` | Test: giá trị tại đầu, cuối, ngoài khoảng đúng kỳ vọng | M1 · N |
| VK-10 | Cảnh (scene) có thời lượng và độ lệch; cảnh lồng được cảnh; mốc thời gian lấy từ phụ đề hoặc giọng (như `at(phrase)`), không ghi cứng số giây | Remotion Sequence, OpenTimelineIO nested stack (SRC-333, SRC-336); `render_lib.at` | Test: đổi giọng dài ra, cảnh và hiệu ứng dịch theo | M1 · B |
| VK-11 | Chuyển cảnh là thành phần mở rộng được: chéo, mở mềm, quét; có tham số và thư viện đăng ký thêm | Editly chuyển cảnh theo thư viện (SRC-334); owner: chuyển cảnh mềm hơn | Test: mỗi chuyển cảnh có ảnh vàng; màu mở mềm luôn trên ngưỡng khung đen (độ sáng 26/255) | M1 · B |
| VK-12 | Dựng tất định: cùng dữ liệu cho cùng khung hình trên Windows và Linux, trong dung sai đo ở M1 (font và làm mịn có thể lệch chút) | Cần cho ảnh vàng; owner dựng trên Windows | Test: khung mẫu từ hai hệ điều hành, độ lệch trung bình dưới dung sai | M1 · B |

### 3.2. Hiệu ứng (`fx`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-13 | Mỗi hiệu ứng là một class kế thừa `Effect` có mã `FX-nn` vĩnh viễn (D-078), một hàng ở bảng danh mục `docs/fx/README.md`, tham số, docstring, ví dụ chạy được và ảnh vàng; `FX-01` đến `FX-10` là phần kỹ thuật chung của danh mục hiệu ứng kênh hiện nay | CH-15 (danh mục hiệu ứng) | Test: đủ mười class, mỗi class có ảnh vàng | M1 · B |
| VK-14 | Thêm hiệu ứng mới là thêm một class và đăng ký, không sửa lõi | MoviePy hiệu ứng là class (SRC-337); Manim plugin (SRC-335) | Test: ví dụ trong tài liệu thêm một hiệu ứng giả và dùng được | M1 · B |
| VK-15 | Mỗi hiệu ứng khai báo mình có chuyển động hay không; **quy tắc kiểm định bật được** (`qa`, D-076): lint báo mọi đoạn đứng yên quá ngưỡng của hồ sơ (kênh hiện nay 2,5 đến 3 giây; trừ thẻ cuối đánh dấu có chủ ý) | CH-15 quy tắc chống đóng băng; `MO-10` | Test: dòng thời gian có ảnh tĩnh 4 giây bị báo | M1 · B |
| VK-16 | **Quy tắc kiểm định bật được** (`qa`, D-076): khi hồ sơ bật, mỗi lớp ảnh phải có dòng nguồn trên màn hình, thiếu thì lỗi trước khi dựng (kênh hiện nay bật) | CH-9 mục 7; `PB-35` của video 07 | Test: lớp ảnh không có nguồn thì dừng, nêu cảnh | M1 · B |
| VK-17 | Bản đồ không vẽ biên giới quốc gia (trừ bản tiếng Việt: gói ngách `layers_allowed_in`, D-084), không có Hoàng Sa, Trường Sa: kiểm trên **bản đồ được khai báo** (`map` trong mục hiệu ứng; gói ngách bắt buộc khai báo cho hiệu ứng nào qua `declare_for`). Luật "ranh giới tỉnh chỉ vẽ với tỉnh khác của Việt Nam" cần dữ liệu địa lý, chưa kiểm (mở, `niche.md` mục 10) | D-022 | Test: cấu hình có biên giới quốc gia bị từ chối, trừ bản tiếng Việt | M4 · B |

### 3.3. Tài nguyên (`assets`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-18 | Tìm font từ thư mục `Docs/Resources/Fonts` của repo trên mọi hệ điều hành; thiếu thì báo đường dẫn đã tìm | Lỗi dựng trên Windows của owner (không thấy Be Vietnam Pro) | Test: chạy từ thư mục lạ vẫn thấy font; thiếu font cho lỗi nêu đường dẫn | M1 · B |
| VK-19 | Nạp ảnh ghi kích thước và màu nền; từ chối tệp lớn hơn trần do bên gọi đặt (không có trần mặc định; kênh hiện nay đặt 50 MiB, D-028); giữ ảnh đã nạp hoặc đã đổi cỡ trong một lần dựng | D-028 | Test: tệp 51 MiB bị từ chối | M1 · N |
| VK-20 | Sổ tài sản `VA-nn` đọc từ mục 7 của kịch bản: kiểm tệp tồn tại, ID khớp, nguồn và giấy phép đã ghi | Quy tắc `VA-nn` trong tài liệu dự án; OpenTimelineIO tham chiếu tệp, không nhúng (SRC-336) | Test: tài sản thiếu tệp hay thiếu giấy phép bị báo | M3 · B |

### 3.4. Âm thanh (`audio`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-21 | Cắt giọng theo câu rồi nối lại với khoảng nghỉ chọn được (giữa câu, giữa cảnh, trước câu cuối, đầu bài); lời, giọng, ngữ điệu từng câu giữ nguyên; có thể bỏ câu theo số thứ tự | `retime_voice.py` đã làm cho video 07 | Test trên tín hiệu tổng hợp: thời lượng bằng tổng đoạn và khoảng nghỉ | M2 · B |
| VK-22 | Không đoạn nào bị câm sau khi cắt (lỗi cắt bằng seek đầu ra làm câm đoạn sau) | Lỗi `retime_voice.py` bản đầu | Test: mức âm RMS của từng đoạn trên ngưỡng | M2 · B |
| VK-23 | Trộn nhạc nền dưới giọng −26 đến −30 dB, tiếng động theo ID `SFX-nn`; chuẩn hóa khoảng −14 LUFS, đỉnh thật không quá −1,5 dBTP | CH-11; hằng `LOUD_*` trong `render_lib.py` | Test: bản trộn mẫu đo trong khoảng cho phép | M2 · B |
| VK-24 | Phụ đề SRT sinh từ giọng và kịch bản, tự làm lại khi cũ hơn giọng hoặc kịch bản; số từ lệch thì lỗi. Có kiểu phụ đề tô sáng từng từ (`subtitles.highlight`, thời gian từng từ chia theo ký tự, D-082) | Lỗi phụ đề cũ ở video 07; Remotion captions (SRC-333) | Test: cắt một câu thì phụ đề được làm lại; từ đang nói được tô và dịch dần sang phải | M2 · B |
| VK-25 | Cắt, chỉnh âm lượng và tốc độ từng clip âm thanh theo cảnh | Remotion `Audio` (SRC-333); MoviePy hiệu ứng âm thanh (SRC-337) | Test: clip chỉnh âm lượng đúng dB | M2 · N |

### 3.5. Kiểm chất lượng (`qa`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-26 | Các dòng kiểm giữ nguyên ID của bộ kiểm hiện nay: `VI-1` khung đen, `VI-2` hình đứng yên, `MO-8`, `MO-10`, `AU-1`, `AU-4`, `TX-1` đến `TX-3` | review-video, `probe.py` | Test: so kết quả với `probe.py` trên cùng video | M2 · B |
| VK-27 | Tờ ghép từng giây: ô 270 điểm ảnh, 4 cột, 12 ô mỗi tờ, nhãn giây | review-video (owner: *"từng giây luôn cho tôi"*) | Test: video 73 giây ra 7 tờ đủ ô | M2 · B |
| VK-28 | Lint dòng thời gian chạy trước khi dựng, báo lỗi trong vài giây: đứng yên quá lâu, thiếu dòng nguồn, chồng chữ, khoảng sáng quá thấp ở mở mềm | Các lỗi video 07 | Test: mỗi lỗi có một dòng thời gian mẫu bị bắt | M2 · B |
| VK-29 | Ảnh vàng có dung sai ghi rõ; cập nhật ảnh vàng cần ghi lý do trong cùng commit | Bất biến "chỉ siết, không nới" (hiến pháp của dự án) | Test: ảnh vàng lệch quá dung sai thì fail | M1 · B |
| VK-30 | Dựng lại video 07 bằng vidkit từ kịch bản, giọng, phụ đề, ảnh và tiếng động của dự án `VP-001` để thử tính khả thi: ra một video đủ cảnh, phụ đề, giọng và tiếng động, qua lint và kiểm tệp; **không cần khớp khung bản 2026-11-11** (D-081) | D-067 mốc 1; D-081; owner, 2026-11-12 | Test: dự án dựng ra tệp đúng khổ, fps, thời lượng, hai luồng; báo cáo khả thi liệt kê chỗ còn thiếu | M1 · B |

### 3.5b. Quy trình dựng (`project`)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-31 | Quy trình sáu bước của D-056; manifest giản đồ 1, đường dẫn ghi bằng `/`; lỗi khi giọng, phụ đề hoặc kịch bản mới hơn manifest; manifest mang số phiên bản giản đồ | D-056; lỗi đường dẫn Windows ở video 06 | Test: manifest viết trên Windows đọc được trên Linux | M3 · B |
| VK-32 | Hai mức chất lượng (nháp, cuối); báo tiến độ và thời gian từng bước; dựng song song nhiều khung vì khung là hàm thuần (VK-01); số tiến trình mặc định là số nhân trừ một (owner, 2026-11-12), chỉnh được bằng `--workers`. Không đặt mục tiêu tốc độ trước khi đo | Manim mức chất lượng (SRC-335); hai bản dựng hiện mất khoảng 6 phút, owner phải chờ | Test: nháp nhanh hơn cuối; số khung hai chế độ bằng nhau; đo thời gian ghi vào `Results` mỗi mốc | M3 · N |
| VK-33 | Bộ nhớ đệm: chỉ dựng lại cảnh có mã hay dữ liệu đổi (khóa là băm của đầu vào). Chỉ làm khi đo thấy dựng lại quá chậm | Manim bộ nhớ đệm (SRC-335); bất biến "không thêm công cụ khi chưa có lý do đo được" | Test: sửa một cảnh chỉ dựng lại cảnh đó | M3 · S |
| VK-34 | Chạy được và test được trên Windows và Linux; đường dẫn, mã hóa tệp, lệnh gọi ffmpeg không phụ thuộc hệ điều hành | D-067 §3 | Test chạy ở cả hai hệ điều hành | M1 · B |
| VK-35 | Xuất dòng thời gian ra tệp mô tả (JSON, mô hình track, clip, marker, metadata, tham chiếu tệp) cho người dựng thuê ngoài; chuyển sang định dạng chuẩn như OpenTimelineIO chỉ khi có người dùng thật | R-19; OpenTimelineIO (SRC-336) | Test: tệp xuất đọc lại ra đúng dòng thời gian | M3 · S |

### 3.6. Ngách và tình huống mẫu (`niche`, ví dụ)
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-36 | **Gói ngách cắm vào được (D-077):** mọi thứ riêng của một ngách nằm trong một gói riêng chọn theo tên, không sửa lõi; hồ sơ ngách là dữ liệu của gói: bảng màu, font, vùng an toàn, thẻ cuối, bộ tiếng động, lời kêu gọi; hồ sơ AMN-8 tái hiện đúng diện mạo hiện nay | D-067 §3; Remotion tham số mặc định (SRC-333) | Test: đổi hồ sơ ngách, màu và font đổi theo mà không sửa hiệu ứng | M4 · B |
| VK-37 | Tình huống mẫu: hiện vật đơn, so sánh hai hiện vật, bản đồ có đường đi, ảnh tư liệu, mốc thời gian; mỗi cái là hàm nhận dữ liệu và trả về cảnh, có ví dụ chạy và test | Video 06 và 07; Editly clip gồm lớp (SRC-334) | Test: mỗi ví dụ dựng ra video ngắn không bị lint | M4 · B |
| VK-38 | Cùng một dòng thời gian cho hai ngôn ngữ: chỉ đổi dữ liệu (chữ, giọng, phụ đề); lệch thời lượng giọng thì cảnh co giãn theo | Hai bản EN và VI của video 07 | Test: cùng cảnh dựng hai ngôn ngữ, lint đều qua | M4 · B |
| VK-39 | Khai báo cảnh bằng tệp dữ liệu (JSON) bên cạnh API Python; chỉ chừa chỗ, làm khi có người dùng không viết Python | Editly mô tả bằng dữ liệu (SRC-334) | Chưa kiểm (mốc S) | M4 · S |

### 3.7. Chung
| ID | Yêu cầu | Nguồn | Cách kiểm | Mốc |
| :--- | :--- | :--- | :--- | :--- |
| VK-40 | Mọi lớp công khai có docstring và ví dụ chạy được; thiếu thì test fail | D-067 §3 | Test quét lớp công khai | M1 · B |
| VK-41 | Test dùng `unittest` có sẵn trong Python, không thêm gói; guard chạy test trước khi cho commit; thời gian chạy test đo ở M1 | D-067 §3; thêm gói là việc chọn công cụ, owner quyết | Guard fail khi test fail | M1 · B |
| VK-43 | Hướng phụ thuộc giữa các mô-đun theo các cạnh của SAD §4, không vòng, nhập qua gói gốc (`media` là chỗ duy nhất gọi ffmpeg) | SAD §4, D-068 | Test quét câu `import`, fail khi có vòng hay đi ngược | M1 · B |
| VK-44 | Tiêm phụ thuộc: lớp nhận cộng tác viên qua hàm khởi tạo; `core`, `scene`, `fx` không vào ra tệp hay tiến trình; không biến toàn cục có trạng thái; chỉ `project` và test được nhập lớp cụ thể (gốc ghép nối) | D-069; `render_lib.py` đang dùng `_PROT`, `_CTX` toàn cục | Test quét `import` và biến cấp mô-đun | M1 · B |
| VK-45 | Bốn tầng test trong bốn thư mục `unit`, `module`, `integration`, `regression`, đối tượng giả trong `tests/fakes/`; guard chạy theo thứ tự đó | D-069 | Cấu trúc thư mục và guard; tầng media không được bỏ qua âm thầm | M1 · B |
| VK-46 | Mỗi yêu cầu `VK-nn` mức B hoặc N được nêu tên trong ít nhất một test | Bất biến "cơ chế hơn trí nhớ" | Test đối chiếu SPEC với các test, fail khi thiếu | M1 · B |
| VK-47 | Mọi triển khai đã đăng ký của một cổng (`Layer`, `Transition`, bộ mã hóa) qua cùng bộ test hợp đồng (Liskov) | D-069 | Test hợp đồng tự chạy trên mọi triển khai trong sổ đăng ký | M1 · B |
| VK-48 | Mỗi lỗi đã sửa để lại một test hồi quy `test_regression_<lỗi>` ghi sự cố; các lỗi đã biết của video 07 là test đầu tiên | D-067 §1 | Danh sách lỗi có test tương ứng | M1 · B |
| VK-49 | Trừu tượng là mặc định: mọi lớp có hành vi là lớp trừu tượng (`abc.ABC`) trong `contracts/` cộng cài đặt trong `impl/`; chỉ kiểu giá trị bất biến và lỗi ở `models/` được là lớp cụ thể và nằm trong danh sách ngoại lệ của test | D-072 (owner) | Test kiến trúc quét mã nguồn theo vị trí và loại lớp | M0 · B |
| VK-50 | Bố cục mã: mỗi tệp tối đa 400 dòng; gốc mô-đun chỉ có `__init__.py`; `contracts/`, `models/`, `impl/` tách nhau; nhập giữa mô-đun chỉ qua gói gốc | D-072 (owner) | Test kiến trúc đếm dòng và quét vị trí, câu `import` | M0 · B |
| VK-51 | Đo thông tin tệp chạy được cả khi máy chỉ có `ffmpeg` mà không có `ffprobe`: thử `ffprobe`, thiếu công cụ thì đọc `ffmpeg -i` | D-073; máy Windows của owner (2026-11-11) | Test parser banner (module) và test đọc clip thật bằng đường lui (integration) | M0 · B |
| VK-52 | Mỗi video có thư mục `produce/` chứa các dự án dựng, mỗi dự án là một thư mục `VP-nnn_<tên>/` với mã vĩnh viễn và `project.json` (đầu vào, khổ khung, nơi ra, đường dẫn tương đối hoặc `repo:`); lệnh `video-check` kiểm đầu vào, sổ tài sản và mã (đúng khuôn, bắt đầu tên thư mục, không trùng, có trong mục lục ngách) | D-079, D-080; owner, 2026-11-12 | Test: dự án đầy đủ không có phát hiện, thiếu đầu vào, tài sản hay mã sai thì báo; hai dự án của video 07 qua kiểm | M1 · B |
| VK-53 | Lệnh `video-new` tạo nhanh thư mục dự án (`produce/VP-nnn_<ngôn ngữ>/` với `project.json`, `scenes.json`, `README.md`): số `VP` là số kế tiếp chưa dùng của kho (không tính số mẫu từ 900), tên theo thư mục video, ngách đọc từ đường dẫn, thêm hàng vào `Videos/README.md` của ngách; `--like` cho bản ngôn ngữ thứ hai dùng chung `scenes.json`; không ghi đè dự án có sẵn | D-080; owner, 2026-11-13 | Test: số kế tiếp, tên, đường dẫn, hàng mục lục, bản dùng chung cảnh, lỗi thư mục có sẵn; dự án tạo ra qua `video-check` chỉ còn báo các đầu vào chưa có | M3 · B |
| VK-57 | Dự án có thể có nhạc nền (`inputs.music` của `project.json`): một đoạn nhạc lặp từ giây 0 đến hết video, thấp hơn giọng `music_below_db` (mặc định 28 dB, trong khoảng gói ngách cho phép, CH-11); bản kê dựng ghi và kiểm tệp nhạc | Owner: video chưa có âm thanh nền (2026-11-13) | Test: mức nhạc đúng công thức, đổi được, không nhạc thì không có cue, mức ngoài khoảng bị từ chối | M2 · B |
| VK-58 | Các khóa chỉnh hiệu ứng viết được trong `scenes.json` và ghi trong USAGE: thẻ có `y` (vị trí) và `size` (cỡ chữ); FX-03 có `dim` (độ tối); FX-06 có `slide`, `push`, `margin`; mọi lớp có `span`, nên một cảnh đổi chi tiết theo từng cụm lời bằng nhiều lớp nối nhau (FX-06 hoặc FX-02 với FX-03 trên cùng một camera) | Owner: thẻ chữ che hình, hiện chi tiết theo lời (video 06, 2026-11-13) | Test: khóa tới đúng hiệu ứng, không có khóa thì giữ giá trị mặc định, hai lớp nối nhau chỉ sáng ở khoảng của mình | M2 · B |
| VK-59 | Lệnh `video-scene <dự án> SC-2 [SC-5 ...]` dựng riêng từng cảnh đã chọn thành một clip ngắn có tiếng (`build/scenes/<tên dự án>_SC-n.mp4`) để xem trước khi dựng cả video: đúng khung hình và đúng đoạn tiếng của cảnh đó trong video (từ lúc cảnh vào, kể cả chỗ chuyển từ cảnh trước, tới lúc cảnh sau bắt đầu); tên cảnh không có thì lỗi kèm danh sách tên; không đụng tới video đầy đủ, bản kê dựng và kết quả rà soát | Owner: dựng cả video mất 6 đến 8 phút chỉ để xem một cảnh vừa đổi (2026-11-13) | Test: lát cắt vẽ đúng khung của cả video; đoạn tiếng cắt đúng độ dài; tên sai báo lỗi, không ghi tệp; trên VP-001 một cảnh ra clip đúng khổ, đúng độ dài, có tiếng và bản kê không đổi | M3 · N |
| VK-60 | Hiệu ứng FX-16 (chia ô chi tiết): nửa trên của khung là một ảnh, nửa dưới chia thành lưới ô (mặc định hai cột); mỗi ô trống cho tới giây của nó (có thể là một cụm lời), rồi hiện dần ra khung của một chi tiết của ảnh thứ hai kèm nhãn ở đáy ô và ở lại tới hết cảnh; nhãn nằm ở đáy ô để phụ đề không đè | Owner: SC-2 video 06, nói tới chi tiết nào của tượng Thích Ca thì hiện chi tiết đó, tối đa bốn ô (2026-11-13) | Test: ô hiện đúng giây và ở lại, bố cục theo thứ tự đọc, hiện dần, nhãn ở đáy ô, tham số sai bị từ chối, khóa viết trong `scenes.json` tới đúng hiệu ứng; ảnh vàng và mẫu hợp đồng lớp | M2 · B |
| VK-61 | Phụ đề không hiện trước lời: khi một câu có khoảng nghỉ bên trong (sau dấu phẩy, dấu hai chấm), thời gian của câu chia theo số chữ trên phần giọng đang nói, không tính khoảng nghỉ; ranh giới cue rơi vào khoảng nghỉ hay ở gần nó (0,4 giây, hay 1 giây khi cue trước kết thúc bằng dấu câu) dời tới lúc giọng nói lại; hai cạnh cue luôn cách nhau ít nhất 0,2 giây (dời cạnh mà làm một cue hết giờ thì giữ chỗ chia theo số chữ); câu không có khoảng nghỉ bên trong chia y như trước | Owner: phụ đề lệch (video 06, 2026-11-13); đo trên giọng thật: 5 cue hiện sớm hay trễ 0,3 đến 0,5 giây | Test: ranh giới vào khoảng nghỉ dời tới cuối khoảng nghỉ, cue vẫn liền nhau và đủ chữ; khoảng nghỉ xa ranh giới không đổi gì; khoảng nghỉ ở ngoài câu bị bỏ qua; `SentenceSpan` mang các khoảng nghỉ bên trong; hồi quy từ video 06 | M2 · B |
| VK-62 | Các khóa của một camera trong `scenes.json` phải theo thứ tự thời gian sau khi cụm lời được đổi ra giây: khóa đứng sau mà rơi trước khóa đứng trước là lỗi nêu cảnh, tên camera, hai khóa và cách sửa, không tự sắp xếp lại (camera sẽ đi tới đi lui giữa các khóa) | Owner: 1:24 đến 1:25 hình tự dịch chuyển không có lý do (video 06, 2026-11-13) | Test hồi quy: khóa sai thứ tự báo lỗi, khóa đúng thứ tự dựng như cũ; mọi dự án hiện có qua lint | M2 · B |
| VK-63 | Hiệu ứng FX-17 (đoạn phim): một clip trong tệp video phát trong khung từ giây `from` của clip, `speed` giây clip cho mỗi giây cảnh, vừa khung (`cover`, cắt phần thừa quanh `focus`) hay giữ nguyên trên nền đen (`contain`), có đẩy chậm `push`, hạt phim `grain`, tối bốn góc `vignette` và mờ vào ra `fade`; tệp nằm trong `clips` của `scenes.json` (VA ID tới đường dẫn tính từ thư mục ảnh); đoạn phim được cắt một lần ra các ảnh đánh số trong thư mục đệm rồi đọc lại từng khung theo `t`, nên khung chỉ phụ thuộc `t` (VK-01); span dài hơn đoạn clip là lỗi nêu số giây còn lại; tiếng của clip bị bỏ | Owner: có phim thật của Lầu Năm Góc (5/8/1964) nên dùng phim, không lấy khung hình làm ảnh ([D-100](../../../Docs/Decisions/D-100_amn13-sound-self-made.md), [D-101](../../../Docs/Decisions/D-101_vidkit-fx17-footage-clip.md), 2026-11-15) | Test: khung theo thời gian và tốc độ, vừa khung và giữ khung, tiêu điểm, đẩy chậm, hạt phim tất định, tối góc, mờ vào ra, tham số sai bị từ chối; cắt thật bằng ffmpeg và dùng lại bộ đệm; ảnh vàng `FX-17.png` | M2 · B |
| VK-64 | Nhạc nền theo cảnh và tiếng động nối vòng: (a) một cảnh trong `scenes.json` có `music` (`id` của tệp `BGM-nn_*.mp3` trong `music_dir` của `project.json`, `below_db`, `fade`, `from`, `until`) thì nhạc đó phát từ đầu cảnh tới hết cảnh, thấp hơn giọng `below_db` (mặc định 28, trong khoảng gói ngách), nối vòng nếu tệp ngắn, mờ vào ở đầu và mờ ra trong những giây đầu của cảnh sau nên hai cảnh có nhạc chuyển chéo (`music` cũng có thể là danh sách nhiều mục nối nhau trong một cảnh); cảnh không có `music` (hoặc `false`) không có nhạc riêng; (b) một tiếng động có `loop`, `until` hay `seconds`, `fade`: lặp tệp cho đủ thời gian từ `at`, cắt đúng, mờ vào và mờ ra bên trong, nên nền 12 đến 20 giây phủ trọn cảnh; (c) `SoundCue` có `seconds`, `fade_in`, `fade_out` | Owner: đổi nhạc theo cảnh; nền dài chỉ phát một lần để lại đoạn im ([D-103](../../../Docs/Decisions/D-103_vidkit-scene-music-and-looped-effects.md), 2026-11-15) | Test: cue có `seconds` nối vòng, cắt, mờ đúng thứ tự trong lệnh ffmpeg; trộn thật bằng ffmpeg: tiếng nối vòng không hở, mờ ở hai đầu, im lặng sau; nhạc từng cảnh đúng giây, mức, mờ, chuyển chéo; thiếu `music_dir`, tệp, mức ngoài khoảng, `until` trước `from` bị từ chối | M2 · B |
| VK-65 | Dấu nhịp và báo cáo nhịp: (a) kịch bản có thể ghi dấu nhịp trong ô lời của cảnh: `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]` (bỏ dấu cũng được), đặt sau chữ cuối của câu cần nghỉ; các dấu này không phải lời đọc nên không ảnh hưởng gióng chữ; (b) gói ngách đặt `pacing`: số giây của từng loại nghỉ (`short`, `medium`, `long`, `silence`), đoạn nói liền dài nhất không có hơi thở (`longest_speech`) và khoảng hở kết thúc một đoạn (`run_break`); (c) lệnh `video-pacing <dự án>` đo từ phụ đề (cắt theo khoảng nghỉ của giọng) và in cho từng cảnh: số hơi thở, hơi thở mỗi phút, đoạn nói liền dài nhất, rồi các dòng `FLAG`: `PACE-SHORT` (nghỉ ngắn hơn đã dặn), `PACE-LONG` (dài hơn), `PACE-RUN` (nói liền quá giới hạn), `PACE-MARK` (dấu nằm giữa câu, không đo được); thoát 1 khi có phát hiện; không sửa tệp nào | Owner: video dài phải dựng như phim, có nghỉ dừng đúng lúc, không đọc liền như Shorts ([D-105](../../../Docs/Decisions/D-105_vidkit-pacing-marks-and-report.md), 2026-11-15) | Test: dấu thành vị trí chữ đúng, thẻ khác bị bỏ; khoảng hở trong, dưới, trên khoảng của loại nghỉ; dấu giữa câu; dấu cảnh sau đếm từ chữ cảnh trước; đoạn nói liền quá dài và đếm hơi thở; gói ngách đổi được số giây, giới hạn 0 bị từ chối; báo cáo in có dòng `FLAG` | M2 · B |
| VK-56 | Thẻ chữ (FX-07, FX-09, FX-10) có nhiều vai chữ: `title` (màu nhấn, đậm, lớn), `strong` (đậm, màu chữ: dòng thường), `body` (thường, nhỏ hơn), `accent` (màu nhấn, nhỏ nhất) và `rule` (đường kẻ ngăn); trong `scenes.json` một dòng là chuỗi, `"---"` (đường kẻ) hay `{"text", "style"}`; vai lạ là lỗi nêu cảnh | Owner: thẻ nguồn kiểu có tiêu đề vàng, dòng đậm, dòng thường và đường kẻ (2026-11-13, mẫu thẻ video 05) | Test: thẻ nhiều vai vẽ chữ màu nhấn, nằm trong khung; chuỗi thường vẽ y như dòng `strong`; vai lạ bị từ chối | M2 · B |
| VK-55 | Lệnh `video-next` cho một dự án (hay mọi dự án của một video) biết đang ở giai đoạn nào và việc kế tiếp, kèm lệnh cần chạy khi có công cụ làm: kịch bản, tệp cảnh, giọng (ghép clip hay thu thêm, nêu cảnh còn thiếu), phụ đề, đầu vào và sổ tài sản, dựng, rà soát (nêu các dòng REVIEW); không sửa tệp nào | Owner: AI khác phải đọc quá nhiều tài liệu mới dùng được kit (2026-11-13) | Test: từng giai đoạn nêu đúng một việc theo thứ tự; thư mục video liệt kê từng dự án; không có dự án là lỗi kèm cách sửa | M2 · B |
| VK-54 | Lệnh `video-join-voice` ghép các clip giọng theo cảnh (`SC-1.mp3`, `SC-2.mp3`...) thành một tệp giọng của video: mỗi clip nguyên vẹn, khoảng nghỉ giữa cảnh và trước cảnh cuối, đầu và cuối theo gói ngách; thiếu clip của một cảnh trong kịch bản thì lỗi nêu cảnh | Owner ghi giọng từng cảnh (video 06, 2026-11-13) | Test: độ dài bằng tổng clip và khoảng nghỉ; mỗi clip còn đủ mức; thiếu clip, clip khác tần số, danh sách rỗng bị báo | M2 · B |
| VK-42 | Thông báo lỗi nêu tệp, cảnh, giây gây lỗi và cách sửa | Lỗi "SRT words differ at word 178" khó hiểu khi gặp | Test: ba lỗi thường gặp có thông báo đủ ba thông tin | M1 · N |

## 4. Mốc và yêu cầu
| Mốc | Phạm vi | Yêu cầu bắt buộc | Xong khi |
| :--- | :--- | :--- | :--- |
| M0 | Walking skeleton: lát cắt mỏng xuyên mười mô-đun (D-071) | Một phần mỏng của VK-01, 03, 04, 05, 07, 12, 16, 18, 19, 29, 40, 42 đến 45, 48 (chi tiết ở [SKELETON](SKELETON.md) §9) | Dựng được clip 2 giây qua một lệnh, bốn tầng test xanh |
| M1 | `core`, `fx`, tài nguyên cơ bản | VK-01 đến 08, 10 đến 16, 18, 29, 30, 34, 40, 41, 43 đến 48 | VK-30: video 07 dựng lại bằng vidkit và báo cáo khả thi (D-081); guard chạy test |
| M2 | `audio`, `qa` | VK-21 đến 24, 26 đến 28 | Bộ kiểm cũ và mới cho cùng kết quả trên video 07 |
| M3 | `project` | VK-20, 31 | Dựng video 07 bằng một lệnh, manifest đúng giản đồ |
| M4 | `niche`, tình huống mẫu | VK-17, 36 đến 38 | Hồ sơ AMN-8 và năm tình huống mẫu có test |
| M5 | Video 06 và tài liệu | Toàn bộ yêu cầu B còn lại | Video 06 dựng lại bằng vidkit; `render_lib.py` có thể gỡ |

Mục N (nên có) làm khi mốc của nó còn chỗ; mục S (sau) không làm cho tới khi có trường hợp thật và được ghi quyết định riêng.

## 5. Ngoài phạm vi
- Giao diện đồ họa xem trước (Remotion Studio, SRC-333): đã có dựng một khung (VK-02) và tờ ghép từng giây (VK-27).
- Tạo ảnh, giọng, nhạc bằng AI; đăng bài; đọc số liệu kênh.
- Thư viện bên thứ ba thay Pillow và ffmpeg (MoviePy, Editly, Remotion): thêm công cụ là việc owner quyết (Tier C của dự án) và chỉ cân nhắc khi đo được cái cản.
- Chuyển cảnh GPU (Editly cần `headless-gl`, khó cài ở một số máy, SRC-334).
- C++: chỉ cân nhắc cho hàm đo được là chỗ chậm (D-067 §3 mục 5).

## 6. Chờ và tiếp theo
- **Chờ owner:** duyệt đặc tả; chọn ngôn ngữ của tên và docstring trong mã (đề xuất tiếng Anh, đặc tả giữ tiếng Việt).
- **Tiếp theo:** mốc 1, theo [SAD](SAD.md).
