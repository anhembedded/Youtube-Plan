# D-206 — AMN-15: Lưu thiết kế Comic Visual Language System (`CVLS`) sạch bản quyền và mở Spike Animation `15–20 giây` (`S-2`: Gemma × Cap) trước khi mở Pilot 01

**Scope:** [AMN-15](../Niches/AMN-15_English-Learning-System/Niche.md), [EPIC-038](../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md), [CVLS `v0.1`](../Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md), [Spike `S-2`](../Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md)
**Date:** 2026-12-03
**Status:** Accepted
**Decided by:** The owner: *"Lam B nhé"* ("Do option B", chat 2026-12-03, [SRC-549](../README.md#7-source-register), phê duyệt Phương án B sau đánh giá rủi ro của `Comic Visual Language System`).
**Supersedes / updates:** Cập nhật mục giọng đọc của [D-203](D-203_amn15-discover-scope-q050.md) §3.3 (bỏ lời dẫn tiếng Việt giải thích trong video chính theo nguyên tắc `No Vietnamese Narration`) và chèn thêm **Spike `S-2` (`15–20s`)** vào trước bước dựng Pilot 01 dài trong [D-204](D-204_amn15-gate2-pass-sl04-narrow-derisk.md) §3.2.
**Answers:** Cách hiện thực hóa ngôn ngữ thị giác truyện tranh động (`CVLS`) cho `AMN-15` mà không vi phạm `C1`, `C3`, `C5`, `D-076`.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích ([SRC-549](../README.md#7-source-register)) |
| ✅ Fact | đã kiểm tra từ nguồn và số đo trong kho mã (`D-175`, `D-200`, `D-205`) |

---

## 1. Context
Sau khi ghi nhận [Creative Vision & Animation Direction](../Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md) (`2026-12-03`), owner đề xuất xây dựng **Comic Visual Language System (`CVLS`)** gồm `6` nhóm ngữ pháp thị giác (*Panel, Emotional/Manpu, Speech, Motion, Lighting/Color, Symbolic Metaphor*) và chữ ký đạo diễn cho `6` nhân vật nhằm đạt chất lượng *Level 3 — Expressive Comic Animation* trên hạ tầng *Level 2 — Skeletal-Free* của `vidkit` + Remotion (`VK-91`, [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)).

Kết quả rà soát kỹ thuật và sư phạm chỉ ra:
- **Điểm mạnh cốt lõi:** `CVLS` giải quyết trực tiếp bài toán làm rõ sắc thái tiếng Anh khi cấm lời dẫn tiếng Việt (`No Vietnamese Narration`, `A38`, `R-44`) và tạo rào cản chống *Inauthentic Content* (`R-43`, [SRC-228](../README.md#7-source-register)).
- **Rủi ro lớn nếu làm rộng ngay:** (1) Remotion qua `VK-91` tốn `222 ms/khung` ([D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)), dựng toàn tập dài bằng Remotion sẽ nghẽn thời gian render; (2) nổ hiệu ứng cùng lúc lời thoại gây quá tải nhận thức (*split-attention*) cho người học `A2→B1`; (3) xây ngay `10` engine hoặc vẽ nhiều tranh ẩn dụ rời sẽ phá trần `C3 = 35 giờ/tuần` chia `4` ngách ([D-202](D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md), `R-42`) và có nguy cơ cài cứng thẩm mỹ ngách vào lõi `vidkit` trái [D-076](../README.md); (4) các ảnh ví dụ từ manga/phim thương mại trong văn bản gốc không được phép lưu vào kho lưu trữ (`C1`, [D-113](D-113_amn8-contextual-broll-and-copyright-guardrails.md)).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **OPT-A.** Chỉ lưu tài liệu `CVLS` sạch bản quyền vào `Research/`, giữ nguyên mọi task `EPIC-038` | Tốn ít giờ nhất lúc này | Không có số đo thực tế về giờ cắt lớp nhân vật, chất lượng mắt nhìn hay độ hiểu `A38` trước khi bàn tới Pilot 01 | [D-204](D-204_amn15-gate2-pass-sl04-narrow-derisk.md) |
| **OPT-B (Đã chọn).** Lưu `CVLS` sạch bản quyền + cập nhật `EPIC-038` mở **Spike `S-2` (`15–20s` `Gemma × Cap` đổ cà phê)** trên tập con `Minimum Viable CVLS` qua Remotion/`VK-91`, giữ khóa Pilot 01 dài & thư viện lớn cho tới khi có số đo `S-2` | Tận dụng ngay `2` giọng `Jessica` + `Mark` đã đạt ở `S-1`; đo đồng thời chất lượng thị giác, tách nền tỷ lệ `v1.1`, độ hiểu `A38` và giờ làm `KPI-7` (`A43`) trong một bài thử cực gọn | Thêm `2` bước chuẩn bị & dựng ngắn (`EPIC-038D`, `EPIC-038E`) trước `EPIC-038B` | Owner, 2026-12-03 ([SRC-549](../README.md#7-source-register)); [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) |
| **OPT-C.** Xây dựng trọn bộ `10` module `CVLS-P..CVLS-A` trước rồi mới dựng video | Đủ công cụ trên lý thuyết | Rơi vào bẫy xây hạ tầng lớn trước khi kiểm chứng sản phẩm; nguy cơ vi phạm `D-076` và vỡ tải `C3` (`R-42`) | Bị loại theo [Creative Vision §13](../Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md) |

## 3. Decision
🟢 Phê duyệt **Phương án B** ([SRC-549](../README.md#7-source-register)):
1. **Lưu quy chuẩn đề xuất [Comic-Visual-Language-System_CVLS.md](../Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) tại `AMN-15/Research/`** kèm `3` rào chắn bắt buộc:
   - *Quy tắc Tách nhịp Nghe – Nhìn:* hiệu ứng mạnh nổ trước/sau câu thoại mục tiêu `0.3–0.8s`, giữ tiêu điểm sạch khi nhân vật phát âm câu tiếng Anh chính (`A38`, `AX-2`, `AX-5`).
   - *Quy tắc Giải phẫu Người lớn (`7.25–7.75` đầu, `R-47`, `C5`):* cấm biến hình *chibi* ngay cả trong cảnh hài.
   - *Quy tắc Nguyên bản & Kiến trúc Hybrid (`C1`, `D-076`, `D-175`):* không lưu/dùng ảnh manga có bản quyền; primitive hình học trong `tools/vidkit/remotion/` giữ trung lập không gắn cứng ngách, còn chữ ký thị giác của `6` nhân vật nằm ở cấu hình ngách; giới hạn tranh ẩn dụ vẽ mới tối đa `1–2` khung/tập khi vào sản xuất.
2. **Chính thức hóa nguyên tắc `No Vietnamese Narration` (cập nhật [D-203](D-203_amn15-discover-scope-q050.md) §3.3):** Video học chính của `AMN-15` sử dụng `100%` hội thoại tiếng Anh tự nhiên (không có giọng dẫn giải thích tiếng Việt; phụ đề bản địa hóa là lớp `CC` tùy chọn).
3. **Chèn Spike `S-2` (`15–20 giây`: *Gemma × Cap Coffee Spill*) vào [EPIC-038](../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md) trước `EPIC-038B`:**
   - Tách làm `2` task con theo mô hình `Master Scene First` của `EPIC-027`: **`EPIC-038D`** (chuẩn bị bộ asset tách nền `RGBA` khớp `BP-20`, ghép tĩnh `4` khung kiểm tra đồng nhất, và lấy `2` lượt thoại ElevenLabs `Jessica` + `Mark`) $\rightarrow$ **`EPIC-038E`** (lập trình tập con `Minimum Viable CVLS` trên Remotion/`VK-91`, xuất `.mkv`, kiểm `video-review` và ghi giờ thật `KPI-7` vào [S2_cvls-coffee-spill-spike.md](../Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md)).
   - **Giữ nguyên khóa sản xuất Pilot dài (`EPIC-038B` giữ `Draft`) và chưa xây 10 module `CVLS`** cho tới khi owner nghiệm thu kết quả và số giờ thực tế của `S-2`.

## 4. Post-decision re-evaluation (`Clarify`, `Approach §7`, `Assumptions`)
- **Clarify (`O2`, `O4`, `O5`, `C1`, `C3`, `C5`, `C7`, `AC3`, `AC5`):** `S-2` bảo vệ trực tiếp `C3` và `O2/AC3` bằng phép đo giờ thật trên lát cắt `15–20s` trước khi dựng tập dài; giữ nguyên `C1` (loại bỏ toàn bộ ảnh tham khảo bản quyền ngoài), `C5` (`Not made for kids`, cấm *chibi*) và `C7` (dùng gói ElevenLabs `D-006` sẵn có, chưa chi tiền mới hay tạo kênh).
- **Risk Register (`Approach §7`):** Cập nhật biện pháp giảm thiểu của `R-42` (đo `KPI-7` qua `S-2` trước khi mở `EPIC-038B`) và `R-44` (thêm *Quy tắc Tách nhịp Nghe – Nhìn* chống quá tải thị giác khi bỏ lời dẫn Việt); giữ nguyên mức độ rủi ro hiện hành cho tới khi có số đo thật từ `S-2`.
- **Assumption Log (`Docs/README.md §6`):** Đồng bộ mô tả `A40`, `A41`, `A43` với mô hình `No Vietnamese Narration` và bước kiểm chứng `S-2`.
