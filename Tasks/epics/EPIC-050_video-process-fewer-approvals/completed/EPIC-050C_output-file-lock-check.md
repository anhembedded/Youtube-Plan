# EPIC-050C — Báo sớm khi tệp xuất đang bị chương trình khác mở

**Status:** ✅ Done (2026-12-15)
**Task type:** Execution
**Reasoning demand:** Low — một kiểm trước khi ghi
**Readiness:** Ready — DoR-1..7 đã điền; mã làm trước theo yêu cầu của chủ kênh, hợp đồng bổ sung khi đóng
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟢 — kiểm sai có thể chặn nhầm
**Size:** S
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Lệnh dựng báo lỗi `WinError 32` sau khi đã chạy hơn một phút khi tệp `.mkv` đang mở trong trình phát, và đã xóa manifest cũ (hai lần ở video Aladdin). Cần báo ngay từ đầu lệnh (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi chỉ lộ sau khi dựng xong phần nặng | Kiểm quyền ghi tệp xuất không có ở đầu lệnh | `AC2` |
| PRB-2 | Manifest cũ bị xóa trước khi lỗi lộ ra | Thứ tự bước ghi | `AC2` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-023](../../../proposal/PRO-023.md) | §4, kiểm tự động số 2 | Authoritative | chấp nhận một phần ở [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md), 2026-12-15 |
| [video_make_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_make_cli.py) | `StandardMakeCommand.run`, `run_video_make` | Authoritative | trước thay đổi: không kiểm tệp xuất; lỗi `WinError 32` đã gặp 2 lần ở video Aladdin |
| [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md) | toàn bộ | Authoritative | D-067, D-069, D-072 |

### 1.4 Scope
- **In-scope:** hợp đồng `OutputWriteProbe`, bản `FileOutputWriteProbe`, nối vào `StandardMakeCommand`/`run_video_make`, kiểm thử, SPEC `VK-180`, `docs/modules/project.md` §15.
- **Out-of-scope:** kiểm các tệp khác (hình, giọng); khóa tệp trên hệ điều hành khác Windows (chỉ kiểm bằng đổi tên, chạy được ở mọi nơi nhưng chưa thử ngoài Windows).
- **Invariants to preserve:** mỗi tệp tối đa 400 dòng, mỗi hàm 40 dòng; lớp trừu tượng trong `contracts/`, bản cài trong `impl/`; lỗi là `VidkitError` nêu tên tệp và cách sửa; chế độ `--estimate` không đổi; manifest cũ giữ nguyên khi lỗi.

## 3. Acceptance criteria
- [x] 1. `AC2`: `video-make` kiểm ngay ở đầu lệnh việc ghi được vào tệp xuất; nếu không, thoát với thông báo nêu tên tệp và việc phải làm (đóng trình phát).
- [x] 2. `AC2`: khi lỗi xảy ra, manifest cũ vẫn còn nguyên.
- [x] 3. Có kiểm thử đơn vị cho trường hợp tệp bị khóa (`AC2`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** thử đổi tên tệp xuất sang `<tên>.vidkit-lockcheck` rồi đổi lại, ngay sau `--estimate` và trước bước 2 của `video-make`.
- **Rationale:** đổi tên bị Windows từ chối đúng khi chương trình khác đang mở tệp, không cần thư viện mới, không ghi nội dung; chạy trước bước 2 nên manifest cũ chưa bị xóa.
- **Decision / authority reference:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md) (PRO-023 §4)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `vidkit/project/contracts/output_write_probe.py` | khai báo `OutputWriteProbe.check(path)` | hợp đồng trừu tượng |
| 2 | `vidkit/project/impl/file_output_write_probe.py` | cài `FileOutputWriteProbe` bằng đổi tên đi và về | tệp bị giữ ném `VidkitError(file, fix)` |
| 3 | `vidkit/project/impl/video_make_cli.py` | thêm `output_probe` vào `StandardMakeCommand`, gọi trước bước 2, truyền bản thật ở `run_video_make` | mã thoát 1, chưa dựng, manifest còn |
| 4 | `tests/unit/project/test_output_write_probe.py`, `tests/module/project/test_output_lock.py` | thêm 5 kiểm thử, gồm ca khóa thật trên Windows | cả 5 qua |
| 5 | `docs/SPEC.md`, `docs/modules/project.md`, `.agents/skills/use-vidkit/SKILL.md` | thêm `VK-180`, §15 và một dòng hướng dẫn | tài liệu khớp mã |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu đổi tên lại thất bại, báo lỗi yêu cầu đổi tên tay về tên cũ, không xóa tệp.
- **Stop conditions:** kiểm này chặn nhầm một dựng hợp lệ (tệp không bị giữ); bản thử cần quyền ghi thư mục mà dự án không có; cần thêm gói ngoài.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/` (contracts, impl, `__init__`) | `OutputWriteProbe`, `FileOutputWriteProbe`, nối vào `video-make` |
| `tools/vidkit/tests/` | 5 kiểm thử |
| `tools/vidkit/docs/`, hướng dẫn use-vidkit | `VK-180`, thiết kế, hướng dẫn |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -X utf8 -m unittest tests.module.project.test_output_lock` (từ `tools/vidkit`) | khóa thì mã thoát 1, chưa dựng; `--estimate` không kiểm | 2026-12-15: OK | Pass |
| 2 | `python -X utf8 -m unittest tests.module.project.test_output_lock` | manifest cũ còn nguyên khi lỗi | 2026-12-15: OK | Pass |
| 3 | `python -X utf8 -m unittest tests.unit.project.test_output_write_probe` | gồm `test_regression_file_open_in_a_player_is_reported_with_its_name_and_fix` | 2026-12-15: OK (ca khóa thật trên Windows) | Pass |

- **Independent review:** Not required — rà soát độc lập đang tạm dừng (D-041); kết quả là phép đo của người thực hiện, không phải xác nhận độc lập.

## Notes (written when done)
Làm xong 2026-12-15, commit `fb5fae5d`. Chưa chạy `video-make` thật với trình phát đang mở, nên chưa thấy thông báo trên màn hình; ca khóa thật trên Windows đã qua ở mức kiểm thử đơn vị. Nhóm test `project` có 1 lỗi có sẵn (`test_paths_are_resolved_against_the_file_and_the_repo_root`, đường dẫn dạng ngắn 8.3 của Windows), không liên quan.
