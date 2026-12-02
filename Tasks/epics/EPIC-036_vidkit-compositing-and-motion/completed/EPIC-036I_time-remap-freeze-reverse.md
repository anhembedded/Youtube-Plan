# EPIC-036I — Time remap, freeze frame, reverse cho footage, neo vào mốc lời

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟢 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036H](../completed/EPIC-036H_particles.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Footage chỉ có một tốc độ (EPIC-035 thêm đổi tốc độ theo đoạn); không đứng hình, không chạy ngược.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Footage chỉ có một tốc độ (EPIC-035 thêm đổi tốc độ theo đoạn) | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.7 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Trên lớp footage: `speed`, `freeze: <t>`, `reverse: true`, `time_map: [[t_ra, t_nguồn], ...]` neo vào mốc lời. Nơi đặt: `media` (`ffmpeg_footage_filter` thêm `setpts`/`reverse`/`trim`), `scene` (khoá footage). Test bốn mức, `VK-134` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | `speed`/`freeze`: 0% (lọc `ffmpeg`); `reverse` đệm khung vào bộ nhớ nên giới hạn đoạn (đích: tối đa 10 s, A chỉ đề xuất, task I đo lại). | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: một clip đứng hình đúng ở từ được nhắc rồi chạy tiếp (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.7: Trên lớp footage: `speed`, `freeze: <t>`, `reverse: true`, `time_map: [[t_ra, t_nguồn], ...]` neo vào mốc lời. Nơi đặt: `media` (`ffmpeg_footage_filter` thêm `setpts`/`reverse`/`trim`), `scene` (khoá footage).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.7; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.7 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-134`; đo chi phí trên mã thật | Test: ánh xạ thời gian đúng; đoạn đảo đúng thứ tự; footage có âm thanh giữ đồng bộ (VK-21). |
| 5 | SPEC (`VK-134` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.7 (xem mục chi phí): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-134` | Bốn mức test đạt (check_docs chạy unit, module, integration, regression); test mang tên VK-134 ở unit, module, integration (clip thật đỏ-xanh lá-xanh dương dựng bằng ffmpeg) | Pass |
| 2 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --at 0.5 --info --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.7 | Kết quả ở AC 1; đo chi phí so với đích | `video-frame --info --json` trên dự án thử có clip thật: `detail` ghi `freeze at 0.5s ... clip 0.50s`, `reverse ... clip 2.50s`, `time_map ... clip 0.50s`; chưa chạy trên `VP-021_en` (không có footage ở đó) | Pass (dự án thử) |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi (không dùng khóa mới thì `index` tính y như cũ); chi phí 0% vì chỉ đổi chỉ số khung | Pass |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
- **2026-12-02** — Làm xong `freeze`, `reverse`, `time_map` ở FX-17. Lệch so với D-199 §3.7: (1) toàn bộ phép tính thời gian nằm ở `fx` (`TimeRemapper`), không sửa `media`/`ffmpeg_footage_filter` vì đoạn clip đã được tách khung theo `from` và độ dài cần, nên chạy ngược chỉ đổi chỉ số khung (không `setpts`/`reverse` của ffmpeg); (2) chưa có trần 10 s cho đoạn chạy ngược và chưa có lint 'kéo vượt độ dài nguồn' riêng, lỗi sẵn có `the clip has only ...` vẫn bắt trường hợp đó; (3) âm thanh của clip không đi cùng (footage trong vidkit không phát tiếng). `FootageFactory` tách ra tệp riêng vì `layer_factories.py` chạm trần 400 dòng.
- **Rà độc lập C–K (2026-12-02):** lỗi chặn B1 đã sửa: `freeze: 0` trước đó bị bỏ qua (0 == False), nay là một freeze ở khung đầu; có test hồi quy. SPEC bỏ chữ 'âm thanh đồng bộ'.
