# EPIC-040A — Thiết kế chi tiết mô-đun `vidkit.comic`, dãy `VK-156..161`, giản đồ `Character Bundle` và hợp đồng DoR cho `EPIC-040C..E`

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** High — Thiết kế hợp đồng lớp trừu tượng (`ABC`), mô hình dữ liệu bất biến, chiều phụ thuộc một chiều giữa `comic`, `core`, `scene`, `intent`, `qa`, `project`, công thức cân chiều cao `cm` trên mặt đất chung và giản đồ `Character Bundle` không vi phạm `D-076`
**Readiness:** Ready — Đủ đầu vào sau [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), [CVLS `v0.1`](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) và [`AMN15_Character_Canon_v1.json`](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/AMN15_Character_Canon_v1.json)
**Source:** Owner, 2026-12-03: *"ok, tao epic đi ní"* ([D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), [SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Thiết kế sai hướng `import` hoặc nhúng hằng số kênh vào `comic` sẽ làm gãy các bài kiểm kiến trúc tự động (`VK-43..50`) khi cài đặt ở `EPIC-040C..E`
**Size:** M — Tạo `tools/vidkit/docs/modules/comic.md`, cập nhật `SAD.md`/`SPEC.md`/`CONTRACTS.md`/`modules/README.md` và điền đủ `7` cổng DoR cho `EPIC-040C..E`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

---

## 1. Context and problem

### 1.1 Context
[D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) phê duyệt kiến trúc `PA-1`: bổ sung mô-đun thuần Python `vidkit.comic` vào `tools/vidkit/` (chia theo cơ chế `panels, actor, speech, fx`) kết hợp các thư mục `Character Bundle` ở tầng dữ liệu ngách, triển khai Đợt 1 tối thiểu cho [Spike `S-2` (`15–20s` `Gemma × Cap`)](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md). Trước khi viết mã ở `EPIC-040C..E`, quy tắc phát triển `vidkit` yêu cầu khóa tài liệu thiết kế mô-đun, đăng ký `VK-nn` và qua rà soát độc lập ở `EPIC-040B`.

### 1.2 Core problems (PRB-1..PRB-4)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các cảnh nhiều nhân vật dễ sai lệch chiều cao tương đối (`160–187 cm`) và vị trí gắn ký hiệu cảm xúc (*manpu*) khi viết tọa độ thủ công | Thiếu bộ quy đổi tự động từ chiều cao `H` (`cm`), độ nâng giày và đơn vị đầu `U = H / N` sang khung tỉ lệ `0..1` | `R-42`, `R-47`, `BP-20` |
| PRB-2 | Chia khung đa giác chéo, *Panel Breaking* và bong bóng thoại biến thiên hiện chưa có lớp gốc trong Python `vidkit` | `FX` hiện có chỉ hỗ trợ chia cột thẳng (`FX-06`) và thẻ chữ nhật (`CardPainter`) | `CVLS-P`, `CVLS-S` |
| PRB-3 | Hiệu ứng chấn động/chữ `SFX` nổ trùng thời điểm phát câu tiếng Anh mục tiêu gây quá tải nhận thức cho người học `A2→B1` | Chưa có siêu dữ liệu vai trò truyện tranh trên `Layer` để `qa` kiểm tự động | `R-44`, `A38`, `AX-2` |
| PRB-4 | Nguy cơ trộn dữ liệu riêng của `6` nhân vật `AMN-15` vào mã nguồn công cụ | Thiếu hợp đồng giản đồ `Character Bundle` tách rời dữ liệu ngách khỏi mã mô-đun | `D-076`, `VK-14`, `VK-43` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) | §3 (ranh giới `PA-1` và lộ trình `2` đợt) | Authoritative | Accepted (`2026-12-03`) |
| [SAD.md](../../../../tools/vidkit/docs/SAD.md) | §4–§5 (đồ thị mô-đun, `Layer`, `GroupLayer`, `ComposedMotion`) | Authoritative | v0.3+ |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | §3–§4 (cách cấp mã `VK-nn` mức `S` ở pha thiết kế, dòng `226`) | Authoritative | `VK-155` hiện là mã cao nhất |
| [AMN15_Character_Canon_v1.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/AMN15_Character_Canon_v1.json) | `schema_version: 1.1`, cấu trúc trường số đo từng nhân vật | Authoritative | `v1.1` (`2026-12-03`) |
| [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) | §2, §4 (`4` nhịp của Spike `S-2` cần Đợt 1 đáp ứng) | Authoritative | `v0.1` |

### 1.4 Scope
- **In-scope:** Viết mới `tools/vidkit/docs/modules/comic.md`; cập nhật `tools/vidkit/docs/SAD.md` (§4), `tools/vidkit/docs/CONTRACTS.md`, `tools/vidkit/docs/SPEC.md` (cấp `VK-156..161` ở mức `S` trong pha thiết kế để giữ `test_traceability.py` xanh cho tới khi `C..E` nâng lên `B` cùng bài test), `tools/vidkit/docs/modules/README.md` và `tools/vidkit/docs/README.md`; định nghĩa giản đồ JSON cho `Character Bundle` (`profile.json`, `signature_fx.json`, `voice.json`); điền đủ `7` cổng DoR cho `EPIC-040C`, `EPIC-040D`, `EPIC-040E` và nâng `EPIC-040B` lên `Ready`.
- **Out-of-scope:** Viết mã Python trong `tools/vidkit/vidkit/` (`EPIC-040C..E`); sửa các mô-đun đang làm dở của `EPIC-039`.
- **Invariants to preserve:** `comic` chỉ nhập `core` và `scene` (thuần, không I/O tệp/tiến trình); mọi lớp có hành vi đều tách `ABC` ở `contracts/` và bản cài ở `impl/`; mọi tọa độ dùng hệ đơn vị tỉ lệ khung `0..1` nhất quán với `D-205` (`Q-051`); không đưa hằng số riêng của `AMN-15` vào thiết kế lõi; `python tools/vidkit/run_tests.py` vẫn xanh sau khi thêm dòng `VK-156..161` mức `S`.

## 2. Evaluation criteria (CR-1..CR-3)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tuân thủ kiến trúc `vidkit` | Chiều phụ thuộc một chiều, đủ `contracts / models / impl`, `0` hằng số kênh, mỗi yêu cầu `VK-156..161` có kế hoạch kiểm thử `4` tầng rõ ràng | PRB-2, PRB-4 |
| CR-2 | Chính xác toán học cho tỷ lệ & điểm neo | Công thức `GroundLineScaler` và điểm neo `Manpu` theo `U = H / N` khớp chính xác bảng số đo `BP-20` (`160–187 cm`) | PRB-1 |
| CR-3 | Sẵn sàng thực thi không cần dò lại (`Zero-hop DoR`) | `EPIC-040C`, `EPIC-040D`, `EPIC-040E` điền đủ `DoR-1..DoR-7` không còn chữ `TODO` thiết kế | PRB-1..PRB-4 |

## 3. Acceptance criteria
- [ ] 1. Tài liệu thiết kế `tools/vidkit/docs/modules/comic.md` hoàn chỉnh (mục tiêu, hợp đồng `ABC` trong `contracts/`, kiểu dữ liệu `models/`, `4` nhóm `impl/panels, actor, speech, fx`, công thức `GroundLineScaler` + neo `U`, quy tắc `LINT-COMIC-SPLIT-ATTENTION`, giản đồ `Character Bundle`, bảng kế hoạch test `4` tầng), liên kết `Vocabulary` ở đầu tệp (`O2`, `AC3`, `C3`, `R-42`, `R-44`, `R-47`, `A38`, `A43`, `D-207`, `D-076`, `D-196`).
- [ ] 2. Cập nhật đồng bộ `SAD.md`, `CONTRACTS.md`, `SPEC.md` (`VK-156..161` tạm gắn mức `S`), `modules/README.md` và `tools/vidkit/docs/README.md` (`O2`, `AC3`); chạy `python tools/vidkit/run_tests.py` giữ nguyên trạng thái xanh.
- [ ] 3. Điền đầy đủ `7` cổng DoR cho `EPIC-040C`, `EPIC-040D`, `EPIC-040E` (`C3`, `R-42`, `A43`) (giữ `Readiness: Blocked` chờ `EPIC-040B` duyệt thiết kế) và chuyển `EPIC-040B` sang `Readiness: Ready`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thiết kế mô-đun `vidkit.comic` theo kiến trúc `PA-1` đã chốt tại [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), phân tách rõ `6` yêu cầu: `VK-156` (chia khung đa giác & *Panel Breaking*), `VK-157` (`GroundLineScaler` theo `cm`), `VK-158` (`ComicActor` & neo `Manpu` theo `U`), `VK-159` (`SpeechBubble` & `ComicSfxText`), `VK-160` (kho hiệu ứng chữ ký & mở rộng `intent`), `VK-161` (`Character Bundle` reader ở `niche`/`assets` & luật `LINT-COMIC-SPLIT-ATTENTION` ở `qa`).
- **Rationale:** Đáp ứng trọn vẹn `4` nhịp của `Spike S-2` mà vẫn giữ mã lõi tổng quát cho mọi ngách truyện tranh.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/modules/comic.md` | Viết đặc tả thiết kế chi tiết mô-đun `vidkit.comic` và giản đồ `Character Bundle` | Đủ hợp đồng, công thức và kế hoạch test |
| 2 | `SPEC.md`, `SAD.md`, `CONTRACTS.md`, `modules/README.md`, `docs/README.md` | Đăng ký `VK-156..161` (mức `S`), cập nhật bảng mô-đun và danh mục tài liệu | Kiểm thử kiến trúc `run_tests.py` xanh |
| 3 | `incomplete/EPIC-040B..E` | Điền chi tiết `DoR-1..DoR-7` cho `C..E`, nâng `EPIC-040B` lên `Ready` | Sẵn sàng vào bước rà thiết kế độc lập |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `EPIC-039` đã dùng tiếp mã `VK-156+` tại thời điểm chạy, tự động cấp dãy `VK-nn` liền kề ngay sau mã cao nhất trong `SPEC.md` và cập nhật đồng bộ sang `C..E`.
- **Stop conditions:** Phát hiện xung đột hợp đồng không thể giải quyết với `Layer` hoặc `IntentExpander` mà không đổi thiết kế `D-207` → dừng và báo cáo owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` | Bản thiết kế mô-đun `vidkit.comic` & giản đồ `Character Bundle` |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md`, `modules/README.md`, `README.md` | Đăng ký `VK-156..161` và nối mô-đun `comic` vào kiến trúc `vidkit` |
| `Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/incomplete/EPIC-040B..E` | Hoàn thiện DoR cho `C..E` và mở `Ready` cho `B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra `tools/vidkit/docs/modules/comic.md` có đủ liên kết `Vocabulary`, hợp đồng `contracts/`, kiểu `models/`, `4` nhóm `impl/`, công thức `GroundLineScaler` và giản đồ `Character Bundle` | Đủ mọi mục theo chuẩn thiết kế mô-đun của `vidkit` | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py --only unit,module` | Toàn bộ test `unit` và `module` (gồm `test_traceability.py`) chạy xanh | Not done | Not done |
| 3 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi trong các tệp tài liệu và task hợp đồng của `EPIC-040` | Not done | Not done |

- **Independent review:** Thực hiện ngay ở nhiệm vụ kế tiếp [EPIC-040B](EPIC-040B_review-comic-module-design.md) (`D-070`).
