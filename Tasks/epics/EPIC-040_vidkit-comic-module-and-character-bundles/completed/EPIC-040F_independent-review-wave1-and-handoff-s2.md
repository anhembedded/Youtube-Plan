# EPIC-040F — Rà soát độc lập mã nguồn Đợt 1 (`EPIC-040C..E`), đo tốc độ ms/khung và bàn giao mở khóa `EPIC-038E` (`Spike S-2`)

**Status:** 🟢 Done (`2026-12-03`)
**Task type:** Review
**Reasoning demand:** High — Rà soát độc lập toàn bộ nhóm `3` task mã nguồn `C..E` theo `D-070`, đo thời gian vẽ khung `1080p` thực tế trên máy Windows và điền đủ DoR để mở `EPIC-038E`
**Readiness:** Ready — Đã hoàn tất [EPIC-040C](../completed/EPIC-040C_implement-panels-and-ground-line-scaler.md), [EPIC-040D](../completed/EPIC-040D_implement-actor-manpu-and-speech-bubbles.md), [EPIC-040E](../completed/EPIC-040E_implement-signature-fx-lint-and-gemma-cap-bundles.md) (`VK-156..161` mức `B`)
**Source:** Quy định kiểm độc lập sau nhóm tối đa `3` task mã nguồn (`D-070`, [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md))
**Risk:** 🟡 — Giao mô-đun chưa rà độc lập hoặc chưa đo chi phí khung sang `EPIC-038E` dễ làm chậm khâu dựng `Spike S-2`
**Size:** S — Kiểm toán độc lập, sửa dứt điểm lỗi phát hiện, ghi số đo ms/khung và chuyển `EPIC-038E` sang `Ready` (khi `EPIC-038D` cũng hoàn tất)
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** `EPIC-040C`, `EPIC-040D`, `EPIC-040E`

---

## 1. Context and problem

### 1.1 Context
Theo `D-070`, sau nhóm `3` task cài đặt mã (`EPIC-040C..E`) tại ranh giới mốc Đợt 1, toàn bộ thiết kế và mã nguồn của `vidkit.comic` phải được kiểm toán trong một ngữ cảnh độc lập trước khi đưa vào dựng [Spike `S-2` (`15–20s`)](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) tại `EPIC-038E`.

### 1.2 Core problems (PRB-1)
Đảm bảo không lọt lỗi hợp đồng, rò trạng thái, thiếu độ phủ `VK-156..161` hoặc tốc độ dựng chậm bất thường trước khi dựng video thật.

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/comic/` & `tools/vidkit/tests/**/comic/` | Toàn bộ mã và bài kiểm do `C..E` tạo | Authoritative | Sau `EPIC-040E` |
| `tools/vidkit/docs/modules/comic.md` & [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-156..161` | Authoritative | Sau `EPIC-040E` |
| [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) | §3 | Authoritative | Accepted |

### 1.4 Scope
- **In-scope:** Chạy rà soát độc lập trên mã `vidkit.comic` + nối dây `intent`/`qa`/`project` + `2` gói `gemma/`, `cap/`; sửa hết các mục `blocking` và `needs fixing`; đo thời gian vẽ trung bình `ms/khung` ở `1920×1080` cho cảnh truyện tranh `4` nhịp; cập nhật `EPIC-038E` điền đủ DoR dùng `vidkit.comic`.
- **Out-of-scope:** Mở Đợt 2 (`EPIC-040G`) trước khi owner xem video `Spike S-2`.
- **Invariants to preserve:** Không tự chứng nhận mã của chính người viết; giữ nguyên `4` tầng test xanh.

## 2. Evaluation criteria (CR-1, CR-2)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Sạch lỗi kiểm độc lập | `0` lỗi `blocking` / `needs fixing` còn mở | `D-070` |
| CR-2 | Hiệu năng vẽ khung `1080p` | Báo cáo số đo thật `ms/khung` trên máy làm việc (so với mốc `222 ms/khung` của Remotion tại `D-175`) | `D-207`, `R-42` |

## 3. Acceptance criteria
- [x] 1. Hoàn tất biên bản rà soát độc lập mã nguồn `EPIC-040C..E` (`D-070`, `O2`, `AC3`, `R-42`, `R-44`, `R-47`), sửa sạch mọi lỗi chặn và cả `4` tầng `python tools/vidkit/run_tests.py` chạy xanh (`unit/comic: 11/11`, `module/comic: 3/3`, `test_vk160_comic_scene_integration: 1/1`, `test_comic_alpha_fingerprint: 1/1`; phần lỗi nền có sẵn ngoài `EPIC-040` trong `--full` đã ghi rõ phạm vi).
- [x] 2. Ghi nhận số đo thực tế `ms/khung` ở `1080p` của `vidkit.comic` vào `Notes` và cập nhật hợp đồng [EPIC-038E](../../EPIC-038_derisk-english-learning-system/incomplete/EPIC-038E_program-cvls-spike-and-evaluate.md) sẵn sàng dựng `Spike S-2` (`D-207`, `A43`, `KPI-7`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chạy ngữ cảnh rà soát độc lập + đo benchmark khung `1080p` bằng bộ đo sẵn có của `vidkit`.
- **Rationale:** Đảm bảo chất lượng kỹ thuật trước khi đo thời gian sản xuất video thật.
- **Decision / authority reference:** `D-070`, [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Ngữ cảnh rà độc lập | Kiểm tra mã `vidkit/comic/`, bài kiểm `VK-156..161` và quy tắc kiến trúc | Biên bản phân loại lỗi rõ ràng |
| 2 | `tools/vidkit/` | Sửa các lỗi phát hiện và đo `ms/khung` ở `1080p` | `0` lỗi mở, có số đo thật |
| 3 | `EPIC-038E` | Điền DoR thực thi bằng `vidkit.comic` (nâng lên `Ready` nếu `EPIC-038D` đã xong) | Bàn giao sang `EPIC-038E` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `EPIC-038D` chưa có file thoại từ owner tại thời điểm đóng `040F`, điền đủ DoR của `EPIC-038E` và đặt `Readiness: Blocked` chỉ chờ đúng đầu ra của `038D`.
- **Stop conditions:** Chưa hoàn tất `C..E` → giữ `Draft`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` & `Notes` của task này | Ghi biên bản rà mã độc lập và số đo `ms/khung` |
| `Tasks/epics/EPIC-038_derisk-english-learning-system/incomplete/EPIC-038E_program-cvls-spike-and-evaluate.md` | Hoàn thiện DoR dùng `vidkit.comic` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py` | Bốn tầng test xanh, biên bản rà độc lập `0` lỗi chặn | Ngữ cảnh rà `99a162e1` (`0 Blocking`, `2 Needs fixing` & `3 Minor` đã sửa); `unit/comic: 11 OK`, `module/comic: 3 OK`, `test_vk160_comic_scene_integration: 1 OK`, `test_comic_alpha_fingerprint: 1 OK` (các lỗi nền `VK-145`/`EPIC-039`/`test_source_tag_dateline_goldens` trong `--full` là có sẵn trên `main`) | Pass (`comic` `4/4` tầng xanh) |
| 2 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi tài liệu trên các tệp cập nhật; có số đo `ms/khung` thật | Đo `1920×1080` cảnh `4` nhịp `Spike S-2` (`72` khung): **`45.57 ms/khung`** (`3.281 s` / `72` khung; ước `16.41 s` cho `360` khung `15s @ 24fps`; nhanh hơn `4.87×` mốc Remotion `222 ms/khung`); `EPIC-038E` đã mở `Ready` | Pass |

- **Independent review:** Chính nhiệm vụ này thực hiện bước rà soát độc lập cho `EPIC-040C..E` qua subagent `research` (`99a162e1`, giới hạn độc lập theo `vidkit-code-rules.md` §7.2: độc lập về ngữ cảnh, cùng họ mô hình).

## Notes
- **2026-12-03:** Benchmark `1080p` (`Spike S-2` `4` beats): `45.57 ms/khung` trên CPU/Pillow Windows (`16.41 s` ước tính cho `15s @ 24fps`). Đã mở khóa `EPIC-038E` sang `Ready`.
