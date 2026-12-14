# Mô-đun `intent` — Dịch ý định thành lớp cấp thấp (`VK-113`)

**Trạng thái:** v0.1, đã cài đặt (`EPIC-035D`, `D-196`). **Đặc tả:** [SPEC](../SPEC.md) (`VK-113`). **Kiến trúc:** [SAD](../SAD.md). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## 1. Hợp đồng
- `IntentExpander` (`contracts/intent_expander.py`): `expand(scene, pack, registry, file="") -> ExpansionResult` — dịch `IntentScene` 3 tầng (`pack` + `registry` + `shots`) thành cấu trúc `cameras`/`layers` cấp thấp và `ExpansionReport` (`ExpandedEntry`), không I/O.
- `FramingPolicy` (`contracts/framing_policy.py`): `frame(picture, move_name, focus, pack, pointer="", scene="", file="") -> (cx, cy, w0, w1)` theo điểm ảnh nguồn.
- `models/`: `PictureMeta`, `IntentPack`, `VideoRegistry`, `ShotIntent`, `IntentScene`, `ExpandedEntry`, `ExpansionResult` (đều là `@dataclass(frozen=True)`, `DATA_ALLOWLIST` `SRC-535`).

## 2. Phụ thuộc
- Nhập: `core` (`VidkitError`). Thuần, không I/O (`test_dependencies.py` `PURE`).
- Được nhập bởi: `project` (`intent_wiring.py`).

## 3. Lỗi & Kiểm thử
- Mọi lỗi đầu vào ném `VidkitError` có `pointer` và `fix`.
- 4 mức test `test_vk113_*`: unit (`tests/unit/intent/`), module + AST khóa + `test_ai_first_capabilities.py` (`tests/module/`), integration `video-frame --info --json` (`tests/integration/project/`), regression (cảnh khóa thô giữ nguyên ảnh vàng).

`shots[].picture` nhận `keys` theo dạng khóa camera (`t`, `x`, `y`, `w`), cùng `ease` và `through`; `keys` không đi cùng `frame` hoặc `move`. Bộ chuyển chỉ giữ cảnh khi mở lại đúng camera và lớp (VK-153). `pack.credit.country` có thể bỏ.

Camera `units: ratio` hiện dùng `smooth` hoặc `linear`; `curve` và `shots.picture.move` với ratio được từ chối cho đến khi kiểm soát được độ vượt biên khi nội suy và chuyển đơn vị.

`shots[].over` nhận danh sách ảnh phủ có `id` và camera (`keys`, `ease`, `through`, `units`), theo thứ tự ghép; dạng chuỗi cũ vẫn dùng được. `credit` nhận id hoặc đối tượng gồm `id` cùng `span`, `edge`, `panel` tùy chọn. Bộ chuyển chỉ giữ cảnh nếu mở ra đúng camera và lớp (VK-153).

`shots[].card` nhận danh sách chữ như trước hoặc đối tượng có `lines` (`text`, `style`) và bố cục `span`, `y`, `size`, `column`, `opacity`, `panel`. Lệnh chuyển chỉ ghi khi lớp mở lại đúng lớp cũ (VK-153).

Khi mở `shots` thất bại, lỗi dùng tệp và pointer cảnh gốc (kể cả `include`); cấu trúc shot sai được báo kèm cách sửa thay vì dựng cảnh trống (VK-153).

`shots[].picture` nhận thêm `backdrop` (`[R, G, B]`, thắng `pack.picture.backdrop`; nếu không ghi thì gói vẫn áp khi shot không có `over`) và `source` (dòng nguồn của lớp ảnh). Ảnh phủ chưa mang được hai khóa này; bộ chuyển giữ cảnh có ảnh phủ như vậy. `shots[].map` nhận `span`, `descend_from`, `trace` (VK-153).
