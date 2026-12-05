# EPIC-042B — Thiết kế hợp đồng `episode-learning.json` & SPEC `PRO-014` Comic Motion (`VK-170+`)

**Status:** ✅ Done (2026-12-05)
**Task type:** Design
**Reasoning demand:** High — Thiết kế cấu trúc dữ liệu dùng chung cho `3` sản phẩm và đặc tả kỹ thuật cho `vidkit.comic` + `timeline.json` tuân thủ `SAD §4` & `vidkit-code-rules.md`
**Readiness:** Ready — Đã đủ đầu vào từ [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [PRO-014](../../../proposal/PRO-014.md), [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md)
**Source:** Owner (`2026-12-05`, [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md))
**Risk:** 🟡 — Nếu schema `episode-learning.json` thiếu trường cho `TPL-02`/`TPL-04` hoặc SPEC `PRO-014` phá chuẩn `PURE` của `vidkit.comic`, code triển khai ở `EPIC-042D/E` sẽ bị kẹt
**Size:** M — Thiết kế 1 JSON schema/contract + cập nhật SPEC `vidkit` (`docs/SPEC.md`, `docs/modules/comic.md`, `docs/fx/KEYS.md`)
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md)

---

## 1. Context and problem

### 1.1 Context
`EPIC-042` triển khai song song `Workstream A` (`PRO-014` chuyển động khung truyện tranh trong `vidkit.comic`) và `Workstream B` (`PRO-015/016/017` dùng chung `episode-learning.json`). Cần hoàn tất hợp đồng dữ liệu và đặc tả kỹ thuật trước khi viết code ở `EPIC-042D` và `EPIC-042E`.

### 1.2 Core problems (`PRB-1`, `PRB-2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa có schema chính thức cho `episode-learning.json` phục vụ đồng thời `TPL-01..08`, `BK-01..06` và `PL-01` | Dễ bị trùng lặp hoặc lệch dữ liệu giữa video chính, sổ tay và video nghe thụ động | `PRO-015`, `PRO-016`, `PRO-017` |
| PRB-2 | `DiagonalSplitLayer` tĩnh và `SpeedLinesLayer` chưa có SPEC cho keyframe chuyển động, fade/taper và 3 biến thể nét manga mới | Chưa thể nối vào `timeline.json` và `qa` kiểm tĩnh | `PRO-014`, `vidkit.comic` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-014](../../../proposal/PRO-014.md) | §2–§3 (`OPT-B`: `DiagonalSplit` động + `4` manga FX) | Authoritative | `Accepted` (`D-214`) |
| [PRO-016](../../../proposal/PRO-016.md) | §2 (`episode-learning.json` structure) | Authoritative | `Accepted` (`D-214`) |
| [tools/vidkit/docs/modules/comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §1–§3 (`VK-156..161`, `DATA_ALLOWLIST`) | Authoritative | `v0.4` |
| [tools/vidkit/docs/schema/timeline.schema.json](../../../../tools/vidkit/docs/schema/timeline.schema.json) | Overlay & comic keys | Authoritative | `EPIC-041` |

### 1.4 Scope
- **In-scope:** (1) Định nghĩa schema & ví dụ mẫu của `episode-learning.json` (hỗ trợ `items[]` động, 6 biến thể `TPL-02`/`BK-04`, 3 state của `TPL-04` với `wait_sec` configurable, `One natural reply` ở `TPL-05`, `PL-01` loops, và sạch mã nội bộ khi xuất bản); (2) Viết SPEC `VK-170+` và thiết kế mở rộng `DiagonalSplitLayer` (animated `split_top_x` / `split_bottom_x` + `PanelExpansion`) + `comic-fx` (`radial_focus_lines`, `vertical_gloom_lines`, `directional_speed_lines`, `impact_burst` với fade/taper) trong `tools/vidkit/docs/modules/comic.md` & `docs/fx/KEYS.md`.
- **Out-of-scope:** Chưa sửa code Python/TSX (`EPIC-042D/E`), chưa đụng `Pilot 01` (`EPIC-042F`).
- **Invariants to preserve:** `vidkit.comic` giữ nguyên tầng thuần `PURE` (`SAD §4`), mọi tọa độ dùng tỷ lệ `0..1`, thời gian dùng giây tường minh (`timeline/1`), mọi giá trị dữ liệu tuân thủ `DATA_ALLOWLIST` (`VK-49`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hợp đồng `episode-learning.json` đủ cho `3` sản phẩm | Ánh xạ được `100%` trường đầu vào của `TPL-01..08`, `BK-01..06` và `PL-01` mà không hardcode số cụm = `5` | PRB-1 |
| CR-2 | SPEC `PRO-014` sạch `SAD` & không trùng class | Mở rộng `DiagonalSplitLayer` & `comic-fx` hiện có; có danh sách `DATA_ALLOWLIST` cập nhật (nếu thêm frozen class) | PRB-2 |

## 3. Acceptance criteria
- [x] 1. Tài liệu & schema `episode-learning.schema.json` hoàn chỉnh, hỗ trợ đủ `TPL-01..08`, `BK-01..06`, `PL-01` (`D-214`, `AX-1..AX-7`, `C1`).
- [x] 2. `tools/vidkit/docs/modules/comic.md`, `tools/vidkit/docs/SPEC.md` (`VK-170+`), và `tools/vidkit/docs/fx/KEYS.md` cập nhật đủ hợp đồng `PRO-014` (`DiagonalSplit` động + `4` biến thể nét manga; `VK-156..161`).
- [x] 3. Chạy `python .github/scripts/check_docs.py --diff` đạt `0` lỗi mới (`D-214`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** Thiết kế JSON Schema thống nhất cho `episode-learning.json` + mở rộng trực tiếp `DiagonalSplitLayer` và `SpeedLinesLayer`/`comic-fx` theo `PRO-014 OPT-B`.
- **Rationale:** Một nguồn dữ liệu cho `3` sản phẩm và dùng lại hạ tầng `vidkit.comic` từ `EPIC-040`.
- **Decision / authority reference:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json` (+ mô tả ngắn) | Định nghĩa schema cho `publication`, `story_recap`, `learning_items[]`, `your_turn`, `passive_listening`, `closure` | Hợp đồng dữ liệu dùng chung sẵn sàng |
| 2 | `tools/vidkit/docs/SPEC.md`, `docs/modules/comic.md`, `docs/fx/KEYS.md`, `docs/schema/timeline.schema.json` | Bổ sung `VK-170+`, key `split_keys` / `radial_focus_lines` / `gloom_lines` / `directional_lines` / `impact_burst` | SPEC `PRO-014` sẵn sàng cho `EPIC-042D` |
| 3 | `check_docs.py` | Kiểm tra liên kết & hợp đồng tài liệu | `0` lỗi mới |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát sinh lớp dữ liệu bất biến mới cho `vidkit.comic`, liệt kê rõ trong `comic.md` để Owner duyệt `DATA_ALLOWLIST` trước khi mở `EPIC-042D`.
- **Stop conditions:** Phát hiện ràng buộc `timeline.schema.json` xung đột với animated split/overlay → báo cáo phương án sửa schema trước khi code.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json` | Schema dữ liệu học tập dùng chung cho `3` sản phẩm |
| `tools/vidkit/docs/SPEC.md`, `docs/modules/comic.md`, `docs/fx/KEYS.md`, `docs/schema/timeline.schema.json` | Đặc tả kỹ thuật `PRO-014` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra schema JSON hợp lệ & phủ đủ `TPL-01..08`, `BK-01..06`, `PL-01` | Valid JSON Schema + đủ mapping | `jsonschema.Draft202012Validator.check_schema` OK (`11` `$defs`, `2026-12-05`); [episode-learning.schema.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json) & [episode-learning-contract.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning-contract.md) | Pass |
| 2 | Đọc đối chiếu `comic.md` & `KEYS.md` với `PRO-014` | Đủ `DiagonalSplit` động & `4` manga FX | [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) (`VK-170..171`), [comic.md](../../../../tools/vidkit/docs/modules/comic.md) (`v0.5`), [KEYS.md](../../../../tools/vidkit/docs/fx/KEYS.md) | Pass |
| 3 | `python .github/scripts/check_docs.py --diff` | `0` lỗi mới | `check_docs.py` & `status_page.py` (`2026-12-05`) | Pass |

- **Independent review:** **PASS** (`0 Blocking`, `0 Needs fixing`, `3 Minor` — `2` Minor đã sửa ngay trong `episode-learning.schema.json` và `comic.md`, `1` Minor bàn giao `EPIC-042D` đồng bộ `fx_keys_comic.py`; rà soát bởi subagent `research` `c543c4d4`, `2026-12-05`).

## Notes
- **2026-12-05** — Owner duyệt (`Duyệt,,` trong chat) toàn bộ deliverables của `EPIC-042B`: [episode-learning.schema.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning.schema.json), [episode-learning-contract.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/episode-learning-contract.md), SPEC `VK-170..171` (`PRO-014` OPT-B), và bổ sung `SplitKeyframe` vào `DATA_ALLOWLIST` (`13` lớp trong [comic.md](../../../../tools/vidkit/docs/modules/comic.md)). Mở khóa `EPIC-042D`.
