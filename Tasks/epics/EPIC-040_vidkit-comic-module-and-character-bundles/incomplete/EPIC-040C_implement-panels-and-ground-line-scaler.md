# EPIC-040C — Cài đặt `vidkit.comic` phần `panels/` (chia khung đa giác, vượt viền khung) và `GroundLineScaler` cân chiều cao mặt đất chung (`VK-156`, `VK-157`)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Cài đặt hình học mặt nạ khung đa giác giữ kênh alpha, cơ chế lớp vượt viền khung (*Panel Breaking*) và phép chiếu chiều cao chân trần `cm` + giày lên mặt đất chung
**Readiness:** Draft — chờ hoàn tất thiết kế ở [EPIC-040A](EPIC-040A_design-comic-module-and-character-bundles.md) và rà độc lập ở [EPIC-040B](EPIC-040B_review-comic-module-design.md)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Lỗi làm mất kênh alpha ở ranh giới ô chéo hoặc sai công thức mặt đất chung sẽ làm hỏng toàn bộ bố cục `Spike S-2`
**Size:** M — Khởi tạo cây `tools/vidkit/vidkit/comic/` và `tests/unit/comic/`, `tests/module/comic/` cho `VK-156`, `VK-157`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040A](EPIC-040A_design-comic-module-and-character-bundles.md), [EPIC-040B](EPIC-040B_review-comic-module-design.md) & owner duyệt danh sách `DATA_ALLOWLIST` (`VK-49`)

---

## 1. Context and problem

### 1.1 Context
Sau khi thiết kế `modules/comic.md` được duyệt ở `EPIC-040B`, nhiệm vụ này khởi tạo cấu trúc mô-đun `vidkit.comic` và cài đặt hai cơ chế nền tảng đầu tiên: chia khung truyện tranh động (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`) và bộ cân chiều cao giải phẫu trên mặt đất chung (`GroundLineScaler`).

### 1.2 Core problems (PRB-1, PRB-2)
Xem [EPIC-040A §1.2](EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-1`, `PRB-2`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` | Hợp đồng `contracts/`, `models/` và đặc tả `panels/` + `GroundLineScaler` (điền bởi `EPIC-040A`) | Authoritative | Sau `EPIC-040B` |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-156`, `VK-157` | Authoritative | Sau `EPIC-040B` |

### 1.4 Scope
- **In-scope:** Tạo `tools/vidkit/vidkit/comic/` (`__init__.py`, `contracts/`, `models/`, `impl/panels/`), nâng `VK-156` và `VK-157` từ `S` lên `B` trong `SPEC.md` cùng lúc với bài kiểm `unit` và `module` (có `__init__.py` đầy đủ trong cây `tests/`), xuất siêu dữ liệu hộp bao cho `video-frame --info` và nâng `EPIC-040D` lên `Ready`.
- **Out-of-scope:** `ComicActor`, `Manpu`, `SpeechBubble` (`EPIC-040D`); kho hiệu ứng `fx` và nối dây `intent`/`project` (`EPIC-040E`).
- **Invariants to preserve:** Tối đa `400` dòng/tệp, `40` dòng/hàm; mọi lớp có hành vi kế thừa `abc.ABC` ở `contracts/`; `comic` chỉ nhập `core` và `scene`; `0` hằng số kích thước cứng hay dữ liệu riêng của `AMN-15`.

## 2. Evaluation criteria (CR-1, CR-2)
Xem [EPIC-040A §2](EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3) (`CR-1`, `CR-2`).

## 3. Acceptance criteria
- [ ] 1. Các lớp khung truyện (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`) và `GroundLineScaler` vượt qua đầy đủ bài kiểm hợp đồng `Layer` (`VK-47`), kiểm hướng nhập (`VK-43`) và kiểm tỷ lệ chiều cao (`VK-156`, `VK-157`, `O2`, `AC3`, `R-42`, `R-47`, `D-207`, `BP-20`).
- [ ] 2. Nâng `VK-156`, `VK-157` lên `B` trong `SPEC.md` (`O2`) và toàn bộ `python tools/vidkit/run_tests.py` chạy xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Điền cụ thể tên lớp/tệp từ `modules/comic.md` ở cuối `EPIC-040A` trước khi chuyển sang `Ready`.
- **Rationale:** Tuân thủ quy trình thiết kế trước, cài đặt sau.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/comic/` & `tests/module/comic/` | Viết bài kiểm thất bại trước cho `VK-156`, `VK-157` | Test chạy và báo đỏ đúng kỳ vọng |
| 2 | `vidkit/comic/contracts/`, `models/`, `impl/panels/` | Cài đặt hợp đồng và các lớp chia khung + `GroundLineScaler` | Test `unit` và `module` chuyển xanh |
| 3 | `SPEC.md` & `EPIC-040D` | Nâng `VK-156`, `VK-157` lên `B` và chuyển `EPIC-040D` sang `Ready` | Bốn tầng kiểm thử xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Lùi tự động về vẽ đa giác `Pillow` khi không bật `OpenCV` (`D-116`).
- **Stop conditions:** Chưa hoàn tất `EPIC-040B` → giữ `Draft`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/` | Khởi tạo mô-đun và nhánh `impl/panels/` |
| `tools/vidkit/tests/unit/comic/`, `tests/module/comic/` | Bài kiểm cho `VK-156`, `VK-157` |
| `tools/vidkit/docs/SPEC.md` | Nâng `VK-156`, `VK-157` lên mức `B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --only unit,module` | Toàn bộ test của `comic` và test kiến trúc `VK-43..50` xanh | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py` | Cả `4` tầng test xanh | Not done | Not done |

- **Independent review:** Thực hiện chung cho nhóm `3` task `C..E` tại [EPIC-040F](EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`).
