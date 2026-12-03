# EPIC-038E — Dựng video Spike S-2 (15–20s Minimum Viable CVLS), kiểm duyệt & đo giờ KPI-7

**Status:** 🟢 Done (`2026-12-03`)
**Task type:** Execution
**Reasoning demand:** High — Cài đặt tập con `Minimum Viable CVLS` theo kiến trúc module `comic` được owner chốt, đồng bộ nhịp thoại/hiệu ứng theo *Quy tắc Tách nhịp Nghe – Nhìn* và đo trọn gói thời gian dựng (`A43`)
**Readiness:** Ready — Đã hoàn tất [EPIC-038D](../completed/EPIC-038D_cvls-spike-assets-and-voice.md) (4 Master Frames + `layers/` + 2 lượt thoại ElevenLabs `vo_gemma_sorry.mp3` & `vo_cap_spare.mp3`) và hoàn tất Đợt 1 của `vidkit.comic` tại [EPIC-040F](../../EPIC-040_vidkit-comic-module-and-character-bundles/completed/EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`45.57 ms/khung` ở `1080p`, [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md))
**Source:** Owner, 2026-12-03: *"Lam B nhé"* ([D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [SRC-549](../../../../Docs/README.md#7-source-register)) & *"ok, tao epic đi ní"* ([D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), [SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Nếu hiệu ứng làm người xem `A2→B1` nghe trượt câu thoại (`R-44`) hoặc tổng thời gian làm `15s` quá lớn (`R-42`), phải điều chỉnh thiết kế trước khi mở `EPIC-038B`
**Size:** M — Lập trình `4` nhịp `15–20s`, ghép âm thanh `-14 LUFS`, chạy kiểm định và tổng hợp bảng đo `S2-Q1..Q4`
**Epic:** [EPIC-038](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-038D](../completed/EPIC-038D_cvls-spike-assets-and-voice.md), [EPIC-040F](../../EPIC-040_vidkit-comic-module-and-character-bundles/completed/EPIC-040F_independent-review-wave1-and-handoff-s2.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi [EPIC-038D](../completed/EPIC-038D_cvls-spike-assets-and-voice.md) hoàn tất bộ asset `RGBA`, bảng ghép tĩnh `4` khung và `2` lượt thoại ElevenLabs (`Jessica` + `Mark`), nhiệm vụ này hiện thực hóa đoạn video hoàn chỉnh **`15–20 giây` (`1920×1080 @ 24 fps`)** theo đặc tả [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) và đánh giá đủ `4` tiêu chí `S2-Q1..Q4` trước khi quyết định mở Pilot 01 (`EPIC-038B`) hay xây dựng module `comic` hoàn chỉnh.

### 1.2 Core problems (PRB-1, PRB-2)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hiệu ứng truyện tranh nổ đè lên câu nói làm giảm khả năng nghe hiểu trực tiếp khi không có lời dẫn Việt | Không tách thời điểm nổ hiệu ứng khỏi nhịp phát âm cụm mục tiêu | `R-44`, `A38`, `AX-2`, `AX-5` |
| PRB-2 | Chưa có số đo thời gian dựng thực tế cho phong cách *Expressive Comic Animation* | Nếu ngoại suy sang `4–6 phút` vượt trần `C3 = 35 giờ/tuần` chia `4` ngách, sản xuất chuỗi sẽ tắc nghẽn | `R-42`, `A43`, `KPI-7`, `C3` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) | §3 (kiến trúc `vidkit.comic` thuần Python + `Character Bundles`) | Authoritative | Accepted (`2026-12-03`) |
| [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) | §3 (quy tắc `CVLS` và ranh giới `S-2`) | Authoritative | Accepted (`2026-12-03`) |
| [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) | §1–§5 (bảng đạo diễn `4` nhịp & `4` câu hỏi đo) | Authoritative | Sau `EPIC-038D` |
| [Comic-Visual-Language-System_CVLS.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) | §2, §5 (`Minimum Viable CVLS` & `7` lớp ghép cảnh) | Authoritative | v0.1 |

### 1.4 Scope
- **In-scope:** Lập trình cảnh `15–20s` theo kiến trúc được owner chốt (`Minimum Viable CVLS`), ghép `2` file thoại + `SFX` + `BGM` (có cắt nhạc `1.0s` ở nhịp *Deadpan*), xuất file `.mkv` cục bộ (ngoài Git theo `D-056`), trích dải khung xem nhanh, chạy kiểm tra âm lượng/hình ảnh và hoàn tất báo cáo `S2-Q1..Q4` + bảng giờ làm ở `S2_cvls-coffee-spill-spike.md`.
- **Out-of-scope:** Mở sản xuất Pilot 01 dài (`EPIC-038B`) hay xây trọn `10` phân hệ `CVLS` khi chưa có nghiệm thu của owner trên kết quả `S-2`.
- **Invariants to preserve:** Không lưu file video `.mkv/.mp4` vào Git (`D-056`, `C6`); tuân thủ *Quy tắc Tách nhịp Nghe – Nhìn* và tỷ lệ `BP-20` (`R-44`, `R-47`); nếu viết mã trong `tools/vidkit/`, phải tuân thủ đầy đủ `.agents/rules/vidkit-code-rules.md` và điền lại DoR chi tiết trước khi chuyển sang `Ready`.

## 2. Evaluation criteria (CR-1, CR-2)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chất lượng hình – âm & tuân thủ `CVLS` | Video `15–20s` (`1920×1080 @ 24 fps`), âm lượng đạt chuẩn `-14 LUFS`, `0` hiệu ứng nổ đè lên câu `"I didn't mean to!"` | PRB-1, A38, A40 |
| CR-2 | Đủ bằng chứng số đo cho cổng quyết định tiếp theo | Có số giờ thực tế trọn khâu (`EPIC-038D + E`), ước tính ngoại suy sang tập `4–6 phút` và kết luận cho `S2-Q1..Q4` | PRB-2, A43, R-42 |

## 3. Acceptance criteria
- [x] 1. Bản dựng `.mkv` `15–20s` của Spike `S-2` hoàn tất cục bộ (`1920×1080 @ 24 fps`), thực hiện đủ `4` nhịp (*Setup, Impact, Reaction, Deadpan BGM cut*) theo [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) và đạt kiểm tra kỹ thuật âm thanh/khung hình (`A40`, `A41`, `R-43`, `R-44`, `R-47`).
- [x] 2. Báo cáo [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) điền đầy đủ bảng giờ thực tế §5 (`A43`, `KPI-7`, `C3`), ảnh dải khung minh chứng (`< 50 MiB`, `D-028`) và kết quả đánh giá `S2-Q1..Q4` (`A38`) để trình owner quyết định bước tiếp theo (mở module `comic` / mở `EPIC-038B` / điều chỉnh).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Dựng cảnh `15–20s` bằng mô-đun `vidkit.comic` thuần Python (`Pillow + OpenCV` cục bộ) cùng `2` gói `characters/gemma/` và `characters/cap/` đã rà ở `EPIC-040F`, không dùng `Remotion VK-91`.
- **Rationale:** Đã chốt tại `D-207` (`PA-1`); chạy trực tiếp trên máy Windows không cần `Node.js` và tích hợp sẵn với `LINT-COMIC-SPLIT-ATTENTION`.
- **Decision / authority reference:** [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Cấu hình/mã cảnh của `Spike-02` | Cài đặt `4` nhịp chuyển động, chia khung, bong bóng thoại và cắt nhạc *Deadpan* | Xuất được bản `.mkv` `15–20s` |
| 2 | Bản dựng `.mkv` & dải khung kiểm tra | Chạy kiểm tra kỹ thuật âm lượng/khung hình và xuất ảnh contact sheet minh chứng | `0` lỗi kỹ thuật |
| 3 | [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) | Ghi tổng giờ thực tế, phân tích tải `C3` và trình owner xem video | Đủ đầu vào quyết định mở `EPIC-038B` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tận dụng đường lùi CPU `Pillow` theo `D-116` nếu cần trên môi trường không dùng tăng tốc `OpenCV`.
- **Stop conditions:** Chưa có asset đã duyệt từ `EPIC-038D` hoặc chưa xong Đợt 1 của `vidkit.comic` tại `EPIC-040F` → giữ `Draft`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Bản dựng cục bộ (ngoài Git, `D-056`) | Tệp video `.mkv` `15–20s` của Spike `S-2` trình owner xem |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Spike-02_CVLS-Coffee-Spill/` | Ảnh dải khung minh chứng (`contact_sheet.jpg`) |
| `Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md` | Hoàn tất bảng giờ §5 và kết luận thực nghiệm `S2-Q1..Q4` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm `ffprobe` & `ebur128` trên bản dựng `.mkv` cục bộ | `1920×1080`, `24 fps`, `-14 LUFS` trong ngưỡng, `0` lỗi chặn | `ffprobe`: `h264 1920×1080 24/1 fps`, `aac`, `15.011s`, `4,707,978 B`; `ebur128`: `I: -14.2 LUFS`, `LRA: 5.0 LU`, `Peak: -0.4 dBFS`; `SplitAttentionRule`: `0` lỗi; `contact_sheet.jpg` (`821,896 B`) đã kiểm mắt (`0` che mặt/tràn khung) | Pass |
| 2 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi liên kết/ID; đủ số đo giờ thật ở `S2_cvls-coffee-spill-spike.md` §5 | Đã điền đủ §5 & §6 `S2_cvls-coffee-spill-spike.md`; `check_docs.py --diff --skip-tests` `0` lỗi trên các tệp sửa | Pass |

- **Independent review:** Không sửa mã nguồn `tools/vidkit/` trong nhiệm vụ này (`vidkit.comic` đã qua rà độc lập tại `EPIC-040F`); ảnh `contact_sheet.jpg` và thông số `ffprobe`/`ebur128` đã kiểm trực tiếp sau bản render cuối.

## Notes
- **2026-12-03:** Đã xuất bản dựng cục bộ `Spike-02_CVLS-Coffee-Spill_1080p.mkv` (ngoài Git theo `D-056`) trong `31.68s` (`360` khung `1080p @ 24 fps`, `I: -14.2 LUFS`) và lưu dải khung minh chứng `contact_sheet.jpg`. Chờ Owner xem video để chốt cổng sang `EPIC-040G` & `EPIC-038B`.
