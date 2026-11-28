# EPIC-025C — Benchmark trên `VP-022_en` và rà soát độc lập `D-070` cho `EPIC-025`

**Status:** 🔵 Ready (2026-11-29) — chờ người rà độc lập
**Task type:** Review
**Reasoning demand:** High — Đo thời gian, peak RAM và chất lượng thị giác thực tế trên `VP-022_en`, đối chiếu pixel bản `final` không đổi và rà soát độc lập `D-070` toàn bộ thay đổi trong `vidkit`.
**Readiness:** Ready — `B` xong; đầu vào là diff của commit cài đặt, `VK-93..97`, D-175, D-176 và ghi chú đo của `B`.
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
| 1 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 1) | Đạt, ký `PASS` | Not done | Not done |
| 2 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 2) | Đạt, ký `PASS` | Not done | Not done |
| 3 | Đọc kiểm mã `B` + chạy `vidkit video-build VP-022_en --quality preview` + `run_tests.py` (tiêu chí 3) | Đạt, ký `PASS` | Not done | Not done |

- **Independent review:** chính tác vụ này; người rà không phải người cài đặt (D-070). Chưa chạy.

## Notes (written when done)
Chưa thực hiện — chờ hoàn thành `EPIC-025B`.

## Resume
- Last verified: `B` xong ngày 2026-11-29, kết quả và giới hạn ở ghi chú của `B`.
- Unchecked: cả ba tiêu chí.
- Blocker: cần một người rà có ngữ cảnh riêng (D-070); người cài đặt không tự ký.
- Next action: chạy rà độc lập khi owner cho phép mở tác nhân hoặc phiên riêng.
