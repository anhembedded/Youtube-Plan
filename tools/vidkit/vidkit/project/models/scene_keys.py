"""Single source of truth for `scenes.json` keys, types and defaults (D-178, VK-98)."""
from __future__ import annotations

from .fx_keys_comic import FX_KEYS_COMIC
from .fx_keys_core import FX_KEYS_CORE, KINDS, KeySpec
from .fx_keys_rich import FX_KEYS_RICH

__all__ = [
    "CAMERA_KEYS",
    "CAMERA_KEY_KEYS",
    "COMMON_LAYER_KEYS",
    "FX_KEYS",
    "KINDS",
    "KeySpec",
    "MUSIC_KEYS",
    "SCENE_KEYS",
    "SFX_KEYS",
    "SUBTITLE_KEYS",
    "TITLE_KEYS",
    "TOP_KEYS",
    "fx_keys",
]

TOP_KEYS: tuple[KeySpec, ...] = (
    KeySpec("$schema_version", "integer", "Phiên bản giản đồ `scenes.json` (bí danh cũ của `version`).", converted=True),
    KeySpec("version", "integer", "Phiên bản giản đồ `scenes.json`.", default=1, converted=True),
    KeySpec("tail", "number", "Số giây giữ thêm sau câu cuối cùng.", default=0.0, converted=True),
    KeySpec("lang", "string", "Mã ngôn ngữ gốc của tệp cảnh (ví dụ `en`, `vi`)."),
    KeySpec("phrases", "object", "Bảng cụm chữ theo ngôn ngữ để đối chiếu mốc `say` xuyên ngôn ngữ."),
    KeySpec("pictures", "object", "Bảng ánh xạ mã `VA-nn` tới đường dẫn ảnh."),
    KeySpec("clips", "object", "Bảng ánh xạ mã `VA-nn` tới tệp video hoặc thư mục chuỗi PNG."),
    KeySpec("motions", "object", "Bảng khai báo chuỗi đồ họa động Remotion theo mã."),
    KeySpec("scenes", "list", "Danh sách các cảnh hoặc mục `{\"include\": \"...\"}`.", converted=True),
    KeySpec("join", "object", "Chuyển cảnh mặc định giữa các cảnh (`fx`, `seconds`)."),
    KeySpec("loudness", "object", "Mục tiêu âm lượng đầu ra (`lufs`, `true_peak_db`)."),
    KeySpec("sound_levels", "object", "Mức đo sẵn cho tiếng động và nhạc nền."),
    KeySpec("voice_mean_db", "number", "Mức âm lượng trung bình của giọng đọc (dB).", converted=True),
    KeySpec("music_below_db", "number", "Số dB nhạc nền nằm dưới giọng đọc.", converted=True),
    KeySpec("source_size", "integer", "Cỡ chữ mặc định của dòng nguồn.", converted=True),
    KeySpec("subjects", "object", "Vùng hình chính theo mã ảnh `VA-nn`: danh sách hộp `[x0, y0, x1, y1]` điểm ảnh của ảnh (sau khi cắt bằng `picture_tones`); `LINT-SUBJECT` báo chữ đè lên vùng này."),
    KeySpec("picture_tones", "object", "Chỉnh tông/cắt/che mặc định theo mã ảnh `VA-nn`."),
    KeySpec("pack", "object", "Gói mặc định của ngách cho cảnh viết bằng ý định (`shots`); `pack.defaults` điền các số lớp để trống (`effect`, `effect_params`, `react`, `depth`, VK-144)."),
    KeySpec("registry", "object", "Sổ tra cứu dùng chung của video (`places`, `credits`, `pictures`, `regions`)."),
    KeySpec("look", "string", "Tên tông màu ngách áp dụng khi dựng bản cuối (`D-197`, `VK-116`)."),
    KeySpec("comment", "any", "Ghi chú tự do cho người đọc, bộ kiểm bỏ qua."),
    KeySpec("schema", "integer", "Phiên bản giản đồ `scenes.json` (bí danh của `version`).", converted=True),
    KeySpec("$schema", "string", "Đường dẫn tới giản đồ JSON cho trình soạn thảo."),
)

SCENE_KEYS: tuple[KeySpec, ...] = (
    KeySpec("name", "string", "Tên cảnh khớp với kịch bản (ví dụ `SC-1`)."),
    KeySpec("source", "string", "Dòng nguồn mặc định cho các ảnh trong cảnh."),
    KeySpec("cameras", "object", "Bảng camera của cảnh, khóa là tên camera."),
    KeySpec("layers", "list", "Danh sách lớp hiệu ứng từ dưới lên trên."),
    KeySpec("shots", "list", "Danh sách shot viết bằng ý định (`D-196`)."),
    KeySpec("title", "object", "Tiêu đề của cảnh (`text`, `at`, `until`, `size`)."),
    KeySpec("subtitles", "bool", "Bật hoặc tắt phụ đề trong cảnh.", default=True),
    KeySpec("subtitle", "object", "Ghi đè kiểu phụ đề riêng cho cảnh."),
    KeySpec("sfx", "list", "Danh sách hiệu ứng âm thanh trong cảnh."),
    KeySpec("music", "any", "Nhạc nền riêng của cảnh (một đối tượng hoặc danh sách)."),
    KeySpec("source_y", "number", "Tọa độ dọc của dòng nguồn trong cảnh.", converted=True),
    KeySpec("source_column", "any", "Cột ngang của dòng nguồn (`[x0, x1]` hoặc tên)."),
    KeySpec("comment", "any", "Ghi chú tự do cho người đọc, bộ kiểm bỏ qua."),
)

CAMERA_KEYS: tuple[KeySpec, ...] = (
    KeySpec("picture", "string", "Mã ảnh `VA-nn` mà camera chiếu."),
    KeySpec("keys", "list", "Danh sách khóa camera theo thời gian."),
    KeySpec("ease", "string", "Đường nội suy giữa các khóa (`smooth`, `linear`, `curve`).", default="smooth", choices=("smooth", "linear", "curve")),
    KeySpec("through", "number", "Số giây kéo tiếp quỹ đạo sang đoạn chuyển cảnh sau.", default=0.0, converted=True),
    KeySpec("units", "string", "Đơn vị camera: px hoặc tỉ lệ ảnh (ratio).", default="px", choices=("px", "ratio")),
)

CAMERA_KEY_KEYS: tuple[KeySpec, ...] = (
    KeySpec("t", "moment", "Thời điểm khóa trong cảnh (giây, `end`, hoặc `{\"say\": ...}`)."),
    KeySpec("x", "number", "Tâm ngang trên ảnh, theo units của camera.", converted=True, unit="px or ratio by camera units"),
    KeySpec("y", "number", "Tâm dọc trên ảnh, theo units của camera.", converted=True, unit="px or ratio by camera units"),
    KeySpec("w", "number", "Bề rộng khung cắt theo units của camera.", converted=True, unit="px or ratio by camera units"),
)

TITLE_KEYS: tuple[KeySpec, ...] = (
    KeySpec("text", "string", "Nội dung chữ tiêu đề."),
    KeySpec("at", "moment", "Thời điểm hiện tiêu đề.", default=0.0),
    KeySpec("until", "moment", "Thời điểm tắt tiêu đề."),
    KeySpec("size", "integer", "Cỡ chữ tiêu đề (điểm ảnh).", default=64, converted=True),
)

SUBTITLE_KEYS: tuple[KeySpec, ...] = (
    KeySpec("size", "integer", "Cỡ chữ phụ đề trong cảnh.", converted=True),
    KeySpec("bottom", "number", "Vị trí đáy phụ đề theo chiều cao khung.", converted=True),
    KeySpec("edge", "number", "Thời gian mờ vào/ra phụ đề.", converted=True),
    KeySpec("highlight", "bool", "Tô sáng từng từ đang đọc."),
)

SFX_KEYS: tuple[KeySpec, ...] = (
    KeySpec("id", "string", "Mã tiếng động (`SFX-nn` hoặc tên tệp trong `sounds/`)."),
    KeySpec("at", "moment", "Thời điểm bắt đầu phát.", default=0.0),
    KeySpec("until", "moment", "Thời điểm kết thúc phát."),
    KeySpec("seconds", "number", "Thời lượng phát tính bằng giây.", converted=True),
    KeySpec("loop", "bool", "Lặp lại cho tới `until`.", default=False),
    KeySpec("fade", "any", "Thời gian mờ vào/ra (một số hoặc `[vào, ra]`).", converted=True),
    KeySpec("gain_mode", "string", "Chế độ mức SFX: `relative` (mặc định, trừ `file_mean_db`) hoặc `absolute` (dB gốc).", default="relative", choices=("relative", "absolute")),
)

MUSIC_KEYS: tuple[KeySpec, ...] = (
    KeySpec("id", "string", "Mã nhạc nền trong `sounds/` hoặc `music/`."),
    KeySpec("below_db", "number", "Số dB nhạc nằm dưới giọng đọc.", converted=True),
    KeySpec("from", "moment", "Thời điểm bắt đầu nhạc.", default=0.0),
    KeySpec("until", "moment", "Thời điểm kết thúc nhạc.", default="end"),
    KeySpec("fade", "any", "Thời gian mờ vào/ra (một số hoặc `[vào, ra]`).", converted=True),
    KeySpec("continue", "bool", "Nối tiếp nhạc từ cảnh trước không đặt lại về 0:00.", default=False),
)

COMMON_LAYER_KEYS: tuple[KeySpec, ...] = (
    KeySpec("fx", "string", "Mã hiệu ứng (`FX-01` đến `FX-29`).", converted=True),
    KeySpec("source", "string", "Dòng nguồn riêng cho lớp ảnh."),
    KeySpec("span", "span", "Khoảng thời gian hiện `[bắt_đầu, kết_thúc]`."),
    KeySpec("source_y", "number", "Tọa độ dọc dòng nguồn cho lớp này.", converted=True),
    KeySpec("source_column", "any", "Cột ngang cho dòng nguồn (`[x0, x1]` hoặc tên)."),
    KeySpec("enter", "string", "Kiểu vào có tên cho lớp (`rise`, `fade`, `pop`, `slide_left`, `slide_right`)."),
    KeySpec("exit", "string", "Kiểu ra có tên cho lớp (`fade`, `sink`)."),
    KeySpec("emphasis", "any", "Kiểu nhấn có tên ở giữa lớp (`pulse`) hoặc cấu hình nhấn chữ của thẻ `FX-07`."),
    KeySpec("keys", "list", "Khóa thô biến đổi lớp `[{t, x, y, scale, opacity, rotate, ease}]`; `t` là giây tính từ đầu clip chứa lớp (`docs/modules/timeline.md` §4.6); `ease` là tên đường cong (`out_cubic`, `in_out_back`, `bezier(0.2,0,0,1)` hay tên trong `pack.easings`)."),
    KeySpec("id", "string", "Tên của lớp trong cảnh để lớp khác đi theo (`parent`); mỗi tên dùng một lần."),
    KeySpec("parent", "string", "Tên lớp cha (`id`) đã khai trước: lớp này đi theo biến đổi của lớp cha."),
    KeySpec("parent_offset", "any", "Lệch `[x, y]` pixel so với lớp cha, quay và co theo lớp cha.", unit="px"),
    KeySpec("depth", "number", "Độ sâu của lớp so với điểm lấy nét; lớp càng xa `focus_depth` càng mờ (VK-138).", converted=True),
    KeySpec("focus_depth", "number", "Độ sâu đang nét (mặc định 0): lớp có `depth` bằng số này không bị mờ.", converted=True),
    KeySpec("blur_max", "number", "Bán kính mờ tối đa (pixel) khi lệch tiêu cự từ 1 trở lên (mặc định 12).", converted=True, unit="px"),
    KeySpec("tilt_deg", "number", "Nghiêng phối cảnh quanh trục ngang, độ (-60 đến 60).", converted=True),
    KeySpec("track", "object", "Lớp đi theo vật bám bằng `video-track`: `{\"file\": \"track.json\", \"name\": \"car\", \"from\": 0}` (VK-135); `from` là giây của clip tại đầu cảnh; lớp giữ vị trí cuối khi mất dấu, `--info` ghi `track car LOST`.", converted=True),
    KeySpec("react", "object", "Lớp đập theo âm thanh `{\"to\": \"voice\" hoặc \"music\", \"amount\": 0.1, \"property\": \"scale\" hoặc \"opacity\"}` (VK-139); `music` cần file WAV.", converted=True),
    KeySpec("mask", "object", "Mặt nạ theo chủ thể `{\"subject\": ..., \"feather\": ...}` hoặc hộp `box`."),
    KeySpec("blend", "string", "Chế độ hòa trộn (`normal`, `multiply`, `screen`, `overlay`)."),
    KeySpec("comment", "any", "Ghi chú tự do cho người đọc, bộ kiểm bỏ qua."),
)

FX_KEYS_MOTION: tuple[tuple[str, tuple[KeySpec, ...]], ...] = (
    ("null", ()),
    ("group", (
        KeySpec("layers", "list", "Các lớp của nhóm, vẽ từ dưới lên trên một tờ trong suốt; `adjust`, `effect`, `warp` trong nhóm chỉ đọc các lớp bên dưới nó trong nhóm (VK-142). Khoá của lớp con kiểm khi dựng, không có cảnh báo khoá lạ.", converted=True),
    )),
    ("adjust", (
        KeySpec("look", "string", "Tên tông màu trong `looks` của `pack.json` ngách (thay bằng các số bên dưới khi đọc cảnh); tên chưa định nghĩa bị từ chối, không có mặc định."),
        KeySpec("brightness", "number", "Độ sáng của mọi lớp bên dưới (1 = giữ nguyên).", converted=True),
        KeySpec("contrast", "number", "Độ tương phản (1 = giữ nguyên).", converted=True),
        KeySpec("saturation", "number", "Độ bão hòa màu (1 = giữ nguyên, 0 = trắng đen).", converted=True),
        KeySpec("blur", "number", "Bán kính làm mờ, pixel.", converted=True, unit="px"),
        KeySpec("tint", "any", "Màu phủ `[r, g, b]`."),
        KeySpec("tint_amount", "number", "Mức phủ màu từ 0 đến 1.", converted=True),
        KeySpec("strength", "number", "Mức áp chung từ 0 đến 1 (1 = đủ).", converted=True),
    )),
    ("effect", (
        KeySpec("effects", "list", "Hiệu ứng ánh sáng theo thứ tự: tên (`glow`, `film-grain`, `vignette`, `light-sweep`, `chromatic-offset`) hoặc `{name, ...số}`."),
        KeySpec("strength", "number", "Mức trộn kết quả với ảnh gốc từ 0 đến 1 (1 = đủ).", converted=True),
    )),
    ("warp", (
        KeySpec("wave", "any", "Sóng chạy dọc ảnh: `{amplitude, wavelength, speed}` (phần khung)."),
        KeySpec("bend", "number", "Độ cong ngang của ảnh, phần bề rộng khung (giữa ảnh lệch nhiều nhất).", converted=True),
        KeySpec("pins", "list", "Ghim kéo ảnh: `[{at: [x, y], to: [x, y]}]`, tọa độ theo phần khung (0 đến 1)."),
        KeySpec("grid", "integer", "Số ô mỗi cạnh của lưới biến dạng (2 đến 64).", default=8, converted=True),
        KeySpec("ease", "string", "Đường cong tăng độ biến dạng từ 0 đến 1 trong khoảng của lớp.", default="linear", converted=True),
    )),
    ("particles", (
        KeySpec("preset", "string", "Loại hạt: `dust`, `embers`, `snow`, `rain` hoặc tên trong `pack.particle_presets`."),
        KeySpec("count", "integer", "Số hạt (0 đến 500; bản xem trước tối đa 100); mặc định theo loại hạt.", converted=True),
        KeySpec("seed", "integer", "Hạt giống: cùng hạt giống thì cùng hình.", default=0, converted=True),
        KeySpec("region", "any", "Vùng rắc hạt `[x0, y0, x1, y1]` theo phần khung (0 đến 1); mặc định cả khung."),
        KeySpec("preset_def", "any", "Do trình đọc điền từ `pack.particle_presets`; không tự viết."),
    )),
)

FX_KEYS_CINEMATIC = (
    ("cinematic-fullbleed", (
        KeySpec("picture", "string", "Ảnh master.", converted=True),
        KeySpec("focal", "point", "Tâm đường camera theo tỷ lệ khung nguồn.", converted=True),
        KeySpec("focal_from", "point", "Điểm focal đầu của reframe trong một master, theo tỷ lệ khung nguồn.", converted=True),
        KeySpec("focal_to", "point", "Điểm focal cuối của reframe trong một master, theo tỷ lệ khung nguồn.", converted=True),
        KeySpec("camera", "object", "Cấu hình chuyển động camera.", converted=True),
        KeySpec("depth_stack", "list", "Các plate có cùng hệ tọa độ, nền nằm dưới.", converted=True),
        KeySpec("foreground", "string", "Preset hạt."),
        KeySpec("particle_between", "string", "Vị trí hạt trong stack hoặc trên cùng.", converted=True),
        KeySpec("particle_options", "object", "Cấu hình hạt, đơn vị theo 720p.", converted=True),
        KeySpec("light_options", "object", "Cấu hình quầng sáng.", converted=True),
        KeySpec("grade", "string", "Tông màu cinematic theo địa điểm: amber-teal, warm-home, redlight-teal, rain-teal, wedding-amber, wedding-night, dawn hoặc none."),
        KeySpec("flicker", "bool", "Bật dao động đèn."),
        KeySpec("grain", "number", "Lượng grain."),
        KeySpec("vignette", "any", "Cường độ vignette hoặc soft."),
        KeySpec("letterbox_ratio", "number", "Tỷ lệ thanh đen trên chiều cao."),
        KeySpec("letterbox_px_1080", "number", "Chiều cao thanh đen tính ở 1080p."),
        KeySpec("span_offset", "number", "Độ lệch thời gian theo giây khi nối liên tục nhiều clip cùng shot (`D-251`)."),
        KeySpec("total_seconds", "number", "Tổng thời lượng của shot liên tục theo giây (`D-251`)."),
    )),
)

FX_KEYS: tuple[tuple[str, tuple[KeySpec, ...]], ...] = FX_KEYS_CORE + FX_KEYS_RICH + FX_KEYS_MOTION + FX_KEYS_COMIC + FX_KEYS_CINEMATIC


def fx_keys(fx: str) -> tuple[KeySpec, ...]:
    """Return the tuple of `KeySpec` entries for effect code `fx`, or `()` if unknown.

    >>> [k.name for k in fx_keys("FX-03")][:2]
    ['camera', 'box']
    """
    for code, keys in FX_KEYS:
        if code == fx:
            return keys
    return ()
