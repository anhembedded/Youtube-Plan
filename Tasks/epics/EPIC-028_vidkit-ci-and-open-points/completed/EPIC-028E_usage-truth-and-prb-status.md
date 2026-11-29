# EPIC-028E — `USAGE` nói đúng hiện trạng và mỗi `PRB` của bản soát 2026-11 có trạng thái

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — phải đọc mã để biết một lỗi đã hết hay chưa.
**Readiness:** Ready — DoR-1..7 đủ.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢 — chỉ sửa tài liệu.
**Size:** M — 17 PRB.
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
- `tools/vidkit/docs/USAGE.md` mục *At a glance* (dòng 9 đến 12) còn ghi "chưa có bộ nhớ đệm nên mỗi lần dựng 72 giây mất khoảng 5 đến 6 phút", "Đã kiểm: Linux ... Windows và CI chưa chạy". Từ EPIC-021 có đệm chuyển động (`build/motion_cache`), EPIC-025 đo trên Windows (RTX 3060) và có `--quality preview`.
- `tools/vidkit/docs/reviews/2026-11_design-and-performance.md` §3 liệt kê `PRB-1` đến `PRB-17` (ngày 2026-11-17). Chưa ai ghi cái nào đã sửa.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người và AI đọc thông tin cũ ở đầu USAGE | Tài liệu không được cập nhật khi thêm tính năng | USAGE |
| PRB-2 | Không biết lỗi nào của bản soát còn | Không có bảng trạng thái | bản soát 2026-11 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/USAGE.md` | *At a glance* | Authoritative | `27711f60` |
| `tools/vidkit/docs/reviews/2026-11_design-and-performance.md` | §3 (PRB-1..17), §7 | Authoritative | 2026-11-17 |
| `Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025C_benchmark-and-review-pipeline.md` | bảng số đo | Authoritative | 2026-11-29 |
| `tools/vidkit/tests/module/architecture/test_traceability.py` | `KNOWN_DEFECTS` | Reference | `27711f60` |
| `git log --oneline -- tools/vidkit` | tìm commit sửa từng PRB | Reference | `27711f60` |

### 1.4 Scope
- **In-scope:** *At a glance* của USAGE; mục mới `## 8. Trạng thái các vấn đề (2026-11-xx)` cuối bản soát.
- **Out-of-scope:** sửa mã; phần còn lại của USAGE (EPIC-029 viết lại §4).
- **Invariants to preserve:** mỗi câu là sự thật có nguồn (commit, test, số đo có ngày) hay ghi "chưa rõ"; không tự đặt số đo mới.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng | Mỗi dòng mới của *At a glance* có nguồn | PRB-1 |
| CR-2 | Đủ | 17/17 PRB có một trạng thái: `Đã sửa`, `Còn`, `Chưa rõ` | PRB-2 |

## 3. Acceptance criteria
- [x] 1. *At a glance* ghi đúng: đệm chuyển động, `--quality preview` và số đo ngày 2026-11-29 (270,5 s lạnh, 57,1 s ấm, VP-022, Windows, RTX 3060), máy đã kiểm (Windows của owner; CI sau EPIC-028A). (CR-1)
- [x] 2. Bảng 17 PRB: ID, trạng thái, bằng chứng (tên test, commit hay `tệp:dòng`). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** sửa tại chỗ; bảng trạng thái thêm vào cuối bản soát, không sửa §3 cũ.
- **Rationale:** bản soát là hồ sơ có ngày; trạng thái là phần thêm.
- **Decision / authority reference:** quy tắc tài liệu (mọi câu là Fact có nguồn, Assumption hay Open).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | USAGE *At a glance* | Viết lại các dòng "Đã kiểm" và "Giới hạn" theo AC 1; dẫn EPIC-025C cho số đo; bỏ câu "chưa có bộ nhớ đệm" | Đúng hiện trạng |
| 2 | Bản soát §3 | Với mỗi PRB: đọc "Bằng chứng" (tệp và dòng nó nêu), mở mã hiện tại ở chỗ đó; tìm test có tên liên quan (`grep -rn "<từ khóa>" tools/vidkit/tests`) và commit (`git log --oneline -S "<tên hàm>" -- tools/vidkit`) | Kết luận từng PRB |
| 3 | Cuối bản soát | Thêm `## 8. Trạng thái các vấn đề (<ngày làm>)`: bảng `PRB` · `Trạng thái` · `Bằng chứng`; `Chưa rõ` khi không chứng minh được, kèm lý do | 17 hàng |
| 4 | Repo | `python .github/scripts/check_docs.py --diff` | 0 phát hiện |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một PRB cần chạy máy có GPU hay OpenCV mới biết: ghi `Chưa rõ — cần đo trên <máy>`.
- **Stop conditions:** thấy một PRB còn và gây sai kết quả video: ghi vào Notes, báo Planner để lập task, không sửa mã ở đây.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/USAGE.md` | *At a glance* đúng |
| `tools/vidkit/docs/reviews/2026-11_design-and-performance.md` | §8 mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc *At a glance*; `grep -n "chưa có bộ nhớ đệm" tools/vidkit/docs/USAGE.md` | Không còn câu cũ; mỗi số có nguồn | `Select-String` 0 dòng; đã ghi `270,5 s` lạnh, `57,1 s` ấm từ `EPIC-025C` | Pass |
| 2 | `python -c "import re,io;t=io.open('tools/vidkit/docs/reviews/2026-11_design-and-performance.md',encoding='utf-8').read();print(len(re.findall(r'^. PRB-', t.split('## 8.')[1], re.M)))"` | `17` | In ra `17` (`14` Đã sửa, `3` Còn: `PRB-8`, `PRB-11`, `PRB-17`) | Pass |

- **Independent review:** Not required (tài liệu, không mã).

## Notes (written when done)
- Đã cập nhật `tools/vidkit/docs/USAGE.md` (*At a glance*) và thêm `## 8. Trạng thái các vấn đề (2026-11-29)` cuối `tools/vidkit/docs/reviews/2026-11_design-and-performance.md`.
