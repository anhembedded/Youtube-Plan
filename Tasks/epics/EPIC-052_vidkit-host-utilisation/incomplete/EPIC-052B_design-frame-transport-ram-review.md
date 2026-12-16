# EPIC-052B — Thiết kế đường trả khung, chia sẻ ảnh, hậu kiểm và đệm cảnh

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** High — đổi hợp đồng giữa bộ dựng song song, bộ đệm cảnh và bộ mã hóa, kèm vòng đời bộ nhớ chung khi lỗi
**Readiness:** Ready — các số đo đã có; owner đã chốt [D-235](../../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md) và [D-236](../../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md)
**Source:** Owner, chat 2026-12-16: *"tạo epic push, tui sẽ làm sau"*, sau khi đọc bản soát hiệu năng
**Risk:** 🟡 — thiết kế sai vòng đời bộ nhớ chung có thể treo bản dựng hoặc rò RAM
**Size:** M — một tài liệu thiết kế và hợp đồng của `EPIC-052C`, `EPIC-052D`
**Epic:** [EPIC-052](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Sau khi bỏ việc vẽ thừa (`EPIC-052A`), bản thử cho thấy ba giới hạn kế tiếp: khung đi qua ống, RAM theo số tiến trình, và hậu kiểm. Số đo ở [bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Đường trả khung có trần khoảng 164 khung mỗi giây dù thêm tiến trình (`PF-4`) | Mỗi khung 6,2 MB được đóng gói rồi gửi qua một ống, tiến trình cha nhận lần lượt | C3 |
| PRB-2 | Video dài không chạy được nhiều tiến trình: thử 8 tiến trình chỉ còn 0,08 đến 0,39 GiB RAM trống (`PF-5`) | `restore_picture` chép riêng mọi ảnh (740 MiB mỗi tiến trình ở `VP-039_en`); OpenBLAS giữ thêm khoảng 354 MiB | C3 |
| PRB-3 | Số tiến trình mặc định không xét RAM, và tài liệu nói khác mã | `workers_for` chặn ở 4; `USAGE.md` và `VK-32` ghi "số nhân trừ một" | C3 |
| PRB-4 | Hậu kiểm mất 23,0 s cho video 63 s (`PF-6`) | Năm lượt ffmpeg nối nhau; riêng `signalstats` 11,0 s | C3 |
| PRB-5 | Đệm cảnh của video dài luôn bị xóa một phần (`PF-7`) | Trần mặc định 8 GiB so với nhu cầu ước lượng 11,1 GiB; tệp `.mkv.part` bỏ dở không được dọn | C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) | §1, §3 | Authoritative | 2026-12-16, `eb76d33e` |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | `_start`, `_chunk`, `ParallelSceneRenderer.raw_ranges` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/render/impl/shared_memory_picture_sharer.py` | `restore_picture`, `SharedMemoryPictureSharer.sharing` | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/render/impl/cached_scene_renderer.py` | `_cached`, `_store_live`, `_compare` (nơi còn giữ khung) | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | `FfmpegMeter._run` và các phép đo | Authoritative | `eb76d33e` |
| `tools/vidkit/vidkit/media/impl/ffv1_segment_store.py` | `_files`, `prune`, `clear` | Authoritative | `eb76d33e` |
| [D-205](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md) | §3.1 | Authoritative | Đệm theo cảnh |

### 1.4 Scope
- **In-scope:** tài liệu `tools/vidkit/docs/reviews/design_epic052.md`; đưa `EPIC-052C` và `EPIC-052D` lên `Ready`; đo thêm bằng bản thử để ngoài kho khi cần.
- **Out-of-scope:** sửa mã; GPU (`EPIC-052E`).
- **Invariants to preserve:** khung trùng từng byte và đúng thứ tự; bộ nhớ có giới hạn dù video dài bao nhiêu; `spawn`, không `fork`; lỗi trong tiến trình con vẫn là `RenderError` có tên cảnh; chạy được trên Linux; mỗi lớp có hành vi là một lớp trừu tượng cộng cài đặt.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không để lại bộ nhớ chung hay tiến trình con sau lỗi, Ctrl+C hay bộ mã hóa dừng sớm | Có kịch bản test cho từng trường hợp | PRB-1, PRB-2 |
| CR-2 | Lợi ích đo được | Mỗi lựa chọn có số đo trên `VP-040_en` hoặc `VP-039_en` | PRB-1 đến PRB-5 |
| CR-3 | Thay đổi hợp đồng nhỏ nhất | Đếm số lớp trừu tượng phải đổi | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Tài liệu thiết kế so ít nhất hai lựa chọn cho mỗi PRB theo CR-1 đến CR-3 và chọn một, có số đo (C3).
- [ ] 2. Thiết kế nói rõ ai giải phóng một ô bộ nhớ chung và khi nào, kể cả khi bộ đệm cảnh còn giữ khung (CR-1, AC3).
- [ ] 3. `EPIC-052C` và `EPIC-052D` đủ DoR-1 đến DoR-7 (C3).

## 4. Approach

### 4.1 Selected solution
Các ứng viên để so, chưa chốt:

| PRB | Ứng viên | Điều đã biết |
| :--- | :--- | :--- |
| PRB-1 | SL-01 vòng ô bộ nhớ chung: tiến trình con ghi RGB thẳng vào ô, ống chỉ chở tên ô · SL-02 mỗi tiến trình con tự mã hóa một đoạn rồi ghép | SL-01 đã thử: 40,4 xuống 33,9 s ở 8 tiến trình. SL-02 chưa đo |
| PRB-2 | SL-03 ảnh đọc thẳng trên bộ nhớ chung, không chép · SL-04 chỉ gửi ảnh của cảnh đang vẽ; cả hai kèm `OPENBLAS_NUM_THREADS=1` cho tiến trình con | Biến này đưa RAM riêng sau khi nạp numpy từ 371 xuống 18 MiB |
| PRB-3 | SL-05 số nhỏ hơn giữa "số nhân thật cộng hai" và "RAM trống chia RAM ước lượng mỗi tiến trình" · SL-06 chia RAM trống theo số đo của tiến trình đầu tiên sau khi nạp cảnh | Hiện trạng bão hòa ở 8 tiến trình trên 6 nhân |
| PRB-4 | SL-07 thêm `-vn` cho hai lượt tiếng và chạy các lượt cùng lúc · SL-08 gộp một lượt · SL-09 cắt lượt `signalstats` theo đoạn | SL-08 đã đo: 11,8 s so với 16,7 s tổng năm lượt. SL-07 và SL-09 chưa đo |
| PRB-5 | SL-10 trần theo số khung và chỗ trống của ổ đĩa · SL-11 giữ 8 GiB và báo trước khi không đủ; cả hai kèm dọn `.part` cũ | Ổ C còn 38 GB ngày đo |

- **Decision / authority reference:** thiết kế trong phạm vi epic; PRB-3 theo [D-236](../../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md), chỉ còn chọn công thức.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Bản thử để ngoài kho | Đo các ứng viên chưa có số | Bảng so theo CR-2 |
| 2 | `tools/vidkit/docs/reviews/design_epic052.md` | Viết lựa chọn, hợp đồng, vòng đời ô nhớ, kế hoạch test, mục tiêu cho cả lệnh `video-make` | AC 1, AC 2 |
| 3 | `EPIC-052C`, `EPIC-052D` trong `incomplete/` | Điền đầu vào, kế hoạch và bảng kiểm | `Readiness: Ready` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** không đo được RAM trống trên một hệ điều hành thì tính theo số nhân và giới hạn ở 4.
- **Stop conditions:** lựa chọn tốt nhất cần một gói mới, hoặc làm đổi điểm ảnh.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/reviews/design_epic052.md` | Tài liệu thiết kế |
| `EPIC-052C`, `EPIC-052D` trong `incomplete/` | Hợp đồng `Ready` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc tài liệu thiết kế, đối chiếu CR-1 đến CR-3 | Mỗi PRB có ít nhất hai lựa chọn và một số đo | Not done | Not done |
| 2 | Đọc mục vòng đời ô nhớ | Có đủ bốn đường: xong, lỗi vẽ, bộ mã hóa dừng, Ctrl+C | Not done | Not done |
| 3 | `python .github/scripts/check_docs.py` | Không có phát hiện | Not done | Not done |

- **Independent review:** Pending fresh reviewer context, rà thiết kế trước khi bắt đầu `EPIC-052C` ([D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md)).

## Notes (written when done)
Not done.
