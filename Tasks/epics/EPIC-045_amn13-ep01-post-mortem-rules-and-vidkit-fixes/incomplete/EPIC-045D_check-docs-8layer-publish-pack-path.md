# EPIC-045D — Cập nhật `check_docs.py` Nhận diện `long/<lang>/publish/Publish-Pack.md`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — Đọc chính xác rule §7d trong `check_docs.py`, giữ tương thích ngược cho các tập cũ và thêm đường dẫn `long/<lang>/publish/Publish-Pack.md`
**Readiness:** Ready — Đã kiểm chứng trực tiếp dòng 258–326 của `check_docs.py` khi kiểm `EP-01`
**Source:** Owner trong chat (`2026-12-13`) + lỗi `check_docs.py` trên `EP-01` (`b4177f76`)
**Risk:** 🟢 — Chỉ sửa script kiểm tài liệu; verify ngay bằng `check_docs.py` trên toàn bộ ~1,780 file
**Size:** S — Sửa ~20 dòng Python trong `.github/scripts/check_docs.py` và bổ sung 1 unit/smoke check nếu có
**Epic:** [EPIC-045 README](../README.md)
**Gate:** Implement / Repo Tooling
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Theo hệ thống sản xuất 3×8 (`D-141`), mỗi biến thể ngôn ngữ/định dạng đặt gói xuất bản trong `long/<lang>/publish/Publish-Pack.md` hoặc `short/<lang>/publish/Publish-Pack.md`. Tuy nhiên, rule §7d trong `.github/scripts/check_docs.py` (dòng 260–325) hiện chỉ tìm `Publish-Pack.md` ở **gốc thư mục video** (`Videos/<slug>/Publish-Pack.md`) kèm các tiêu đề cũ `### 1.5.`, `### 2.1.`, `### 2.3.`. Điều này buộc `EP-01` phải giữ thêm 1 file wrapper ở gốc tập mới qua được CI check.

### 1.2 Core problems (`PRB-1`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tập phim 8 tầng phải tạo file `Publish-Pack.md` trùng ở gốc thư mục tập để vượt `check_docs.py` | `check_docs.py` §7d chưa quét `long/*/publish/Publish-Pack.md` / `short/*/publish/Publish-Pack.md` và vẫn áp dụng bắt buộc cấu trúc mục `Short` cho phim `long` | Mọi tập `D-141` (`AMN-13`, `AMN-8`, `AMN-14`, `AMN-15`) |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [`.github/scripts/check_docs.py`](../../../../.github/scripts/check_docs.py) | Mục `# 7d.` (`#L258-L326`) | Authoritative | Baseline commit `44b06026` |
| [`Docs/Documentary-System/common/artifact-templates/Publish-Pack.template.md`](../../../../Docs/Documentary-System/common/artifact-templates/Publish-Pack.template.md) | Cấu trúc chuẩn gói xuất bản `8` tầng | Authoritative | Baseline commit `44b06026` |

### 1.4 Scope
- **In-scope:** Mở rộng `.github/scripts/check_docs.py` §7d để chấp nhận khi có `Publish-Pack.md` ở gốc (tương thích ngược) HOẶC `long/<lang>/publish/Publish-Pack.md` / `short/<lang>/publish/Publish-Pack.md` khớp `VP-*/build-manifest.json`; tách kiểm định caption ngắn (`### 2.1.`/`2.3.`) áp dụng đúng cho format Short thay vì ép vào bản dài YouTube-only.
- **Out-of-scope:** Không xóa các `Publish-Pack.md` gốc của các tập đã đóng (`AMN-8`, `who-controlled-the-village`, `EP-01`) trừ khi có lệnh riêng.
- **Invariants to preserve:** Mọi tập đang pass trong `check_docs.py` (`1,784` files) phải tiếp tục pass `100%`; không nới lỏng kiểm tra `build-manifest.json` (`sha256_12`) hay quy tắc chống rò mã nội bộ.

---

## 2. Evaluation criteria (`CR-1..2`)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chấp nhận cấu trúc 8 tầng mà không vỡ các tập cũ | `python3 .github/scripts/check_docs.py` thoát mã `0` trên toàn repo, đồng thời pass bài test trên thư mục giả lập chỉ có `long/en/publish/Publish-Pack.md` | PRB-1 |
| CR-2 | Vẫn bắt lỗi thiếu `Publish-Pack.md` thật sự | Nếu 1 thư mục tập có `build-manifest.json` mà không có cả file gốc lẫn `long|short/*/publish/Publish-Pack.md`, `check_docs.py` vẫn báo `FAIL` | PRB-1 |

---

## 3. Acceptance criteria
- [ ] 1. Cập nhật `.github/scripts/check_docs.py` §7d để tìm `Publish-Pack.md` ở cả `<video>/Publish-Pack.md` lẫn `<video>/{long,short}/*/publish/Publish-Pack.md` (`CR-1`, `CR-2`).
- [ ] 2. Với `Publish-Pack.md` thuộc `long/*/publish/`, kiểm tra đủ khối tiêu đề, mô tả YouTube sạch mã nội bộ và bình luận ghim thay vì bắt buộc mục `Facebook Reels` / `TikTok` vốn chỉ áp dụng cho `short` (`CR-1`).
- [ ] 3. Kiểm chứng cả trường hợp thiếu file vẫn fail và toàn repo `python3 .github/scripts/check_docs.py` thoát mã `0` (`CR-1`, `CR-2`).

---

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Giữ nguyên kiểm tra chặt chẽ với `<video>/Publish-Pack.md` legacy (để 100% các tập cũ không đổi hành vi), và bổ sung nhánh quét `<video>/(long|short)/<lang>/publish/Publish-Pack.md` khớp `PUBLISH_PACK` template của `Documentary-System`.
- **Rationale:** Zero breaking change cho các tập `AMN-8`/`AMN-13` cũ, đồng thời giải phóng các tập `D-141` mới khỏi việc tạo file wrapper ở gốc.
- **Decision / authority reference:** `D-141`, `.github/scripts/check_docs.py`.

### 4.2 Execution plan
| Step | Target file | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `.github/scripts/check_docs.py` | Đọc trọn đoạn `# 7d.` và thiết kế điều kiện phân nhánh Legacy vs 8-layer (`long`/`short`) | Rõ tiêu chí không trùng lặp |
| 2 | `.github/scripts/check_docs.py` | Áp dụng sửa đổi cho §7d | Nhận diện đúng `long/<lang>/publish/Publish-Pack.md` |
| 3 | Kiểm chứng | Chạy `python3 .github/scripts/status_page.py; python3 .github/scripts/check_docs.py` và kiểm case biên | Exit `0` toàn repo |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát hiện bất kỳ `Publish-Pack.md` cũ nào đang dựa vào check mới bị fail ngoài dự kiến, giữ nguyên rule cho legacy file.
- **Stop conditions:** Dừng ngay nếu thay đổi làm giảm tỷ lệ phát hiện tập thiếu `Publish-Pack.md`.

---

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.github/scripts/check_docs.py` | Hỗ trợ đường dẫn & schema `Publish-Pack.md` của hệ thống 8 tầng |

---

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Xem diff `.github/scripts/check_docs.py` §7d | Hỗ trợ cả hai đường dẫn gốc và `*/publish/Publish-Pack.md` | Not done | Not done |
| 2 | Kiểm tra điều kiện với `long/*/publish/Publish-Pack.md` | Không đòi mục `### 2.1.` Short khi đang kiểm gói Long-only | Not done | Not done |
| 3 | `python3 .github/scripts/status_page.py; python3 .github/scripts/check_docs.py` | `OK:` và exit `0` | Not done | Not done |

- **Independent review:** Not required (`check_docs.py` CI gate check verifies toàn repo).

## Notes (written when done)
Chưa thực hiện.
