# D-199 — `vidkit`: thiết kế 13 khả năng ghép lớp và chuyển động, đích chi phí và độ chính xác, thứ tự triển khai

**Scope:** [EPIC-036](../../Tasks/epics/EPIC-036_vidkit-compositing-and-motion/README.md) ([EPIC-036A](../../Tasks/epics/EPIC-036_vidkit-compositing-and-motion/completed/EPIC-036A_design-thirteen-capabilities.md))
**Date:** 2026-12-02
**Status:** Accepted (rà độc lập `EPIC-036B`, ba vòng, 2026-12-02; Q-047 đến Q-049 đã đóng theo [SRC-543](../README.md#7-source-register))
**Decided by:** Trợ lý, trong phạm vi owner duyệt ([SRC-542](../README.md#7-source-register)) và triết lý AI-first của [D-196](D-196_vidkit-ai-first-philosophy-and-intent-module.md). Không thêm gói bên thứ ba; ba điểm cần owner nằm ở §4 (Q-047 đến Q-049).
**Answers:** EPIC-036A

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đo thực tế ngày 2026-12-02, mã và số ở [bằng chứng đo](../Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) |
| 🔵 Proposed | thiết kế đề xuất, chờ rà ở `EPIC-036B` |
| ❓ Open | chờ owner trả lời |

---

## 1. Bối cảnh và đích chung

13 khả năng của một app dựng kiểu After Effects chưa có ở `vidkit` sau EPIC-035 (README epic §2). Mọi khả năng dựng trên module `intent`, keyframe, mask và 2.5D của EPIC-035, và theo năm nguyên tắc của D-196: ý định trước toạ độ, mặc định từ gói ngách, kiểm được không cần mắt, lỗi có `pointer` và `fix`, sửa nhỏ giữ nhỏ.

### 1.1 Ba phép đo trước (2026-12-02)
✅ Fact (máy phiên làm việc; chi tiết, giới hạn và mã ở [bằng chứng đo](../Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md)):

| Phép đo | Kết quả | Quyết định thiết kế |
| :--- | :--- | :--- |
| M1 banding, 9 khung tối của `VP-021_en` (chuỗi giả lập, không phải đường dựng thật) | Số mức xám xấp xỉ bằng nhau (lệch tối đa 1 mức) ở ghép 8 bit và số thực; sai số cộng dồn 0,52 đến 0,59 mức. Chưa đo chuyển màu do `vidkit` tự sinh | Không ghép tuyến tính mặc định (chi phí, M3). 🔵 Đề xuất thu hẹp L thành độ chính xác cao ở lớp tạo chuyển màu cộng dithering; bước đầu của L là đo M1b trên chuyển màu `vidkit` sinh (§3.10, Q-048) |
| M2 bám chuyển động, 12 ảnh, đường biết trước | Lucas-Kanade: trung bình 1,18 px (3,7 ms/khung); so khớp mẫu: 10,9 px, trôi | Chọn Lucas-Kanade làm cài đặt đầu (so với một biến thể so khớp mẫu ngây thơ, không bù xoay và co; chưa chứng minh hơn bộ bám đã chỉnh); kiểm tin cậy tiến-lùi và cờ mất dấu (§3.8) |
| M3 chi phí (1080p) | 100 hạt 2,4 ms; 500 hạt 6,4 ms; mesh warp 11 ms; DOF 5 lớp 265 ms; ghép tuyến tính 81,2 ms (so với 0,7 ms) | Đích chi phí ở từng khả năng; DOF và ghép tuyến tính có cách giảm (§3.10, §3.11) |

### 1.2 Đích chung
- **Khi khả năng tắt: 0% chi phí và ảnh vàng không đổi** (README epic §1).
- **Khi bật:** đích từng khả năng ở §3 (CR-2); khả năng không đạt đích chi phí thì tắt mặc định và ghi lý do (§4.3 của task A).
- **Gói:** không thêm gói nào vào dự án. NumPy và OpenCV dùng theo D-116 (tuỳ chọn, có đường lùi). Ba điểm cần owner ở §4.

---

## 2. Thứ tự triển khai, tệp chung và mã `VK-nnn`

### 2.1 Một chuỗi
Các task sửa chung `scene_keys.py`, `intent_keys.py`, `layer_factories.py`, `scene_file_reader.py`, `USAGE.md`, `KEYS.md`, `use-vidkit/SKILL.md`, `test_classes.py`, `test_traceability.py`, nên chạy **một chuỗi**:

`C → D → E → F → G → H → I → K → M → N → O → J → L → P`

Lý do: C, D, E là nền (J, K, M, N cần lớp cha và đường cong); F, G, H, I, K, M, N, O độc lập nhau và không cần quyết định của owner; J và L cuối chuỗi vì chờ owner (Q-047, Q-048). P chờ C đến O (J và L khi đã trả lời).

### 2.2 Số `VK-nnn`
`VK-128` đến `VK-140`, mỗi khả năng một mã (bảng ở §3). Giữ mức `S` trong SPEC suốt pha thiết kế để `test_traceability.py` không đỏ sớm; từng task C đến O nâng mã của mình lên `B` cùng commit với test của nó (cách của EPIC-035).

---

## 3. Mười ba khả năng

Mỗi mục có bảng năm nguyên tắc AI-first (CR-1), nơi đặt mã, đích chi phí (CR-2) và test bắt buộc. Dưới đây "khoá" là khoá trong tệp cảnh; khoá mới đi vào danh mục khoá có kiểu (`VK-98`).


### 3.1 Lớp cha và null object — task `EPIC-036C` — `VK-128`

- **Khoá:** `parent: <id lớp>` (cộng dồn biến đổi của cha), `parent_offset`; lớp `null` (`{"kind":"null","id":...}`) không vẽ gì, chỉ mang biến đổi.
- **Nơi đặt:** `scene` (`ParentChain` trong `contracts/`, `ParentTransformResolver` trong `impl/`, giải chuỗi cha một lần mỗi khung theo `t`).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `parent` nói "đi theo lớp X", không ghi toạ độ từng khung; toạ độ thô vẫn là lối thoát. |
| 2 Mặc định ở gói | Mặc định ở gói: không cần; vị trí con tính tương đối so với cha, theo khung và `Theme`. |
| 3 Kiểm không cần mắt | Kiểm không cần mắt: `video-frame --info` in `parent` và vị trí đã cộng dồn của mọi lớp; lint báo vòng cha-con. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: vòng cha-con hay `parent` trỏ lớp không có → `pointer` (cảnh, lớp) và `fix` ("bỏ `parent` ở lớp X hoặc đổi cha"). |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi nhãn đi theo ảnh là một dòng `parent`, không đụng toạ độ. |

- **Chi phí và đích (CR-2):** 0% khi không có `parent`; O(số lớp) mỗi khung khi có (không đo thêm: phép nhân ma trận 2×3).
- **Test bắt buộc:** Test: cộng dồn đúng với hai và ba cấp; vòng bị bắt; một nhãn đi theo ảnh khi máy quay lia, vị trí đúng mọi khung; ảnh vàng không đổi khi không dùng.

### 3.2 Adjustment layer — task `EPIC-036D` — `VK-129`

- **Khoá:** `adjust: {over: [lớp...] | "below", look: <tên>, blur, blend}` áp hiệu ứng cho kết quả của các lớp bên dưới trong khoảng của nó.
- **Nơi đặt:** `scene` (`AdjustmentLayer` bọc kết quả ghép; dùng lại `MaskedLayer` cho mặt nạ và `Blender` cho chế độ ghép); màu toàn cảnh có thể đi qua `lut3d` của `ffmpeg` ở bước mã hóa (D-197 §1.1).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `adjust` + tên `look`, không khai từng lớp bị ảnh hưởng. |
| 2 Mặc định ở gói | Mặc định ở gói: bảng `looks` (tên → thông số chỉnh màu, độ mờ); gói chọn `look` mặc định cho từng ngách. |
| 3 Kiểm không cần mắt | Kiểm: `--info` liệt kê các lớp bị phủ trong khoảng; `video-frame --compare` so khung có và không có. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: `over` trỏ lớp không có, `look` không có trong gói → `pointer` và `fix` (gợi ý tên gần nhất). |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi `look` một cảnh là một khoá. |

- **Chi phí và đích (CR-2):** Một lượt thêm toàn khung: ghép `alpha_composite` của `vidkit` 5,07 ms (D-197 §1.1, máy owner); chỉnh màu Pillow `Color3DLUT` ~35 ms (+30% của khung 116 ms). Chỉnh màu **cả cảnh hoặc cả video** đi qua `lut3d` của `ffmpeg` ở bước mã hóa (không tốn ms trong Python); adjustment **có giới hạn thời gian hay lớp** chạy trong Python. Đích: một lượt ghép hay mờ dưới +10%; chỉnh màu LUT trong Python +30% nên chỉ khi khai `adjust` (0% khi tắt).
- **Test bắt buộc:** Test: adjustment chỉ ảnh hưởng lớp bên dưới; thứ tự lớp đúng; so khung `--compare` có/không; ảnh vàng không đổi khi tắt.

### 3.3 Đường cong easing tùy ý có tên — task `EPIC-036E` — `VK-130`

- **Khoá:** `ease: <tên>` ở mọi keyframe: họ vào/ra/vào-ra (quad, cubic, expo, back, elastic, bounce), `bezier(x1,y1,x2,y2)`, `hold`; thêm vào bảng easing có sẵn (`smooth`, `linear`, `curve`).
- **Nơi đặt:** `core` (`Easing` trừu tượng đã có; thêm cài đặt trong `impl/` và đăng ký vào `dict_registry`), `scene` (`keyframe_layer_motion` tra tên).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: tên có nghĩa (`settle`, `snap`) thay cho số; `bezier` là lối thoát. |
| 2 Mặc định ở gói | Mặc định ở gói: tên easing do gói đặt (`settle` = bezier cụ thể); nhiều video chung một nhịp. |
| 3 Kiểm không cần mắt | Kiểm: `video-motion` báo đỉnh tốc độ và gia tốc của đường cong; `--info` in tên đã tra. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: tên không có → `pointer` và `fix` với gợi ý `difflib`; `bezier` ngoài [0,1] ở trục x → `fix` nêu khoảng đúng. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi nhịp cả video là đổi một dòng trong gói. |

- **Chi phí và đích (CR-2):** 0%: hàm thuần theo `t`.
- **Test bắt buộc:** Test: giá trị ở hai đầu bằng 0 và 1; đơn điệu khi yêu cầu; `bezier` khớp bảng giá trị chuẩn; ảnh vàng không đổi cho `smooth`/`linear`/`curve`.

### 3.4 Trim path và write-on cho mọi đường — task `EPIC-036F` — `VK-131`

- **Khoá:** `trim: [bắt đầu, kết thúc]` (0 đến 1, có keyframe) cho mọi lớp hình vẽ; ý định `write_on: <giây>` vẽ dần đường theo `ease`.
- **Nơi đặt:** `fx` (`TrimPath` dùng chung `polyline` và `anchored_shape`; tuyến bản đồ hiện có chuyển sang dùng chung).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `write_on` nói "vẽ dần trong N giây", không tính độ dài đường. |
| 2 Mặc định ở gói | Mặc định ở gói: thời lượng và `ease` mặc định của hiệu ứng vẽ dần theo ngách. |
| 3 Kiểm không cần mắt | Kiểm: `--info` in độ dài đường (px) và đoạn đã vẽ ở thời điểm `t`; `video-motion` đo tốc độ đầu bút. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: `trim` ngoài [0,1] hay bắt đầu sau kết thúc → `pointer` và `fix`. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: một khoá `write_on` thay cho keyframe tay. |

- **Chi phí và đích (CR-2):** Tỉ lệ độ dài đường vẽ; đích: không chậm hơn đường vẽ đầy đủ hôm nay (đường chỉ được vẽ ít hơn).
- **Test bắt buộc:** Test: độ dài cắt đúng ở các tỉ lệ; trim 0..1 giống ảnh vàng của đường không trim.

### 3.5 Bộ hiệu ứng ánh sáng và chất liệu dùng chung — task `EPIC-036G` — `VK-132`

- **Khoá:** Hiệu ứng có tên gắn được vào mọi lớp: `glow`, `film-grain`, `vignette`, `light-sweep`, `chromatic-offset`; khoá `fx: [{name, ...}]` hay `look` của gói.
- **Nơi đặt:** `fx` (mỗi hiệu ứng một lớp trong `impl/`, đăng ký thành `FX-nn` mới, cùng bảng `fx/README.md`). **Dùng lại, không làm bản thứ hai:** FX-17 (`footage_layer.py`) đã có `grain`, `vignette`, `seed`; `film-grain` và `vignette` mới tách phần tính đó thành lớp dùng chung và FX-17 gọi lại, ảnh vàng của FX-17 không đổi.

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: gọi theo tên (`film-grain`), không tự vẽ nhiễu từng cảnh. |
| 2 Mặc định ở gói | Mặc định ở gói: cường độ và hạt giống của `film-grain`, `vignette` theo ngách; không nằm trong `fx`. |
| 3 Kiểm không cần mắt | Kiểm: `test_effect_index.py` giữ bảng và mã bằng nhau; `--info` in hiệu ứng đã gắn và thông số. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: thông số ngoài khoảng → `pointer` và `fix` nêu khoảng. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: bật/tắt `film-grain` cho một cảnh là một khoá. |

- **Chi phí và đích (CR-2):** Glow dựng ở nửa độ phân giải; grain từ bảng nhiễu sinh sẵn theo hạt giống. Đích: dưới +15% mỗi hiệu ứng khi bật, 0% khi tắt.
- **Test bắt buộc:** Test: mỗi hiệu ứng có ảnh vàng; hạt giống cố định cho ảnh y hệt; hợp đồng `Layer` chạy tự động cho hiệu ứng mới (VK-47).

### 3.6 Particle có hạt giống cố định — task `EPIC-036H` — `VK-133`

- **Khoá:** `particles: {preset: dust|embers|snow|rain, vùng, mật độ, seed}`; hạt giống cố định cho cùng ảnh.
- **Nơi đặt:** `fx` (`ParticleField` trừu tượng; bộ sinh số ngẫu nhiên có hạt giống được truyền vào, không đọc từ môi trường).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `preset` + vùng, không liệt kê hạt. |
| 2 Mặc định ở gói | Mặc định ở gói: bảng `particle_presets` (kích thước, tốc độ, màu theo ngách). |
| 3 Kiểm không cần mắt | Kiểm: `--info` in số hạt và hạt giống; `--compare` cùng hạt giống cho ảnh y hệt. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: số hạt vượt trần (lint, mặc định 500) → `pointer` và `fix`. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi mật độ là một số. |

- **Chi phí và đích (CR-2):** Đo M3: 100 hạt 2,4 ms, 500 hạt 6,4 ms ở 1080p (2% và 5,5% của khung 116 ms của máy owner). Ở `preview` 854×480 (khung thật 16,5 ms) 500 hạt là khoảng +32%. Đích: dưới +6% ở 1080p với trần 500 hạt; ở `preview` trần 100 hạt.
- **Test bắt buộc:** Test: cùng hạt giống cùng ảnh; hạt ngoài vùng không vẽ; trần hạt bị lint bắt.

### 3.7 Time remap, freeze frame và reverse cho footage — task `EPIC-036I` — `VK-134`

- **Khoá:** Trên lớp footage: `speed`, `freeze: <t>`, `reverse: true`, `time_map: [[t_ra, t_nguồn], ...]` neo vào mốc lời.
- **Nơi đặt:** `media` (`ffmpeg_footage_filter` thêm `setpts`/`reverse`/`trim`), `scene` (khoá footage).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `freeze` và `speed` có nghĩa, không phải số khung. |
| 2 Mặc định ở gói | Mặc định ở gói: tốc độ làm chậm mặc định cho cảnh nhấn mạnh (nếu ngách muốn). |
| 3 Kiểm không cần mắt | Kiểm: `--info` in bảng ánh xạ thời gian; lint báo footage bị kéo vượt độ dài nguồn. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: `time_map` không đơn điệu → `pointer` và `fix`; `reverse` quá trần độ dài → nêu trần. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: một khoá `freeze`. |

- **Chi phí và đích (CR-2):** `speed`/`freeze`: 0% (lọc `ffmpeg`); `reverse` đệm khung vào bộ nhớ nên giới hạn đoạn (đích: tối đa 10 s, A chỉ đề xuất, task I đo lại).
- **Test bắt buộc:** Test: ánh xạ thời gian đúng; đoạn đảo đúng thứ tự; footage có âm thanh giữ đồng bộ (VK-21).

### 3.8 Bám chuyển động trên footage — task `EPIC-036J` — `VK-135`

- **Khoá:** Lệnh `video-track` tiền xử lý: bám một vùng trong clip, ghi `track.json` (vị trí theo thời gian); lớp dùng `parent: track:<tên>`.
- **Nơi đặt:** `media` (cài đặt OpenCV Lucas-Kanade kim tự tháp, cổng `MotionTracker` trừu tượng ở `media/contracts/`), `project` (lệnh). Dựng chỉ đọc `track.json`: `project` nạp tệp và dựng một `LayerMotion` (`TrackMotion`) từ các điểm rồi bọc lớp con như lớp cha (§3.1); không đổi `Ctx`, `scene`/`fx`/`core` không đọc tệp.

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `parent: track:<tên>` như lớp cha thường. |
| 2 Mặc định ở gói | Mặc định ở gói: ngưỡng tin cậy và độ làm mượt theo ngách. |
| 3 Kiểm không cần mắt | Kiểm: `video-track --json` in sai số tiến-lùi và cờ mất dấu; `--info` in đường bám. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: mất dấu → `pointer` (clip, khung) và `fix` (đổi vùng, đổi khung đầu). |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: bám lại một vùng chạy lại một lệnh, không sửa cảnh. |

- **Chi phí và đích (CR-2):** Đo M2: Lucas-Kanade 3,7 ms/khung ở 1080p, sai số trung bình 1,18 px; so khớp mẫu có cập nhật trôi 10,9 px (loại). Đích đề xuất: sai số trung bình dưới 0,5% chiều rộng khung (khoảng 10 px ở 1080p; M2 đo 0,06% trên chuyển động tổng hợp) trên một clip thật có vật chuyển động biết trước, cộng cờ mất dấu; chạy một lần, dựng không tốn thêm.
- **Test bắt buộc:** Test: trên đường biết trước sai số dưới đích; ảnh ít chi tiết bị cờ mất dấu; dựng không import OpenCV.

### 3.9 Puppet và mesh warp cho ảnh tĩnh — task `EPIC-036K` — `VK-136`

- **Khoá:** `warp: {pins: [{at: [x,y], to: [x,y]}], grid, ease}` biến dạng ảnh theo ghim; ý định `bend`/`wave` có tên.
- **Nơi đặt:** `fx` (`MeshWarp` dùng `PIL.Image.transform` kiểu `MESH`, không cần OpenCV; có thể tăng tốc bằng `cv2.remap` nếu có, giữ đường lùi Pillow theo D-116).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `bend`/`wave` thay cho ghim từng điểm; ghim là lối thoát. |
| 2 Mặc định ở gói | Mặc định ở gói: độ sâu sóng, độ cứng mặc định. |
| 3 Kiểm không cần mắt | Kiểm: `--info` in ghim và độ lệch tối đa (px); lint báo ghim ngoài khung. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: ghim ngoài ảnh hay lưới quá mịn → `pointer` và `fix`. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi độ sóng là một số. |

- **Chi phí và đích (CR-2):** Đo M3: `cv2.remap` 11 ms ở 1080p (9,5%). Cài đặt Pillow đo lại ở task K; nếu quá +20% thì dùng lưới thưa hơn.
- **Test bắt buộc:** Test: ghim cố định thì điểm đó đứng yên; không có lỗ trong ảnh (VK-05); ảnh vàng không đổi khi tắt.

### 3.10 Ghép màu độ chính xác cao (16 bit), lint banding — task `EPIC-036L` — `VK-137`

- **Khoá:** Khoá `precision: float` ở lớp tạo chuyển màu (vignette, glow, `look`) và dithering ở lần làm tròn cuối; lint đo banding. Ghép tuyến tính cả khung chỉ khi bật `--linear`.
- **Nơi đặt:** `core` (`Blender` có thêm cài đặt dùng số thực; bộ làm tròn có dithering), `qa` (lint banding).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `precision` ở lớp cần, không phải cờ toàn dự án. |
| 2 Mặc định ở gói | Mặc định ở gói: bật dithering và mức dithering theo ngách. |
| 3 Kiểm không cần mắt | Kiểm: lint `banding` in số mức xám và độ dài bậc dài nhất ở vùng tối; `--info` in lớp nào dùng số thực. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: `--linear` khi thiếu NumPy → `pointer` và `fix` nêu cài đặt. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: tắt dithering là một khoá. |

- **Chi phí và đích (CR-2):** Đo M3: ghép tuyến tính float 81,2 ms ở 1080p, khoảng +70% của khung 116 ms (so với 5,07 ms ghép Pillow của `vidkit`), nên không bật mặc định. Chưa có cách đo giảm banding bằng mắt; ảnh vàng đổi chỉ khi bật và có lý do ở `GOLDEN.md`.
- **Test bắt buộc:** Test: dithering cho cùng ảnh với cùng hạt giống; lint bắt gradient 8 bit có bậc dài; ảnh vàng không đổi khi tắt.

### 3.11 Camera 3D và độ sâu trường ảnh (DOF) — task `EPIC-036M` — `VK-138`

- **Khoá:** `depth: <số>` ở lớp, camera có `z`, `tilt`, `fov`; `focus: <độ sâu | chủ thể>` làm mờ lớp ngoài tiêu cự.
- **Nơi đặt:** `fx` (mở rộng `parallax_layer.py` đã có của EPIC-035: phép chiếu phối cảnh `PERSPECTIVE` của Pillow, và `DepthBlur`; `fx` được import `scene` và `core`).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `focus: <chủ thể>` lấy từ hộp chủ thể của EPIC-035, không khai bán kính mờ. |
| 2 Mặc định ở gói | Mặc định ở gói: mức mờ tối đa, số lớp độ sâu (mặc định 3). |
| 3 Kiểm không cần mắt | Kiểm: `--info` in độ sâu từng lớp và bán kính mờ; `--compare` có/không DOF. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: `focus` trỏ chủ thể không có → `pointer` và `fix`. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi điểm lấy nét là một khoá. |

- **Chi phí và đích (CR-2):** Đo M3: DOF ngây thơ 5 lớp 265 ms ở 1080p (+228%), quá đắt. Thiết kế: 3 lớp, mờ ở 1/4 độ phân giải, lưu kết quả mờ của lớp tĩnh. Đích: dưới +20% chỉ khi khai `focus`, 0% khi không.
- **Test bắt buộc:** Test: lớp ở tiêu cự không mờ; bán kính mờ tăng theo khoảng cách; lớp tĩnh chỉ mờ một lần (đếm lần gọi).

### 3.12 Chuyển động theo âm thanh — task `EPIC-036N` — `VK-139`

- **Khoá:** `react: {to: voice|music, drives: scale|opacity|glow, amount}`: giá trị chạy theo đường bao âm lượng.
- **Nơi đặt:** `audio` (`EnvelopeAnalyst` trừu tượng, cài đặt dùng thư viện chuẩn `wave` và Python thuần, không cần NumPy; tính đường bao một lần). `project` dựng `EnvelopeMotion` (một `LayerMotion`) từ `EnvelopeSamples` và bọc lớp; không đổi `Ctx`, khung vẫn là hàm của `t` (VK-01).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: nói "nhấp nhô theo giọng", không keyframe từng nhịp. |
| 2 Mặc định ở gói | Mặc định ở gói: dải tần và độ làm mượt theo ngách. |
| 3 Kiểm không cần mắt | Kiểm: `video-motion` báo giá trị `react` theo giây; `--info` in đường bao tóm tắt. |
| 4 Lỗi chỉ ra cách sửa | Lỗi: thiếu nguồn âm → `pointer` và `fix`. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: đổi `amount` là một số. |

- **Chi phí và đích (CR-2):** Tra bảng O(1) mỗi khung; đích: dưới +2% thời gian khung khi bật, 0% khi tắt; đường bao tính một lần mỗi lần dựng.
- **Test bắt buộc:** Test: đường bao khớp tín hiệu tổng hợp; im lặng thì giá trị đứng yên; cùng âm thanh cùng ảnh.

### 3.13 Xuất có alpha và proxy — task `EPIC-036O` — `VK-140`

- **Khoá:** `--alpha png|prores4444` cho chuỗi/clip có alpha; `--proxy` chỉ tạo footage proxy (clip nội khung giảm độ phân giải để tua nhanh khi xem trước); bản xem nhanh đã có là `--quality preview`, không làm lại. `--alpha` bỏ nền đục, dựng RGBA, mã hóa `prores_ks` 4444 hoặc chuỗi PNG.
- **Nơi đặt:** `media` (`ffmpeg_encoder` thêm hồ sơ mã hóa), `project` (cờ), `niche` (dữ liệu hồ sơ xuất; `project` ánh xạ sang `ExportProfile`).

| Nguyên tắc D-196 | Cách thỏa |
| :--- | :--- |
| 1 Ý định trước | Ý định trước: `--alpha` nói "muốn lớp trong suốt", không khai codec. |
| 2 Mặc định ở gói | Mặc định ở gói: hồ sơ xuất (`export_profiles`) theo ngách. |
| 3 Kiểm không cần mắt | Kiểm: `--info` và kiểm tệp (ffprobe) báo kênh alpha; `--json` thêm khoá, không đổi khoá cũ (D-179). |
| 4 Lỗi chỉ ra cách sửa | Lỗi: bộ mã hóa thiếu alpha → `pointer` và `fix` nêu bộ mã hóa thay thế. |
| 5 Sửa nhỏ giữ nhỏ | Sửa nhỏ: thêm một hồ sơ xuất là một mục trong gói. |

- **Chi phí và đích (CR-2):** Proxy tạo một lần mỗi footage; `--alpha` chỉ chạy khi gọi.
- **Test bắt buộc:** Test (tích hợp, cần `ffmpeg`): tệp có kênh alpha; chuỗi PNG đúng số khung; proxy nhỏ hơn nguồn.

### 3.14 Lớp học các số đo và bảng `VK-nnn`
| Mã | Khả năng | Task | Mốc |
| :--- | :--- | :--- | :--- |
| `VK-128` | Lớp cha và null object | `EPIC-036C` | M4 · S |
| `VK-129` | Adjustment layer | `EPIC-036D` | M4 · S |
| `VK-130` | Đường cong easing tùy ý có tên | `EPIC-036E` | M4 · S |
| `VK-131` | Trim path và write-on cho mọi đường | `EPIC-036F` | M4 · S |
| `VK-132` | Bộ hiệu ứng ánh sáng và chất liệu dùng chung | `EPIC-036G` | M4 · S |
| `VK-133` | Particle có hạt giống cố định | `EPIC-036H` | M4 · S |
| `VK-134` | Time remap, freeze frame và reverse cho footage | `EPIC-036I` | M4 · S |
| `VK-135` | Bám chuyển động trên footage | `EPIC-036J` | M4 · S |
| `VK-136` | Puppet và mesh warp cho ảnh tĩnh | `EPIC-036K` | M4 · S |
| `VK-137` | Ghép màu độ chính xác cao (16 bit), lint banding | `EPIC-036L` | M4 · S |
| `VK-138` | Camera 3D và độ sâu trường ảnh (DOF) | `EPIC-036M` | M4 · S |
| `VK-139` | Chuyển động theo âm thanh | `EPIC-036N` | M4 · S |
| `VK-140` | Xuất có alpha và proxy | `EPIC-036O` | M4 · S |

---

## 4. Điểm cần owner

### 4.1 Q-047 — Nhóm gói tuỳ chọn `motion` cho bám chuyển động (J) và ghép tuyến tính (L)
Bám chuyển động cần OpenCV và NumPy khi chạy `video-track`; ghép tuyến tính `--linear` cần NumPy. Chuyển động theo âm thanh (N) không cần: dùng `wave` của thư viện chuẩn. `pyproject.toml` hiện chỉ khai `matting` (có NumPy, D-177); OpenCV dùng không khai (D-116). **Đề xuất:** thêm nhóm tuỳ chọn `motion = ["opencv-python-headless", "numpy"]`, chỉ `video-track` và `--linear` cần; dựng và mọi lệnh khác không cần (dựng đọc `track.json`). Đây là chọn thêm gói (cần owner duyệt).

### 4.2 Q-048 — Thu hẹp ghép màu 16 bit (L)
Đo M1 (chuỗi giả lập, chưa phải chuyển màu `vidkit` sinh) cho thấy ghép số thực không thêm mức xám khi nguồn đã 8 bit; đo M3 cho thấy ghép tuyến tính cả khung tốn khoảng 81 ms mỗi lớp ở 1080p (+70% khung). **Đề xuất:** thay "ghép tuyến tính 16 bit toàn khung" bằng "độ chính xác cao ở lớp tạo chuyển màu và dithering ở lần làm tròn cuối, kèm lint banding"; ghép tuyến tính cả khung chỉ khi gọi `--linear`. Đây là thu hẹp phạm vi đã duyệt (cần owner duyệt).

### 4.3 Q-049 — Giá trị đông cứng mới trong danh sách ngoại lệ `VK-49`
13 kiểu giá trị đông cứng không có hành vi (cùng loại Q-045), mỗi kiểu thuộc module ghi bên cạnh:

| Kiểu | Module | Lý do |
| :--- | :--- | :--- |
| `ParentLink` (C) | `scene` | cha và độ lệch của một lớp đi theo |
| `AdjustSpec` (D) | `scene` | tên `look`, các lớp bị phủ, chế độ ghép |
| `TrimRange` (F) | `fx` | khoảng cắt đường `[bắt đầu, kết thúc]` |
| `EffectSpec` (G) | `fx` | tên hiệu ứng và thông số |
| `ParticlePreset` (H) | `fx` | cỡ, tốc độ, màu, mật độ |
| `TimeMapPoint` (I) | `media` | một cặp (giây ra, giây nguồn) |
| `TrackPoint`, `TrackReport` (J) | `media` | điểm bám; báo cáo tin cậy và cờ mất dấu |
| `WarpPin` (K) | `fx` | ghim `at` và `to` |
| `PrecisionSpec` (L) | `core` | số thực hay 8 bit, mức dithering |
| `DepthSpec` (M) | `fx` | độ sâu, điểm lấy nét, bán kính mờ tối đa |
| `EnvelopeSamples` (N) | `audio` | mảng đường bao âm lượng (bộ tính `EnvelopeAnalyst` là lớp trừu tượng) |
| `ExportProfile` (O) | `media` | codec, kênh alpha, đuôi tệp |

`BezierCurve` (E) không xin ngoại lệ: là một cài đặt của `Easing` trong `impl/`. **Đề xuất:** thêm 13 kiểu này vào danh sách ở `test_classes.py`; thêm vào danh sách cần owner (quy tắc mã §1b).

### 4.4 Khi chưa có câu trả lời
Q-047, Q-048, Q-049 đã đóng (owner chọn đề xuất, SRC-543). Cả 13 task C đến O có đủ DoR và chờ rà độc lập `EPIC-036B` đạt; khi đạt, đặt `Ready`. Phạm vi L thu hẹp vẫn là 🔵 đề xuất: bước đầu của L là đo M1b và ghi kết quả trước khi viết mã.

---

## 5. Hệ quả
- Một chuỗi 13 task; J và L cuối vì chờ owner.
- `VK-128..140` ở mức `S` đến khi từng task nâng lên `B` (`VK-128` đã lên `B` cùng task C).
- Ba số đo trước làm đích chi phí; mỗi task đo lại trên mã thật và báo nếu vượt đích.
- Quy tắc mã không đổi: không gói mới, tệp ≤400 dòng, hàm ≤40 dòng.

## 6. Giới hạn của bản ghi
- Số đo là mã thử trên máy phiên làm việc, không phải máy Windows của owner; chưa có người đánh dấu tay cho bám chuyển động; chưa so mắt người cho banding.
- Rà độc lập ở `EPIC-036B` chưa chạy: bản ghi này là đề xuất, không phải đã xác nhận.
