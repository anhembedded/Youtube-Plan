# EPIC-025C — Benchmark trên `VP-022_en` và rà soát độc lập `D-070` cho `EPIC-025`

**Status:** 🔴 Blocked (2026-11-29) — rà xong hai vòng, kết quả FAIL vì tiêu chí cần owner quyết
**Task type:** Review
**Reasoning demand:** High — Đo thời gian, peak RAM và chất lượng thị giác thực tế trên `VP-022_en`, đối chiếu pixel bản `final` không đổi và rà soát độc lập `D-070` toàn bộ thay đổi trong `vidkit`.
**Readiness:** Blocked — owner quyết: 16 golden đỏ và 6 liên kết hỏng, tiêu chí 2 và 3 viết lại của `EPIC-025B`, mục tiêu 1080p đã bỏ, `D-176` (gồm việc `final` có nên mặc định `angle`).
**Source:** [EPIC-025](../README.md) & [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).
**Risk:** 🟡 — Cần chứng minh thực tế trên dự án 8m10s (`VP-022_en`), tránh nhận định bằng ước lượng.
**Size:** S — Chạy benchmark thật `preview` vs `final`, kiểm tra peak RAM, rà mã độc lập, ký `PASS`/`FAIL`.
**Epic:** [EPIC-025](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [EPIC-025B](../completed/EPIC-025B_implement-preview-gpu-and-lint-upgrades.md).

---

## 1. Context and problem

### 1.1 Context
Mọi cải tiến hiệu năng của `vidkit` đều phải được chứng minh bằng số đo thật trên dự án có thật (`VP-022_en` — `490 s`, `14.702` khung ở `30 fps`, `24` clip Remotion) và kiểm tra bảo toàn chất lượng `final` (`D-134`, `D-146`).

### 1.2 Core problems
Xác nhận `preview` (`480p @ 10 fps`) chạy nhanh, đúng tiếng–hình, không đè manifest chính, peak RAM ổn định và `final` không sai lệch chất lượng.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025A_design-preview-profile-and-gpu-pipeline.md` | Hợp đồng `VK-94..97` | Authoritative | Khóa ở A |
| `Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025B_implement-preview-gpu-and-lint-upgrades.md` | Danh sách tệp & kết quả từ B | Reference | Khóa ở B |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/produce/VP-022_en/project.json` | Dự án đối chứng 8m10s | Reference | Hiện hành (`VP-022_en`) |

### 1.4 Scope
- **In-scope:** Đọc kiểm độc lập toàn bộ diff của `EPIC-025B`, chạy benchmark `--quality preview` (`480p @ 10 fps`) trên `VP-022_en` (đo thời gian tổng, thời gian render/khung, peak RAM), xác nhận `build-manifest.json` chính và `.mp4` `1080p` vẫn nguyên vẹn, kiểm `python tools/vidkit/run_tests.py` đầy đủ, ký kết quả `PASS`/`FAIL`.
- **Out-of-scope:** Không chỉnh sửa kịch bản hoặc tài sản sáng tạo của `VP-022_en`.
- **Invariants to preserve:** Không chấp nhận ước lượng thời gian/RAM — mọi số liệu phải lấy trực tiếp từ log chạy máy thật.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Số đo benchmark thật trên `VP-022_en` | Ghi đủ thời gian `--quality preview`, peak RAM khi chạy cache lạnh/ấm, `AU-1..AU-5` PASS | Hiệu năng thực tế |
| CR-2 | Độc lập kiến trúc & bảo toàn `final` | 4 tầng test `vidkit` PASS; rà soát `D-070` `PASS`; `.mp4` `1080p` gốc & manifest chính không bị ghi đè | An toàn hệ thống |

## 3. Acceptance criteria
- [ ] 1. Biên bản rà soát độc lập `D-070` đạt `PASS`, xác nhận toàn bộ thay đổi ở `B` giữ vững `VK-40..50` (`AC3`, `D-069`).
- [ ] 2. Kết quả chạy `--quality preview` trên `VP-022_en` được đo trực tiếp, nhanh vượt trội so với `1.737 s`, đúng độ dài và âm thanh, không đụng file `final` (`O2`, `C3`).
- [ ] 3. Bộ test `vidkit` đầy đủ và `check_docs.py` đều xanh (`AC3`, `D-070`).

## 4. Approach
Chờ `EPIC-025B` hoàn tất, tiến hành rà mã và chạy benchmark đối chứng trên `VP-022_en`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/epics/EPIC-025_.../completed/EPIC-025C_*.md` | Biên bản rà soát `D-070` kèm bảng số đo benchmark `VP-022_en` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 1) | Đạt, ký `PASS` | Biên bản bên dưới | Pass |
| 2 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 2) | Đạt, ký `PASS` | Biên bản bên dưới | Pass |
| 3 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 3) | Đạt, ký `PASS` | Biên bản bên dưới | Fail |

- **Independent review:** chính tác vụ này; người rà không phải người cài đặt (D-070). Đã chạy hai vòng, xem biên bản.

## Biên bản rà soát độc lập `D-070` và đo (2026-11-29, hai vòng)
Người rà là một tác nhân có ngữ cảnh riêng, cùng loại model: độc lập về ngữ cảnh, không độc lập về model (code rules 7.2).

| Tiêu chí | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| 1. `D-070`, `VK-40..50` | PASS (vòng 2) | Không còn lỗi chặn; test hồi quy bắt được lỗi dọn đệm cũ |
| 2. `preview` đo thật, nhanh hơn nhiều, đúng độ dài và tiếng, không đụng bản chính | PASS | Bảng dưới |
| 3. Bộ test và `check_docs.py` xanh | NOT MET như chữ | 16 golden đỏ và 6 liên kết hỏng, đều có sẵn |

| `VP-022_en` `--quality preview`, RTX 3060, RAM 15,37 GiB, mỗi loại một lần | Đệm lạnh | Đệm ấm |
| :--- | :--- | :--- |
| `video-build total` | 270,5 s | 57,1 s |
| Pha chuyển động (28 chuỗi) | 203,7 s | 1,5 s |
| Dựng khung và mã hóa (4.901 khung) | 44,3 s | 35,0 s |
| So với 1.737 s (1080p ghi trong epic) | nhanh 6,4 lần | nhanh 30 lần |
| RAM toàn máy đỉnh (nền trước khi chạy, GiB) | 87,8% (8,0) | 85,8% (9,1) |
| Tổng bộ nhớ tiến trình của lần dựng, working set / private (GiB) | 4,08 / 5,25 | 4,12 / 5,28 |

`ffprobe`: 854×480, 10 fps, 4.901 khung, 490,1 s, tiếng AAC 490,1 s. Tệp giả của bản chính và `build-manifest.json` không đổi byte sau `video-build` và `video-scene`.
`final`: 532 khung lấy mẫu ghép bằng mã cũ và mã mới không khác pixel nào; cầu nối mới với `--gl null` cho một khung mỗi thành phần trùng chuỗi cũ. **Chưa dựng lại cả bản 1080p.**

**Vòng 1 (FAIL):** `video-make --quality preview` ghi lại phụ đề đầu vào; dọn đệm có thể xóa chuỗi của lần dựng khác; khung `null` lưu dưới khóa `angle`; 17/18 đột biến sống sót; số liệu điểm ảnh của `D-176` không tái lập. Đã sửa.
**Vòng 2:** các lỗi trên đã sửa; 33/40 đột biến bị bắt. Sau vòng 2 thêm test cho việc gắn đệm vào video và khóa trùng của lint, **chưa được rà lại**.
**Còn mở:** không có test hợp đồng cho `MotionCache` (hai cài đặt); đường lùi GL thử lại backend hỏng ở mỗi lần dựng; chuỗi dùng quá một giờ trước vẫn có thể bị lần dựng khác dọn.

## Resume
- Last verified: hai vòng rà ngày 2026-11-29; Sau các sửa ngày 2026-11-29: unit 305 OK, module 678 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa.
- Unchecked: tiêu chí 3.
- Blocker: owner quyết: 16 golden đỏ và 6 liên kết hỏng, tiêu chí 2 và 3 viết lại của `EPIC-025B`, mục tiêu 1080p đã bỏ, `D-176` (gồm việc `final` có nên mặc định `angle`).
- Next action: owner trả lời; ghi quyết định, đánh dấu tiêu chí và đóng tác vụ.
