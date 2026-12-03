"""Typed key specifications for core effects FX-01 through FX-07 (D-178, VK-98)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["FX_KEYS_CORE", "KINDS", "KeySpec"]

KINDS = ("number", "integer", "bool", "string", "rgb", "box", "point", "moment", "span", "list", "object", "any")


@dataclass(frozen=True)
class KeySpec:
    """Schema metadata for one key in `scenes.json` (D-178, VK-98).

    >>> KeySpec("dz", "number", "Tốc độ phóng.", default=0.03, converted=True).kind
    'number'
    """
    name: str
    kind: str
    doc: str
    default: object = None
    choices: tuple[str, ...] = ()
    converted: bool = False
    unit: str = ""

    def __post_init__(self) -> None:
        if self.kind not in KINDS:
            raise ValueError(f"unknown key kind {self.kind!r}; expected one of {', '.join(KINDS)}")


FX_KEYS_CORE: tuple[tuple[str, tuple[KeySpec, ...]], ...] = (
    ("FX-01", (
        KeySpec("picture", "string", "Mã ảnh VA-nn trong bảng `pictures`."),
        KeySpec("dz", "number", "Tỉ lệ phóng chậm trong suốt khoảng hiện.", default=0.03, converted=True),
        KeySpec("max_zoom", "number", "Hệ số phóng tối đa.", converted=True),
        KeySpec("backdrop", "rgb", "Màu nền thay cho màu rút từ ảnh.", converted=True),
        KeySpec("transparent", "bool", "Giữ kênh trong suốt PNG để ghép lên lớp dưới.", default=False),
    )),
    ("FX-02", (
        KeySpec("camera", "string", "Tên camera khai báo trong `cameras` của cảnh."),
        KeySpec("picture", "string", "Mã ảnh VA-nn trong bảng `pictures`."),
        KeySpec("backdrop", "rgb", "Màu nền thay cho màu rút từ ảnh.", converted=True),
        KeySpec("transparent", "bool", "Giữ kênh trong suốt PNG để ghép lên lớp dưới.", default=False),
    )),
    ("FX-03", (
        KeySpec("camera", "string", "Tên camera đặt vùng sáng."),
        KeySpec("box", "box", "Vùng sáng `[x0, y0, x1, y1]` theo phần ảnh hoặc phần khung.", default=(0, 0, 0, 0), converted=True),
        KeySpec("dim", "number", "Độ tối phủ bên ngoài vùng sáng (0 đến 1).", default=0.6, converted=True),
    )),
    ("FX-04", (
        KeySpec("camera", "string", "Tên camera đặt thước đo."),
        KeySpec("box", "box", "Đoạn hoặc hộp `[x0, y0, x1, y1]` cần đo.", default=(0, 0, 0, 0), converted=True),
        KeySpec("label", "string", "Chữ số đo ghi cạnh ngoặc."),
        KeySpec("horizontal", "bool", "Ngoặc nằm ngang (`true`) hay dọc (`false`).", default=True),
    )),
    ("FX-05", (
        KeySpec("picture", "string", "Mã ảnh VA-nn; bỏ trống khi phóng từ khung đang hiện."),
        KeySpec("camera", "string", "Tên camera; bỏ trống khi phóng từ khung đang hiện."),
        KeySpec("box", "box", "Vùng kính lúp `[x0, y0, x1, y1]`.", default=(0, 0, 0, 0), converted=True),
        KeySpec("to_box", "box", "Vùng đích để kính lúp trượt tới khi không có `picture`."),
        KeySpec("size", "number", "Đường kính kính lúp theo phần chiều rộng khung."),
        KeySpec("anchor", "point", "Tâm đặt kính lúp `[x, y]` theo phần khung."),
        KeySpec("zoom_in", "number", "Hệ số phóng bên trong kính lúp."),
        KeySpec("edge", "number", "Thời gian mờ vào/ra của kính lúp (giây)."),
        KeySpec("room", "number", "Khoảng hở quanh kính lúp khi đặt cạnh vùng gốc."),
    )),
    ("FX-06", (
        KeySpec("pictures", "list", "Hai mã ảnh `[trên, dưới]` để so sánh."),
        KeySpec("boxes", "list", "Hai hộp `[hộp_1, hộp_2]` cắt từ hai ảnh.", converted=True),
        KeySpec("real_widths", "list", "Bề rộng thật của hai vật để tính tỉ lệ.", converted=True),
        KeySpec("labels", "list", "Hai nhãn cho hai nửa so sánh.", converted=True),
        KeySpec("slide", "number", "Thời gian trượt vào vị trí so sánh (giây).", default=0.6, converted=True),
        KeySpec("push", "number", "Biên độ đẩy nhẹ mỗi nửa.", default=0.05, converted=True),
        KeySpec("margin", "number", "Lề giữa hai nửa và mép khung.", default=1.7, converted=True),
        KeySpec("layout", "string", "Kiểu xếp hai nửa (`rows` hoặc `columns`).", default="rows", choices=("rows", "columns")),
        KeySpec("marks", "list", "Danh sách dấu nhấn trên ảnh so sánh."),
        KeySpec("sources", "list", "Nguồn riêng cho từng ảnh trong cặp."),
        KeySpec("label_gap", "number", "Khoảng cách giữa nhãn và ảnh.", converted=True),
        KeySpec("reveal_under", "bool", "Hiện ảnh dưới dần theo đường quét.", default=False),
        KeySpec("fade_out", "number", "Thời gian mờ ra ở cuối lớp (giây).", converted=True),
    )),
    ("FX-07", (
        KeySpec("lines", "list", "Các dòng chữ của thẻ (chuỗi, `---`, hoặc `{text, style, opacity}`)."),
        KeySpec("card", "string", "Tên kiểu thẻ hoặc mã màu thẻ."),
        KeySpec("camera", "string", "Tên camera gắn thẻ."),
        KeySpec("box", "box", "Hộp đặt thẻ `[x0, y0, x1, y1]`.", converted=True),
        KeySpec("backdrop", "rgb", "Màu nền thẻ.", converted=True),
        KeySpec("opacity", "number", "Độ đục toàn thẻ (0 đến 1).", converted=True),
        KeySpec("emphasis", "list", "Danh sách cụm chữ được đổi màu nhấn theo thời điểm."),
        KeySpec("panel", "bool", "Vẽ khung nền thẻ (`true`) hay chỉ chữ (`false`)."),
        KeySpec("column", "any", "Cột đặt thẻ khi chia cột (`[x0, x1]` hoặc tên)."),
        KeySpec("y", "number", "Tọa độ dọc của thẻ (phần chiều cao khung).", converted=True),
        KeySpec("size", "integer", "Cỡ chữ của thẻ (điểm ảnh).", converted=True),
    )),
)
