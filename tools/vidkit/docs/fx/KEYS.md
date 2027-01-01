# Từ điển khóa của một lớp (`layer` trong `timeline.json`)

Tệp được sinh tự động từ `vidkit.project.models.scene_keys` (`python -m vidkit video-describe --write-docs`, D-178, VK-98). Không sửa tay.

Chỉ hai nhóm bảng áp dụng cho `timeline.json` (D-213): **Khóa chung của mọi lớp** và các bảng **Hiệu ứng**; mọi giờ trong một lớp là giây tính từ đầu clip chứa nó (`docs/modules/timeline.md` §4.1, §4.6) và mốc `{"say": ...}` không dùng được (chỉ nhận số và `"end"`). Các bảng còn lại (khóa cấp cao nhất, cảnh, camera, tiêu đề, phụ đề, tiếng động, nhạc nền) là của tệp `scenes.json` cũ, đã gỡ; giữ để tra cứu.

## Khóa cấp cao nhất (`scenes.json`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `$schema_version` | `integer` | — | Phiên bản giản đồ `scenes.json` (bí danh cũ của `version`). |
| `version` | `integer` | `1` | Phiên bản giản đồ `scenes.json`. |
| `tail` | `number` | `0.0` | Số giây giữ thêm sau câu cuối cùng. |
| `lang` | `string` | — | Mã ngôn ngữ gốc của tệp cảnh (ví dụ `en`, `vi`). |
| `phrases` | `object` | — | Bảng cụm chữ theo ngôn ngữ để đối chiếu mốc `say` xuyên ngôn ngữ. |
| `pictures` | `object` | — | Bảng ánh xạ mã `VA-nn` tới đường dẫn ảnh. |
| `clips` | `object` | — | Bảng ánh xạ mã `VA-nn` tới tệp video hoặc thư mục chuỗi PNG. |
| `motions` | `object` | — | Bảng khai báo chuỗi đồ họa động Remotion theo mã. |
| `scenes` | `list` | — | Danh sách các cảnh hoặc mục `{"include": "..."}`. |
| `join` | `object` | — | Chuyển cảnh mặc định giữa các cảnh (`fx`, `seconds`). |
| `loudness` | `object` | — | Mục tiêu âm lượng đầu ra (`lufs`, `true_peak_db`). |
| `sound_levels` | `object` | — | Mức đo sẵn cho tiếng động và nhạc nền. |
| `voice_mean_db` | `number` | — | Mức âm lượng trung bình của giọng đọc (dB). |
| `music_below_db` | `number` | — | Số dB nhạc nền nằm dưới giọng đọc. |
| `source_size` | `integer` | — | Cỡ chữ mặc định của dòng nguồn. |
| `subjects` | `object` | — | Vùng hình chính theo mã ảnh `VA-nn`: danh sách hộp `[x0, y0, x1, y1]` điểm ảnh của ảnh (sau khi cắt bằng `picture_tones`); `LINT-SUBJECT` báo chữ đè lên vùng này. |
| `picture_tones` | `object` | — | Chỉnh tông/cắt/che mặc định theo mã ảnh `VA-nn`. |
| `pack` | `object` | — | Gói mặc định của ngách cho cảnh viết bằng ý định (`shots`); `pack.defaults` điền các số lớp để trống (`effect`, `effect_params`, `react`, `depth`, VK-144). |
| `registry` | `object` | — | Sổ tra cứu dùng chung của video (`places`, `credits`, `pictures`, `regions`). |
| `look` | `string` | — | Tên tông màu ngách áp dụng khi dựng bản cuối (`D-197`, `VK-116`). |
| `comment` | `any` | — | Ghi chú tự do cho người đọc, bộ kiểm bỏ qua. |
| `schema` | `integer` | — | Phiên bản giản đồ `scenes.json` (bí danh của `version`). |
| `$schema` | `string` | — | Đường dẫn tới giản đồ JSON cho trình soạn thảo. |

## Khóa một cảnh (`scene`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `name` | `string` | — | Tên cảnh khớp với kịch bản (ví dụ `SC-1`). |
| `source` | `string` | — | Dòng nguồn mặc định cho các ảnh trong cảnh. |
| `cameras` | `object` | — | Bảng camera của cảnh, khóa là tên camera. |
| `layers` | `list` | — | Danh sách lớp hiệu ứng từ dưới lên trên. |
| `shots` | `list` | — | Danh sách shot viết bằng ý định (`D-196`). |
| `title` | `object` | — | Tiêu đề của cảnh (`text`, `at`, `until`, `size`). |
| `subtitles` | `bool` | `True` | Bật hoặc tắt phụ đề trong cảnh. |
| `subtitle` | `object` | — | Ghi đè kiểu phụ đề riêng cho cảnh. |
| `sfx` | `list` | — | Danh sách hiệu ứng âm thanh trong cảnh. |
| `music` | `any` | — | Nhạc nền riêng của cảnh (một đối tượng hoặc danh sách). |
| `source_y` | `number` | — | Tọa độ dọc của dòng nguồn trong cảnh. |
| `source_column` | `any` | — | Cột ngang của dòng nguồn (`[x0, x1]` hoặc tên). |
| `comment` | `any` | — | Ghi chú tự do cho người đọc, bộ kiểm bỏ qua. |

## Khóa camera (`cameras.<tên>`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Mã ảnh `VA-nn` mà camera chiếu. |
| `keys` | `list` | — | Danh sách khóa camera theo thời gian. |
| `ease` | `string` | `smooth` | Đường nội suy giữa các khóa (`smooth`, `linear`, `curve`). (chọn: `smooth`, `linear`, `curve`) |
| `through` | `number` | `0.0` | Số giây kéo tiếp quỹ đạo sang đoạn chuyển cảnh sau. |
| `units` | `string` | `px` | Đơn vị camera: px hoặc tỉ lệ ảnh (ratio). (chọn: `px`, `ratio`) |

## Khóa điểm dừng camera (`cameras.<tên>.keys[]`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `t` | `moment` | — | Thời điểm khóa trong cảnh (giây, `end`, hoặc `{"say": ...}`). |
| `x` | `number` | — | Tâm ngang trên ảnh, theo units của camera. Đơn vị: px or ratio by camera units. |
| `y` | `number` | — | Tâm dọc trên ảnh, theo units của camera. Đơn vị: px or ratio by camera units. |
| `w` | `number` | — | Bề rộng khung cắt theo units của camera. Đơn vị: px or ratio by camera units. |

## Khóa tiêu đề cảnh (`title`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `text` | `string` | — | Nội dung chữ tiêu đề. |
| `at` | `moment` | `0.0` | Thời điểm hiện tiêu đề. |
| `until` | `moment` | — | Thời điểm tắt tiêu đề. |
| `size` | `integer` | `64` | Cỡ chữ tiêu đề (điểm ảnh). |

## Khóa kiểu phụ đề cảnh (`subtitle`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `size` | `integer` | — | Cỡ chữ phụ đề trong cảnh. |
| `bottom` | `number` | — | Vị trí đáy phụ đề theo chiều cao khung. |
| `edge` | `number` | — | Thời gian mờ vào/ra phụ đề. |
| `highlight` | `bool` | — | Tô sáng từng từ đang đọc. |

## Khóa tiếng động (`sfx[]`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `id` | `string` | — | Mã tiếng động (`SFX-nn` hoặc tên tệp trong `sounds/`). |
| `at` | `moment` | `0.0` | Thời điểm bắt đầu phát. |
| `until` | `moment` | — | Thời điểm kết thúc phát. |
| `seconds` | `number` | — | Thời lượng phát tính bằng giây. |
| `loop` | `bool` | `False` | Lặp lại cho tới `until`. |
| `fade` | `any` | — | Thời gian mờ vào/ra (một số hoặc `[vào, ra]`). |
| `gain_mode` | `string` | `relative` | Chế độ mức SFX: `relative` (mặc định, trừ `file_mean_db`) hoặc `absolute` (dB gốc). (chọn: `relative`, `absolute`) |

## Khóa nhạc nền (`music`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `id` | `string` | — | Mã nhạc nền trong `sounds/` hoặc `music/`. |
| `below_db` | `number` | — | Số dB nhạc nằm dưới giọng đọc. |
| `from` | `moment` | `0.0` | Thời điểm bắt đầu nhạc. |
| `until` | `moment` | `end` | Thời điểm kết thúc nhạc. |
| `fade` | `any` | — | Thời gian mờ vào/ra (một số hoặc `[vào, ra]`). |
| `continue` | `bool` | `False` | Nối tiếp nhạc từ cảnh trước không đặt lại về 0:00. |

## Khóa chung của mọi lớp (`layers[]`)

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `fx` | `string` | — | Mã hiệu ứng (`FX-01` đến `FX-29`). |
| `source` | `string` | — | Dòng nguồn riêng cho lớp ảnh. |
| `span` | `span` | — | Khoảng thời gian hiện `[bắt_đầu, kết_thúc]`. |
| `source_y` | `number` | — | Tọa độ dọc dòng nguồn cho lớp này. |
| `source_column` | `any` | — | Cột ngang cho dòng nguồn (`[x0, x1]` hoặc tên). |
| `enter` | `string` | — | Kiểu vào có tên cho lớp (`rise`, `fade`, `pop`, `slide_left`, `slide_right`). |
| `exit` | `string` | — | Kiểu ra có tên cho lớp (`fade`, `sink`). |
| `emphasis` | `any` | — | Kiểu nhấn có tên ở giữa lớp (`pulse`) hoặc cấu hình nhấn chữ của thẻ `FX-07`. |
| `keys` | `list` | — | Khóa thô biến đổi lớp `[{t, x, y, scale, opacity, rotate, ease}]`; `t` là giây tính từ đầu clip chứa lớp (`docs/modules/timeline.md` §4.6); `ease` là tên đường cong (`out_cubic`, `in_out_back`, `bezier(0.2,0,0,1)` hay tên trong `pack.easings`). |
| `id` | `string` | — | Tên của lớp trong cảnh để lớp khác đi theo (`parent`); mỗi tên dùng một lần. |
| `parent` | `string` | — | Tên lớp cha (`id`) đã khai trước: lớp này đi theo biến đổi của lớp cha. |
| `parent_offset` | `any` | — | Lệch `[x, y]` pixel so với lớp cha, quay và co theo lớp cha. Đơn vị: px. |
| `depth` | `number` | — | Độ sâu của lớp so với điểm lấy nét; lớp càng xa `focus_depth` càng mờ (VK-138). |
| `focus_depth` | `number` | — | Độ sâu đang nét (mặc định 0): lớp có `depth` bằng số này không bị mờ. |
| `blur_max` | `number` | — | Bán kính mờ tối đa (pixel) khi lệch tiêu cự từ 1 trở lên (mặc định 12). Đơn vị: px. |
| `tilt_deg` | `number` | — | Nghiêng phối cảnh quanh trục ngang, độ (-60 đến 60). |
| `track` | `object` | — | Lớp đi theo vật bám bằng `video-track`: `{"file": "track.json", "name": "car", "from": 0}` (VK-135); `from` là giây của clip tại đầu cảnh; lớp giữ vị trí cuối khi mất dấu, `--info` ghi `track car LOST`. |
| `react` | `object` | — | Lớp đập theo âm thanh `{"to": "voice" hoặc "music", "amount": 0.1, "property": "scale" hoặc "opacity"}` (VK-139); `music` cần file WAV. |
| `mask` | `object` | — | Mặt nạ theo chủ thể `{"subject": ..., "feather": ...}` hoặc hộp `box`. |
| `blend` | `string` | — | Chế độ hòa trộn (`normal`, `multiply`, `screen`, `overlay`). |
| `comment` | `any` | — | Ghi chú tự do cho người đọc, bộ kiểm bỏ qua. |

## Hiệu ứng `FX-01`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Mã ảnh VA-nn trong bảng `pictures`. |
| `dz` | `number` | `0.03` | Tỉ lệ phóng chậm trong suốt khoảng hiện. |
| `max_zoom` | `number` | — | Hệ số phóng tối đa. |
| `backdrop` | `rgb` | — | Màu nền thay cho màu rút từ ảnh. |
| `transparent` | `bool` | `False` | Giữ kênh trong suốt PNG để ghép lên lớp dưới. |

## Hiệu ứng `FX-02`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `camera` | `string` | — | Tên camera khai báo trong `cameras` của cảnh. |
| `picture` | `string` | — | Mã ảnh VA-nn trong bảng `pictures`. |
| `backdrop` | `rgb` | — | Màu nền thay cho màu rút từ ảnh. |
| `transparent` | `bool` | `False` | Giữ kênh trong suốt PNG để ghép lên lớp dưới. |

## Hiệu ứng `FX-03`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `camera` | `string` | — | Tên camera đặt vùng sáng. |
| `box` | `box` | `(0, 0, 0, 0)` | Vùng sáng `[x0, y0, x1, y1]` theo phần ảnh hoặc phần khung. |
| `dim` | `number` | `0.6` | Độ tối phủ bên ngoài vùng sáng (0 đến 1). |

## Hiệu ứng `FX-04`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `camera` | `string` | — | Tên camera đặt thước đo. |
| `box` | `box` | `(0, 0, 0, 0)` | Đoạn hoặc hộp `[x0, y0, x1, y1]` cần đo. |
| `label` | `string` | — | Chữ số đo ghi cạnh ngoặc. |
| `horizontal` | `bool` | `True` | Ngoặc nằm ngang (`true`) hay dọc (`false`). |

## Hiệu ứng `FX-05`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Mã ảnh VA-nn; bỏ trống khi phóng từ khung đang hiện. |
| `camera` | `string` | — | Tên camera; bỏ trống khi phóng từ khung đang hiện. |
| `box` | `box` | `(0, 0, 0, 0)` | Vùng kính lúp `[x0, y0, x1, y1]`. |
| `to_box` | `box` | — | Vùng đích để kính lúp trượt tới khi không có `picture`. |
| `size` | `number` | — | Đường kính kính lúp theo phần chiều rộng khung. |
| `anchor` | `point` | — | Tâm đặt kính lúp `[x, y]` theo phần khung. |
| `zoom_in` | `number` | — | Hệ số phóng bên trong kính lúp. |
| `edge` | `number` | — | Thời gian mờ vào/ra của kính lúp (giây). |
| `room` | `number` | — | Khoảng hở quanh kính lúp khi đặt cạnh vùng gốc. |

## Hiệu ứng `FX-06`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `pictures` | `list` | — | Hai mã ảnh `[trên, dưới]` để so sánh. |
| `boxes` | `list` | — | Hai hộp `[hộp_1, hộp_2]` cắt từ hai ảnh. |
| `real_widths` | `list` | — | Bề rộng thật của hai vật để tính tỉ lệ. |
| `labels` | `list` | — | Hai nhãn cho hai nửa so sánh. |
| `slide` | `number` | `0.6` | Thời gian trượt vào vị trí so sánh (giây). |
| `push` | `number` | `0.05` | Biên độ đẩy nhẹ mỗi nửa. |
| `margin` | `number` | `1.7` | Lề giữa hai nửa và mép khung. |
| `layout` | `string` | `rows` | Kiểu xếp hai nửa (`rows` hoặc `columns`). (chọn: `rows`, `columns`) |
| `marks` | `list` | — | Danh sách dấu nhấn trên ảnh so sánh. |
| `sources` | `list` | — | Nguồn riêng cho từng ảnh trong cặp. |
| `label_gap` | `number` | — | Khoảng cách giữa nhãn và ảnh. |
| `reveal_under` | `bool` | `False` | Hiện ảnh dưới dần theo đường quét. |
| `fade_out` | `number` | — | Thời gian mờ ra ở cuối lớp (giây). |

## Hiệu ứng `FX-07`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `lines` | `list` | — | Các dòng chữ của thẻ (chuỗi, `---`, hoặc `{text, style, opacity}`). |
| `card` | `string` | — | Tên kiểu thẻ hoặc mã màu thẻ. |
| `camera` | `string` | — | Tên camera gắn thẻ. |
| `box` | `box` | — | Hộp đặt thẻ `[x0, y0, x1, y1]`. |
| `backdrop` | `rgb` | — | Màu nền thẻ. |
| `opacity` | `number` | — | Độ đục toàn thẻ (0 đến 1). |
| `emphasis` | `list` | — | Danh sách cụm chữ được đổi màu nhấn theo thời điểm. |
| `panel` | `bool` | — | Vẽ khung nền thẻ (`true`) hay chỉ chữ (`false`). |
| `column` | `any` | — | Cột đặt thẻ khi chia cột (`[x0, x1]` hoặc tên). |
| `y` | `number` | — | Tọa độ dọc của thẻ (phần chiều cao khung). |
| `size` | `integer` | — | Cỡ chữ của thẻ (điểm ảnh). |

## Hiệu ứng `FX-08`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `map` | `object` | — | Khai báo các lớp và tên địa danh bản đồ vẽ cho chính sách ngách. |
| `routes` | `list` | — | Danh sách tuyến đường vẽ trên bản đồ. |
| `stops` | `list` | — | Danh sách điểm dừng đánh dấu trên bản đồ. |
| `camera` | `string` | — | Tên camera theo bản đồ. |
| `points` | `list` | — | Danh sách tọa độ điểm `[kinh, vĩ]`. |
| `draw_seconds` | `number` | `2.0` | Thời gian vẽ tuyến đường (giây). |
| `style` | `string` | — | Tên kiểu bản đồ (cũ, ưu tiên `look`). |
| `window` | `list` | — | Khung địa lý `[lon_min, lat_min, lon_max, lat_max]`. |
| `places` | `list` | — | Danh sách địa danh hiển thị trên bản đồ. |
| `rivers` | `list` | — | Danh sách sông ngòi hiển thị trên bản đồ. |
| `border_policy` | `string` | `none` | Kiểu vẽ biên giới (`none` hoặc `dashed`). (chọn: `none`, `dashed`) |
| `fig` | `string` | `FIG. 1` | Số hình minh họa góc trên bản đồ. |
| `title` | `string` | — | Tiêu đề chính của tấm bản đồ. |
| `subtitle` | `string` | — | Phụ đề của tấm bản đồ. |
| `footer` | `string` | — | Chú thích chân bản đồ. |
| `map_box` | `box` | — | Hộp đặt bản đồ trong khung `[x0, y0, x1, y1]`. |
| `route_label` | `string` | — | Nhãn chung cho tuyến đường. |
| `push` | `number` | `0.0` | Biên độ phóng nhẹ trên bản đồ. |
| `zoom_from` | `list` | — | Khung địa lý ban đầu `[lon_min, lat_min, lon_max, lat_max]` trước khi thu phóng. |
| `route_span` | `span` | — | Khoảng thời gian `[bắt_đầu, kết_thúc]` vẽ tuyến. |
| `relief` | `bool` | `True` | Bật nền địa hình nổi. |
| `tracks` | `list` | — | Các tuyến di chuyển có mũi tên và mốc thời gian. |
| `zones` | `list` | — | Các vùng tiếp xúc hoặc vùng tô bán trong suốt. |
| `fill` | `bool` | — | Tô đặc vùng bản đồ. |
| `descend_from` | `list` | — | Khung địa lý bắt đầu hạ góc nhìn `[lon0, lat0, lon1, lat1]`. |
| `label_scale` | `number` | — | Hệ số phóng cỡ chữ nhãn trên bản đồ. |
| `subtitle_top` | `number` | — | Vị trí dọc của phụ đề bản đồ. |
| `look` | `string` | — | Diện mạo bản đồ (`paper`, `dark`, `glass`, `vellum`). (chọn: `paper`, `dark`, `glass`, `vellum`) |
| `tilt` | `bool` | — | Nghiêng nhẹ phối cảnh bản đồ. |
| `border_colour` | `rgb` | — | Màu viền nét đứt của bản đồ. |
| `border_width` | `number` | — | Độ dày viền nét đứt của bản đồ. |
| `regions` | `list` | — | Các vùng địa giới hành chính cần tô màu. |
| `region_datasets` | `list` | — | Danh sách tệp GeoJSON cho `regions`. |
| `region_styles` | `object` | — | Bảng kiểu tô và viền theo tên vùng. |
| `region_name_prop` | `string` | — | Tên thuộc tính GeoJSON chứa tên vùng. |
| `land_dataset` | `string` | — | Bộ dữ liệu đất liền (ví dụ `10m`, `50m`). |
| `border_dataset` | `string` | — | Bộ dữ liệu biên giới đồng bộ với đất liền. |
| `legend` | `list` | — | Danh sách mục trong hộp chú giải bản đồ. |
| `scale_bar` | `bool` | — | Hiện thước tỉ lệ trên bản đồ. |
| `graticule` | `bool` | — | Hiện lưới kinh vĩ tuyến trên bản đồ. |

## Hiệu ứng `FX-09`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `question` | `string` | — | Câu hỏi đặt ở đầu thẻ. |
| `options` | `list` | — | Các phương án trả lời. |
| `answer` | `string` | — | Đáp án đúng. |
| `lines` | `list` | — | Các dòng chữ của thẻ. |
| `opacity` | `number` | — | Độ đục toàn thẻ (0 đến 1). |
| `emphasis` | `list` | — | Danh sách cụm chữ nhấn sáng theo thời điểm. |
| `panel` | `bool` | — | Vẽ khung nền thẻ (`true`) hay chỉ chữ (`false`). |
| `column` | `any` | — | Cột đặt thẻ (`[x0, x1]` hoặc tên). |
| `y` | `number` | — | Tọa độ dọc của thẻ. |
| `size` | `integer` | — | Cỡ chữ của thẻ. |

## Hiệu ứng `FX-10`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `lines` | `list` | — | Các dòng chữ của thẻ hai lớp. |
| `card` | `string` | — | Tên kiểu thẻ. |
| `camera` | `string` | — | Tên camera gắn thẻ. |
| `box` | `box` | — | Hộp đặt thẻ `[x0, y0, x1, y1]`. |
| `opacity` | `number` | — | Độ đục toàn thẻ (0 đến 1). |
| `emphasis` | `list` | — | Danh sách cụm chữ nhấn sáng theo thời điểm. |
| `panel` | `bool` | — | Vẽ khung nền thẻ (`true`) hay chỉ chữ (`false`). |
| `column` | `any` | — | Cột đặt thẻ (`[x0, x1]` hoặc tên). |
| `y` | `number` | — | Tọa độ dọc của thẻ. |
| `size` | `integer` | — | Cỡ chữ của thẻ. |

## Hiệu ứng `FX-15`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `entries` | `list` | — | Các mục mốc thời gian `[mốc, nội_dung]`. |
| `figure` | `any` | — | Số hoặc cặp nhãn hình minh họa. |
| `style` | `string` | — | Kiểu dòng thời gian (`ruler` hoặc mặc định). |
| `start_year` | `number` | — | Năm bắt đầu của thước thời gian. |
| `end_year` | `number` | — | Năm kết thúc của thước thời gian. |
| `title` | `string` | — | Tiêu đề thước thời gian. |
| `fig` | `string` | — | Nhãn hình minh họa. |
| `subtitle` | `string` | — | Phụ đề thước thời gian. |
| `footer` | `string` | — | Chú thích chân thước thời gian. |
| `events` | `list` | — | Các sự kiện đánh dấu trên thước. |
| `dimensions` | `list` | — | Các đoạn đo khoảng cách năm trên thước. |
| `silences` | `list` | — | Các khoảng lặng đánh dấu trên thước. |
| `break` | `any` | — | Điểm ngắt quãng trên thước (bí danh `scale_break`). |
| `scale_break` | `any` | — | Điểm ngắt quãng trên thước. |
| `major_step` | `number` | `20.0` | Bước chia vạch chính (năm). |
| `minor_step` | `number` | `5.0` | Bước chia vạch phụ (năm). |
| `y` | `number` | `0.6` | Tọa độ dọc của thước thời gian. |
| `cursor` | `list` | — | Cặp mốc `[bắt_đầu, kết_thúc]` cho con trỏ chạy dọc dòng thời gian. |
| `orientation` | `string` | `vertical` | Hướng dòng thời gian (`vertical` hoặc `horizontal`). (chọn: `vertical`, `horizontal`) |

## Hiệu ứng `FX-16`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `pictures` | `list` | — | Danh sách mã ảnh hiển thị trong lưới. |
| `cells` | `list` | — | Danh sách ô lưới chi tiết. |
| `boxes` | `list` | — | Danh sách hộp cắt từ ảnh. |
| `labels` | `list` | — | Nhãn cho từng ô trong lưới. |
| `camera` | `string` | — | Tên camera của lưới. |
| `focus` | `box` | `(0.0, 0.0, 0.0, 0.0)` | Hộp tập trung `[x0, y0, x1, y1]`. |
| `columns` | `integer` | — | Số cột của lưới. |
| `split` | `number` | — | Thời điểm tách sang lưới. |
| `slide` | `number` | — | Thời gian trượt vào vị trí. |
| `push` | `number` | — | Biên độ đẩy nhẹ trên lưới. |
| `margin` | `number` | — | Lề quanh lưới. |
| `since` | `any` | — | Mốc bắt đầu hiện lưới. |

## Hiệu ứng `FX-17`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `clip` | `string` | — | Mã clip trong `clips` hoặc chuỗi chuyển động trong `motions`. |
| `mode` | `string` | `fill` | Chế độ phát clip (`fill` hoặc `fit`). |
| `from` | `number` | `0.0` | Giây bắt đầu cắt trong clip nguồn. |
| `speed` | `number` | `1.0` | Tốc độ phát clip. |
| `fade` | `any` | — | Thời gian mờ vào/ra (một số hoặc `[vào, ra]`). |
| `push` | `number` | — | Biên độ phóng nhẹ trên clip. |
| `grain` | `number` | — | Độ nhiễu hạt phim phủ lên clip. |
| `vignette` | `number` | — | Độ tối bốn góc phủ lên clip. |
| `fit` | `string` | — | Cách vừa khung (`cover` hoặc `contain`). (chọn: `cover`, `contain`) |
| `focus` | `point` | — | Điểm trọng tâm `[x, y]` khi cắt khung. |
| `seed` | `integer` | `0` | Hạt giống ngẫu nhiên cho nhiễu hạt. |
| `crop` | `box` | — | Hộp cắt trên clip nguồn `[x0, y0, x1, y1]`. |
| `box` | `box` | — | Hộp đặt clip góc nhỏ `[x0, y0, x1, y1]`. |
| `rect` | `box` | — | Hộp đặt clip góc nhỏ (ưu tiên hơn `box`). |
| `border` | `bool` | `True` | Vẽ viền quanh clip góc nhỏ. |
| `transparent` | `bool` | `False` | Ghép kênh alpha thẳng RGBA lên lớp dưới. |
| `freeze` | `number` | — | Giữ nguyên một khung từ giây này của lớp trở đi (VK-134). |
| `reverse` | `bool` | — | Chạy ngược đoạn clip đã mở (VK-134). |
| `time_map` | `list` | — | Neo thời gian `[[giây của lớp, giây của clip], ...]`, tăng dần (VK-134). |
| `map` | `object` | — | Khai báo lớp và địa danh bản đồ cho chính sách ngách. |

## Hiệu ứng `FX-18`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Mã ảnh nền để bám điểm (`snap`). |
| `camera` | `string` | — | Tên camera chung với ảnh nền. |
| `tracks` | `list` | — | Danh sách đường di chuyển và phát bắn. |

## Hiệu ứng `FX-19`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `category` | `string` | — | Loại nguồn (`LỜI KỂ`, `HỒ SƠ`, `ẢNH`, `NGÀY NAY`). |
| `text` | `string` | — | Chữ hiển thị trên thẻ nguồn. |
| `country` | `string` | — | Quốc gia gắn trên thẻ nguồn. |
| `badge` | `string` | — | Nhãn phụ hoặc huy hiệu. |
| `y` | `number` | `0.08` | Tọa độ dọc của thẻ nguồn. |
| `x` | `number` | — | Tọa độ ngang của thẻ nguồn. |
| `size` | `integer` | `36` | Cỡ chữ thẻ nguồn. |
| `edge` | `number` | `0.3` | Thời gian mờ vào/ra (giây; `0` để giữ nguyên suốt cảnh). |
| `panel` | `bool` | `True` | Vẽ hộp nền thẻ (`false`: chỉ vẽ dòng chữ gọn có viền). |

## Hiệu ứng `FX-20`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `text` | `string` | — | Chữ ngày tháng hoặc địa điểm. |
| `y` | `number` | `0.12` | Tọa độ dọc của dòng định vị. |
| `x` | `number` | — | Tọa độ ngang của dòng định vị. |
| `size` | `integer` | `42` | Cỡ chữ dòng định vị. |
| `align` | `string` | `center` | Căn lề chữ (`left`, `center`, `right`). |

## Hiệu ứng `FX-21`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `title` | `string` | — | Tên hiện vật hoặc tiêu đề thẻ kết. |
| `eyebrow` | `string` | — | Dòng đề mục nhỏ phía trên. |
| `subtitle` | `string` | — | Phụ đề thẻ kết. |
| `fields` | `list` | — | Lưới cặp `[nhãn, giá_trị]`. |
| `museum` | `string` | — | Tên bảo tàng hoặc nguồn lưu trữ. |
| `credit` | `string` | — | Dòng ghi công ảnh/tư liệu. |
| `promise` | `string` | — | Dòng cam kết của kênh. |
| `follow` | `string` | — | Chữ thanh kêu gọi theo dõi. |
| `bottom` | `number` | — | Lề đáy của thẻ kết. |

## Hiệu ứng `FX-22`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `name` | `string` | — | Tên hiện vật hoặc nhãn hồi. |
| `lines` | `list` | — | Các dòng phụ (bảo tàng, số hiệu, nguồn ảnh hoặc câu chủ đề). |
| `top` | `number` | — | Tọa độ đỉnh khối chú thích. |
| `at` | `point` | — | Tọa độ `[x, y]` đặt cạnh vật thể. |
| `align` | `string` | — | Căn lề khối chú thích. |
| `size` | `integer` | — | Cỡ chữ chú thích (trong `literary` là cỡ câu chủ đề). |
| `edge` | `number` | — | Thời gian mờ vào/ra (giây). |
| `style` | `string` | `default` | Phong cách hiển thị (`default` hoặc `literary`, PRO-026). (chọn: `default`, `literary`) |
| `tracking` | `number` | `0.24` | Độ giãn chữ nhãn hồi trong `literary`. |
| `accent` | `rgb` | — | Màu nhấn đường kẻ mảnh. |
| `text_colour` | `rgb` | — | Màu chữ chính. |
| `rule_opacity` | `number` | `0.55` | Độ đục đường kẻ mảnh (0 đến 1). |
| `scrim` | `number` | `0.72` | Độ tối góc lan mềm trong `literary` (0 đến 1). |
| `drift_px` | `number` | — | Biên độ trượt dọc nhẹ khi tan vào (pixel tham chiếu). |

## Hiệu ứng `FX-23`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `camera` | `string` | — | Tên camera chính để bản đồ thu nhỏ theo dõi. |
| `picture` | `string` | — | Mã ảnh toàn cảnh của bản đồ thu nhỏ. |
| `labels` | `list` | — | Hai nhãn `[đầu_cuộn, cuối_cuộn]`. |
| `view` | `list` | — | Khung cố định `[x0, y0, x1, y1]` theo pixel ảnh khi không theo camera. |
| `width` | `number` | — | Bề rộng dải theo phần chiều rộng khung. |
| `top` | `number` | — | Tọa độ đỉnh của dải. |
| `align` | `string` | — | Căn lề dải bản đồ thu nhỏ. |

## Hiệu ứng `FX-24`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `camera` | `string` | — | Tên camera (bỏ trống khi đánh dấu trực tiếp theo khung). |
| `marks` | `list` | — | Danh sách dấu gạch chân, tô sáng, khung hoặc khoanh tròn; mỗi dấu nhận thêm `trim: [đầu, cuối]` (0 đến 1) và `write_on: giây` (+ `ease`) để vẽ dần đường (VK-131). |
| `dim` | `number` | `0.0` | Độ tối nền ngoài vùng đánh dấu. |
| `edge` | `number` | `0.3` | Thời gian mờ vào/ra (giây). |

## Hiệu ứng `FX-25`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `bursts` | `list` | — | Danh sách mốc chớp sáng. |
| `peak` | `number` | `0.55` | Độ sáng đỉnh của chớp. |
| `decay` | `number` | `0.45` | Thời gian tắt dần của chớp (giây). |
| `center` | `point` | `(0.5, 0.45)` | Tâm chớp sáng `[x, y]`. |
| `colour` | `rgb` | — | Màu chớp sáng. |
| `edge` | `number` | `0.1` | Thời gian mờ vào/ra. |
| `horizon` | `number` | — | Cao độ đường chân trời (0 đến 1) khi chớp theo đường chân trời. |
| `spots` | `list` | — | Danh sách tọa độ ngang của các điểm chớp trên chân trời. |
| `salvo` | `integer` | — | Số phát chớp trong một loạt. |
| `size` | `number` | — | Kích thước quầng chớp trên chân trời. |
| `label` | `string` | — | Nhãn minh họa bắt buộc khi dùng `horizon`. |

## Hiệu ứng `FX-26`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `darken` | `number` | — | Mức hạ sáng (0 đến 1). |
| `desaturate` | `number` | — | Mức giảm bão hòa màu (0 đến 1). |
| `tint` | `rgb` | — | Màu phủ tông lạnh/ấm. |
| `tint_strength` | `number` | — | Độ mạnh màu phủ (0 đến 1). |
| `edge` | `number` | — | Thời gian mờ vào/ra (giây). |

## Hiệu ứng `FX-27`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `center` | `point` | — | Tâm lan vòng sóng `[x, y]`. |
| `rings` | `integer` | — | Số vòng đồng tâm. |
| `period` | `number` | — | Chu kỳ mỗi vòng lan (giây). |
| `max_radius` | `number` | — | Bán kính tối đa theo phần khung. |
| `colour` | `rgb` | — | Màu vòng sóng. |
| `peak` | `number` | — | Độ đục đỉnh của vòng sóng. |
| `width` | `number` | — | Độ dày nét vòng sóng. |
| `edge` | `number` | — | Thời gian mờ vào/ra (giây). |

## Hiệu ứng `FX-28`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `total` | `integer` | — | Tổng số ô trong lưới. |
| `lit` | `any` | — | Số ô sáng hoặc danh sách chỉ số ô sáng. |
| `first` | `moment` | — | Thời điểm ô đầu tiên bật sáng. |
| `step` | `number` | — | Khoảng cách giữa các ô sáng (giây). |
| `box` | `box` | — | Hộp đặt lưới `[x0, y0, x1, y1]`. |
| `colour` | `rgb` | — | Màu ô sáng. |
| `gap` | `number` | — | Khoảng hở giữa các ô. |
| `grow` | `number` | — | Thời gian mỗi ô sáng lên (giây). |
| `edge` | `number` | — | Thời gian mờ vào/ra (giây). |

## Hiệu ứng `FX-29`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `eyebrow` | `string` | — | Dòng đề mục nhỏ phía trên tiêu đề. |
| `title` | `string` | — | Tiêu đề mở đầu phim tài liệu hoặc câu trích dẫn. |
| `subtitle` | `string` | — | Phụ đề bên dưới tiêu đề. |
| `x` | `number` | — | Tọa độ ngang của tiêu đề. |
| `y` | `number` | — | Tọa độ dọc của tiêu đề. |
| `size` | `integer` | — | Cỡ chữ tiêu đề. |
| `edge` | `number` | — | Thời gian mờ vào/ra (giây). |
| `style` | `string` | `default` | Phong cách hiển thị (`default` hoặc `literary`, PRO-026). (chọn: `default`, `literary`) |
| `mode` | `string` | `title` | Chế độ thẻ trong `literary` (`title` hoặc `quote`). (chọn: `title`, `quote`) |
| `tracking` | `number` | — | Độ giãn chữ tựa chính. |
| `sub_tracking` | `number` | `0.08` | Độ giãn chữ dòng phụ đề. |
| `accent` | `rgb` | — | Màu nhấn đường kẻ mảnh. |
| `text_colour` | `rgb` | — | Màu chữ chính. |
| `rule_opacity` | `number` | `0.55` | Độ đục đường kẻ mảnh (0 đến 1). |
| `letterbox_rules` | `bool` | — | Hiện 2 đường viền ngang trên/dưới dải letterbox. |
| `scrim` | `bool` | — | Hiện vầng tối mờ giữa khung. |
| `background` | `rgb` | — | Màu nền phẳng tùy chọn phủ toàn khung. |
| `drift_px` | `number` | `0.0` | Biên độ trượt dọc nhẹ khi tan vào (pixel tham chiếu). |

## Hiệu ứng `adjust`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `look` | `string` | — | Tên tông màu trong `looks` của `pack.json` ngách (thay bằng các số bên dưới khi đọc cảnh); tên chưa định nghĩa bị từ chối, không có mặc định. |
| `brightness` | `number` | — | Độ sáng của mọi lớp bên dưới (1 = giữ nguyên). |
| `contrast` | `number` | — | Độ tương phản (1 = giữ nguyên). |
| `saturation` | `number` | — | Độ bão hòa màu (1 = giữ nguyên, 0 = trắng đen). |
| `blur` | `number` | — | Bán kính làm mờ, pixel. Đơn vị: px. |
| `tint` | `any` | — | Màu phủ `[r, g, b]`. |
| `tint_amount` | `number` | — | Mức phủ màu từ 0 đến 1. |
| `strength` | `number` | — | Mức áp chung từ 0 đến 1 (1 = đủ). |

## Hiệu ứng `cinematic-fullbleed`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Ảnh master. |
| `focal` | `point` | — | Tâm đường camera theo tỷ lệ khung nguồn. |
| `focal_from` | `point` | — | Điểm focal đầu của reframe trong một master, theo tỷ lệ khung nguồn. |
| `focal_to` | `point` | — | Điểm focal cuối của reframe trong một master, theo tỷ lệ khung nguồn. |
| `camera` | `object` | — | Cấu hình chuyển động camera. |
| `depth_stack` | `list` | — | Các plate có cùng hệ tọa độ, nền nằm dưới. |
| `foreground` | `string` | — | Preset hạt. |
| `particle_between` | `string` | — | Vị trí hạt trong stack hoặc trên cùng. |
| `particle_options` | `object` | — | Cấu hình hạt, đơn vị theo 720p. |
| `light_options` | `object` | — | Cấu hình quầng sáng. |
| `grade` | `string` | — | Tông màu cinematic theo địa điểm: amber-teal, warm-home, redlight-teal, rain-teal, wedding-amber, wedding-night, dawn hoặc none. |
| `flicker` | `bool` | — | Bật dao động đèn. |
| `grain` | `number` | — | Lượng grain. |
| `vignette` | `any` | — | Cường độ vignette hoặc soft. |
| `letterbox_ratio` | `number` | — | Tỷ lệ thanh đen trên chiều cao. |
| `letterbox_px_1080` | `number` | — | Chiều cao thanh đen tính ở 1080p. |
| `span_offset` | `number` | — | Độ lệch thời gian theo giây khi nối liên tục nhiều clip cùng shot (`D-251`). |
| `total_seconds` | `number` | — | Tổng thời lượng của shot liên tục theo giây (`D-251`). |

## Hiệu ứng `comic-bubble`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `style` | `string` | — | Kiểu bong bóng: `normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`, `deadpan_minimal`, `extracted_overlay`. |
| `text` | `string` | — | Lời thoại trong bong bóng (bắt buộc trừ `extracted_overlay`). |
| `box_ratio` | `any` | — | Hộp bong bóng `[x0, y0, x1, y1]` theo phần khung. |
| `tail_tip_ratio` | `any` | — | Đầu đuôi bong bóng `[x, y]` theo phần khung. |
| `target_phrase` | `string` | — | Cụm lời được nói cùng lúc bong bóng hiện. |
| `target_span` | `list` | — | Khoảng nói cụm đó `[bắt đầu, kết thúc]`, mỗi đầu là số giây tính từ đầu clip hoặc `"end"`; mốc `{"say": ...}` bị từ chối ở `timeline.json`. |
| `picture` | `string` | — | Mã ảnh RGBA của bong bóng đã tách (`extracted_overlay`). |
| `pop_seconds` | `number` | — | Thời gian bong bóng bật ra (mặc định 0,14 giây). |
| `text_box_ratio` | `any` | — | Vùng chữ bên trong PNG giấy `[x0,y0,x1,y1]` theo tỷ lệ ảnh. Bật chữ thời gian dựng cho `extracted_overlay`; tô `target_phrase` đúng `target_span`. |
| `font_role` | `string` | — | Vai trò phông chữ cho bong bóng giấy có `text_box_ratio` (mặc định `serif_semibold`). |
| `hold_highlight` | `bool` | — | Giữ màu tô sáng `target_phrase` từ `target_span` bắt đầu cho đến hết thời lượng bong bóng (tránh tắt về đen trước khi thoát). |
| `max_font_ratio` | `number` | — | Trần cỡ chữ tối đa theo tỉ lệ chiều cao khung hình cho `extracted_overlay` để cân bằng kích thước chữ giữa các câu liên tiếp. |

## Hiệu ứng `comic-fx`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `kind` | `string` | — | Hiệu ứng chữ ký: `speed_lines` (tương thích cũ), `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`, `impact_frame`, `color_shift`, `deadpan_hold` (khoảng lặng mà luật `LINT-COMIC-SPLIT-ATTENTION` bảo vệ). |
| `center_ratio` | `any` | — | Tâm tia tốc độ `[x, y]` theo phần khung (`speed_lines`, `radial_focus_lines`, `impact_burst`). |
| `count` | `integer` | — | Số tia/sọc (`speed_lines` mặc định 24; `radial_focus_lines` / `gloom_lines` / `directional_lines` / `impact_burst`). |
| `colour` | `rgb` | — | Màu tia/sọc (`speed_lines`, `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`). |
| `inner_radius_ratio` | `number` | — | Bán kính trong theo phần cạnh ngắn khung (`radial_focus_lines`, `impact_burst`). |
| `outer_radius_ratio` | `number` | — | Bán kính ngoài theo phần cạnh dài khung (`radial_focus_lines`, `impact_burst`). |
| `angle_deg` | `number` | — | Góc hướng tia tính bằng độ (`directional_lines`). |
| `region_ratio` | `any` | — | Vùng rủ sọc `[x0, y0, x1, y1]` theo phần khung (`gloom_lines`). |
| `drift_ratio` | `number` | — | Biên độ trôi dọc theo phần khung (`gloom_lines`). |
| `scroll_speed_ratio` | `number` | — | Tốc độ trôi tia mỗi giây theo phần khung (`directional_lines`). |
| `taper` | `bool` | — | Thuôn nhọn đầu nét manga (`radial_focus_lines`, `directional_lines`, `impact_burst`; mặc định có). |
| `fade_in_seconds` | `number` | — | Thời gian mờ hiện vào từ đầu clip (giây). |
| `fade_out_seconds` | `number` | — | Thời gian mờ dần ra trước cuối clip (giây). |
| `flash_colour` | `rgb` | — | Màu chớp (`impact_frame`). |
| `tint_colour` | `rgb` | — | Màu phủ cảm xúc (`color_shift`). |
| `opacity` | `number` | — | Độ đục từ 0 đến 1 (`impact_frame`, `color_shift`, và 4 biến thể nét manga `VK-171`). |
| `disruptive` | `bool` | — | Hiệu ứng có tính là gây xao nhãng cho luật `LINT-COMIC-SPLIT-ATTENTION` hay không (mặc định có cho `speed_lines`/`impact_*`/`directional_lines`; có thể tắt cho nét nhẹ `<= 0.35`). |
| `min_silence_seconds` | `number` | — | Khoảng lặng tối thiểu của `deadpan_hold` (giây, mặc định 1). |

## Hiệu ứng `comic-manpu`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `kind` | `string` | — | Loại biểu tượng cảm xúc, ví dụ `sweat` (mặc định). |
| `picture` | `string` | — | Mã ảnh biểu tượng; bỏ trống thì vẽ biểu tượng có sẵn. |
| `head_center_ratio` | `any` | — | Tâm đầu nhân vật `[x, y]` theo phần khung. |
| `head_height_u_ratio` | `number` | — | Chiều cao đầu `U` theo phần chiều cao khung (trên 0). |
| `offset_u` | `any` | — | Độ lệch so với tâm đầu `[dx, dy]` tính bằng `U`. |
| `size_u` | `number` | — | Cỡ biểu tượng tính bằng `U` (trên 0). |
| `pulse_hz` | `number` | — | Nhịp phình thu mỗi giây (0 là đứng yên). |

## Hiệu ứng `comic-motion`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `picture` | `string` | — | Mã ảnh nền của khung (MasterFrame). |
| `motion_kind` | `string` | — | Chuyển động nhẹ: `static` (mặc định), `breath`, `bob`, `slide_in`, `parallax`. |
| `amplitude_ratio` | `number` | — | Biên độ theo phần khung (mặc định 0,015). |
| `period_seconds` | `number` | — | Chu kỳ (giây, phải trên 0 khi có chuyển động). |
| `span_offset` | `number` | — | Độ lệch pha theo giây khi nối liên tục nhiều clip cùng plate (`D-251`). |
| `total_seconds` | `number` | — | Tổng thời lượng của shot liên tục theo giây (`D-251`). |

## Hiệu ứng `comic-panel`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `kind` | `string` | — | Kiểu khung: `polygon` (mặc định), `inset` (trượt vào), `diagonal_split` (hai ảnh chia chéo), `panel_breaking` (vật thể vượt khỏi viền). |
| `picture` | `string` | — | Mã ảnh đặt trong khung (`polygon`, `inset`, `panel_breaking`). |
| `pictures` | `list` | — | Hai mã ảnh `[trái, phải]` của `diagonal_split`. |
| `cutout` | `string` | — | Mã ảnh RGBA của vật thể vượt khung (`panel_breaking`). |
| `polygon` | `list` | — | Các đỉnh của khung truyện `[[x, y], ...]` theo phần khung (từ -0,25 đến 1,25), ít nhất ba đỉnh. |
| `border_width_ratio` | `number` | — | Bề dày viền theo phần bề rộng khung (mặc định 0,006). |
| `border_colour` | `rgb` | — | Màu viền khung. |
| `gutter_colour` | `rgb` | — | Màu khe giữa hai khung. |
| `enter_offset` | `any` | — | Độ lệch lúc bắt đầu trượt vào `[dx, dy]` theo phần khung (`inset`). |
| `enter_seconds` | `number` | — | Thời gian trượt vào (giây, `inset`). |
| `placement` | `string` | — | Cách đặt ảnh trong `inset`: `canvas` (mặc định, ảnh đăng ký theo canvas) hoặc `panel` (ảnh cắt theo khung bao của panel và đi cùng panel, `VK-175`). |
| `focal` | `any` | — | Điểm của ảnh `[x, y]` (0 đến 1) giữ ở tâm panel (`placement: panel`, mặc định `[0.5, 0.5]`). |
| `zoom` | `number` | — | Phóng thêm trên cỡ phủ kín panel, từ 1 trở lên (`placement: panel`). |
| `enter_scale` | `number` | — | Hệ số cỡ panel quanh trọng tâm lúc bắt đầu mở, trên 0 (`inset`, `VK-176`). |
| `exit_seconds` | `number` | — | Đoạn cuối của khoảng hiện panel thu lại (giây, `inset`, `VK-176`). |
| `exit_offset` | `any` | — | Độ lệch cuối `[dx, dy]` theo phần khung khi thu (`inset`, `VK-176`). |
| `exit_scale` | `number` | — | Hệ số cỡ panel lúc thu xong, trên 0 (`inset`, `VK-176`). |
| `split_top_x` | `number` | — | Vị trí ngang đường chia ở mép trên, từ 0 đến 1 (`diagonal_split`, mặc định 0,5). |
| `split_bottom_x` | `number` | — | Vị trí ngang đường chia ở mép dưới, từ 0 đến 1 (`diagonal_split`, mặc định 0,5). |
| `split_keys` | `list` | — | Danh sách keyframe `[{"at", "split_top_x", "split_bottom_x", "easing?"}, ...]` để animate đường chia theo giây kể từ đầu clip (`diagonal_split`, `VK-170`). |
| `gutter_width_ratio` | `number` | — | Bề dày khe chia theo phần bề rộng khung (`diagonal_split`). |

## Hiệu ứng `comic-sfx`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `text` | `string` | — | Chữ tượng thanh, ví dụ `SPLASH!`. |
| `anchor_ratio` | `any` | — | Vị trí `[x, y]` theo phần khung. |
| `tilt_deg` | `number` | — | Độ nghiêng của chữ (mặc định -8). |
| `scale` | `number` | — | Hệ số cỡ chữ (trên 0, mặc định 1). |
| `burst_style` | `string` | — | Hình nổ sau chữ: `none`, `impact` (mặc định), `radial`. |

## Hiệu ứng `effect`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `effects` | `list` | — | Hiệu ứng ánh sáng theo thứ tự: tên (`glow`, `film-grain`, `vignette`, `light-sweep`, `chromatic-offset`) hoặc `{name, ...số}`. |
| `strength` | `number` | — | Mức trộn kết quả với ảnh gốc từ 0 đến 1 (1 = đủ). |

## Hiệu ứng `group`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `layers` | `list` | — | Các lớp của nhóm, vẽ từ dưới lên trên một tờ trong suốt; `adjust`, `effect`, `warp` trong nhóm chỉ đọc các lớp bên dưới nó trong nhóm (VK-142). Khoá của lớp con kiểm khi dựng, không có cảnh báo khoá lạ. |

## Hiệu ứng `null`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|

## Hiệu ứng `particles`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `preset` | `string` | — | Loại hạt: `dust`, `embers`, `snow`, `rain` hoặc tên trong `pack.particle_presets`. |
| `count` | `integer` | — | Số hạt (0 đến 500; bản xem trước tối đa 100); mặc định theo loại hạt. |
| `seed` | `integer` | `0` | Hạt giống: cùng hạt giống thì cùng hình. |
| `region` | `any` | — | Vùng rắc hạt `[x0, y0, x1, y1]` theo phần khung (0 đến 1); mặc định cả khung. |
| `preset_def` | `any` | — | Do trình đọc điền từ `pack.particle_presets`; không tự viết. |

## Hiệu ứng `warp`

| Khóa | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `wave` | `any` | — | Sóng chạy dọc ảnh: `{amplitude, wavelength, speed}` (phần khung). |
| `bend` | `number` | — | Độ cong ngang của ảnh, phần bề rộng khung (giữa ảnh lệch nhiều nhất). |
| `pins` | `list` | — | Ghim kéo ảnh: `[{at: [x, y], to: [x, y]}]`, tọa độ theo phần khung (0 đến 1). |
| `grid` | `integer` | `8` | Số ô mỗi cạnh của lưới biến dạng (2 đến 64). |
| `ease` | `string` | `linear` | Đường cong tăng độ biến dạng từ 0 đến 1 trong khoảng của lớp. |
