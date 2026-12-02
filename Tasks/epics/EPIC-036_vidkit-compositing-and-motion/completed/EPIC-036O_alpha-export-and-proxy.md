# EPIC-036O — Xuất có kênh alpha (chuỗi PNG hay ProRes 4444) và proxy để xem nhanh

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — theo bản ghi thiết kế của EPIC-036A.
**Readiness:** Ready — D-199 Accepted sau EPIC-036B; Q-047 đến Q-049 đã đóng (SRC-543).
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟢 — làm dựng chậm hơn đích hay đổi ảnh vàng không có lý do.
**Size:** M — mã, test bốn mức, tài liệu.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036N](../completed/EPIC-036N_audio-reactive-motion.md) (chuỗi một lối, D-199 §2.1)

---

## 1. Context and problem

### 1.1 Context
Chỉ ra `.mkv` H.264.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chỉ ra `.mkv` H.264. | Engine chưa có khả năng này ở dạng AI viết được | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §10 | Authoritative | bản ở `main` 2026-12-02 |
| `tools/vidkit/docs/SAD.md` | §1, §4, §7 | Authoritative | bản ở `main` 2026-12-02 |
| `Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md`, `Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md` | toàn bộ | Authoritative | bản ở `main` 2026-12-02 |
| [D-199](../../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) | §3.13 (mục của khả năng này), §1.2, §2, §4 | Authoritative | 2026-12-02, sau EPIC-036B |
| [Bằng chứng đo EPIC-036A](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-036A_vidkit-premeasure/README.md) | M1 đến M3 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `--alpha png|prores4444` cho chuỗi/clip có alpha; `--proxy` chỉ tạo footage proxy (bản xem nhanh đã có là `--quality preview`); `--alpha` bỏ nền đục, mã hóa `prores_ks` 4444 hoặc chuỗi PNG. Nơi đặt: `media` (`ffmpeg_encoder` thêm hồ sơ mã hóa), `project` (cờ), `niche` (hồ sơ xuất). Test bốn mức, `VK-140` lên mốc `B` ở SPEC, USAGE, `KEYS.md`, `use-vidkit` cùng commit.
- **Out-of-scope:** khả năng khác của epic; đổi khả năng của EPIC-035.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | AI-first | Năm nguyên tắc D-196 đều thỏa | PRB-1 |
| CR-2 | Chi phí | Proxy tạo một lần mỗi footage; `--alpha` chỉ chạy khi gọi. | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Kết quả: một cảnh xuất ra chuỗi PNG có alpha, mở lại thấy vùng trong suốt đúng (CR-1).
- [x] 2. Có cách kiểm không cần mắt (`--info`, lint, `video-motion` hay `--compare`).
- [x] 3. Bốn mức test sạch; ảnh vàng không đổi khi khả năng tắt; tài liệu cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-199 §3.13: `--alpha png|prores4444` cho chuỗi/clip có alpha; `--proxy` chỉ tạo footage proxy (bản xem nhanh đã có là `--quality preview`); `--alpha` bỏ nền đục, mã hóa `prores_ks` 4444 hoặc chuỗi PNG. Nơi đặt: `media` (`ffmpeg_encoder` thêm hồ sơ mã hóa), `project` (cờ), `niche` (hồ sơ xuất).
- **Rationale:** D-196 năm nguyên tắc; ba phép đo trước của EPIC-036A đặt đích chi phí (D-199 §1.1).
- **Decision / authority reference:** D-199 §3.13; SRC-542.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `contracts/` của module ở bảng "Nơi đặt", `models/` (kiểu giá trị theo Q-049) | Viết lớp trừu tượng và kiểu đông cứng, docstring có ví dụ chạy được | Hợp đồng đủ, test hợp đồng tự chạy (VK-47) |
| 2 | `impl/`, `layer_factories.py`, `scene_keys.py`, `intent_keys.py`, danh mục khoá (`VK-98`) | Cài đặt và đăng ký khoá; mặc định lấy từ gói ngách | Khoá chạy, khoá sai có `pointer` và `fix` |
| 3 | `--info`, lint, `video-motion` hay `--compare` | Thêm đầu ra máy đọc được theo D-199 §3.13 | Kiểm được không cần mắt |
| 4 | `tests/unit`, `module`, `integration`, `regression` | Viết test mang tên `VK-140`; đo chi phí trên mã thật | Test (tích hợp, cần `ffmpeg`): tệp có kênh alpha; chuỗi PNG đúng số khung; proxy nhỏ hơn nguồn. |
| 5 | SPEC (`VK-140` từ `S` lên `B`), `test_traceability.py`, USAGE, `KEYS.md`, `use-vidkit/SKILL.md` | Cập nhật cùng commit | Tài liệu khớp mã; `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** chi phí đo trên mã thật vượt đích của D-199 §3.13 (xem mục chi phí): tắt mặc định, ghi lý do ở Notes và `GOLDEN.md` nếu ảnh vàng đổi. Không dùng gói ngoài D-116.
- **Stop conditions:** cần gói bên thứ ba; chi phí vượt đích; ảnh vàng đổi không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt, gồm test mang tên `VK-140` | python run_tests.py: bốn mức đạt; test VK-140 tích hợp (cần ffmpeg): chuỗi PNG 10 khung RGBA, góc trong suốt, chữ không trong suốt; mov prores có pix_fmt yuva; proxy 144 px nhỏ hơn nguồn 720p và lần hai báo đã mới | Đạt |
| 2 | `cd tools/vidkit && python -m vidkit video-build <dự án mẫu> --alpha png --json` trên dự án mẫu và trên `VP-021_en`; đối chiếu đầu ra máy đọc được theo D-199 §3.13 | Kết quả ở AC 1; đo chi phí so với đích | video-scene --alpha ghi tỉ lệ điểm ảnh trong suốt (99,9 phần trăm ở cảnh chỉ có dòng nguồn) và alpha thấp nhất của khung đầu; ffprobe báo yuva444p12le, nb_frames 10; chi phí ở 480x270: 4 ms mỗi khung PNG, 7 ms mov; chỉ chạy khi gọi | Đạt |
| 3 | `cd tools/vidkit && python run_tests.py`; `python3 .github/scripts/check_docs.py` | Ảnh vàng không đổi khi tắt; tài liệu cùng commit; guard sạch | Ảnh vàng không đổi (guard sạch); SPEC VK-140 sang B, USAGE cùng commit; thêm test hồi quy cho lỗi lớp bọc làm đen lớp nền | Đạt |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
Lệch so với D-199 §3.13: (1) `--alpha` là cờ của `video-scene` (xuất từng cảnh) không phải của `video-build`: video-build vẫn ra mkv H.264 mờ đục; (2) `--proxy` là lệnh riêng `video-proxy <clip>` vì nó không dựng cảnh; chưa tự thay footage bằng proxy khi dựng; (3) xuất alpha chạy một tiến trình (không song song), không có tiếng, phụ đề burned-in là lớp nên vẫn có; (4) chuyển cảnh dissolve giữa lớp chưa hỗ trợ nền trong suốt. Trong lúc làm phát hiện lỗi có sẵn: lớp bọc (AnimatedLayer, MaskedLayer, DepthLayer) vẽ lớp trong lên bề mặt đen đặc nên lớp nhỏ hơn khung làm đen mọi thứ bên dưới; đã sửa bằng create_clear (canvas trong suốt) ở contract CanvasFactory và có test hồi quy; ảnh vàng không đổi nên không lớp thật nào dựa vào lỗi đó. Ảnh hưởng cả enter/exit/keys của D-197 và react của VK-139: nên đọc lại khi review Q.
