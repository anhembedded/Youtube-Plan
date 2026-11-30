# EPIC-034B — Thiết kế EPIC-034A đạt rà độc lập

**Status:** 🟡 In progress
**Task type:** Review
**Reasoning demand:** High — rà bảy tính năng và các thiết kế cũ bị sửa, trong ngữ cảnh mới, chỉ đọc.
**Readiness:** Ready — D-191 đã viết (EPIC-034A).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — thiết kế lọt lỗi chặn vào các task mã chạy song song.
**Size:** M — một bản ghi lớn, có thể nhiều vòng.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập của `vidkit` (D-070): người rà không phải người viết, ngữ cảnh mới, chỉ đọc. Các task C đến J chạy song song sau B, nên lỗi thiết kế phải bắt ở đây.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi thiết kế lộ ra khi đã viết mã ở nhiều task cùng lúc | Không ai ngoài người viết đọc thiết kế trước khi chia việc | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | toàn bộ | Authoritative | bản của A |
| [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md) | §2 CR-1 đến CR-4, §3 | Authoritative | bản của A |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** đọc thiết kế, bảng thiết kế cũ phải sửa, hợp đồng C đến J; ghi biên bản trong tệp này.
- **Out-of-scope:** sửa thiết kế (A sửa, rồi rà lại phần sửa).
- **Invariants to preserve:** người rà không sửa tệp nào ngoài biên bản; không tự chứng nhận..

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 lỗi chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Biên bản rà ghi từng phát hiện theo nhóm chặn, lớn, nhỏ; vòng cuối không còn lỗi chặn hay lỗi lớn (CR-1).
- [ ] 2. Người rà xác nhận CR-1 đến CR-4 của A và bảng thiết kế cũ phải sửa không sót bản ghi, quy trình hay hướng dẫn nào nhắc tới lệnh bị đổi.
- [ ] 3. Mỗi hợp đồng C đến J đặt `Ready` có lệnh kiểm chạy được.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà độc lập theo D-070 trong ngữ cảnh mới, chỉ đọc; mỗi vòng một biên bản trong tệp này.
- **Rationale:** người viết không tự chứng nhận việc của mình.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tệp ở §1.3 | Đọc, chạy lệnh kiểm, ghi phát hiện | Biên bản vòng 1 |
| 2 | Phần đã sửa | Rà lại | Biên bản vòng sau |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** người rà là người đã viết phần được rà.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Tệp này (biên bản) | Thêm biên bản từng vòng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc biên bản | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Đọc biên bản | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Đọc biên bản | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Đây là task rà.

## Rà độc lập lần 1 (2026-11-30, ngữ cảnh rà mới, chỉ đọc): không đạt

Người rà đối chiếu D-191 với mã `tools/vidkit` và xác nhận phần lớn dữ kiện ở §1; thiếu một dữ kiện quan trọng: `SoundCue` không mang loại giọng, nhạc hay tiếng động.

| Nhóm | Phát hiện | Đã sửa ở |
| :--- | :--- | :--- |
| Chặn (2) | Cue không mang loại nên `video-sound` không tách giọng và nhạc; C, D, E, H, I sửa chung tệp và E, H, I cần `record_data` trước | D-191 §3.5 (phân loại theo đường dẫn), §3.0 (hai chuỗi D → E → F, E → G và D → C → H → I), §3.2a (D làm `record_data`); README epic, TRACKING, hợp đồng C đến I |
| Lớn (9) | Tệp trộn phụ bị chuẩn hóa độ to, `bed_below_db` là hiệu `mean_db` chứ không phải LUFS; gốc lớp chưa đủ cụ thể; `qa` không lấy được `pointer`; `LINT-GLYPH`, `LINT-CONTRAST` cần dữ liệu lớp không có; cách đo tương phản báo nhầm chữ có viền và vẽ khung quá nhiều; ngưỡng 8 mức không có nguồn; `sample` ghi tệp và thiếu định nghĩa; bảng thiết kế cũ thiếu tài liệu mô-đun, mẫu QC, thang rà; thiếu đích thời gian tờ 20 khung | D-191 §3.1, §3.2, §3.3, §3.4, §3.5, §3.7, §3.9; hợp đồng D đến J |
| Nhỏ (13) | Vùng an toàn khác lề `Theme`; khung cuối của cảnh; `--join` ở cắt thẳng; `subjects` với ảnh bị cắt; khóa trùng của `record_data`; `frames` khi chỉ có `--compare`; `pointer` làm đổi JSON cũ; mức và mã thoát của `SOUND-*`; `subtitle.box` khi không in; điều kiện dừng của I; sổ thời gian theo `project.output`; lệnh kiểm chưa chạy được; chữ cũ trong E và J; phông `.notdef` rỗng | D-191 §3.1 đến §3.7, §3.10; hợp đồng |

Người rà chưa kiểm: chạy test hay lệnh; đọc trực tiếp D-072, D-076, D-186, SRC-531; `tests/fakes` có giả của `MediaMeter` không; `Camera.transform_at` phụ thuộc khổ khung; toàn bộ bảng DoR của B, J, K.

## Rà độc lập lần 2 (2026-11-30, ngữ cảnh rà mới, chỉ đọc, phạm vi phần sửa của lần 1): không đạt

Người rà xác nhận đã sửa xong: tệp trộn phụ không chuẩn hóa và đơn vị `mean_db`; ngưỡng so ảnh 0; ước lượng `sample`; bảng thiết kế cũ; đích thời gian tờ 20 khung. Còn lại:

| Nhóm | Phát hiện | Đã sửa ở |
| :--- | :--- | :--- |
| Chặn (1) | Phân loại cue theo thư mục sai: `VP-021_en`, `VP-014_en`, `VP-016_en` để nhạc và tiếng động chung một thư mục | D-191 §3.5: phân loại theo tệp cảnh (`voice`, `music`, tên `<m.id>_`, tên `<sfx.id>_`); hợp đồng H |
| Lớn (4) | Hai chuỗi vẫn chung tệp mã; gốc lớp không tới được bộ dựng và lint; pointer sai trong tệp `include` và hai dạng khác nhau; `subjects` thiếu đường đi dữ liệu, mâu thuẫn hệ tọa độ, `LINT-CONTRAST` đo nhầm tấm nền của thẻ | D-191 §3.0 (một chuỗi D → E → F → G → C → H → I), §3.2 (`SceneSpec.origin`, `BuiltVideo.origins`, một dạng pointer), §3.3 (`subjects` sau khi cắt, đường đi qua `SceneScope` và nhà máy lớp, `glyph_only`); hợp đồng C đến I |
| Nhỏ (7) | Phông theo vai trò; `Finding.fix`; `CONTRACTS.md` dòng 217; `ring` và viền cố định điểm ảnh; lệnh kiểm cần `prepare.py`, dự án có nhạc, chỗ trống `<bản cũ>`; `SOUND-UNDER` thiếu ngưỡng giọng và biên; ca biên (cảnh rỗng, mọi khung có chuyển động, bộ mã hóa `auto`, doctest `MediaMeter`) | D-191 §3.1, §3.3, §3.5, §3.7, §3.8, §3.9, §3.10; hợp đồng |

Người rà chưa kiểm: chạy test hay lệnh; Remotion có dùng phông vai trò của gói không; bên trong `CheckRow`, `EncoderChooser`, `RoleFontSource`, `TextLayer`; từng bước của J; `$lang` trong mảng `layers`; 13 lỗi nhỏ của vòng 1 từng cái một.

**Đã hết hai vòng rà theo quy tắc `develop-vidkit`.** Phần sửa của vòng 2 chưa được ai rà. Chạy vòng 3 hay không là quyết định của owner.

## Resume
- **Kết quả đã kiểm:** vòng 1 và vòng 2 FAIL; mọi phát hiện đã sửa ở D-191 bản 1.2 và các hợp đồng (2026-11-30).
- **Tiêu chí chưa đạt:** 1 (vòng cuối không còn lỗi chặn hay lỗi lớn), 2, 3.
- **Chặn:** hết hai vòng rà; cần owner quyết: rà vòng 3 phần sửa của vòng 2, hay chấp nhận rủi ro và để rà mã EPIC-034K bắt lỗi còn lại.
- **Việc kế tiếp:** theo quyết định của owner.
