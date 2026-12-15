# EPIC-050A — Kiểm hình trước khi dựng: trùng, thiếu, chưa đăng ký, thiếu chú thích hình AI

**Status:** ✅ Done (2026-12-15)
**Task type:** Execution
**Reasoning demand:** Medium — quy tắc rõ nhưng phải khớp với cách vidkit đọc bố cục
**Readiness:** Ready — DoR-1..7 đã điền khi đóng việc
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — kiểm quá chặt có thể chặn video hợp lệ
**Size:** M
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Ở video Aladdin của AMN-16, owner thấy hình trùng và thiếu sau khi xem bản dựng; máy chỉ báo thiếu mục đăng ký tài sản. Cần kiểm trước khi dựng và báo ngay (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cùng một hình xuất hiện ở nhiều cảnh mà không ai chủ ý | Không có quy tắc kiểm trùng trong bước dựng | `AC2` |
| PRB-2 | Cảnh không có hình đúng nội dung và bị thay hình tạm | Không so danh sách cảnh của kịch bản với hình đã dùng | `AC2` |
| PRB-3 | Hình AI thiếu chú thích "Minh họa do AI vẽ" | Chú thích viết tay, không kiểm | `AC2` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-023](../../../proposal/PRO-023.md) | §4, kiểm tự động số 3 | Authoritative | chấp nhận một phần ở [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md), 2026-12-15 |
| [D-226](../../../../Docs/Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md) | chú thích "Minh họa do AI vẽ" trên màn hình | Authoritative | 2026-12-15 |
| [timeline_assets.py](../../../../tools/vidkit/vidkit/project/impl/timeline_assets.py) | `registered_files`, `unregistered` | Reference | kiểm "chưa đăng ký" đã có, giữ nguyên |
| [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md) | toàn bộ | Authoritative | D-067, D-069, D-072 |

### 1.4 Scope
- **In-scope:** mô hình `PictureFinding`, hợp đồng `PictureUseChecker`, bản `RegisterPictureUseChecker`, lệnh `video-pictures`, kiểm thử, `VK-182`, `docs/modules/project.md` §16, USAGE.
- **Out-of-scope:** nối vào `video-make` (chạy riêng); so danh sách cảnh của kịch bản với hình (EPIC-050D); kiểm chất lượng hình.
- **Invariants to preserve:** tối đa 400 dòng mỗi tệp, 40 dòng mỗi hàm; lớp trừu tượng trong `contracts/`, bản cài trong `impl/`; `video-timeline` không đổi; cảnh báo không làm hỏng lệnh, chỉ lỗi mới trả mã 1.

## 3. Acceptance criteria
- [x] 1. `AC2`: kiểm báo hình dùng lặp quá số lần cho phép của một ngách (số lần đặt trong gói ngách) và nêu cảnh nào.
- [x] 2. `AC2`: kiểm báo hình đã đăng ký mà không clip nào dùng (cảnh báo); hình chưa đăng ký vẫn do `video-timeline` chặn như trước. So danh sách cảnh của kịch bản với hình chuyển sang [EPIC-050D](../incomplete/EPIC-050D_generate-voice-lines-publish-pack-image-plan.md), vì kịch bản chưa có danh sách cảnh có cấu trúc.
- [x] 3. `AC2`: kiểm báo mọi hình AI (theo dòng đăng ký) thiếu dòng chú thích trên màn hình.
- [x] 4. Có kiểm thử đơn vị cho từng kiểm trên bố cục của video Aladdin (`AC2`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** một bộ kiểm riêng đọc `timeline.json` và dòng đăng ký, ba luật `PU-1..PU-3`, giới hạn lặp mặc định 1 và đổi được bằng `--max-repeat`.
- **Rationale:** không đụng mô hình timeline (luật `TL-nn` không do ngách bật tắt); hình AI nhận ra từ dòng đăng ký nên không cần khóa mới trong tệp; lặp có chủ ý vẫn làm được.
- **Decision / authority reference:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md) (PRO-023 §4)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `vidkit/project/models/picture_finding.py`, `contracts/picture_use_checker.py` | khai báo mô hình và hợp đồng | giao diện trừu tượng |
| 2 | `vidkit/project/impl/register_picture_use_checker.py` | cài `PU-1`, `PU-2`, `PU-3` | báo đúng ba loại |
| 3 | `vidkit/project/impl/video_pictures_cli.py`, `cli.py` | lệnh `video-pictures [--max-repeat N]` | mã thoát 1 khi có lỗi |
| 4 | `tests/unit/project/test_picture_use_checker.py`, `tests/module/project/test_pictures_command.py` | 7 kiểm thử | cả 7 qua |
| 5 | `docs/SPEC.md`, `docs/modules/project.md`, `docs/USAGE.md`, hướng dẫn use-vidkit | `VK-182` và hướng dẫn | tài liệu khớp mã |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** dự án thiếu `inputs.timeline` hoặc `inputs.register` thì báo lỗi nêu tệp và cách sửa, không kiểm.
- **Stop conditions:** kiểm báo lỗi trên một video đã duyệt và hợp lệ (báo nhầm); cần thêm gói ngoài; cần đổi mô hình timeline.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/` | mô hình, hợp đồng, bộ kiểm, lệnh `video-pictures` |
| `tools/vidkit/tests/` | 7 kiểm thử |
| `tools/vidkit/docs/`, hướng dẫn use-vidkit | `VK-182`, thiết kế, hướng dẫn |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -X utf8 -m unittest tests.unit.project.test_picture_use_checker` (từ `tools/vidkit`) | lặp quá giới hạn báo `PU-1` kèm các clip; nâng giới hạn thì hết | 2026-12-15: OK | Pass |
| 2 | `python -X utf8 -m vidkit video-pictures <dự án Aladdin>` | 0 lỗi, hai cảnh báo `PU-2` (VA-01, VA-03 bỏ có chủ ý) | 2026-12-15: đúng như vậy | Pass |
| 3 | `python -X utf8 -m unittest tests.unit.project.test_picture_use_checker` | hình AI không chú thích báo `PU-3`, có chú thích thì qua | 2026-12-15: OK | Pass |
| 4 | `python -X utf8 -m unittest tests.unit.project.test_picture_use_checker tests.module.project.test_pictures_command` | 7 kiểm thử qua, gồm `test_regression_aladdin_repeated_picture_is_reported_with_its_clips`; chạy lệnh trên bố cục Aladdin thật với `--max-repeat 0` báo 11 hình | 2026-12-15: OK | Pass |

- **Independent review:** Not required — rà soát độc lập đang tạm dừng (D-041); kết quả là phép đo của người thực hiện, không phải xác nhận độc lập.

## Notes (written when done)
Làm xong 2026-12-15. Phạm vi nhỏ hơn bản nháp: chưa so danh sách cảnh của kịch bản với hình (kịch bản chưa có danh sách cảnh có cấu trúc, chuyển sang 050D), và lệnh chạy riêng, chưa nối vào `video-make`. Chưa thử trên video nào ngoài Aladdin. Nhận ra hình AI dựa vào chữ trong cột nguồn của dòng đăng ký: ngách khác viết khác thì không bị bắt.
