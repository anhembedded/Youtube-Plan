# vidkit — Soát xét thiết kế và tốc độ (2026-11)

**Trạng thái:** 1.0 (2026-11-17), bản soát xét của người bảo trì ([D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)). **Việc làm theo:** [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc đang soát:** [SAD](../SAD.md) v0.3.

## At a glance
- **Vấn đề:** vidkit chạy được và có 735 test xanh, nhưng ba lỗi chức năng lọt qua test, nhiều chỗ nối giữa các mô-đun dựa vào quy ước ngầm thay vì hợp đồng, và tốc độ dựng ở khổ thật (1080 × 1920, 30 khung/giây) vẫn ở mức 121 đến 151 ms mỗi khung khi chạy một tiến trình.
- **Kết luận:** kiến trúc mười mô-đun, phụ thuộc một chiều và bốn tầng test là nền tốt, giữ nguyên. Cần sửa 17 vấn đề `PRB-1` đến `PRB-17` (mục 3): 3 lỗi chức năng, 9 điểm yếu thiết kế, 5 điểm nghẽn tốc độ.
- **Không làm ở đây:** không sửa mã; không đo trên máy của owner; không đo đường tăng tốc OpenCV và GPU (máy đo không có).
- **Giới hạn:** mọi số đo là trên máy đám mây 4 nhân ảo (mục 1); số trên máy owner sẽ khác và được đo ở EPIC-016A.
- **Xong khi:** mỗi `PRB-n` có một task của EPIC-016 nhận, hoặc ghi rõ không làm và vì sao.
- **Chờ:** owner đọc và cho bắt đầu EPIC-016.
- **Tiếp theo:** EPIC-016A (phép đo lặp lại được) và EPIC-016B (sửa ba lỗi).

## 1. Phạm vi và cách soát
- **Mã được soát:** `tools/vidkit/vidkit/` ở commit `70da5b4` (13.696 dòng, 262 tệp, mười mô-đun); đọc toàn bộ `render`, `scene`, phần vẽ của `core`, các hiệu ứng chính của `fx`, `qa`, `media`, và gốc ghép nối `project`.
- **Máy đo:** máy đám mây Linux, 4 nhân ảo, 15 GB RAM, không có card đồ họa; Python 3.13.18, Pillow 12.3.0, ffmpeg 6.1.1; không cài OpenCV và NumPy, nên mọi số là của đường Pillow và `libx264`.
- **Dự án đo:** (a) dự án mẫu `examples/sample-video` (`VP-901_en`), chép ra thư mục tạm và đặt khổ 1080 × 1920, 30 khung/giây (702 khung, 23,4 giây); (b) video 07 thật `VP-001_en` (2.175 khung, 72,5 giây), đo mỗi khung thứ sáu.
- **Cách đo thời gian vẽ:** dựng cảnh bằng `compose_video(..., accel="pillow")`, gọi `scene.frame(t, ctx)` cho từng khung trong một tiến trình, bấm giờ quanh `draw` của từng lớp và chạy `cProfile` quanh `frame`. Thời gian cả lệnh đo bằng đồng hồ quanh `video-build` và `video-review`.
- **Nhãn:** "Đo" là số tôi đo ngày 2026-11-17 theo cách trên; "Đọc mã" là điều thấy trong mã nhưng chưa chạy lại được trên máy này.

## 2. Số đo (2026-11-17)

### 2.1 Bộ test
| Tầng | Số test | Thời gian |
| :--- | :-: | :-: |
| unit | 157 | 0,6 s |
| module | 498 | 21,5 s |
| integration | 41 | 83,6 s |
| regression | 39 | 3,0 s |
| Cả bốn tầng | 735, đều xanh | 108,7 s |

### 2.2 Thời gian dựng, dự án mẫu ở 1080 × 1920, 30 khung/giây (702 khung)
| Phép đo | Kết quả |
| :--- | :--- |
| Vẽ khung, một tiến trình (`scene.frame`) | 136,4 ms mỗi khung (95,8 s) |
| Đổi khung sang RGB rồi sang byte để gửi bộ mã hóa | 3,6 + 2,5 = 6,0 ms mỗi khung; 6,2 MB mỗi khung |
| `video-build --workers 1` (vẽ và mã hóa) | 105,7 s, 151 ms mỗi khung |
| `video-build` mặc định (3 tiến trình trên 4 nhân) | 43,4 s, 62 ms mỗi khung: nhanh gấp 2,44 lần với 3 tiến trình |
| CPU dùng trong lúc `video-build` mặc định (3 tiến trình vẽ trên 4 nhân) | 79 % của 4 nhân: ba tiến trình vẽ làm việc bằng 2,3 nhân, ffmpeg 0,7 nhân, tiến trình cha 0,2 nhân |
| `video-build --workers 4`; `--workers 6` (cùng máy 4 nhân) | 41,8 s, 92 % của 4 nhân; 41,8 s, 93 % (không nhanh thêm) |
| `video-review` không vẽ tờ ghép (5 lượt giải mã) | 16,1 s cho video 23,4 s |
| `video-review` có tờ ghép (24 khung) | 17,6 s |
| Dự án mẫu ở khổ đã commit (540 × 960, 15 khung/giây, 351 khung), một tiến trình | 64,7 ms mỗi khung |

Thời gian vẽ chia theo phép tính của Pillow (cùng lượt đo 702 khung): `resize` (lấy mẫu LANCZOS) 47,2 s (49 %); `gaussian_blur` 24,7 s (26 %); `alpha_composite` 7,1 s (7 %); vẽ chữ 5,5 s (6 %).

### 2.3 Thời gian vẽ theo lớp
| Lớp | Dự án mẫu 1080 × 1920: phần thời gian, ms mỗi lần vẽ | `VP-001_en`: phần thời gian, ms mỗi lần vẽ |
| :--- | :-: | :-: |
| `InfoCard` (`info-card`, 09, 10) | 37,2 %; 93,4 | 3,0 %; 11,0 |
| `SplitCompare` (`split-compare`) | 21,0 %; 80,0 | 30,1 %; 172,2 |
| `ImageLayer` (`micro-push`) | 19,8 %; 69,4 | 6,4 %; 106,7 |
| `PanTiltReveal` (`pan-and-tilt-reveal`) | 12,7 %; 56,1 | 44,7 %; 66,2 |
| `Spotlight` (`spotlight`) | 3,5 %; 33,0 | 1,5 %; 35,4 |
| `Timeline` (`timeline`) | 3,3 %; 44,8 | 4,0 %; 55,9 |
| `SubtitleLayer` (`subtitles`) | 2,4 %; 3,1 | 6,4 %; 7,3 |
| `MapJourney` (`map-journey`) | không có | 2,8 %; 70,6 |
| `Loupe` (`loupe-inset`) | không có | 1,1 %; 22,8 |
| `SourceLineLayer`, `TextLayer` | 0,3 %; dưới 0,5 | 0,2 %; dưới 0,5 |

`VP-001_en` vẽ trung bình 121,4 ms mỗi khung (363 khung được đo). Con số cơ sở ghi ở EPIC-009R cho cùng video là khoảng 124 ms mỗi khung: ở khổ thật, đường Pillow một tiến trình chưa nhanh hơn trước EPIC-014 một cách đo được.

### 2.4 Bảy dự án thật có còn dựng cảnh được không (`video-build --lint-only`)
| Dự án | Kết quả |
| :--- | :--- |
| `VP-001_en`, `VP-002_vi`, `VP-006_vi`, `VP-007_vi` | Dựng cảnh và lint sạch |
| `VP-003_en`, `VP-004_vi` | Dừng: "the bed would sit 28 dB under the voice, outside 18 to 26 dB" (`PRB-3`) |
| `VP-005_vi` | Dừng: chưa có tệp phụ đề (đầu vào chưa làm, không phải lỗi của bộ công cụ) |

## 3. Vấn đề (PRB-1 đến PRB-17)
Mỗi vấn đề chỉ nêu chỗ đau và nguyên nhân; cách sửa nằm ở task nhận nó.

### 3.1 Lỗi chức năng
| ID | Vấn đề | Bằng chứng | Hậu quả |
| :--- | :--- | :--- | :--- |
| PRB-1 | `video-review --niche <ngách>` dừng với `NameError` khi không kèm `--repo` | Đo: chạy lại được. `project/impl/video_review_cli.py:63` gọi `_repo_root` mà tệp không nhập tên này | Không dùng được ngưỡng của gói ngách khi kiểm một tệp video rời |
| PRB-2 | Tùy chọn `--accel` được nhận nhưng không tới nơi dùng ở `video-make` và `video-scene`; `video-frame` không có tùy chọn này | Đọc mã: `video_make_cli.py:78` tự dựng `argparse.Namespace` thiếu `accel`; `video_scene_cli.py:65` gọi `compose_video` không truyền; `video_build_cli.py:96` lấy mặc định `auto` | Gõ `--accel pillow` vẫn có thể dựng bằng đường OpenCV; khung xem thử và video có thể khác điểm ảnh. Cùng cơ chế với lỗi `--clips` ngày 2026-11-16 đã ghi trong `KNOWN_DEFECTS` |
| PRB-3 | Hai trong bảy dự án thật không còn dựng cảnh được sau khi đổi mức nhạc của ngách (D-132) | Đo: mục 2.4. Mức mặc định 28 dB là số viết thẳng trong `project_video_builder.py:198` và `:251`, nằm ngoài khoảng 18 đến 26 của gói ngách | Video đã làm không dựng lại được nếu không sửa tệp cảnh; không có phép kiểm nào báo khi một thay đổi của bộ công cụ hay gói ngách làm hỏng dự án đã có |

### 3.2 Thiết kế
| ID | Vấn đề | Bằng chứng | Hậu quả |
| :--- | :--- | :--- | :--- |
| PRB-4 | Hợp đồng ngầm trên ảnh: bốn thuộc tính riêng gắn vào ảnh Pillow (`_patch`, `_opaque`, `_ink_bounds`, `_shm_array`) mang nghĩa giữa `fx`, `core` và `render`; bộ vẽ chữ trả về lớp trong suốt to bằng cả khung cho một dòng chữ nhỏ | Khoảng 20 dòng trong 7 tệp (`ink_cache.py:29`, `pillow_canvas.py:43-51,65`, `pillow_text.py:110-119`, `padded_lanczos_sampler.py:76`, `cv_lanczos_sampler.py:53,88`, `mini_map.py:163,173`, `parallel_scene_renderer.py:35`); hợp đồng `Canvas`, `TextRenderer`, `ImageSampler` không nhắc tới | Một lần `copy()` hay `convert()` làm mất thuộc tính mà không báo, mã rẽ sang nhánh khác; một cài đặt `Canvas` khác không thể đúng nếu không biết bí mật này (trái nguyên tắc thay thế được) |
| PRB-5 | Dựng song song dựa vào thứ nằm ngoài hợp đồng | `core/models/types.py:18-27`: biến toàn cục `_picture_reducer` đổi được (quy tắc mã 2.2 cấm); `parallel_scene_renderer.py:28-29`: dùng `shm._mmap` là phần riêng của CPython; `:83-90`: trạng thái treo trên thuộc tính của hàm; `:126-144`: xóa bộ đệm bằng cách dò mọi đối tượng có thuộc tính tên `_cache` hay `_work`, mỗi 300 khung; `:59`: `except (OSError, Exception): return None` | Có thể hỏng khi đổi phiên bản Python; lỗi bị nuốt; một lớp đặt tên bộ đệm khác đi là rò bộ nhớ hoặc không được dọn; khó test |
| PRB-6 | Lệnh vừa nối dây vừa chạy: 12 tệp `*_cli.py` tự tạo bộ thích ứng bên trong hàm lệnh và gọi nhau bằng `argparse.Namespace` dựng tay | 54 chỗ tạo bộ thích ứng trong 12 tệp (`FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())` lặp 4 chỗ); 3 chỗ nhập trễ `from .cli import renderer` để tránh vòng nhập; tên riêng `_repo_root` được 10 chỗ ở tệp khác dùng | Các bước của quy trình không test được bằng đối tượng giả (trái quy tắc mã mục 2); thêm một tùy chọn phải sửa nhiều chỗ, quên một chỗ là thành `PRB-1`, `PRB-2` |
| PRB-7 | Tệp cảnh `scenes.json` không có mô hình: được đọc như `dict` thô ở bộ dựng và ở từng nhà máy hiệu ứng | 136 chỗ `spec.get(...)`, `need(spec, ...)` trong `project/impl`; không có số phiên bản giản đồ (`project.json` có); `scene_file_guard.py` biến mọi `KeyError`, `TypeError`, `ValueError`, `IndexError`, kể cả lỗi của chính bộ công cụ, thành "a value in the scene file is not usable"; `ProjectVideoBuilder` 261 dòng, 14 tham số khởi tạo, lo cả hình, máy quay, tiếng động, nhạc và độ lớn | Sai chính tả một khóa không bị báo (lặng lẽ dùng mặc định); lỗi hiện từng cái một sau mỗi lần chạy; lỗi lập trình bị che thành lỗi của người viết tệp cảnh; giá trị mặc định nằm rải rác (gốc của `PRB-3`) |
| PRB-8 | Hai đường dựng và hai khái niệm ngách sống song song | Lệnh `build` đi qua `StandardClipBuilder`, `NicheProfile` và các tình huống mẫu của mô-đun `niche`; mọi lệnh `video-*` đi qua `ProjectVideoBuilder` và `NichePack` (nằm trong `project`). `FnLayer` không còn mã sản xuất nào dùng; `ImageLayer` giữ "đường cũ" không có bộ lấy mẫu; `ImageCamera` không có test; dữ liệu trình diễn của một ngách nằm trong mã (`amn_fx_demo_specs.py`) trái AD-7. `project` chiếm 3.643 trong 13.696 dòng (27 %) | Người đọc SAD tìm hồ sơ ngách ở `niche` nhưng mã thật ở `project`; mã không dùng vẫn phải giữ xanh; gốc ghép nối thành nơi chứa nghiệp vụ |
| PRB-9 | Hợp đồng `Layer` lỏng | `kind` là chuỗi tự do: 5 giá trị đang dùng (`image`, `text`, `source_line`, `transition`, `overlay`) trong khi hợp đồng ghi 3 (`scene/contracts/layer.py:14`); `span` là bộ hai số dù đã có kiểu `Span`; `Scene.layers` của chuỗi cảnh trả về rỗng; hiệu ứng rẽ nhánh theo chuỗi `card_style == "label"` (`cards.py:38`, `dateline.py:70,103`, `source_tag.py:100,144`) và `cards.py:38` tạo bộ vẽ thẻ mới ở mỗi khung; `scene` nhập lớp cụ thể `PillowCanvas` (`layered_scene.py:4`, `dissolve_layer.py:4`); 23 trong 41 tệp của `fx` nhập thẳng Pillow | Quy tắc lint lọc theo chuỗi dễ bỏ sót loại lớp mới; thêm một kiểu thẻ phải sửa nhiều hiệu ứng (trái nguyên tắc mở để thêm, đóng với sửa); cổng `Canvas` và `TextRenderer` trên thực tế không thay được |
| PRB-10 | Hình phụ thuộc vào máy: `--accel auto` chọn bộ lấy mẫu OpenCV khi máy có cài gói | Đọc mã: `render_adapters.py:46-48`; `cv_lanczos_sampler.py:83` mặc định nội suy bậc ba (`INTER_CUBIC`) dù tên lớp là Lanczos, thu nhỏ trước bằng `INTER_AREA`. Chưa chạy được trên máy đo (không có OpenCV) | Cùng một dự án cho điểm ảnh khác nhau trên hai máy; ảnh vàng (dựng bằng Pillow) không bảo vệ đường này; chưa có ai quyết đường nào là hình chuẩn của video giao |
| PRB-11 | Khó đọc: giới hạn 400 dòng mỗi tệp và 40 dòng mỗi hàm được giữ bằng cách dồn dòng | Đo: 1.179 dòng dài hơn 120 ký tự, 383 dòng hơn 160, 74 dòng hơn 200, dài nhất 884 ký tự (`audio/__init__.py`) | Khác biệt giữa hai bản mã (diff) không đọc được; rà soát độc lập kém hiệu quả |
| PRB-12 | Số đo tốc độ đã ghi không so cùng thứ, và không có phép đo lặp lại được | EPIC-014F ghi "nhanh gấp 5,9 lần" khi so 124 ms mỗi khung của `VP-001_en` (1080 × 1920, 30 khung/giây) với dự án mẫu; dự án mẫu trong repo là 540 × 960, 15 khung/giây (351 khung, khớp con số 351 đã ghi), và mốc "43,5 s" của nó là 124 ms nhân 351, không phải số đo. Không có lệnh đo chuẩn, bản dựng không in thời gian từng bước | Không biết việc tối ưu nào có ích thật; số ở mục 2.3 cho thấy tốc độ vẽ ở khổ thật chưa đổi |

### 3.3 Tốc độ
| ID | Vấn đề | Bằng chứng | Hậu quả |
| :--- | :--- | :--- | :--- |
| PRB-13 | Lấy mẫu ảnh chiếm phần lớn thời gian và không có bản nháp khổ nhỏ | Đo: `resize` 49 % ở dự án mẫu; ba lớp lấy mẫu chiếm 81 % ở `VP-001_en`, 56 đến 172 ms mỗi lần vẽ. `--quality sample` chỉ đổi bộ mã hóa, không đổi khổ vẽ | Xem thử một lần cắt cũng tốn như bản cuối |
| PRB-14 | Nội dung đứng yên vẫn bị vẽ lại ở mọi khung | Đo: `InfoCard` 93 ms mỗi lần vẽ ở 1080 × 1920 (nền thẻ, làm mờ quầng sáng trên cả khung, từng dòng chữ), `Spotlight` 33 đến 35 ms, `Timeline` 45 đến 56 ms; `gaussian_blur` 26 % tổng thời gian. Đọc mã: phụ đề vẽ lại ở mỗi bước mờ dần vì khóa đệm chứa độ mờ (`subtitle_layer.py`, `_render`); mặt nạ tối viền của `footage-clip` dựng lại mỗi khung | Một thẻ hiện 5 giây tốn như 150 khung hình khác nhau |
| PRB-15 | `FootageLayer` làm bẩn bộ đệm của bộ lấy mẫu | Đọc mã (`footage_layer.py`, `draw`): mỗi khung tạo một `Picture` mới, mà bộ đệm 16 chỗ của bộ lấy mẫu lấy khóa theo danh tính của `Picture`; ảnh còn bị đổi RGB sang RGBA rồi lại sang RGB. Chưa đo (hai dự án đo không có `footage-clip`) | Trong cảnh có phim tư liệu, bản chuẩn bị sẵn của ảnh tĩnh bị đẩy khỏi bộ đệm và phải làm lại |
| PRB-16 | Dựng song song không dùng hết máy và chưa tỉ lệ với số tiến trình | Đo: 3 tiến trình cho 2,44 lần và chỉ dùng 79 % của 4 nhân; thêm tiến trình thứ tư nhanh hơn 13 %. Đọc mã: `workers_for` (`project/impl/cli.py:38-46`) chọn một nửa số luồng trên máy nhiều hơn 4 luồng (12 luồng thì 6 tiến trình), mỗi tiến trình vẽ chỉ chạy một luồng; card đồ họa chỉ làm việc mã hóa, không vẽ. Mỗi khung (6,2 MB) đi từ tiến trình con về tiến trình cha bằng `pickle`, rồi đi tiếp qua ống vào ffmpeg; chưa tách được phần của việc chuyển khung và phần của bộ mã hóa | Owner thấy khi dựng không tài nguyên nào chạy hết (chat 2026-11-17): trên máy 12 luồng, tối đa khoảng một nửa CPU được dùng để vẽ; thêm nhân không thêm tốc độ tương ứng; video dài 8 đến 15 phút (D-114) chịu nặng nhất |
| PRB-17 | Hậu kiểm giải mã cả tệp một lần cho mỗi câu hỏi | Đo: 16,1 s cho video 23,4 s. Đọc mã: `ffmpeg_meter.py` chạy 5 lượt (độ lớn, khoảng lặng, độ sáng, khung đen, khung đứng); tờ ghép chạy một tiến trình ffmpeg cho mỗi khung. D-116 mục 3 đã định gộp vào một lượt nhưng mới bỏ được lượt đo lặp | Thời gian hậu kiểm tăng theo độ dài video (chưa đo trên video dài) |

### 3.4 Ghi nhận nhỏ (xử lý trong task gần nhất, không lập task riêng)
- `FfmpegEncoder.encode` chỉ đọc luồng lỗi của ffmpeg sau khi ghi xong mọi khung; nếu ffmpeg in nhiều lỗi, ống đầy và cả hai bên chờ nhau. Đọc mã, chưa gặp.
- `SequentialScene.frame` dò tuyến tính qua mọi cảnh ở mỗi khung; nhỏ với video ngắn, tăng theo số cảnh của video dài.
- `make_encoder` và các hàm lệnh in thẳng ra màn hình thay vì qua `Reporter`.
- `VP-005_vi` báo thiếu tệp bằng lỗi hệ điều hành thô, không có gợi ý cách sửa (VK-42).

## 4. Tiêu chí đánh giá cho việc sửa (CR-1 đến CR-6)
| ID | Tiêu chí | Chỉ tiêu và cách đo | Cho |
| :--- | :--- | :--- | :--- |
| CR-1 | Hình không đổi khi không chủ ý đổi | 0 điểm ảnh khác trên mọi ảnh vàng và trên khung của `VP-001_en` trước và sau mỗi task; mọi thay đổi hình có chủ ý cần owner xem khung và đồng ý | Mọi PRB |
| CR-2 | Dự án đã có vẫn chạy | Mọi dự án `VP-nnn` có đủ đầu vào dựng cảnh và lint như trước, không phải sửa `project.json` hay `scenes.json`; đo bằng phép kiểm của EPIC-016B | PRB-3, PRB-6, PRB-7, PRB-8 |
| CR-3 | Mỗi lỗi để lại một test hồi quy | Một test `test_regression_<lỗi>` đỏ trước khi sửa và xanh sau khi sửa (quy tắc mã mục 4) | PRB-1, PRB-2, PRB-3 |
| CR-4 | Tốc độ được đo, không ước | Số ms mỗi khung và thời gian từng bước, đo bằng lệnh đo của EPIC-016A trên cùng dự án, cùng máy, trước và sau; chỉ tiêu cụ thể chốt sau khi có số của máy owner | PRB-12 đến PRB-17 |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | 0 thuộc tính riêng gắn lên ảnh, 0 biến toàn cục đổi được, 0 chỗ dùng phần riêng của trình thông dịch; có test kiến trúc giữ các số này ở 0 | PRB-4, PRB-5, PRB-9 |
| CR-6 | Chạy được trên Linux và Windows không có card rời | Bốn tầng test xanh với chỉ Pillow và ffmpeg (D-116) | Mọi PRB |

## 5. Điều đang tốt, giữ nguyên
- Mười mô-đun với chiều phụ thuộc một chiều được test giữ (`test_dependencies.py`); cổng do mô-đun cần nó khai báo.
- Khung là hàm thuần của `t` và `ctx`, nên dựng song song và dựng một khung lẻ đều đúng (VK-01, VK-02).
- Bốn tầng test, ảnh vàng, truy vết yêu cầu `VK-nn` tới test, và danh sách ngoại lệ chỉ được co lại.
- Lỗi mang tệp, cảnh, giây và cách sửa (`VidkitError`).
- Bộ mã hóa phần cứng có phép thử thật và tự lùi về `libx264` (EPIC-014D); bộ đệm chữ tĩnh của EPIC-014A cho kết quả đo được (`SourceLineLayer`, `TextLayer` dưới 0,5 ms mỗi lần vẽ).

## 6. Chưa soát
- Chưa đọc kỹ từng dòng của `audio` (1.591 dòng) và `assets`; chưa soát tài liệu thiết kế từng mô-đun so với mã.
- Chưa chạy trên Windows, chưa chạy với OpenCV, NumPy hay card đồ họa: `PRB-2`, `PRB-10`, `PRB-15` là điều đọc trong mã.
- Chưa đo bộ nhớ khi dựng video dài.

## 7. Tiếp theo
Việc sửa được chia thành 14 task ở [EPIC-016](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md), theo thứ tự: đo trước (A), sửa lỗi (B), thiết kế (C đến G, L, M), tốc độ (H đến K), đóng (N). Owner duyệt việc bắt đầu.

## 8. Trạng thái các vấn đề (2026-11-29)
| PRB | Trạng thái | Bằng chứng |
| :--- | :--- | :--- |
| PRB-1 | Đã sửa | [EPIC-016B](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016B_fix-three-defects-and-project-check.md) (`video_review_cli.py`, test hồi quy) |
| PRB-2 | Đã sửa | [EPIC-016B](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016B_fix-three-defects-and-project-check.md) (`--accel` nối qua `video_make_cli.py`, `video_scene_cli.py`, `video_frame_cli.py`) |
| PRB-3 | Đã sửa | [EPIC-016B](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016B_fix-three-defects-and-project-check.md) (`project_video_builder.py` dùng mức nhạc của gói ngách D-132) |
| PRB-4 | Đã sửa | [EPIC-016E](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016E_image-patch-type.md) (`ImagePatch`, test kiến trúc AST giữ 0 thuộc tính riêng) |
| PRB-5 | Đã sửa | [EPIC-016F](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016F_parallel-render-inside-contracts.md) (`SharedMemoryPictureSharer`, xóa `_picture_reducer` và `_mmap`, `clear_cache()`) |
| PRB-6 | Đã sửa | [EPIC-016C](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016C_commands-with-one-wiring-place.md) (`CommandWiring` làm nơi nối dây duy nhất) |
| PRB-7 | Đã sửa | [EPIC-016D](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016D_scene-file-model-and-validation.md) (`SceneModel`, tách `ProjectSceneBuilder` và `ProjectAudioPlanner`) |
| PRB-8 | Còn | [EPIC-016L](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016L_one-build-path.md) chưa làm (`StandardClipBuilder` và `ProjectVideoBuilder` vẫn song song) |
| PRB-9 | Đã sửa | [EPIC-016G](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016G_layer-contract-and-theme-strategies.md) (`LayerKind`, `Layer.span: Span`, `CanvasFactory` qua `Ctx`, `CardStyle`) |
| PRB-10 | Đã sửa | [EPIC-016I](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016I_one-reference-sampler.md) (`CvCubicSampler` / `PaddedLanczosSampler` trong `test_epic016i_sampler.py`) |
| PRB-11 | Còn | [EPIC-016M](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016M_line-length-limit.md) chưa làm (chưa có test giữ giới hạn độ dài dòng) |
| PRB-12 | Đã sửa | [EPIC-016A](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016A_benchmark-command-and-baseline.md) (`video-bench`, `docs/benchmarks/2026-11_baseline.md`) |
| PRB-13 | Đã sửa | [EPIC-016J](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016J_draft-render-size.md) (`--draft-scale`) và `EPIC-025` (`--quality preview` 480p @ 10 fps) |
| PRB-14 | Đã sửa | [EPIC-016H](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016H_cache-static-content.md) (`static_spans`, `clear_cache()`, `InfoCard` giảm `143,0 -> 2,4 ms`) |
| PRB-15 | Đã sửa | [EPIC-016I](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016I_one-reference-sampler.md) (chuẩn hóa bộ đệm lấy mẫu và `FootageLayer`) |
| PRB-16 | Đã sửa | [EPIC-016F](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016F_parallel-render-inside-contracts.md) (`SharedMemoryPictureSharer`, `5dc2a87e` đặt mặc định 4 nhân) |
| PRB-17 | Còn | [EPIC-016K](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016K_review-in-one-decode-pass.md) chưa làm (`ffmpeg_meter.py` vẫn chạy nhiều lượt giải mã) |
