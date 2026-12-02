# D-196 — `vidkit`: triết lý AI-first (năm nguyên tắc kiểm bằng máy) và thiết kế module `intent` dịch ý định thành lớp

**Scope:** [EPIC-035](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/README.md) ([EPIC-035A](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/completed/EPIC-035A_ai-first-philosophy-and-intent-module.md))
**Date:** 2026-12-02
**Status:** Accepted (rà độc lập `EPIC-035C` Vòng 2 `PASS`; owner duyệt `Q-046` ngày 2026-12-02, [SRC-534](../README.md#7-source-register))
**Decided by:** Trợ lý, trong phạm vi owner duyệt ([SRC-533](../README.md#7-source-register) và duyệt hướng AI-first ngày 2026-12-02); quy tắc mã §10 và mọi ngoại lệ mới cần owner duyệt.
**Answers:** EPIC-035A

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🔵 Proposed | phương án/thiết kế đề xuất, chờ rà hoặc owner duyệt |
| ❓ Open | chặn bước cài đặt cho tới khi có câu trả lời |

---

## 1. Context & Hiện trạng mã (khảo sát 2026-12-02)

- ✅ Fact (đo 2026-12-02 trên `main`, tệp [`VP-021_en/scenes.json`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en/scenes.json)): tệp dài **5.790 dòng**, gồm **15 cảnh**, **182 lớp** (`FX-19`: 62, `FX-02`: 47, `FX-07`: 27, `FX-17`: 22, `FX-08`: 7, `FX-26`: 5, `FX-09`: 4, `FX-24`: 4, `FX-03`: 2, `FX-29`: 1, `FX-15`: 1) và **47 máy quay**.
- ✅ Fact (đếm khóa lặp trong `VP-021_en/scenes.json`, 2026-12-02): phần lớn độ dài đến từ khóa kiểu dáng và vị trí lặp lại nguyên xi ở mọi lớp:
  - `FX-19` (62 lần): `category`, `badge`, `country`, `y`, `x`, `size` lặp 62/62 lần.
  - `FX-07` (27 lần): `y`, `size`, `column`, `opacity`, `panel` lặp 27/27 lần.
  - `FX-17` (22 lần): `speed`, `fit`, `push` lặp 22/22 lần.
  - `FX-08` (7 lần): `style`, `look`, `fill`, `tilt`, `label_scale`, `border_policy`, `subtitle_top`, `window`, và `region_styles` (11 vùng) lặp 7/7 lần.
  - `FX-02` (47 lần): `backdrop` (15 lần), `transparent` (14 lần).
- ✅ Fact (đo 2026-12-02 trên `tools/vidkit/vidkit/`):
  - Đường dựng thật: `scenes.json` → `project/impl/scene_file_reader.py` (383 dòng) → `project/impl/layer_factories.py` (392 dòng) → lớp cấp thấp của `fx`/`scene`.
  - Module `niche/` (`requests.py` 105 dòng, `situations.py` 88 dòng, `single_object_use_case.py` 25 dòng) chỉ có 5 tình huống mẫu (`SingleObjectRequest`, `ComparisonRequest`, `MapJourneyRequest`, `ArchivePhotoRequest`, `TimelineRequest`) dùng cho `project/impl/standard_clip_builder.py` (46 dòng, lát cắt walking skeleton), **không** nối vào đường dựng `scenes.json`.
  - Spike [`S-1`](../Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/S1_intent-rewrite-sc3.md) (2026-12-02): viết lại `SC-3` của `VP-021_en` bằng ý định 3 tầng (gói ngách + sổ video + shot cảnh) giảm phần riêng của cảnh từ **487 dòng xuống 75 dòng (-85%)** với **12/12 khung `diff = 0.0`** (Mức 1), và **66 dòng (-86%)** khi sinh cả máy quay từ ý định (Mức 2).

---

## 2. Triết lý AI-first: Năm nguyên tắc và cách kiểm bằng máy

Người viết cảnh là AI (không thấy chuyển động, chỉ đọc ảnh tĩnh, `--info`, lint, số đo); người duyệt cuối là owner. Mọi khả năng mới và mọi module của `vidkit` tuân theo 5 nguyên tắc sau:

| # | Nguyên tắc | Ý nghĩa thiết kế | Cách kiểm bằng máy (hiện có / bổ sung ở `EPIC-035D..R`) |
| :-: | :--- | :--- | :--- |
| **1** | **Ý định trước, tọa độ sau** | AI khai điều muốn có (shot, chủ thể, chuyển động có tên, nguồn); bộ dịch tính vị trí, khung máy quay và thời điểm. Khóa thô (`cameras`, `layers`, `frame`) chỉ là lối thoát khi cần chỉnh tay. | **Hiện có:** `D-178` (`scene_keys.py` kiểm kiểu). **Thêm (`EPIC-035D`):** `intent_keys.py` + test hai chiều AST cho khóa ý định; `video-frame --info` in tọa độ/hộp đã bung từ ý định. |
| **2** | **Mặc định từ gói ngách** | Gu của kênh (kiểu thẻ, vị trí dòng nguồn, kiểu bản đồ, bảng màu, cỡ chữ, kiểu vào/ra, chuyển cảnh) nằm ở gói ngách; cảnh không lặp lại khóa kiểu dáng. | **Hiện có:** `test_no_hard_assumptions.py` (cấm hằng số kênh trong lõi). **Thêm (`EPIC-035D`, `G`):** kiểm tra lược đồ gói ngách khi nạp; lint cảnh báo khi cảnh lặp/lệch tông màu hoặc mặc định của gói. |
| **3** | **Kiểm được không cần mắt** | Khả năng nào cũng phải có đầu ra chữ/số trong `--info`, `--compare`, `qa` lint, hoặc `video-motion`. Không thêm hiệu ứng "mù" mà AI không đo được. | **Thêm (`EPIC-035D`):** test kiến trúc `tests/module/architecture/test_ai_first_capabilities.py` quét bảng khả năng/FX đã đăng ký và **fail** nếu một khả năng thiếu cả đầu ra `--info`/lint/`video-motion`. |
| **4** | **Lỗi chỉ chỗ sửa** | Mọi lỗi và chẩn đoán đều có `pointer` (tệp, cảnh, shot/lớp) và `fix` (câu lệnh/cách sửa cụ thể); mọi khóa có kiểu trong danh mục khóa. | **Hiện có:** `Diagnostic` (`D-178`) và `VidkitError` (`VK-42`). **Thêm (`EPIC-035D`):** test hợp đồng `IntentExpander` kiểm mọi lỗi đầu vào đều có `pointer` và `fix` khác rỗng. |
| **5** | **Thay đổi nhỏ** | Sửa một shot, một dòng nguồn hay một thông số gói chỉ sửa 1 dòng, không chép lại cả cảnh hay cả bảng màu. | **Hiện có:** `include` từng cảnh (`VK-99`, `D-178`). **Thêm (`EPIC-035D`, `B`):** tách 3 tầng dữ liệu (`pack` / `video registry` / `scene intent`); `video-frame --compare` hỗ trợ `--scenes` để kiểm diff sau sửa nhỏ. |

---

## 3. Thiết kế module `intent` — So sánh phương án

### 3.1 Các phương án vị trí của tầng dịch ý định

| Phương án | Mô tả | Lợi | Chi phí & Rủi ro |
| :--- | :--- | :--- | :--- |
| **A. Mở rộng `niche` hiện có** | Đặt `IntentExpander` vào `tools/vidkit/vidkit/niche/`, gộp chung với `NicheProfile` và 5 `UseCase` của walking skeleton. | Không thêm thư mục mới. | Trộn lẫn **dữ liệu ngách + tình huống mẫu cũ** (`SingleObjectRequest` chỉ dùng cho `StandardClipBuilder`) với **bộ máy dịch ý định tổng quát không biết kênh** (`D-076`). `niche` dễ phình to và vi phạm S (Single Responsibility). |
| **B. Module mới `intent` giữa `project` và `fx`/`scene`/`niche` (Đề xuất)** | Tạo `tools/vidkit/vidkit/intent/` (`contracts/`, `models/`, `impl/`). `intent` nhận `IntentScene` + gói ngách + sổ video, xuất ra đặc tả lớp cấp thấp (`ExpandedScene`) và báo cáo dịch (`ExpansionReport`). `project` ghép `intent` trước `layer_factories`. | Tách biệt rõ: `intent` thuần logic dịch, không phụ thuộc I/O hay kênh (`D-076`); `core`, `scene`, `fx` hoàn toàn không biết `intent` hay AI; `niche` giữ nguyên cho walking skeleton (`StandardClipBuilder`) và hồ sơ ngách; chỉ một đường dựng cuối (`layer_factories`). | Thêm 1 module vào SAD §4 và `test_dependencies.py`. |
| **C. Đặt bộ dịch vào `project/impl/`** | Viết `intent_expander.py` trực tiếp trong `project/impl/` cạnh `scene_file_reader.py`. | Không đổi đồ thị module ở SAD §4. | `project` vốn là composition root (ghép nối CLI và pipeline), dễ thành "thùng chứa" logic nghiệp vụ; khó test đơn vị tách biệt khỏi CLI/file I/O. |

### 3.2 Quyết định chọn phương án & Sơ đồ mũi tên nhập

🔵 **Chọn Phương án B: Module mới `intent`** (`tools/vidkit/vidkit/intent/`).

**Quan hệ với thứ đã có (`CR-1`):**
- **`niche`:** giữ nguyên `NicheProfile` và 5 `UseCase` cho `StandardClipBuilder` (không phá walking skeleton); dữ liệu mặc định của gói ngách (JSON) được `project` nạp qua `assets` và truyền vào `intent` dưới dạng giá trị bất biến (`IntentPack`).
- **Danh mục khóa (`D-178`):** dùng lại `KeySpec`, `check_keys`, `check_kinds` để kiểm khóa của `shots`, `pack`, `registry`.
- **`layer_factories.py`:** giữ nguyên làm một đường dựng duy nhất; `intent` dịch ý định thành cấu trúc lớp cấp thấp tương thích `SceneFileSpec` / `BaseLayerSpec`, không tạo đường dựng song song thứ hai.
- **`--info` và `--json` (`D-179`, `D-191`):** `intent` trả `ExpansionReport` (đã sinh lớp nào, máy quay nào, lấy mặc định từ đâu) để `video-frame --info` và `--json` báo lại cho AI.

```mermaid
flowchart TB
  project["project (Composition Root)<br/>CLI, SceneFileReader, layer_factories"]
  intent["intent (MỚI)<br/>dịch ý định -> lớp cấp thấp + ExpansionReport"]
  niche["niche<br/>NicheProfile, 5 UseCase cũ"]
  qa["qa<br/>lint, probe, video-motion"]
  fx["fx<br/>FX-01..29, chuyển cảnh"]
  scene["scene<br/>Scene, Layer"]
  core["core<br/>Toán, Canvas, Camera, VidkitError"]

  project --> intent
  project --> niche
  project --> qa
  intent --> core
  intent --> scene
  intent --> fx
  niche --> fx
  niche --> scene
  fx --> scene
  qa --> scene
  scene --> core
```

*Lưu ý phụ thuộc (`D-072`, `VK-43`):* `core`, `scene`, `fx`, `qa` **không bao giờ** nhập `intent` hay `niche`. `intent` chỉ nhập `core` (và kiểu/hợp đồng từ `scene`, `fx` nếu cần tham chiếu tên FX, tuyệt đối không I/O). Chỉ `project` nối `intent` vào `SceneFileReader` và `layer_factories`.

### 3.3 Hợp đồng chính của module `intent`, `pointer` và kế hoạch test (`VK-113`, `EPIC-035D`)

- **`contracts/intent_expander.py` — `IntentExpander(abc.ABC)`:**
  - Chữ ký: `expand(self, scene: IntentScene, pack: IntentPack, registry: VideoRegistry) -> ExpansionResult`
  - Tiền điều kiện: `scene`, `pack`, `registry` là giá trị bất biến đã kiểm khóa/kiểu (`intent_keys`); `intent` không đọc tệp hay gọi `subprocess`.
  - Hậu điều kiện: trả `ExpansionResult(scene_spec: SceneSpec, report: tuple[ExpandedEntry, ...])`; mọi lớp sinh ra có `span` hợp lệ và mọi máy quay có khóa trong giới hạn ảnh nguồn; mọi `ExpandedEntry` ghi rõ `(layer_index, fx, source_kind: "shot" | "pack" | "registry", detail)`.
  - Bất biến & Lỗi: không giữ trạng thái giữa các lần gọi; nếu thiếu `subject`/`credit`/`place` hoặc sai kiểu thì ném `VidkitError` có `pointer` (ví dụ `"/scenes/0/shots/2/picture/focus"`), `file`, `scene`, và `fix` khác rỗng.
- **`contracts/framing_policy.py` — `FramingPolicy(abc.ABC)`:**
  - Chữ ký: `frame(self, picture: PictureMeta, move_name: str, focus: str | None, pack: IntentPack) -> tuple[float, float, float, float]`
  - Đơn vị: trả `(cx, cy, w0, w1)` theo **điểm ảnh của ảnh nguồn** (`cx, cy` là tâm; `w0, w1` là bề rộng khung nhìn tại `t=0` và `t=end` theo tỉ lệ khung của `pack`); `from`/`t` tính bằng **giây**.
  - Tiền/hậu điều kiện: `move_name` phải có trong `pack.moves`; nếu `move.of == "subject"` thì `focus` phải có trong `picture.subjects`, nếu thiếu ném `VidkitError` có `pointer` và `fix`.
- **`models/` (chỉ `@dataclass(frozen=True)` không hành vi, hợp lệ theo quy tắc mã §1b.2 — không cần thêm ngoại lệ `VK-49`):** `IntentPack`, `VideoRegistry`, `PictureMeta`, `IntentScene`, `ShotIntent`, `ExpandedEntry`, `ExpansionResult`.
- **Mở rộng `VidkitError` (`core`) & khung `--json` (`D-179`):**
  - `VidkitError` thêm tham số tùy chọn `pointer: str | None = None`; khung `error` của `D-179` thêm khóa `"pointer": str | None` (tương thích ngược, giữ `"vidkit": 1`).
  - `video-frame --info --json` thêm khóa tùy chọn `"intent_expansion": [...]` trong mỗi phần tử `frames[]` (lấy từ `ExpansionReport`, không phá cấu trúc cũ).
- **Kế hoạch test 4 mức cho `VK-113` (`test_vk113_*`):**
  - *Unit:* `test_vk113_framing_policy_units_and_bounds`, `test_vk113_intent_error_has_pointer_and_fix`.
  - *Module:* `test_vk113_intent_expander_matches_sc3_layers`, `test_ai_first_capabilities` (đỏ khi khả năng thiếu `--info`/lint/`video-motion`), `test_intent_keys_two_way_ast`.
  - *Integration:* `test_vk113_video_frame_info_json_includes_intent_expansion`.
  - *Regression:* cảnh viết bằng khóa thô cũ giữ nguyên **100% ảnh vàng** (`diff = 0`).

### 3.4 Ví dụ thực tế trên `VP-021_en` (`SC-3`) — Trước và sau (`CR-3`)

Theo kết quả đo từ [`S-1`](../Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/S1_intent-rewrite-sc3.md) trên cảnh `SC-3` của `VP-021_en`:

- **Trước (bản gốc `VP-021_en/scenes.json`):** **487 dòng** riêng cho `SC-3` (12 lớp, 3 máy quay, lặp lại toàn bộ thông số thẻ `FX-07`, nguồn `FX-19`, bản đồ `FX-08` và 11 vùng `region_styles`).
- **Sau (Mức 1 — máy quay giữ số):** **75 dòng** (**-85%**), bung ra **12/12 khung giống từng điểm ảnh (`diff = 0.0`)**.
- **Sau (Mức 2 — máy quay từ ý định):** **66 dòng** (**-86%**), trích đoạn đầy đủ ý định `SC-3`:

```json
{
  "name": "SC-3",
  "shots": [
    {
      "until": "But that promise",
      "map": {
        "window": [105.6, 107.4, 10.1, 11.2],
        "places": ["Saigon", "Long An"],
        "route": ["Saigon", "Long An"],
        "zone": {"at": "Long An", "km": 18, "label": "REGION 1"},
        "footer": "DEC 1963 AUDIT · REGION 1 FOCUS"
      },
      "card": ["REGION 1 FOCUS", "Long An Province"],
      "credit": "FRUS-352"
    },
    {
      "until": "The province had become",
      "clip": {"id": "CL-01", "from": 0.0},
      "credit": "NARA-111"
    },
    {
      "until": "on paper",
      "picture": {"id": "VA-29", "focus": "soldiers", "move": "push"},
      "over": "EP03-GFX03",
      "mood": "night",
      "card": ["DECEMBER 1963", "Inspectors walk the perimeter"],
      "credit": "FRUS-352"
    },
    {
      "until": "end",
      "picture": {"id": "VA-29", "move": "pull"},
      "credit": "FRUS-352"
    }
  ]
}
```

---

## 4. Consequences

1. Tạo nháp `§10 AI-first` trong [`.agents/rules/vidkit-code-rules.md`](../../.agents/rules/vidkit-code-rules.md) (chờ owner duyệt ở `Q-046`).
2. Cập nhật [`tools/vidkit/docs/SAD.md`](../../tools/vidkit/docs/SAD.md) (§1 và §4) với module `intent` (gắn nhãn đề xuất từ `D-196`).
3. `EPIC-035B` dùng 5 nguyên tắc và module `intent` này để thiết kế 14 khả năng còn lại.
4. `EPIC-035C` rà độc lập `D-196` cùng bản ghi của `EPIC-035B` trước khi mở `EPIC-035D`.

---

## 5. Open questions

| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-046 | Owner duyệt mục `§10 AI-first` mới trong `.agents/rules/vidkit-code-rules.md` (5 nguyên tắc kiểm bằng máy và test kiến trúc `test_ai_first_capabilities.py`; không thêm ngoại lệ `VK-49` mới)? | `EPIC-035D` | 2026-12-02 |
