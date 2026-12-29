# Phân rã 3 tầng ảnh (`SUB`) — Lô `{SC-xx..SC-yy}` · `{Tên tập}` (`{niche}`, `{long/vi | short/vi}`)
<!-- LAYOUT: TABLE — bảng 11 cột đồng bộ 1:1 với 06_COMIC_PAGE_DIRECTION.md -->
<!-- SCHEMA: SUBFRAMES_BATCH_V1 -->
<!-- REQUIRED: EPISODE, SCENE_RANGE, SCRIPT_PATH, TIMING_SOURCE, STYLE_PROFILE, TOTAL_GEN, TOTAL_ZERO_GEN -->

> **Đồng bộ `1:1`:** `../06_COMIC_PAGE_DIRECTION.md` *(khi chép vào `subframes/<lô>.md` của tập phim)* · **Nguồn kịch bản:** `{05_SCRIPT.md + ngày khóa}` · **Nguồn thời lượng:** `{durations.json đo thật | ước lượng tạm *}` · **Quy chuẩn hình:** `{Docs/Niches/<niche>/rules/visual-director.md}` · **Trần zoom:** cảnh/mặt thường `≤ 1.06`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.05`, `macro-push ≤ 1.12` (chỉ vật chứng), `0` dải phụ đề đáy (nếu kênh khóa full-bleed).

## Tổng hợp lô `{SC-xx..SC-yy}`

| Cảnh | Thật (`s`) | `SUB` (`s`) | Nhịp | `MASTER_KF` | `NEW_IMG` | `EDIT_FROM_KF` | Cần tạo | `VIDKIT_REFRAME` | `HOLD` | `0 gen` | `Hero 2.5D` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `SC-xx` | `0.00` | `0.0` | `0` | `0` | `0` | `0` | **`0`** | `0` | `0` | `0` | `0 (0.0s)` |
| **TỔNG** | **`0.00`** | **`0.0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0 (0.0s)`** |

---

## `{SC-xx}` — {Tên cảnh} (`{s}` đo thật → `{n}` nhịp, TB **`{s/n} s`/nhịp**)

- **Tổng hợp asset `{SC-xx}`:** **`{m}` `MASTER_KF`** + **`{n}` `NEW_IMG`** + **`{k}` `EDIT_FROM_KF`** = **`{m+n+k}` ảnh cần tạo** · **`{r}` `VIDKIT_REFRAME` + `{h}` `HOLD`** = **`{r+h}` nhịp `0 gen`** · **`Hero 2.5D`:** `{ID (s) | 0 (0.0s)}`.
- **Grade / Ánh sáng & Particle:** `{grade · particle có nguồn sáng rõ | none}` *(cấm mưa/bụi procedural)*.
- **Khóa trang phục & tạo hình theo bối cảnh/nghi lễ (tách rõ nếu cảnh qua nhiều ngày/buổi/trong nhà ↔ ra phố; dịp đặc biệt khóa đủ `6` lớp `tóc · đội/cài đầu · trang sức · trang điểm · giày · phụ kiện` — anchor không khóa cứng tóc mặc định):** `{bối cảnh 1: kiểu + màu + chất liệu cụ thể}` · `{bối cảnh 2: ...}` *(cấm `"A/B"`, cấm nhãn mơ hồ `"áo màu nhạt"`, `"áo thường"`, `"tông sẫm"`)*.
- **Khóa cảnh & an toàn:** `{[NO-HUMOR ZONE] / Withhold / cấm chữ đọc được/UI / continuity chính}`.

| Nhịp (`SUB`) | Mốc (`s`) | Dài (`s`) | Neo `T-ID` / `H/A` | Tầng / Nguồn | `2.5D` | Post-Move (Vidkit) | Máy quay điện ảnh (`LOCKED` — 7 trụ) | Chỉ đạo ngắn (chống minh họa literal) | Inline State (`Ai · Trang phục/Đạo cụ · Biểu cảm/Ánh mắt · Giờ/Sáng`) | `LOCKED` / `OPEN` |
| :--- | :---: | ---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `SCxx-KF01a` | `0.0–4.5` | `4.5` | `{H/A L... / T...}` | `MASTER_KF` | `{— / 2.5D}` | `{WS/MS/CU}` · `{camera-job}` (`{<= trần}`) · `dissolve {0.45s}` | Subtext: {1 câu} · Góc/POV: {góc + vị trí máy, cấm ngang mắt vuông tường mặc định} · Z/Occlusion: FG {vật che} → MG {chủ thể} → BG {hậu cảnh} · Eye path: {A → B → C} · Khung/Chắn: {cột/cửa/kính} · Light split: {chia phe sáng–tối} · Eyeline/Withhold: {ai nhìn ai / giấu ai} | {tác động tâm lý / hành động ngắn} | **Ai:** {tên + tuổi} · **Trang phục/đạo cụ:** {**đúng 1 bộ `kiểu + màu + chất liệu`** — thêm *`face identity ONLY — CẤM copy kiểu tóc/trang phục mặc định của anchor`* nếu khác anchor; đạo cụ đếm rõ} · **Biểu cảm/ánh mắt:** {mắt khô mặc định} · **Giờ/sáng:** {buổi, thời tiết, nguồn sáng} | **LOCKED:** `{16:9 / 9:16}` full-bleed; {chất liệu, màu, đạo cụ, `0` chữ/UI, `0` particle phô diễn, cấm hàng ngang phẳng} · **OPEN:** {chi tiết nền phụ, nếp vải/tay phụ, brushwork nền} |
| `SCxx-KF01b` | `4.5–9.0` | `4.5` | `{T...}` | `VIDKIT_REFRAME` | — | `{MS/CU}` · `{camera-job}` (`{<= trần}`) · *(0 gen — reframe từ `SCxx-KF01a`)* | — *(0 gen — kế thừa 7 trụ từ `SCxx-KF01a`)* | {mô tả crop/focal shift giữ đúng trần zoom} | *(0 gen — kế thừa từ `SCxx-KF01a`)* | *(0 gen — không gen ảnh mới)* |
| `SCxx-KF01c` | `9.0–13.5` | `4.5` | `{T...}` | `EDIT_FROM_KF` | — | `{MCU/CU}` · `{camera-job}` (`{<= trần}`) | {đủ 7 trụ như trên} | {thay đổi nhỏ có kiểm soát từ `SCxx-KF01a`} | **Ai:** {tên + tuổi, từ `SCxx-KF01a`} · **Trang phục/đạo cụ:** {khớp 1:1 `KF01a` trừ đổi trạng thái có lý do} · **Biểu cảm/ánh mắt:** {...} · **Giờ/sáng:** {...} | **LOCKED:** {...} · **OPEN:** {...} |
| `SCxx-KF01d` | `13.5–18.0` | `4.5` | `{T...}` | `NEW_IMG` | — | `{WS/MS/CU}` · `{camera-job}` (`{<= trần}`) | {đủ 7 trụ như trên} | {góc mới / phản ứng / insert vật chứng} | **Ai:** {...} · **Trang phục/đạo cụ:** {đúng 1 bộ `kiểu + màu + chất liệu` + `identity ONLY` nếu cần} · **Biểu cảm/ánh mắt:** {...} · **Giờ/sáng:** {...} | **LOCKED:** {...} · **OPEN:** {...} |
| `SCxx-KF01e` | `18.0–22.5` | `4.5` | `{T...}` | `HOLD` | — | `{MS}` · `quiet-hold` (`≤ 1.04`) · *(0 gen — HOLD `SCxx-KF01d`)* | — *(0 gen — kế thừa 7 trụ từ `SCxx-KF01d`)* | {lý do giữ tĩnh / khoảng lặng} | *(0 gen — kế thừa từ `SCxx-KF01d`)* | *(0 gen — không gen ảnh mới)* |

## Quy tắc kiểm trước khi giao `image-producer`
- [ ] Mọi dòng tạo ảnh (`MASTER_KF` / `NEW_IMG` / `EDIT_FROM_KF`) đủ đúng **`11` cột** và đủ **`7` trụ** (hoặc ghi rõ ngoại lệ `quiet-hold` / đối xứng có chủ ý trong `06_COMIC_PAGE_DIRECTION.md`).
- [ ] **`0` cụm trang phục mơ hồ** (`"áo màu nhạt"`, `"áo thường"`, `"tông sẫm"`, `"A/B"`) và tách rõ theo từng bối cảnh/buổi.
- [ ] Tổng giây `SUB` khớp `durations.json` (hoặc voice `manifest.json`) + nghỉ khóa + `GIỮ HÌNH` (sai số `≤ 0.3 s`).
- [ ] Tổng `MASTER_KF / NEW_IMG / EDIT_FROM_KF / VIDKIT_REFRAME / HOLD / Hero 2.5D` khớp **`1:1`** với `06_COMIC_PAGE_DIRECTION.md` (bảng tổng hợp tập / `§2`).
