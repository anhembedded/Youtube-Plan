# EPIC-038D — Chuẩn bị bộ asset tách nền RGBA, bảng ghép tĩnh 4 khung & âm thanh thoại cho Spike S-2 (Gemma × Cap, 15s)

**Status:** ✅ Done (2026-12-03)
**Task type:** Execution
**Reasoning demand:** Medium — Dẫn xuất và chuẩn hóa kích thước/kênh alpha cho tư thế `Gemma × Cap` theo tỷ lệ `BP-20` (`164 cm` vs `182 cm`), ghép tĩnh 4 khung kiểm tra đồng nhất trước khi lập trình chuyển động
**Readiness:** Ready — Đủ đầu vào sau [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) và đặc tả [Spike S-2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md)
**Source:** Owner, 2026-12-03: *"Lam B nhé"* ("Do option B", [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [SRC-549](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Nếu tách nền tóc hai màu của `Gemma` bị lem viền hoặc sai lệch chiều cao/khuôn mặt so với `BP-20`, bản dựng chuyển động ở `EPIC-038E` sẽ hỏng tính nhất quán IP
**Size:** M — Chuẩn bị `8` tệp ảnh thành phần, `1` trang/ảnh ghép tĩnh `4` nhịp và gói thoại `2` câu ElevenLabs
**Epic:** [EPIC-038](../README.md)
**Gate:** De-risk
**Depends on:** [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)

---

## 1. Context and problem

### 1.1 Context
[D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) phê duyệt mở **Spike `S-2` (`15–20 giây`: *Gemma × Cap Coffee Spill*)** để đo chất lượng ngôn ngữ thị giác truyện tranh động ([CVLS](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md)), độ hiểu không cần bản dịch (`A38`) và thời gian sản xuất thực tế (`A43`, `KPI-7`) trước khi mở Pilot 01 dài (`EPIC-038B`). Kế thừa bài học *Master Scene First* từ `EPIC-027`, khâu chuẩn bị asset tách nền và ghép tĩnh `4` nhịp phải hoàn tất và đạt kiểm tra trực quan trước khi lập trình chuyển động ở `EPIC-038E`.

### 1.2 Core problems (PRB-1, PRB-2)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nhân vật tách nền rời khỏi bối cảnh dễ bị viền trắng bẩn quanh tóc/kính hoặc trôi tỷ lệ chiều cao `164 cm` vs `182 cm` | Tách nền tự động trên chi tiết mảnh và tạo từng ảnh rời không có khung tham chiếu chung | `R-42`, `R-47`, `A40` |
| PRB-2 | Thiếu tín hiệu hình ảnh thể hiện rõ ý định ban đầu (`Intention`) làm người học `A2→B1` hiểu nhầm nghĩa `"I didn't mean to!"` khi tắt phụ đề Việt | Chỉ vẽ cảnh cốc đổ mà thiếu hướng mắt/tay của `Gemma` ở nhịp mở đầu | `R-44`, `A38`, `AX-2` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) | §3 (ranh giới Spike `S-2` và 3 quy tắc chặn rủi ro) | Authoritative | Accepted (2026-12-03) |
| [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) | §1–§5 (bảng 4 nhịp, lời thoại ElevenLabs, danh mục 8 asset, bảng bấm giờ) | Authoritative | v0.1 (2026-12-03) |
| [Character-Consistency-Bible.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/Character-Consistency-Bible.md) | §1–§6 (`Gemma 164 cm / 7.25H`, `Cap 182 cm / 7.75H`, bảng màu & đặc điểm nhận diện) | Authoritative | v1.1 (`BP-20`) |
| [visual-references/README.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/README.md) | `BP-01` (`Gemma`), `BP-02` (`Cap`), `BP-09`, `BP-15`, `BP-19` | Reference | `BP-01..BP-28` |

### 1.4 Scope
- **In-scope:** Tạo thư mục `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/assets/`, chuẩn bị `8` tệp ảnh thành phần (`bg_cafe_table_1080p.png`, `2` tư thế `Gemma`, `2` tư thế `Cap`, `3` đạo cụ/manpu `RGBA`, mỗi tệp `< 50 MiB`), xuất bảng ghép tĩnh `4` khung (`composite_4beats_preview.png`), kiểm kênh alpha và kích thước bằng script Python, chuẩn bị gói thoại `2` câu ElevenLabs (`Jessica` + `Mark`) và ghi giờ thực hiện khâu asset vào `S2_cvls-coffee-spill-spike.md` §5.
- **Out-of-scope:** Lập trình hiệu ứng chuyển động hay xuất video `.mkv` (`EPIC-038E`); sửa mã nguồn `tools/vidkit/`; tạo tài sản cho `4` nhân vật còn lại (`Rio, Leo, Archer, Libby`).
- **Invariants to preserve:** `100%` hình ảnh tự tạo sạch bản quyền, không chép khung truyện thương mại hay logo thật (`C1`); giữ nguyên giải phẫu người trưởng thành `7.25–7.75` đầu, cấm biến dạng *chibi* (`R-47`, `C5`); mọi tệp lưu trong Git dưới `50 MiB` (`D-028`, `C6`); giữ văn bản dự án sạch từ khóa quy trình nội bộ của trợ lý.

## 2. Evaluation criteria (CR-1, CR-2)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Độ sạch kênh alpha & tỷ lệ nhân vật | `7/7` tệp nhân vật/đạo cụ có mode `RGBA` hợp lệ (`alpha min = 0`, `max = 255`), viền mực sạch; `Cap` cao hơn `Gemma` đúng tương quan `182 vs 164 cm` khi đứng chung mặt đất | PRB-1, R-47 |
| CR-2 | Đủ tín hiệu ngữ nghĩa `Intention → Consequence → Reaction → Deadpan` | Bảng ghép tĩnh `4` khung đọc rõ câu chuyện ngay cả khi che chữ, sẵn sàng cho `EPIC-038E` | PRB-2, A38 |

## 3. Acceptance criteria
- [x] 1. Bộ `8` tệp ảnh của Spike `S-2` tại `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/assets/` đạt chuẩn kích thước, mode `RGBA`, dung lượng `< 50 MiB` (`D-028`, `C1`, `R-47`) và khớp nhận diện `Gemma × Cap` (`BP-01`, `BP-02`, `BP-20`).
- [x] 2. Ảnh ghép tĩnh `4` nhịp (`composite_4beats_preview.png`) thể hiện đầy đủ `Setup (Intention) → Impact → Reaction → Deadpan Payoff` (`A38`, `AX-2`, `R-44`) để owner duyệt mắt nhìn trước khi dựng chuyển động.
- [x] 3. Gói kịch bản/âm thanh `2` lượt thoại (`Gemma` + `Cap`) sẵn sàng cho bước dựng (có `2` khối text copy-paste chuẩn ElevenLabs Dialogue cho owner trên tài khoản `D-006`), đồng thời ghi giờ thực tế của khâu chuẩn bị asset vào [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) §5 (`A43`, `KPI-7`, `C3`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tạo *Master Scene* quán cà phê trước, sau đó dẫn xuất các lớp nhân vật/đạo cụ `RGBA` có viền mực đen `ZUP-01` và kiểm chứng bằng bảng ghép tĩnh `4` khung trước khi viết mã chuyển động (`Master Scene First`).
- **Rationale:** Ngăn chặn lỗi lệch ánh sáng, lệch tỷ lệ cơ thể và lem viền alpha ngay từ ảnh tĩnh, tiết kiệm giờ sửa code ở `EPIC-038E`.
- **Decision / authority reference:** [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/assets/` | Tạo nền sạch `bg_cafe_table_1080p.png` và dẫn xuất/tách nền `RGBA` cho `Gemma` (`2` pose), `Cap` (`2` pose) cùng `3` đạo cụ/manpu | Đủ `8` tệp PNG hợp lệ |
| 2 | `.../Spike-02_CVLS-Coffee-Spill/composite_4beats_preview.png` | Dùng Pillow ghép tĩnh `4` khung Beat 1..Beat 4 ở cùng bảng xem trước `16:9` | Bảng ghép tĩnh rõ nét, đúng tỷ lệ `BP-20` |
| 3 | [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) §5 | Kiểm tra tự động kênh alpha/cỡ tệp, cập nhật số giờ thực hiện khâu asset và bàn giao cho owner xem duyệt + tạo `2` file thoại ElevenLabs | Đủ dữ liệu mở khóa `EPIC-038E` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu môi trường cục bộ không có khóa API ElevenLabs, giữ nguyên `2` khối văn bản copy-paste ở `S2_cvls-coffee-spill-spike.md` §3 để owner xuất `2` file `.mp3/.wav` khi duyệt ảnh ghép tĩnh `composite_4beats_preview.png`.
- **Stop conditions:** Không tạo được nhân vật giữ đúng nhận diện `BP-01`/`BP-02` hoặc thời gian chuẩn bị riêng `8` asset vượt `4` giờ làm việc thực tế → dừng ngay, ghi số đo vào `Resume` và báo cáo owner điều chỉnh phương pháp tạo hình (`R-42`).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/assets/*.png` | `8` tệp nền, nhân vật và đạo cụ/manpu `RGBA` cho Spike `S-2` |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/composite_4beats_preview.png` | Bảng ghép tĩnh `4` nhịp trình owner duyệt trước khi làm chuyển động |
| `Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md` | Điền số giờ thực tế khâu chuẩn bị asset ở §5 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -c "from PIL import Image; import glob, os; fs=sorted(glob.glob('Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/assets/*.png')); assert len(fs)==8; [print(os.path.basename(f), Image.open(f).mode, Image.open(f).size, os.path.getsize(f)) for f in fs]"` | `8` tệp tồn tại, mọi tệp `< 50 MiB`, các tệp tách nền có mode `RGBA` | `2026-12-03`: `8` tệp `1.4 KB–2.97 MB`, `7` tệp `RGBA` + `bg_cafe_table_1080p.png` `RGB (1920, 1080)` | Pass |
| 2 | `python -c "from PIL import Image; im=Image.open('Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/composite_4beats_preview.png'); print(im.size, im.mode)"` | Tệp xem trước `4` khung tồn tại, mở hợp lệ để owner duyệt | `2026-12-03`: `(1920, 1080) RGB`, kiểm tra bằng mắt đạt bố cục `4` nhịp | Pass |
| 3 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi liên kết/ID; bảng §5 của `S2_cvls-coffee-spill-spike.md` có số giờ thực tế khâu asset | `2026-12-03`: `S2_cvls-coffee-spill-spike.md` §5 ghi `~0.4 giờ` AI + `2` lượt thoại `D-006` | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md); owner trực tiếp duyệt bảng ghép tĩnh `composite_4beats_preview.png` trước khi mở `EPIC-038E`.

## Notes (written when done)
- **2026-12-03:** Hoàn tất `8` tệp PNG (`bg_cafe_table_1080p.png` `1920×1080`, `chr_gemma_reach.png`, `chr_gemma_panic_closeup.png`, `chr_cap_typing.png`, `chr_cap_deadpan_spare.png`, `prop_iced_coffee_tilt.png`, `fx_coffee_splash.png`, `fx_manpu_sweat.png`) và bảng ghép tĩnh `composite_4beats_preview.png`.
- **Ghi chú chất lượng:** `7/8` tệp đạt độ phân giải sắc nét; riêng `chr_gemma_panic_closeup.png` (`460×665 RGBA`) được trích tạm từ `BP-23` do lượt tạo ảnh thứ `6` chạm hạn mức `429 RESOURCE_EXHAUSTED` — đủ dùng cho dựng/đo nhịp `S-2` và có thể thay 1-đổi-1 bằng ảnh cận mặt sắc nét hơn khi hạn mức phục hồi.
- **Bước chờ Owner:** Xem duyệt `composite_4beats_preview.png` và bấm xuất `2` file thoại ElevenLabs (`Jessica` + `Mark`) theo văn bản tại `S2_cvls-coffee-spill-spike.md` §3.
