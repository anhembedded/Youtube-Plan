"""Typed key specifications for the comic layers of `vidkit.comic` (EPIC-040E, VK-98, VK-156, VK-158, VK-159). Positions are frame ratios (0 to 1), never pixels."""
from __future__ import annotations

from .fx_keys_core import KeySpec

__all__ = ["FX_KEYS_COMIC"]

FX_KEYS_COMIC: tuple[tuple[str, tuple[KeySpec, ...]], ...] = (
    ("comic-panel", (
        KeySpec("kind", "string", "Kiểu khung: `polygon` (mặc định), `inset` (trượt vào), `diagonal_split` (hai ảnh chia chéo), `panel_breaking` (vật thể vượt khỏi viền)."),
        KeySpec("picture", "string", "Mã ảnh đặt trong khung (`polygon`, `inset`, `panel_breaking`)."),
        KeySpec("pictures", "list", "Hai mã ảnh `[trái, phải]` của `diagonal_split`."),
        KeySpec("cutout", "string", "Mã ảnh RGBA của vật thể vượt khung (`panel_breaking`)."),
        KeySpec("polygon", "list", "Các đỉnh của khung truyện `[[x, y], ...]` theo phần khung (từ -0,25 đến 1,25), ít nhất ba đỉnh."),
        KeySpec("border_width_ratio", "number", "Bề dày viền theo phần bề rộng khung (mặc định 0,006)."),
        KeySpec("border_colour", "rgb", "Màu viền khung."),
        KeySpec("gutter_colour", "rgb", "Màu khe giữa hai khung."),
        KeySpec("enter_offset", "any", "Độ lệch lúc bắt đầu trượt vào `[dx, dy]` theo phần khung (`inset`)."),
        KeySpec("enter_seconds", "number", "Thời gian trượt vào (giây, `inset`)."),
        KeySpec("split_top_x", "number", "Vị trí ngang đường chia ở mép trên, từ 0 đến 1 (`diagonal_split`, mặc định 0,5)."),
        KeySpec("split_bottom_x", "number", "Vị trí ngang đường chia ở mép dưới, từ 0 đến 1 (`diagonal_split`, mặc định 0,5)."),
        KeySpec("split_keys", "list", "Danh sách keyframe `[{\"at\", \"split_top_x\", \"split_bottom_x\", \"easing?\"}, ...]` để animate đường chia theo giây kể từ đầu clip (`diagonal_split`, `VK-170`)."),
        KeySpec("gutter_width_ratio", "number", "Bề dày khe chia theo phần bề rộng khung (`diagonal_split`)."),
    )),
    ("comic-motion", (
        KeySpec("picture", "string", "Mã ảnh nền của khung (MasterFrame)."),
        KeySpec("motion_kind", "string", "Chuyển động nhẹ: `static` (mặc định), `breath`, `bob`, `slide_in`, `parallax`."),
        KeySpec("amplitude_ratio", "number", "Biên độ theo phần khung (mặc định 0,015)."),
        KeySpec("period_seconds", "number", "Chu kỳ (giây, phải trên 0 khi có chuyển động)."),
    )),
    ("comic-bubble", (
        KeySpec("style", "string", "Kiểu bong bóng: `normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`, `deadpan_minimal`, `extracted_overlay`."),
        KeySpec("text", "string", "Lời thoại trong bong bóng (bắt buộc trừ `extracted_overlay`)."),
        KeySpec("box_ratio", "any", "Hộp bong bóng `[x0, y0, x1, y1]` theo phần khung."),
        KeySpec("tail_tip_ratio", "any", "Đầu đuôi bong bóng `[x, y]` theo phần khung."),
        KeySpec("target_phrase", "string", "Cụm lời được nói cùng lúc bong bóng hiện."),
        KeySpec("target_span", "list", "Khoảng nói cụm đó `[bắt đầu, kết thúc]`, mỗi đầu là giây hoặc mốc `{\"say\": ...}`."),
        KeySpec("picture", "string", "Mã ảnh RGBA của bong bóng đã tách (`extracted_overlay`)."),
        KeySpec("pop_seconds", "number", "Thời gian bong bóng bật ra (mặc định 0,14 giây)."),
    )),
    ("comic-sfx", (
        KeySpec("text", "string", "Chữ tượng thanh, ví dụ `SPLASH!`."),
        KeySpec("anchor_ratio", "any", "Vị trí `[x, y]` theo phần khung."),
        KeySpec("tilt_deg", "number", "Độ nghiêng của chữ (mặc định -8)."),
        KeySpec("scale", "number", "Hệ số cỡ chữ (trên 0, mặc định 1)."),
        KeySpec("burst_style", "string", "Hình nổ sau chữ: `none`, `impact` (mặc định), `radial`."),
    )),
    ("comic-manpu", (
        KeySpec("kind", "string", "Loại biểu tượng cảm xúc, ví dụ `sweat` (mặc định)."),
        KeySpec("picture", "string", "Mã ảnh biểu tượng; bỏ trống thì vẽ biểu tượng có sẵn."),
        KeySpec("head_center_ratio", "any", "Tâm đầu nhân vật `[x, y]` theo phần khung."),
        KeySpec("head_height_u_ratio", "number", "Chiều cao đầu `U` theo phần chiều cao khung (trên 0)."),
        KeySpec("offset_u", "any", "Độ lệch so với tâm đầu `[dx, dy]` tính bằng `U`."),
        KeySpec("size_u", "number", "Cỡ biểu tượng tính bằng `U` (trên 0)."),
        KeySpec("pulse_hz", "number", "Nhịp phình thu mỗi giây (0 là đứng yên)."),
    )),
    ("comic-fx", (
        KeySpec("kind", "string", "Hiệu ứng chữ ký: `speed_lines` (tương thích cũ), `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`, `impact_frame`, `color_shift`, `deadpan_hold` (khoảng lặng mà luật `LINT-COMIC-SPLIT-ATTENTION` bảo vệ)."),
        KeySpec("center_ratio", "any", "Tâm tia tốc độ `[x, y]` theo phần khung (`speed_lines`, `radial_focus_lines`, `impact_burst`)."),
        KeySpec("count", "integer", "Số tia/sọc (`speed_lines` mặc định 24; `radial_focus_lines` / `gloom_lines` / `directional_lines` / `impact_burst`)."),
        KeySpec("colour", "rgb", "Màu tia/sọc (`speed_lines`, `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`)."),
        KeySpec("inner_radius_ratio", "number", "Bán kính trong theo phần cạnh ngắn khung (`radial_focus_lines`, `impact_burst`)."),
        KeySpec("outer_radius_ratio", "number", "Bán kính ngoài theo phần cạnh dài khung (`radial_focus_lines`, `impact_burst`)."),
        KeySpec("angle_deg", "number", "Góc hướng tia tính bằng độ (`directional_lines`)."),
        KeySpec("region_ratio", "any", "Vùng rủ sọc `[x0, y0, x1, y1]` theo phần khung (`gloom_lines`)."),
        KeySpec("drift_ratio", "number", "Biên độ trôi dọc theo phần khung (`gloom_lines`)."),
        KeySpec("scroll_speed_ratio", "number", "Tốc độ trôi tia mỗi giây theo phần khung (`directional_lines`)."),
        KeySpec("taper", "bool", "Thuôn nhọn đầu nét manga (`radial_focus_lines`, `directional_lines`, `impact_burst`; mặc định có)."),
        KeySpec("fade_in_seconds", "number", "Thời gian mờ hiện vào từ đầu clip (giây)."),
        KeySpec("fade_out_seconds", "number", "Thời gian mờ dần ra trước cuối clip (giây)."),
        KeySpec("flash_colour", "rgb", "Màu chớp (`impact_frame`)."),
        KeySpec("tint_colour", "rgb", "Màu phủ cảm xúc (`color_shift`)."),
        KeySpec("opacity", "number", "Độ đục từ 0 đến 1 (`impact_frame`, `color_shift`, và 4 biến thể nét manga `VK-171`)."),
        KeySpec("disruptive", "bool", "Hiệu ứng có tính là gây xao nhãng cho luật `LINT-COMIC-SPLIT-ATTENTION` hay không (mặc định có cho `speed_lines`/`impact_*`/`directional_lines`; có thể tắt cho nét nhẹ `<= 0.35`)."),
        KeySpec("min_silence_seconds", "number", "Khoảng lặng tối thiểu của `deadpan_hold` (giây, mặc định 1)."),
    )),
)
