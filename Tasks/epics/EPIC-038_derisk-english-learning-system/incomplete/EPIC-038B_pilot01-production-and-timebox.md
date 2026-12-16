# EPIC-038B — Dựng Pilot 01 AMN-15 & đo giờ thực tế KPI-7 (wip/amn15)

**Status:** 🟡 In progress (`QG-1..QG-6` xong, `HG-1` đã duyệt)
**Task type:** Execution
**Reasoning demand:** High — Sản xuất trọn gói Pilot 01 (`01_EDITORIAL_DIRECTION` → `08_FINAL_QC`), bấm giờ thật (`A43`) và kiểm đối chiếu *Inauthentic Content* (`A40`)
**Readiness:** Ready — Đã hoàn tất Spike `S-2` tại [EPIC-038E](../completed/EPIC-038E_program-cvls-spike-and-evaluate.md) & `6/6` `Character Bundles` tại [EPIC-040G](../../EPIC-040_vidkit-comic-module-and-character-bundles/completed/EPIC-040G_wave2-remaining-character-bundles-and-extended-cvls.md); owner đã nghiệm thu `S-2` (`2026-12-03`, lưu ý bổ sung kho SFX Foley phong phú hơn cho Pilot 01)
**Source:** Owner, 2026-12-02 ([D-204](../../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)); cập nhật thứ tự sau `S-2` tại [D-206](../../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)
**Risk:** 🔴 — Nếu giờ dựng vượt tải `C3` (`R-42`) hoặc thiết kế không đạt tiêu chuẩn khác biệt `SRC-228` (`R-43`), phải chỉnh quy trình trước khi nhân rộng
**Size:** L — Trọn vòng đời 1 video Pilot dài + `1` Short cắt thử
**Epic:** [EPIC-038](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-038E](../completed/EPIC-038E_program-cvls-spike-and-evaluate.md) & nghiệm thu `S-2` của owner

---

## 1. Context and problem

### 1.1 Context
Sau khi `S-1` xác nhận phương án giọng đọc (`A41`) và owner chọn đề tài Pilot 01, nhiệm vụ này dựng trọn vẹn `1` tập Pilot đầu tiên trên worktree `wip/amn15` để đo số giờ thực tế `KPI-7` (`A43`) và kiểm tra tính độc lập/khác biệt (`A40`).

### 1.2 Core problems (`PRB-2`, `PRB-3`, `PRB-4`)
Xem [Discover AMN-15 §2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Channel/README](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) | `CH-1..CH-5`, `AX-1..AX-7` | Authoritative | v1.0 |
| [D-204](../../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) | §3 (ranh giới bước 1 De-risk) | Authoritative | Accepted |

### 1.4 Scope
- **In-scope:** Khởi tạo thư mục video Pilot 01 trên `wip/amn15`, hoàn tất hồ sơ tiền kỳ (kế thừa đủ `AX-1..AX-7`, `PB-n`, *linguistic QA*), dựng bản `.mkv` bằng `vidkit` + `1` Short trích thử, ghi đầy đủ giờ làm từng khâu vào `Results.md` (`KPI-7`) và lập `Publish-Pack.md`.
- **Out-of-scope:** Tạo kênh công khai hay xuất bản video khi chưa có duyệt của owner (`C7`); sản xuất tập thứ 2 trở đi của `MVP 20` cụm.
- **Invariants to preserve:** `100%` hội thoại/hình tự làm (`C1`, `R-47`); không lưu tệp video cuối trong Git (`D-056`); mọi file `Publish-Pack.md` truy vết đủ `AX-1`, `AX-7`, `AX-8`, `AX-9`, `SRC-204`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đo giờ thực tế (`KPI-7`) | Ghi đủ thời gian của AI và owner theo từng khâu vào `Results.md` | PRB-4, R-42 |
| CR-2 | Đạt chuẩn chính sách & trải nghiệm | `0` lỗi `C1`/`C5` (`SRC-228`), đạt đủ `AX-1..AX-7` | PRB-2, PRB-3 |

## 3. Acceptance criteria
- [ ] 1. Hồ sơ `01_EDITORIAL_DIRECTION.md` (hoặc `Pilot-Brief.md`) của Pilot 01 trên `wip/amn15` liệt kê đủ `R-42..R-47`, `AMN-15 DS-1..DS-5`, `C5`, `AX-1..AX-7` và mục `Insight` một câu (`O4`, `AC5`, `C1`).
- [ ] 2. Kịch bản Pilot 01 vượt qua *linguistic QA* (`R-44`, `A41`), dựng thành `.mkv` bằng `vidkit` đạt `0` FLAG kỹ thuật (`A40`, `R-43`), và có `Publish-Pack.md` hoàn chỉnh (`C5 d`).
- [ ] 3. Bảng `Results.md` ghi đủ giờ làm thực tế (`KPI-7`, `A43`, `R-42`, `AC3`, `C3`) kèm đề xuất có khả thi chạy song song `4` ngách hay không.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thực hiện trọn vòng đời Pilot 01 trên worktree `wip/amn15` sau khi `EPIC-038A` xong và owner duyệt giọng + đề tài.
- **Rationale:** Chưa khóa vào chuỗi `12–16` video cho tới khi có số đo `KPI-7` thật.
- **Decision / authority reference:** [D-204](../../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Thư mục `Videos/<pilot-01>/` (`wip/amn15`) | Lập brief, kịch bản, kiểm *linguistic QA* và storyboard trình owner duyệt | Tiền kỳ đạt chuẩn |
| 2 | `produce/VP-nnn/` (`wip/amn15`) | Dựng bản `.mkv` bằng `vidkit`, kiểm `video-review` và `prepublish.py` | Bản dựng đạt `0` FLAG |
| 3 | `Results.md` (`wip/amn15`) | Tổng hợp giờ thực tế `KPI-7` để mở `EPIC-038C` | Dữ liệu đầu vào cho `EPIC-038C` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu giờ làm ước tính ngay từ khâu storyboard vượt xa phần tải `C3` còn lại, dừng dựng full và báo cáo để cắt gọn độ phức tạp đồ họa.
- **Stop conditions:** `EPIC-038A` chưa xong hoặc owner chưa chốt giọng/đề tài Pilot 01.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Videos/<pilot-01>/` (`wip/amn15`) | Bộ hồ sơ Pilot 01, `build-manifest.json`, `Publish-Pack.md`, `Results.md` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi brief và truy vết `AX-1..AX-7` | Not done | Not done |
| 2 | Chạy kiểm tra `vidkit` và `prepublish.py` trên bản dựng Pilot 01 | `0` FLAG chặn xuất bản | Not done | Not done |
| 3 | Đọc `Results.md` đối chiếu `C3 = 35 giờ/tuần` | Có số giờ thật `KPI-7` | Not done | Not done |

- **Independent review:** Chờ thực hiện phản biện 5 vai tại `QG-7` (`D-041`).

## Resume

- **2026-12-16 · Bàn giao sang PC.** Mở [handover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/HANDOVER.md) để tìm bản Long Private và xác minh trạng thái Studio, lấy đúng MP4 nếu cần chuyển máy, rồi duyệt Blueprint Short v1.3.

- **2026-12-16 · Learner-Centric Packaging.** [Publish Pack v1.2](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) ưu tiên title A về cách nói về cuối tuần. Owner chốt ứng viên trên bản khóa. Ghi hiệu quả bằng dữ liệu thực sau khi phát hành. SRT và nghiệm thu bản dựng còn mở.

- **2026-12-16 · Hoàn thiện gói đăng Long.** [Publish Pack v1.1](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) đối chiếu mẫu AMN-13, có copy Studio, A/B/C, Notebook đã xác minh và kế hoạch End Screen. Tiếp tục khóa SRT, rà nguồn âm và hai cue trên đúng MP4, phản biện và nghiệm thu trước khi đăng.

- **2026-12-16 · Khôi phục bản Long để kiểm.** MP4 cục bộ `pilot01-long-qc.mp4`, SHA-256 `96a77518f0d8778bc48c43902ecdc52814f6792b7bccb55efa116171596dad2d`. Giải mã đủ 23.505 frame, bảy chương khớp v2.41, đã soi các điểm sửa. Mở [gói đăng Long](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) để lấy đường dẫn. Tiếp theo khóa phụ đề, kiểm lại nguồn âm và hai cue trên bản tái dựng, thêm URL Notebook công khai và nghiệm thu. Chưa tải lên Studio.

- **2026-12-16 · Thiết kế lại format Short.** [PRO-024](../../../proposal/PRO-024.md) v0.2 chốt bản đề xuất A dài 21,5 giây, với paraphrase từ frame đầu, CK-04 ở 2,7–6 giây và cú chuyển từ túi đi chơi sang bát popcorn. Kế hoạch kiểm tách so sánh hai bản dựng khỏi thử riêng phần mở. Owner đã duyệt thử A theo D-230. Đã cập nhật rule thử, 01 và Blueprint Short v1.3. Chờ HG-1 cho v1.3 trước khi chuyển 04/05. Bản Short v1.1 dùng làm đối chứng.

- **2026-12-16 · Chuẩn bị đăng.** [Long](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) có ba JPEG 1920 × 1080, copy và bảy chapter đối chiếu từ hồ sơ v2.41, PDF sáu trang. Khôi phục đúng MP4 v2.41 hoặc dựng bản thay thế và kiểm lại, xử lý QG-7, phụ đề, link Notebook công khai và các Human Gate. [Short](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/short/en/publish/Publish-Pack.md) có bìa trích từ MP4 v1.1 tại 0:01 và SRT đúng bản. Chờ HG-2/HG-3.

- **2026-12-15 · Short 9:16.** Đã gen và ghép artwork, dựng lại sau phản biện. [QG-7 PASS](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/short/07_REVIEW_REPORT.md) cho MP4 v1.1, SHA-256 `db0a6383ca9d64bee0d41896a013f4ba9898911843fc25a4a9ddaea8a72ae851`. Chờ Owner HG-2, sau đó kiểm HG-3 trên điện thoại. Nháp gói đăng đã khớp v1.1. One Minor: sàn trong inset và wide khác nhau.

- **2026-12-15 · ZUP-01 v2.0.** [Hồ sơ thử mỹ thuật](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/zup01-v2-trial/README.md) đã được Owner duyệt về định hướng. Ở lượt sửa mỹ thuật, ưu tiên đối chiếu café, street và gallery ban ngày, rồi sửa plate có bằng chứng lệch màu hoặc lệch continuity. Các yêu cầu QG hiện hành tiếp tục áp dụng.

- **2026-12-15 · D-231.** Ở lượt duyệt kế tiếp, đối chiếu bản v2.41 với [tiêu chí AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/rules/01_EDITORIAL_RULES.md#tiêu-chí-theo-cổng). Kiểm nhịp setup–reaction–payoff, cue dễ bị cường điệu, khả năng hiểu khi xem bằng tiếng Anh và lời hứa trong gói đăng. Chưa có kết quả tái kiểm theo D-231.

- **2026-12-14 · Tái kiểm v2.41.** Đã đối chiếu nguồn theo SHA, trích gói nghe hai cue và mối nối. 162 hàng shot đã chạy craft_signals; ERR-L06 đóng trong phạm vi bảng và ID âm. [QG-7](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/07_REVIEW_REPORT.md) tiếp tục REVISE.
- **Tiếp theo.** Nghe hai cue FP-S04-01 và FP21, các mối nối S04/gallery, xác nhận từng lớp ở ba vùng mix cũ, xử lý AA-24 và duyệt HG-1/2/3. Gói đăng cần URL Notebook công khai.


- **2026-12-14 · v2.41.** Đã bỏ hai frame chớp mặt tiền café trong mỗi lượt truyện, giữ nguyên nhịp và thoại. Bản duyệt đã giải mã và xác minh AAC. [Ảnh đối chiếu và số đo](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/README.md#bản-duyệt-v241--2026-12-14).

- **2026-12-14 · v2.40.** Đã sửa hai ô trích Notebook, kiểm độc lập, giải mã toàn tập và xác minh AAC trùng v2.39. Đã rà dấu vết các cue thay toàn timeline, sàng lọc lời phát theo 101 cửa sổ và chuẩn bị bản Notebook nhẹ cùng gói đăng. [Kết quả](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/README.md#bản-duyệt-v240--2026-12-14).
- **Còn mở.** Chốt đối chiếu lời/phạm vi AA-22/23 và nguồn ngoài vùng thay; hoàn thiện bảng shot đủ trường. Cần URL Notebook công khai và các duyệt phạm vi HG-1, HG-2, HG-3. QG-7 đang REVISE.


- **2026-12-14 · Bản duyệt v2.39.** Đã xuất 13:03,5 và giải mã đầy đủ sau khi tái dựng nền v2.37 từ v2.35. Hai lượt S04 và phố → gallery đã thay lớp âm thanh theo nguồn đã ghi, ghép Jessica ORI-06 và giữ 22,64 s đọc Summary trở lên. [Số đo và recipe](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/README.md).
- **Tiếp theo.** QG-7 tiếp tục REVISE. Kiểm AA-22/23 theo lời phát và rà nguồn cùng mối nối ngoài vùng đã thay. Phạm vi HG-1 bảy chương cần Owner xác nhận; HG-2/HG-3 chưa ký. Gói đăng nháp đã đồng bộ mốc chapter, còn thiếu URL Notebook công khai.

- **Last verified result (`2026-12-04`):**
  - Đã lưu đủ **`MF-11` (`MF-11_cafe-until-next-time.jpg`, `1024×576`, `516,143 B`)** và **`VO-L04` (`18.52s`, `-23.2 LUFS`)** kèm các clip cắt `T18..T25`, `R01..R05`, khóa **`VA-01..04` = 100% `🟢 CLEARED`** cho bản **Long `16:9` `4` Phases** (lưu ý minh bạch: ElevenLabs bỏ sót `1` câu dẫn Recall 3 *"So, what happened to my cozy night?"*, đã dùng sạch câu `T20` gốc của Cap *"What did you end up doing?"*).
  - Đã dựng & kiểm định hoàn tất **`pilot01_long_4phase_v1.mkv`** tại `build/` (`SHA256[:16]: 50e1434b20120ea7`, `152.0s = 2m32s`, `3,648` khung `1920×1080 @ 24 fps`, **`I = -14.8 LUFS`**, **`Peak = -1.7 dBFS`**, `SplitAttentionRule = 0 findings`) + `long_4phase_contact_sheet_v1.jpg` (`20/20` khung sạch) + `.srt`.
- **Unchecked criteria:**
  - Chờ Owner kiểm xem bản `.mkv` `4` Phase (`long`) trên điện thoại/máy tính, quyết định có cần gen bù `1` câu Gemma ở Recall 3 không, rồi chạy độc lập `QG-7 PASS` + chốt `HG-2` / `HG-3` & `08_FINAL_QC` + `Publish-Pack`.
  - Phần 2 (`short/en` `9:16`): chờ Owner gen `3` lượt thoại ở `short/en/05b`.
- **Blocker:** Chờ Owner xem `build/pilot01_long_4phase_v1.mkv` và xác nhận sang `QG-7 PASS` / `HG-2` / `HG-3` (hoặc gửi bổ sung thoại `short/en`).
- **Next action:** Sau khi Owner xem `pilot01_long_4phase_v1.mkv` (và quyết định câu Recall 3 nếu muốn), chạy phản biện độc lập `QG-7 PASS`, hoàn thiện `08_FINAL_QC` + `Publish-Pack`, xin Owner ký `HG-2`/`HG-3`, rồi dựng Phần 2 (`short/en`) bằng `timeline.json` nếu owner duyệt [PRO-013](../../../proposal/PRO-013.md) ([D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md): không dựng video mới bằng `scenes.json`).

- **Tái lập bản duyệt v2.35 (2026-12-14):** Đã đồng bộ `wip/amn15` với `main`. Đường dẫn file trong năm timeline nguồn đều tồn tại. Đã dựng và kiểm container/phụ đề cho VP-040, VP-041, VP-042 và VP-043 ở 1080p30. Hash AAC của bản v2.33 trùng hồ sơ v2.34. VP-032, Notebook 1080p và bản nền v2.34 đã dựng lại. Bản v2.35 đã ghép và qua QC của recipe. Tiếp theo: Owner xem và nghe bản duyệt ở tốc độ thật để quyết định QG-6, sau đó tiếp tục các cổng theo task. Recipe dùng `libx264` trên máy này, thay cho NVENC không khả dụng. File dựng lại là bản duyệt QG-6.

- **Bản duyệt v2.36 (2026-12-14):** Đã ghép khung lỗi Python vào hai lượt xem, kiểm các khung nối, hash luồng AAC và giải mã toàn tập thành công. Bản duyệt mới sẵn sàng để Owner xem và nghe ở tốc độ thật tại QG-6.

- **Bản duyệt v2.37 (2026-12-14):** Đã thay ba take Cap Owner chọn ở năm vị trí. Đã kiểm luồng hình trùng hash v2.36, bảy chapter và giải mã MP4. Chờ Owner nghe chuyển câu trong bản dựng ở QG-6.

- **Bàn giao phản biện tiền kỳ (2026-12-14):** Owner đồng ý chuyển sang QG-7 cho v2.37. Đã nhận diện lệch trạng thái ERR-L01/VA-04 giữa báo cáo cũ và sổ nguồn. Phiên sau pull `main` và review v2.37: đối chiếu âm thanh thực dùng, chuẩn bị frame và trang review đúng bản rồi chạy QG-7 độc lập. HG-2 và HG-3 chưa ký.

- **Kết quả QG-7 trên v2.37 (2026-12-14):**
  - **Last verified result:** Đã pull `main`, xác minh `pilot01-v237-1080p-review.mp4` (`775,50 s = 12:55,5`, `23.265` frames, `7` chapters, SHA-256 `d5ea61181eb24e4e198731a158f48156e9fc85c92bd561047a6943765ef27a61`, `-16,3 LUFS`, `LRA 9,3 LU`, True Peak `-1,9 dBFS`). Đã trích `30` khung hình + dựng [trang review QG-7](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-v237/review.html) và `contact-sheet-v237.jpg`. Đã chạy kiểm cơ học (`check_narration.py`, `strip_voice_tags.py`, `check_stock.py`, `craft_signals.py`) và hoàn tất phản biện độc lập 5 vai trong subagent riêng (`long/07_REVIEW_REPORT.md v3.0`: **`🟡 REVISE`**). Xác nhận thực chất `100%` âm thanh `v2.37` là ElevenLabs tự tạo/kho dự án (`0` tệp bên thứ ba).
  - **Unchecked criteria:** Đóng `2` lỗi `Major` doc-sync (`ERR-L01`: cập nhật `02_SOURCE_DOSSIER.md` §0/§1/§3/§4 từ `UNVERIFIED` sang `CLEARED` và bổ sung đủ audio `v2.15/v2.23/opening/shared` vào `06b` §1 & `asset-register-long-en.md`; `ERR-L04`: đồng bộ `04`, `05`, `05b`, `06` theo bản `7` chương `775,5 s` và `v2.37` Cap B-takes), rồi tái xác minh `QG-7 PASS`; sau đó trình Owner `HG-2` (+ kiểm `1×` trên điện thoại), sửa nhẹ `ERR-L05` (`TPL-06` mép trên) khi dựng bản cuối, hoàn thiện `08_FINAL_QC.md` + `Publish-Pack.md` + `HG-3`.
  - **Blocker:** `ERR-L01` & `ERR-L04` (đồng bộ hồ sơ) chặn `QG-7 PASS`; `HG-2`, `HG-3` và quyết định đăng công khai (`D-204`) chưa ký.
  - **Next action:** Đóng `ERR-L01` và `ERR-L04` trong `02`, `04`, `05`, `05b`, `06`, `06b`, `asset-register-long-en.md`, chạy lại kiểm định `QG-7 PASS` để trình Owner duyệt `HG-2`.


- **Sửa hồ sơ sau QG-7 (2026-12-14):** Đồng bộ mốc bảy chương v2.37, chỉ mục lời/cue, ba take B, khung kiểm, bảng âm thanh và mã SFX. Khớp sóng xác nhận nguồn VA-317..321 và rằng VA-763/ENV06-B có mặt trong bản review. **Còn mở:** chứng từ VA-763, danh mục stem ENV06-B, đối chiếu nguyên văn toàn audio và quyết định HG-1 phần mở rộng. Giữ QG-7 REVISE; HG-2/HG-3 chưa ký. Tiếp theo: khóa hai nguồn hoặc thay chúng bằng các cue đã xác minh, kiểm nguyên văn và mốc thoại, rồi tái kiểm độc lập.

- **Đối chiếu cue thoại v2.37:** Đã lập bảng waveform từ 108 take có cue; 101 vị trí khớp theo chương, năm điểm take B qua kiểm hẹp. Còn phân loại các take không khớp nguyên file, xác nhận lời thực phát, nguồn VA-763 và phần mix ENV06-B chưa kiểm.

- **Chuẩn bị phát hành (2026-12-14):** Đã soạn bản nháp nội dung YouTube và ba mẫu thumbnail, tạo ORI-06 Jessica qua MCP. Đã xuất proof v2.38 chỉ thay các cửa sổ nhạc cảnh bếp và âm đoạn gallery ở hai lượt xem. Còn kiểm nghe/số đo dư ở bản proof, canh đủ thời gian đọc khi tích hợp ORI-06, chốt URL Notebook và tái phản biện QG-7 trước HG-2. Không ghi nhận quyết định phát hành.

- **Proof v2.38b:** Bản thay âm thanh toàn tập canh lại từ PCM đã qua decode, hash hình trùng và giữ bảy chương. Bảy cửa sổ kiểm mỗi lượt cho thấy trung vị tín hiệu VA-763 giảm khoảng 95%; chưa đóng điều kiện nguồn bằng số này. Dùng v2.38b cho lượt kiểm tiếp, giữ ORI-06 Jessica riêng cho tới khi cân lại cửa sổ đọc Summary.
