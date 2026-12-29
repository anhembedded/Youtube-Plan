# 06 — Đạo diễn Hình ảnh Tập phim (`Cinematic Full-Bleed` / `Comic Page`)
<!-- LAYOUT: SECTIONS — cấu trúc gọn để dễ đọc và ánh xạ 1:1 với 05, 06b và timeline -->
<!-- SCHEMA: VISUAL_DIRECTION_V2 -->
<!-- REQUIRED: EPISODE, MODE, SCRIPT_PATH, TIMING_SOURCE, NICHE_RULE, STATUS -->

- **Tập / Định dạng / Tỷ lệ:** {Mã tập} · {`16:9` dài / `9:16` ngắn}
- **Chế độ dựng:** {`Cinematic Full-Bleed Multi-Keyframe` *(mặc định)* | `Comic Page PG##/G#` *(chỉ khi Blueprint chọn)*}
- **Nguồn kịch bản khóa:** {đường dẫn `05_SCRIPT.md` + ngày khóa}
- **Nguồn thời lượng:** {`durations.json` đo thật | ước lượng tạm `*`}
- **Quy chuẩn ngách áp dụng:** `Docs/Niches/<niche>/rules/visual-director.md` + `Channel/visual-references/README.md`
- **Trạng thái:** {`🟡 Draft` | `🟢 Pass (QG-6)`}

---

## 0. Khóa chung toàn tập
- **Tư duy chống minh họa chữ:** mỗi khung trả lời *quyền lực / ẩn ý / điều bị giấu* (`supplement / counterpoint / withhold`), qua **test tắt tiếng**.
- **Ảnh nguồn sạch:** không chữ/số/UI/watermark trong tranh; **không chừa dải phụ đề đáy** trên `16:9` full-bleed (phụ đề là lớp hậu kỳ).
- **Trần kỹ thuật (`cinematic-presentation.md`):** zoom mặt/cảnh thường `≤ 1.06`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.05`, `macro` vật chứng `≤ 1.12`; pan `±0.03`; grain `≤ 0.015`.
- **Vùng nhạy cảm / `[NO-HUMOR ZONE]`:** {danh sách cảnh — cấm đùa hình/tiếng, cấm hiệu ứng phô diễn}.

---

## 1. Visual Production Bible (bắt buộc trước khi viết khung)

### 1a. Anchor Nhân vật `3` lớp (`Identity · State · Relationship`)
| Nhân vật | Identity (tuổi, tỷ lệ, đặc điểm cố định) | State / Trang phục khóa | Relationship / Quyền lực khung | Trạng thái anchor |
| :--- | :--- | :--- | :--- | :--- |
| `{TÊN CHÍNH}` | {tuổi, vóc, nét mặt, tóc} | {giai đoạn / đồ} | {vị thế, khoảng cách, ưu tiên sáng} | {`owner-approved` / `candidate`} |
| `{TÊN PHỤ}` | {tuổi, plain, không lấn tuyến chính} | {đồ theo vai} | {chắn/lùi/đứng biên} | {`owner-approved` / `candidate`} |

### 1b. Costume, Occasion Styling & Body-State Continuity Matrix (`1` dòng mỗi cảnh — ngữ cảnh & nghi lễ thắng giai đoạn)
| Cảnh | Không gian / Giờ / Dịp đặc biệt | Nhân vật chính (**1 bộ cụ thể mỗi bối cảnh**: `kiểu + màu + chất liệu`; nếu là **dịp đặc biệt/nghi lễ** khóa đủ `6` lớp `tóc · đội/cài đầu · trang sức · trang điểm · giày · phụ kiện` — anchor không khóa cứng tóc mặc định; **cấm** `A/B` & nhãn mơ hồ) | Nhân vật phụ & Đạo cụ | Trạng thái cơ thể (khô/ướt/ngủ/vừa dậy/mệt) | Lý do đổi / giữ đồ & Đường cong tạo hình |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | {nơi, giờ, thời tiết — tách rõ nếu cảnh qua nhiều ngày/buổi hoặc trong nhà ↔ ra phố} | {đúng 1 bộ cụ thể + màu + chất liệu + tóc/son/giày cho mỗi bối cảnh} | {đồ + vật chứng} | {cụ thể} | {mở đầu / chuyển ngày / trong nhà→ra phố / giữ vì…} |

### 1c. Motif Vật chứng & Không gian lặp (vòng mở → đóng)
| Vật chứng / Không gian | Chuỗi cảnh | Dịch chuyển ý nghĩa |
| :--- | :--- | :--- |
| `{Đạo cụ}` | `SC-xx → SC-yy` | {từ nghĩa A → nghĩa B} |

---

## 2. Đạo diễn từng Cảnh (`Cinematic Full-Bleed` — mặc định)

> **Quy tắc `3` tầng chống khung tĩnh:** `MASTER_KF` (ảnh gốc chính) → `SUB` (`3–5 s` refresh gắn nhãn `NEW_IMG` / `EDIT_FROM_KF` / `VIDKIT_REFRAME` / `HOLD`) → `Hero 2.5D` (chọn lọc `~8–15` cảnh đinh). Kiểm `s/KF` theo `durations.json` (báo cờ nếu `> 20 s/KF`). Nếu tập dài tách bảng `SUB` sang thư mục `subframes/<lô>.md`, ghi rõ link ngay đầu cảnh để `image-producer` bắt buộc đọc trước khi gen.

### `SC-01` — {Tên cảnh} · `{T-ID dải}` · `{giây thật}` · `{s/KF}`
- **Phân tích 5 câu:**
  - *Câu hỏi kịch tính:* {điều đặt cược dưới thoại}
  - *Muốn / Giấu:* {mỗi nhân vật}
  - *Dịch chuyển:* {trước → sau cảnh}
  - *Điểm chuyển:* {từ/khoảng lặng}
  - *Cấm lặp thoại:* {điều thoại đã nói đủ}
- **Chiến lược & Vùng âm (`06b`):** `{supplement | counterpoint | withhold}` · `{ASC-01-*}` · `{BGM-nn / lặng}`

#### `SC-01-KF01` · `{MASTER_KF | NEW_IMG | EDIT_FROM_KF | VIDKIT_REFRAME | HOLD}` · `{T-ID}` · `{giữ X s}`
- **Inline state:** `Ai:` {tên rõ} · `Trang phục/đạo cụ:` {**đúng 1 bộ rõ `kiểu + màu + chất liệu`**, cấm `A/B` và nhãn mơ hồ; tách theo buổi/trong nhà ↔ ra phố; dịp đặc biệt/nghi lễ khóa đủ `tóc · đội/cài đầu · trang sức · trang điểm · giày · phụ kiện`; thêm *`chỉ lấy mặt từ anchor, cấm copy kiểu tóc/trang phục mặc định của anchor`* khi khác} · `Biểu cảm/ánh mắt:` {mắt khô mặc định} · `Giờ/sáng:` {buổi, thời tiết, nguồn sáng}
- **7 trụ điện ảnh (`LOCKED`):** `Subtext:` {1 câu} · `Góc/POV:` {OTS/low/high/khe cửa/phản chiếu — cấm mặc định ngang mắt vuông tường} · `Z/Occlusion:` {FG/MG/BG + vật che} · `Eye path:` {A → B → C} · `Khung/Chắn:` {cột/cửa/kính} · `Light split:` {chia phe sáng–tối} · `Eyeline/Withhold:` {ai nhìn ai/giấu mặt ai}
- **`OPEN`:** {chi tiết phụ, nếp vải/tay phụ, hoa văn nền, chất cọ}
- **Post-Move (Vidkit):** `{establishing-push | profile-drift | macro-push | pull-back | memory-pull | quiet-hold | ending-hold}` · zoom `{<= trần}` · pan `{<= trần}` · chuyển `{dissolve/fade-black}`

---

## 3. Danh sách `Hero 2.5D` (chỉ chọn lọc)
| ID | Thời lượng (s) | Lớp `bg / subject / fg` | Hướng parallax | Yêu cầu kiểm halo/mask |
| :--- | ---: | :--- | :--- | :--- |
| `{SC-xx-KFyy}` | `{s}` | {mô tả} | {trái/phải} | {mép tóc/vai} |

---

## 4. Chế độ tùy chọn: `Comic Page` (`PG##/G#` — chỉ dùng khi Blueprint chọn)
<!-- Nếu không dùng chế độ comic-page, ghi: "Không áp dụng (tập này dùng Cinematic Full-Bleed)." -->
- **Mỗi trang `PG##`:** 1 slide toàn cảnh `establishing` (`2–4 s`) · 1 master đầy đủ (không lưới đều máy móc; ô lớn nhất = điểm chuyển cảm xúc) · bảng đo crop (`rect`/polygon sau khi nhận master) · z-order chồng lớp · thứ tự mắt đọc & trạng thái lộ ô theo cue `T-ID`.
