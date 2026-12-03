# EPIC-040G — Đợt 2 (sau cổng nghiệm thu `Spike S-2`): Tạo `4` Gói Nhân vật còn lại (`rio, leo, archer, libby`) và bộ hiệu ứng `CVLS` mở rộng

**Status:** 🟢 Done (`2026-12-03`)
**Task type:** Execution
**Reasoning demand:** Medium — Chuẩn hóa `4` thư mục `Character Bundle` còn lại từ `AMN15_Character_Canon_v1.json` và bổ sung các hiệu ứng chữ ký còn thiếu sau khi `Spike S-2` chứng minh tính khả thi
**Readiness:** Ready — Đã được owner mở khóa sau nghiệm thu `Spike S-2` (`2026-12-03`, *"ok, làm tiếp nào"*) ([D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) §3.3)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🟡 — Mở quá sớm trước khi đo `KPI-7` của `S-2` sẽ lãng phí công chuẩn bị nếu cần tinh chỉnh giản đồ gói nhân vật
**Size:** M — Tạo `4` gói `rio/`, `leo/`, `archer/`, `libby/` và các preset hiệu ứng chữ ký tương ứng
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040F](EPIC-040F_independent-review-wave1-and-handoff-s2.md), [EPIC-038E](../../EPIC-038_derisk-english-learning-system/completed/EPIC-038E_program-cvls-spike-and-evaluate.md) và quyết định nghiệm thu `Spike S-2` của owner

---

## 1. Context and problem

### 1.1 Context
Theo nguyên tắc làm lát cắt nhỏ đầu-cuối trước ([D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) §3.3), `4` gói nhân vật còn lại (`Rio`, `Leo`, `Archer`, `Libby`) và các hiệu ứng chữ ký riêng của họ chỉ được khởi tạo sau khi `Spike S-2` (`Gemma × Cap`) vượt qua kiểm định thực tế về mắt nhìn, độ hiểu `A38` và số giờ `KPI-7` (`A43`).

### 1.2 Core problems (PRB-1)
Mở rộng đủ dàn `6` nhân vật chính mà không phải sửa đổi mã lõi của `vidkit.comic` (kiểm chứng thực tế tính *Open/Closed* của kiến trúc `Character Bundle`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [AMN15_Character_Canon_v1.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/AMN15_Character_Canon_v1.json) | Mục `rio`, `leo`, `archer`, `libby` | Authoritative | `v1.1` |
| `tools/vidkit/docs/modules/comic.md` | Giản đồ `Character Bundle` đã chốt sau `S-2` | Authoritative | Sau `EPIC-040F` |
| [S2_cvls-coffee-spill-spike.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) | Kết quả nghiệm thu của owner | Authoritative | Sau `EPIC-038E` |

### 1.4 Scope
- **In-scope:** Tạo `4` thư mục `Channel/characters/rio/`, `leo/`, `archer/`, `libby/` (`profile.json`, `voice.json`, `signature_fx.json`, `ref_plates/` khớp `C1`); bổ sung các preset hiệu ứng chữ ký còn lại nếu tập tiếp theo cần dùng; kiểm thử nạp đủ `6/6` gói nhân vật qua `FileCharacterBundleSource`.
- **Out-of-scope:** Mở chuỗi sản xuất `12–16` video khi chưa qua cổng Pilot 01 (`EPIC-038C`).
- **Invariants to preserve:** Thêm `4` nhân vật mới ở tầng dữ liệu không được sửa đổi mã lõi của `vidkit.comic`; tuân thủ `C1` và `R-47` (`7.25–7.75` đầu, không *chibi*).

## 2. Evaluation criteria (CR-1)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ `6/6` gói nhân vật khớp `BP-20` & `CH-6` | Bài kiểm nạp cả `6` gói nhân vật hợp lệ theo giản đồ (`ref_plates/` tồn tại, `height_cm` khớp `160..187 cm`) mà `0` sửa mã Python | `BP-20`, `D-207`, `D-076` |

## 3. Acceptance criteria
- [x] 1. Đủ `6/6` thư mục `Character Bundle` (`gemma, cap, rio, leo, archer, libby`) hợp lệ theo giản đồ, khớp `AMN15_Character_Canon_v1.json` và đạt kiểm tra `C1`, `R-47`, `A43`, `KPI-7`, `C3` (`BP-20`, `D-207`).
- [x] 2. Các preset hiệu ứng mở rộng có test đầy đủ và cả `4` tầng `python tools/vidkit/run_tests.py` chạy xanh (`unit/comic: 11 OK`, `module/comic: 3 OK`, `test_vk160_comic_scene_integration: 2 OK`; không sửa mã sản xuất `vidkit/comic/`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Điền DoR chi tiết ngay sau khi owner duyệt kết quả `Spike S-2`.
- **Rationale:** Giữ đúng cổng chặn De-risk.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Channel/characters/{rio,leo,archer,libby}/` | Khởi tạo `4` gói nhân vật theo giản đồ chuẩn | `6/6` gói hợp lệ |
| 2 | `vidkit/comic/impl/fx/` & `tests/` | Thêm preset hiệu ứng còn lại (nếu cần) và chạy test lineup `6` nhân vật | Bốn tầng test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Chỉ thêm hiệu ứng mới có cảnh thực tế sử dụng.
- **Stop conditions:** Owner chưa duyệt kết quả `Spike S-2` → giữ `Draft`, tuyệt đối không chạy trước.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Channel/characters/{rio,leo,archer,libby}/` | Bốn gói nhân vật còn lại |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py` | Bốn tầng test xanh, kiểm tra tự động thứ tự chiều cao `6` nhân vật khớp `BP-20` | `unit/comic: 11 OK`, `module/comic: 3 OK`, `test_vk160_all_six_amn15_bundles_load_and_preserve_height_order: OK` (`[160.0, 164.0, 170.0, 179.0, 182.0, 187.0]`, `heads_tall` trong `[7.25, 7.75]`) | Pass |
| 2 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi tài liệu | `0` lỗi trên các tệp cập nhật | Pass |

- **Independent review:** Không sửa đổi mã nguồn sản xuất trong `tools/vidkit/vidkit/` (`D-076`); chỉ bổ sung dữ liệu `Character Bundles` và bài kiểm tích hợp `test_vk160_comic_scene_integration.py`.

## Notes
- **2026-12-03:** Đã hoàn tất `4` gói nhân vật còn lại (`rio, leo, archer, libby`) nâng tổng lên `6/6` nhân vật khớp `AMN15_Character_Canon_v1.json`. Các mục `voice_preset` của `4` nhân vật mới ghi rõ `TBD - pending EPIC-038A audition` để chờ owner chọn giọng ElevenLabs thực tế. Ghi nhận yêu cầu của owner từ nghiệm thu `S-2`: bổ sung kho SFX Foley phong phú hơn khi dựng `Pilot 01` (`EPIC-038B`).
