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
- **Last verified result (`2026-12-03`):** Đã khởi tạo `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/` (*When Weekend Plans Fall Through*, `CK-01..CK-05`), hoàn tất `QG-1..QG-6` (`HG-1` duyệt bởi Owner, `PACKAGING-LOCKED`, `10` prompt *Master Frame*, `3` block ElevenLabs `CH-6`, bảng Foley `SFX-01..07` + `BGM-01`), và đồng bộ lên `main`.
- **Unchecked criteria:**
  - AC 2–3: chưa chạy `QG-7` (`07_REVIEW_REPORT.md`), chưa tải file Foley SFX `CC0` (`VA-04`) và chưa có audio/Master Frames thật từ Owner để dựng `.mkv`, `Publish-Pack.md`, `Results.md`.
- **Blocker:** Chờ Owner gen `3` block thoại ElevenLabs (`05b`), gen `10` Master Frames (`06`), và khóa tệp Foley SFX `CC0` (`06b` / `VA-04`) trước `HG-2`.
- **Next action:** Chạy phản biện độc lập 5 vai (`review-preproduction`, `QG-7`) cho `long/` và `short/`, rồi thu gom asset để qua `HG-2` và dựng `.mkv` bằng `vidkit.comic`.

- **Kiểm tra bổ sung (2026-12-14):** Worktree `wip/amn15`: bản dài chưa có project vidkit, frame preview từng shot hay file media trong thư mục video; `07_REVIEW_REPORT.md` vẫn là mẫu Draft, `QG-7` và `HG-2` Pending. `video-doctor` báo thiếu Pillow raqm; `video-next` báo không tìm thấy project. `craft_signals.py` không nhận diện shot; `check_narration.py` lỗi mã hóa console Windows, chưa có kết quả hoàn chỉnh.
- **Hành động tiếp theo:** Bổ sung preview cho từng shot và trang review ở Tầng 6; chạy phản biện QG-7 độc lập, xử lý lỗi rồi trình owner HG-2. Sau đó thu voice và asset theo kế hoạch đã duyệt, xử lý môi trường vidkit và dựng. Không coi các bước chưa thực hiện là đã đạt.

- **Đính chính (2026-12-14):** Kiểm tra trên đây chỉ áp dụng worktree `wip/amn15` cũ, không phản ánh checkout `main`: ở đó đã có các project `VP-026..VP-043`, nhiều asset và các bản dựng/xem thử. Không dùng ghi chú trước làm kết luận rằng toàn dự án thiếu project, hình hoặc voice. Cần đối chiếu trạng thái mới nhất trên `main` trước khi đồng bộ worktree và dựng tiếp.

- **Dựng lại v2.35 (2026-12-14):** Checkout `main` có recipe và media nguồn, nhưng chưa tìm thấy bản nền v2.34 1080p hay ba render VP-032/040/041; video-check VP-042 báo lỗi register. Đã nạp DLL `libraqm` sẵn có và `video-doctor` PASS; recipe ghép dùng NVENC không chạy trên máy thiếu NVIDIA. Đã hỏi owner vị trí bản v2.34 hoặc v2.35. Tiếp theo: nhận đúng file nền, kiểm hash/đầu vào, xử lý kiểm tra project và encoder, rồi dựng theo recipe và kiểm bản xuất.
