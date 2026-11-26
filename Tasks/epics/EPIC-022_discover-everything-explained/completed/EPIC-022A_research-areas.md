# EPIC-022A — Khảo sát 9 mảng bằng chứng DA-1 đến DA-9 cho AMN-14

**Status:** ✅ Done (2026-11-26)
**Task type:** Research
**Reasoning demand:** High — Đánh giá thị trường giải thích cơ chế tiếng Việt, đối chiếu rủi ro lệch tệp tên kênh và nguồn hình cho sự kiện hiện đại
**Readiness:** Ready — Đã chốt [Q-035](../../../../Docs/README.md#5-open-question-register) (`PIL-01` + `PIL-02`, `ConMeoBietBoi`, Hybrid)
**Source:** Owner, 2026-11-26 ([D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [SRC-478](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Tên kênh lệch tệp hoặc thiếu nguồn hình hợp pháp cho sự kiện hiện đại có thể loại ngách ngay ở lớp cổng
**Size:** M — Discover mỏng theo [D-015](../../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md) (một buổi làm việc)
**Epic:** [EPIC-022](../README.md)
**Gate:** Discover
**Depends on:** [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [Q-035](../../../../Docs/README.md#5-open-question-register)

---

## 1. Context and problem

### 1.1 Context
`AMN-14` đã có bộ quy chuẩn Tầng 0 (`rules/00..03`), chốt phạm vi ban đầu từ [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) và câu trả lời [Q-035](../../../../Docs/README.md#5-open-question-register). Khảo sát này đo bằng chứng thực địa trên 9 mảng `DA-1..DA-9`.

### 1.2 Core problems (`PRB-1..PRB-5`)
Xem bảng `PRB-1` đến `PRB-5` tại [Discover AMN-14 §2](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §1 (bốn lớp), §4 (`DA-1..DA-10`), §5 (truy vết Clarify) | Authoritative | v1.4 |
| [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) | Toàn bộ khung `§1..§4` | Authoritative | v0.1 (2026-11-26) |
| [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) | §3 (5 chốt phạm vi Discover) | Authoritative | Accepted (2026-11-26) |
| [AMN-11 Discover](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) | §4 (`DA-1`, `DA-5`, `DA-7`) | Reference | v0.5 (2026-11-10) |

### 1.4 Scope
- **In-scope:** Khảo sát YouTube tiếng Việt (`hl=vi&gl=VN`), đọc trang chính sách/nguồn chính thức cho `DA-1..DA-9`, lưu bản chụp vào `Docs/Evidence/SRC-479.tsv`, cập nhật `Discover.md` §4 (`DA-1..DA-9` và bảng `AX-n`) và `Sources.md`.
- **Out-of-scope:** `DA-10`, chấm bảng tổng hợp và đề xuất Gate 2 (`EPIC-022B`), lập `Channel/`, kịch bản hay video thử (De-risk).
- **Invariants to preserve:** Đọc và lưu nguồn thật vào `Docs/Evidence/` trước khi ghi Fact; số liệu không có nguồn giữ nhãn Assumption; giữ nguyên cấu trúc 10 mảng của `Niche-Criteria`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ bằng chứng cho 9 mảng | 9/9 mảng `DA-1..DA-9` có nguồn `SRC-n` đã đọc/đo hoặc lý do chuyển De-risk | PRB-1..5 |
| CR-2 | Kiểm chứng định vị tên kênh & 2 trụ cột | Có số đo tìm kiếm YouTube phân biệt `"ConMeoBietBoi"`, `"Con Mèo Biết Bơi"`, `"kỹ sư chơi ghita"` và chủ đề `PIL-01` + `PIL-02` | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [x] 1. Owner đã chốt [Q-035](../../../../Docs/README.md#5-open-question-register) (`PIL-01` + `PIL-02`, tên kênh `ConMeoBietBoi`, mức lộ mặt Hybrid).
- [x] 2. `DA-1` đến `DA-9` trong [Discover AMN-14](../../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) điền đủ kết luận có nguồn (`SRC-479` lưu tại `Docs/Evidence/` và ghi tại `Sources.md`), kèm bộ nguyên tắc trải nghiệm người xem `AX-1..AX-8` tại `DA-2`.
- [x] 3. Kho 50 chủ đề mở đầu theo `PIL-01` + `PIL-02` được xác nhận (`DA-6`, `CR-23`) cùng phương án nguồn hình `100%` đồ họa tự dựng (`D-155`) + quay Hybrid (`C1`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Đo 12 truy vấn YouTube Việt Nam (`SRC-479.tsv`), đối chiếu chính sách gốc đã đọc (`SRC-228`, `SRC-192`, `SRC-340`, `SRC-114`, `SRC-57`) và kết quả `AMN-11` (`SRC-250`, `SRC-257`).
- **Rationale:** Xác minh nhanh các giả thuyết rủi ro nhất về trùng tên kênh, khoảng trống thị trường và tính hợp lệ chính sách.
- **Decision / authority reference:** [D-157](../../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md` | §4 (`DA-1` đến `DA-9` và `AX-1..AX-8`) |
| `Docs/Niches/AMN-14_Everything-Explained/Sources.md` & `Docs/Evidence/SRC-479.tsv` | Danh mục và bản lưu 106 dòng kết quả đo YouTube VN |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm mục `Q-035` tại `Docs/README.md` §5 | Trạng thái `Closed` | [Docs/README.md §5](../../../../Docs/README.md#5-open-question-register) | Pass |
| 2 | Đọc `Discover.md` §4 & kiểm `Docs/Evidence/SRC-479.tsv` | Đủ 9 mảng và bảng `AX-1..AX-8`, `SRC-479.tsv` có dữ liệu thật | [`SRC-479.tsv`](../../../../Docs/Evidence/SRC-479.tsv) | Pass |
| 3 | Chạy `python3 .github/scripts/check_docs.py --diff` | `0` lỗi liên kết, nguồn và cấu trúc | Kết quả kiểm tra cuối phiên | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md); đã tự đối chiếu quy tắc chất lượng dữ liệu.

## Notes (written when done)
Hoàn tất 2026-11-26: `SRC-479.tsv` cho thấy `"kỹ sư chơi ghita"` trùng 10/10 video dạy guitar, còn `ConMeoBietBoi` sạch đối thủ trùng tên nhưng bản có dấu `"Con Mèo Biết Bơi"` lẫn vào nhạc thiếu nhi; khoảng trống rõ nhất nằm ở góc kỹ sư bóc tách cơ chế từ sự kiện thời sự (`nổ bình gas`, `mã hóa đầu cuối`).
