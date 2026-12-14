# EPIC-045B — Đưa Mẫu Thị giác Đã Duyệt của `EP-01` vào `Best-Practice-Visuals` cho `EP-02+`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — Trích khung hình đã duyệt sau khi `EP-01 HG-3` khóa và ghi vào chỉ mục `BP-nn` sẵn có
**Readiness:** Blocked — Chờ Owner ký phê duyệt `EP-01 HG-3` (theo `AGENTS.md`, chỉ mẫu đã được Owner duyệt mới được đưa vào `Best-Practice-Visuals` / `visual-references`)
**Source:** Owner trong chat (`2026-12-13`) + quy tắc `visual-references` trong `AGENTS.md`
**Risk:** 🟢 — Chỉ bổ sung ảnh tham chiếu `< 50 MiB` và cập nhật bảng `BP-nn`
**Size:** S — Trích `4–5` khung tham chiếu từ `VP-039_en` và cập nhật `Best-Practice-Visuals/README.md`
**Epic:** [EPIC-045 README](../README.md)
**Gate:** Implement / Post-EP01
**Depends on:** `EP-01 HG-3` (`08_FINAL_QC.md`)

---

## 1. Context and problem

### 1.1 Context
`VP-039_en` đã phát triển nhiều mẫu bố cục **Dark Cinematic** (nền phim lưu trữ phủ tối `75%` + typography Editorial), trong đó Owner đã chấm `8.0/10` trên 12 contact sheet ([`D-217`](../../../../Docs/Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)): nổi bật nhất là **`21 / 30` (`S09`, `9/10`)**, **`Tracing the Source` (`S28`, `9/10`)**, **`Same Case` (`S05`, `8.5/10`)**, **`K-50M's Lineage` (`S25–S27`, `8.5/10`)**, **`Three Eras` (`S51`, `8.5/10`)**, **`End Screen` (`S54`, `8.5/10`)**; đồng thời chỉ rõ các cảnh cần tránh lỗi *Container Addiction* (`S12 SKS` `6.5`, `S53 Selected Sources` chữ nhỏ `6.5`, `S45 UH-1/AH-1G` hai card `7.0`, `S06 Wood & Alloy` 3 hộp `8.0` $\rightarrow$ đã lưu sơ đồ khắc phục tại [`BP-05`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/BP-05_unified-canvas-anti-container-schematic.png)). Sau khi `EP-01 HG-3` khóa, `EPIC-045B` sẽ trích các khung `8.5–9/10` làm `BP-06+` trong `Channel/Best-Practice-Visuals/` kèm ghi chú áp dụng `D-217` cho `EP-02+`.

### 1.2 Core problems (`PRB-1`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các bài học thị giác thành công của `EP-01` còn nằm rải rác trong `VP-039_en` / `VP-037` / `08_FINAL_QC.md` | Chưa tổng hợp các khung đã qua duyệt của `EP-01` vào kho chuẩn `Channel/Best-Practice-Visuals/` | `EP-02+`, `write-storyboard` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md) | §5 (`HG-3` phải ở trạng thái đã duyệt) | Authoritative | Chờ duyệt `HG-3` |
| [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md) | Toàn bộ danh mục `BP-01..05` & quy tắc `D-217` | Authoritative | Đã có `BP-05` (`D-217`) |
| [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/project.json`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/project.json) | `S05`, `S06`, `S15a/b`, `S23..S28`, `S45`, `S53`, `S54` | Reference | Commit `b4177f76` |

### 1.4 Scope
- **In-scope:** Trích ảnh PNG/JPG (`< 50 MiB`) từ các khung được Owner xác nhận đạt ở `EP-01 HG-3` vào `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/` và ghi thêm mã `BP-05+` vào `README.md`.
- **Out-of-scope:** Không chỉnh sửa `EP-01`; không thay đổi mẫu `BP-01..04` đã khóa trước đó.
- **Invariants to preserve:** Chỉ đưa vào kho mẫu những khung thật sự đã được Owner phê duyệt (`HG-3`), ghi kèm bài học `vN -> vN+1` và mỗi tệp `< 50 MiB` (`D-028`).

---

## 2. Evaluation criteria (`CR-1`)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tối thiểu 4 mẫu mới từ `EP-01` được lập chỉ mục `BP-nn` kèm ảnh mẫu & quy tắc tái dùng | Đọc `Channel/Best-Practice-Visuals/README.md` thấy đủ mã `BP-nn`, đường dẫn ảnh hợp lệ và link về `EP-01` | PRB-1 |

---

## 3. Acceptance criteria
- [ ] 1. Kiểm tra `EP-01 long/en/08_FINAL_QC.md` §5 đã có phê duyệt **`HG-3`** từ Owner trước khi thực hiện.
- [ ] 2. Lưu các ảnh khung mẫu đã duyệt vào `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/` (mỗi file `< 50 MiB`, không chứa nội dung bị cấm `[BAN-06]`).
- [ ] 3. Cập nhật `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md` với mã `BP-nn` mới, quy tắc bố cục và bài học `EP-01` (`CR-1`).
- [ ] 4. Chạy `python3 .github/scripts/check_docs.py` đạt `exit 0`.

---

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Mở task ngay sau khi `EP-01 HG-3` khóa, trích các frame chuẩn từ `VP-039_en` bằng `vidkit video-frame` (hoặc copy từ `plates/` kết hợp với overlay) và cập nhật nối tiếp danh mục `BP-nn`.
- **Rationale:** Đảm bảo `Best-Practice-Visuals` chỉ chứa mẫu đã được kiểm định bởi Owner ngoài thực tế.
- **Decision / authority reference:** `AGENTS.md` (quy tắc `visual-references`), `EP-01 HG-3`.

### 4.2 Execution plan
| Step | Target file | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `EP-01/long/en/08_FINAL_QC.md` | Xác nhận `HG-3` đã khóa và Owner không còn phản hồi sửa mẫu | Điều kiện mở khóa đạt |
| 2 | `Channel/Best-Practice-Visuals/` | Lưu ảnh tham chiếu từ `VP-039_en` (`S06`, `S15b`, `S27`, `S45`, `S53/S54`) | Có ảnh tham chiếu sắc nét, `< 50 MiB` |
| 3 | `Channel/Best-Practice-Visuals/README.md` | Thêm mục `BP-05+` mô tả khi nào dùng, cấu trúc lớp và lỗi cần tránh | Tài liệu `Tầng 6` trỏ dùng trực tiếp |
| 4 | Repo check | Chạy `status_page.py` & `check_docs.py` | Exit `0` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu Owner yêu cầu sửa một khung cụ thể trước khi duyệt `HG-3`, chỉ ghi các khung không bị trả sửa hoặc đợi sửa xong `EP-01`.
- **Stop conditions:** Dừng ngay nếu `EP-01 HG-3` vẫn đang ở trạng thái `PENDING_OWNER_REVIEW`.

---

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md` | Bổ sung bảng mẫu `BP-nn` từ `EP-01` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/` | Ảnh tham chiếu trích từ `VP-039_en` |

---

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra `OWNER_HG3_BLOCK` trong `08_FINAL_QC.md` | `status: APPROVED` và có ngày/tên Owner | Not done | Not done |
| 2 | Kiểm tra file ảnh mới trong `Channel/Best-Practice-Visuals/` | Mọi ảnh `< 50 MiB`, mở xem rõ chữ/bố cục | Not done | Not done |
| 3 | Kiểm tra `Channel/Best-Practice-Visuals/README.md` | Có đủ dòng `BP-nn` mới trỏ đúng file ảnh | Not done | Not done |
| 4 | `python3 .github/scripts/status_page.py; python3 .github/scripts/check_docs.py` | Exit `0` | Not done | Not done |

- **Independent review:** Not required (`HG-3` đã là bước duyệt trực tiếp của Owner).

## Notes (written when done)
Chưa thực hiện — chờ `EP-01 HG-3`.
