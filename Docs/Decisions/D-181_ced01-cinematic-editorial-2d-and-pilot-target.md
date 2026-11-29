# D-181 — Chuẩn hóa triết lý thị giác & hoạt hình `CED-01` (Cinematic Editorial 2D) cho mọi định dạng minh họa và chốt Pilot trên `who-controlled-the-village`

**Scope:** Toàn dự án (`Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md`) · [`AMN-13 VI`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/README.md) · [`TASK-019`](../../Tasks/backlog/TASK-019_ced01-pilot-who-controlled-the-village.md)
**Date:** 2026-11-29
**Status:** Accepted *(chính sách kiến trúc; `CED-01 v1.0` ở trạng thái Proposed chờ kiểm định Pilot §14)*
**Decided by:** The owner trong phiên `/grill-me` ngày `2026-11-29` ([SRC-521](../README.md#7-source-register))
**Supersedes / extends:** Kế thừa [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) (giữ động cơ Hybrid `vidkit` + Remotion `VK-91`), cập nhật phần phong cách hình ảnh trong [D-153](D-153_amn13-separate-vietnamese-comic-channel.md) (`Channel-vi/`), thay thế hướng thử nghiệm *Ligne-Claire thuần* và *Sơn mài puppet* (`VP-023_en`, `VP-024_en`).

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | Chủ sở hữu thống nhất toàn bộ 5 nhánh thiết kế trong phiên `/grill-me` (`2026-11-29`, [SRC-521](../README.md#7-source-register)); nhánh `wip/amn13` đã dọn bỏ hai bản thử `VP-023_en` và `VP-024_en` tại commit `61dda0f3` |
| 🟢 Owner decision | Áp dụng `CED-01` cho mọi định dạng minh họa toàn dự án; giữ kênh `AMN-13 EN` thuần tư liệu gốc; chuyển Pilot §14 sang `who-controlled-the-village` khi pipeline Tầng 5 $\rightarrow$ 6 sẵn sàng |

---

## 1. Context

Sau khi thử nghiệm hai biến thể hoạt hình ngắn trên `gulf-of-tonkin-1964` (`VP-023_en` gắn hiệu ứng trên tranh Ligne-Claire tĩnh và `VP-024_en` cắt ghép puppet/sprite từ bộ tranh Sơn mài), Owner nhận định hướng animation hành động liên tục (cắt khớp nhân vật/tàu xe dồn dập) không phù hợp về nhịp kể chuyện tài liệu lẫn chi phí chuẩn bị asset, và chuyển hướng sang triết lý **`CED-01 — Cinematic Editorial 2D`**:
- Chuyển từ *"diễn hoạt chuyển động vật lý liên tục"* sang *"animate meaning, attention, atmosphere, and narrative progression"* (*Limited Animation, Animated Graphic Novel, and Editorial Motion Design*).
- Loại bỏ hoàn toàn sơn mài/vàng lá (*no lacquer or gold-leaf*), chuyển sang mỹ thuật tạp chí lịch sử giữa thế kỷ XX (`40%` Ligne Claire · `30%` Mid-Century Editorial · `20%` Cinematic Illustration · `10%` Archival Print Texture) với bảng 9 màu `INK / DEEP_TEAL / EDITORIAL_TEAL / SLATE_BLUE / PAPER_CREAM / WARM_OCHRE / RUST_RED / OLIVE / RADAR_GREEN` và khung mặc định `16:9` (`1920×1080 @ 24 fps`).
- Tập `gulf-of-tonkin-1964` thuộc lứa kịch bản cũ; trong khi Tập 3 **`who-controlled-the-village`** ([`long/en/05_SCRIPT.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md), `Pass F+`, `QG-5` Pass) đã áp dụng chuẩn sản xuất mới nhất nên phù hợp làm tập kiểm định chuẩn hơn.

---

## 2. Options

| Option | Trade-offs | Decision |
| :--- | :--- | :---: |
| **1. Chuẩn hóa `CED-01` toàn dự án cho dòng minh họa + giữ `AMN-13 EN` thuần tư liệu (`D-153`) + Pilot §14 trên `who-controlled-the-village` chờ pipeline Tầng 5 $\rightarrow$ 6 của Owner** | Tránh xây code thừa trước khi pipeline asset cố định; giữ ranh giới tin cậy kênh EN; kế thừa nguyên động cơ `vidkit` + Remotion `VK-91` (`D-175`); pilot bám kịch bản mới nhất `Pass F+` | 🟢 **Chosen** |
| **2. Áp dụng `CED-01` cho cả `AMN-13 EN` lẫn `AMN-13 VI`** | Phá bỏ phân tách thuần tư liệu gốc của kênh EN (`D-097`, `D-153`), tăng rủi ro nhãn AI và tranh cãi độ xác thực tư liệu | Rejected |
| **3. Tiếp tục thử nghiệm trên `gulf-of-tonkin-1964` hoặc dựng sẵn code Remotion trước khi có pipeline Tầng 5 $\rightarrow$ 6** | Dễ lệch chuẩn schema khi pipeline Tầng 5 $\rightarrow$ 6 của Owner được đưa vào; lệch chuẩn kịch bản `V3`/`Pass F+` | Rejected |

---

## 3. Decision

1. **Chuẩn hóa `CED-01` cấp dự án & Chính sách cấm khung xương (`CED-MOTION-001`):** Ban hành [`Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md`](../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) (`v1.0 proposed`, chờ Pilot §14 xác thực trước khi khóa) làm chuẩn thị giác & hoạt hình biên tập cho mọi định dạng minh họa trên toàn dự án (`AMN-13 VI` và các ngách minh họa về sau). Ban hành chính sách bắt buộc **`CED-MOTION-001` (Skeletal-Free Production Policy)**: cấm triệt để skeletal animation, bone rigging, IK, skin weighting và mesh deformation; nhân vật được biểu hiện qua dáng vẽ trọn vẹn và hoán đổi trạng thái hình thái (*"Animate the scene, not the anatomy"*).
2. **Bảo toàn phân tách hai kênh `AMN-13` (`D-153`):** Kênh Tiếng Anh `Where They Stood` (`Channel/`) giữ nguyên định dạng thuần tư liệu gốc, không dùng hình AI minh họa; `Channel-vi/` (*Hồ Sơ Bằng Tranh*) chuyển Style Bible từ Ligne-Claire thuần sang `CED-01`.
3. **Giữ động cơ `D-175` & dọn bản thử cũ:** Giữ kiến trúc Hybrid `vidkit` + Remotion (`VK-91`, [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)); rút bỏ `VP-023_en`, `VP-024_en`, `TonkinShortBeat.tsx` và `SonMaiDemoBeat.tsx` khỏi nhánh `wip/amn13` (giữ bài học: vùng an toàn chữ/phụ đề, tách alpha thực không dùng JPG caro, ghép mép sóng/lớp nền kín).
4. **Chốt Pilot kiểm định (`CED-01 §14`) trên `who-controlled-the-village`:** Giao nhiệm vụ [TASK-019](../../Tasks/backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) kiểm định `CED-01` ở khổ `16:9` (`1920×1080 @ 24 fps`, `L0–L4`, `Barlow Condensed` + `IBM Plex Sans/Mono` tiếng Việt) nối tiếp từ [`who-controlled-the-village/long/en/05_SCRIPT.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/en/05_SCRIPT.md). Tuân thủ nghiêm ngặt `CED-MOTION-001`. **Không code trước** hệ thống sinh/tách asset cho tới khi Owner cung cấp pipeline visual Tầng 5 $\rightarrow$ Tầng 6.

---

## 4. Consequences

- Cập nhật [`Channel-vi/README.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/README.md) và [`Channel-vi/Visual-Style-and-Workflow.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/Visual-Style-and-Workflow.md) trỏ về `CED-01`.
- Mọi bước sản xuất kế tiếp của `CED-01` chờ tín hiệu bàn giao pipeline visual Tầng 5 $\rightarrow$ 6 từ Owner để khởi chạy `TASK-019` (`who-controlled-the-village` Pilot §14).
