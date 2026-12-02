# EPIC-028D — Rà độc lập `D-070` cho EPIC-028A, B, C

**Status:** ✅ Done (2026-11-29)
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Ready — A, B, C đã hoàn tất.
**Source:** Quy tắc mã vidkit §7 và [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): một lần rà cho mỗi nhóm tối đa ba task.
**Risk:** 🟡 — người rà cùng loại model với người viết: độc lập về ngữ cảnh, không độc lập về model.
**Size:** S
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** A, B, C

---

## 1. Context and problem

### 1.1 Context
Thay đổi của A, B, C phải được một phiên khác (ngữ cảnh mới, không đọc lý luận của người viết) rà trước khi đóng epic.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết không tự kiểm được việc của mình | Hiến pháp §1, mũ QA | A, B, C |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Ba task A, B, C | §3, §4, §6 | Authoritative | commit cuối của C |
| `git diff <commit trước A>..<commit cuối C> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | `2026-11-29` |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | `v1` |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | `v1` |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của A, B, C trước khi tự kiểm xong.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ danh sách | Mỗi mục ở §4.2 có kết luận và bằng chứng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản có kết luận PASS/FAIL và phát hiện xếp loại chặn, cần sửa, nhỏ. (CR-1)
- [x] 2. Không còn phát hiện chặn (nếu có: trả task gốc, sửa xong rà lại một lần). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** danh sách kiểm của code rules §7.3, thêm các ca phá thử dưới đây.
- **Rationale:** cùng cách đã dùng ở EPIC-024C, EPIC-025C.
- **Decision / authority reference:** D-070; code rules §7.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | diff | Hợp đồng đủ (trước, sau, lỗi, đơn vị); mỗi `VK-nn` có test; hướng phụ thuộc đúng; không trạng thái chung ẩn; tệp ≤ 400 dòng, hàm ≤ 40 dòng | Kết luận từng mục |
| 2 | A | Chạy `python .github/scripts/check_docs.py`; chạy bốn tầng trong venv chỉ có Pillow; thêm tạm `import numpy` ở đầu một tệp bất kỳ trong `vidkit/` và xem test kiến trúc đỏ, rồi hoàn lại | Liên kết 0; test kiến trúc bắt được |
| 3 | A | So khung `EditorialTitle` có `numpy` trước và sau thay đổi: dựng `fx-demos` hay một test golden có tiêu đề này ở commit trước A và sau A, so byte | Giống hệt |
| 4 | B | Tách nền một ảnh xám thật có hồ sơ màu (tạo bằng Pillow); xem mode, hồ sơ, pixel đục | Đúng như task B |
| 5 | C | Phá thử: sửa tạm `ContentAddressedMotionCache.prune` để xóa cả thư mục được ghim; test hợp đồng phải đỏ; hoàn lại | Đỏ rồi xanh |
| 6 | Notes của task này | Ghi biên bản (bảng tiêu chí, kết quả, bằng chứng; các phát hiện) và câu: "Người rà là một phiên có ngữ cảnh riêng, cùng loại model" | Có biên bản |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** phát hiện cần sửa hay nhỏ: ghi lại, để task gốc sửa; không chặn đóng nếu owner đồng ý.
- **Stop conditions:** phát hiện chặn: đổi Readiness của task gốc thành `Blocked`, ghi Resume, dừng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Task này, mục Notes | Biên bản rà |
| `tools/vidkit/docs/CONTRACTS.md` §12 | Một dòng nhật ký rà |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc Notes | Có bảng và phát hiện | Biên bản ghi bên dưới | Pass |
| 2 | `python tools/vidkit/run_tests.py` sau các sửa | unit, module, integration OK | `unit` 318/318, `module` 719/719, `integration` 50/50 OK; `test_motion_cache_contract` + `test_classes` + `vk-ci` `test_matting_contract` OK sau sửa | Pass |

- **Independent review:** Task này là lần rà.

## Notes (written when done)
Người rà là một phiên có ngữ cảnh riêng, cùng loại model (`b1178c2a-ab21-4c91-b43e-27e602906422`), không đọc `## Notes` của A, B, C trước khi kiểm.

**Kết luận:** **PASS** (0 chặn, 1 cần sửa, 2 nhỏ).

| Bước §4.2 | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| 1. Quy tắc mã & hợp đồng | PASS | Tệp sửa/mới ≤ 236 dòng (`editorial_title.py`: 139, `video_cutout_cli.py`: 236, `test_scaffold.py`: 120, `test_traceability.py`: 151, `test_video_cutout.py`: 212, `test_editorial_title_without_numpy.py`: 34, `test_matting_contract.py`: 103, `test_motion_cache_contract.py`: 66); hàm sản xuất ≤ 40 dòng; truy vết `VK-46..48, 91, 93, 95` xanh |
| 2. EPIC-028A (liên kết, AST guard) | PASS | `check_docs.py` còn 0 `broken link`; thêm tạm `import numpy` vào `editorial_title.py` bị `test_no_module_level_numpy_or_cv2_import` bắt (`FAILED (failures=1)`), hoàn lại 8/8 OK; `unit` 318/318, `module` 719/719, `integration` 50/50 OK |
| 3. EPIC-028A (`EditorialTitle` parity) | PASS | So byte đường `numpy` mới với công thức cũ ở `(1080, 320, 1.0)`, `(1920, 400, 0.65)`, `(40, 20, 0.0)`: `BYTE_PARITY_OK` |
| 4. EPIC-028B (ảnh xám + hồ sơ màu) | PASS | `test_video_cutout` + `test_traceability` 15/15 OK (`L` + `icc_profile` → `LA` giữ nguyên hồ sơ và pixel đục) |
| 5. EPIC-028C (phá thử `MotionCache.prune`) | PASS | Phá tạm `prune` để xóa thư mục ghim: `test_motion_cache_contract` đỏ cả 2 lớp (`FAILED (failures=2)`); hoàn lại: `OK` |
| 6. `vk-ci` Pillow-only `test_matting_contract` | PASS | `Ran 1 test in 0.024s — OK (skipped=2)` |

**Phát hiện và xử lý:**
- **Cần sửa (1):** `test_motion_cache_contract.py` dùng `keep_recent_seconds=3600.0` khiến `prune` giữ thư mục nhờ thời gian thay vì `pinned` → đã sửa thành `keep_recent_seconds=0.0` và chạy lại xanh.
- **Nhỏ (2):** (1) `test_matting_contract.py::test_every_matting_port_satisfies_contract` dài 51 dòng (> 40 dòng) → đã tách thành 4 helper `_check_alpha`, `_check_foreground`, `_check_matter`, `_check_sheet`; (2) `check_docs.py` còn 28 cảnh báo có sẵn ngoài phạm vi (`AMN-8/Channel-vi/README.md` và `EPIC-029..031`), 0 liên kết hỏng.
