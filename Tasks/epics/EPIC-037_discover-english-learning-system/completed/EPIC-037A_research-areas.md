# EPIC-037A — Khảo sát 9 mảng bằng chứng DA-1 đến DA-9 cho AMN-15

**Status:** ✅ Done (2026-12-02)
**Task type:** Research
**Reasoning demand:** High — Cần đánh giá thực địa thị trường học tiếng Anh trên YouTube VN, chính sách Made for Kids / Inauthentic Content, bản quyền sách giáo khoa và độ tự nhiên của giọng AI
**Readiness:** Ready — Đã chốt [Q-050](../../../../Docs/README.md#5-open-question-register) tại [D-203](../../../../Docs/Decisions/D-203_amn15-discover-scope-q050.md)
**Source:** Owner, 2026-12-02 ([D-202](../../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md), [SRC-544](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Dễ đụng cổng loại ở lớp 0 (`CR-36` Made for Kids, `C5 c` nội dung lặp từ template) hoặc lệch định vị đối thủ
**Size:** S — Discover mỏng ưu tiên `Mức 0` theo [D-015](../../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md) (ngân sách đề xuất `4–6` giờ làm việc, chưa phải ước tính chi tiết)
**Epic:** [EPIC-037](../README.md)
**Gate:** Discover
**Depends on:** [D-202](../../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md), [Q-050](../../../../Docs/README.md#5-open-question-register)

---

## 1. Context and problem

### 1.1 Context
Owner đã mở ngách ứng viên `AMN-15` vào Discover mỏng ([D-202](../../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md)) dựa trên đề xuất kênh học tiếng Anh ([SRC-544](../../../../Docs/README.md#7-source-register)). Khảo sát này đo bằng chứng thực địa cho 9 mảng `DA-1..DA-9` và kiểm chứng các điểm mù đã tách tại `Discover.md §2`.

### 1.2 Core problems (`PRB-1..PRB-6`)
Xem bảng `PRB-1` đến `PRB-6` tại [Discover AMN-15 §2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#2-problems).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §1 (bốn lớp), §4 (`DA-1..DA-10`) | Authoritative | v1.4 |
| [Discover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) | §1–§4 (`Mức 0..2`, `H1..H6`, `SL-01..04`) | Authoritative | v0.3 (2026-12-02) |
| [Đánh giá SL-04](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md) | §1–§5 (ứng viên series `SL-04`, dải thời lượng, `4` format) | Reference | v0.2 (2026-12-02) |
| [D-202](../../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md) | §3 (ranh giới Discover và kỷ luật bằng chứng) | Authoritative | Accepted (2026-12-02) |
| [YouTube-Policies-Compliance](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md) | Toàn bộ quy định nguyên bản & AI | Reference | v1.1 |

### 1.4 Scope
- **In-scope:** Ưu tiên `Mức 0` trong ngân sách đề xuất `4–6` giờ (trả lời khán giả cụ thể, cách họ học tiếng Anh trên YouTube, khoảng trống đối thủ, điểm khác biệt thực hành của `AMN-15`, chính sách *Made for Kids* / *Inauthentic Content* và bản quyền *Global Success* nếu giữ nhánh SGK); kiểm chứng sơ bộ `H1`, `H2`, `H6` bằng `.github/scripts/youtube_search.py`; kiểm tra `Mức 1` (độ tự nhiên giọng nói, định dạng hợp nguồn lực) và ghi nhận cơ bản `Mức 2`; lưu bằng chứng vào `Docs/Evidence/` và cập nhật `Discover.md §4` (`DA-1..DA-9`, `AX-n`).
- **Out-of-scope:** `DA-10`, chấm bảng tổng hợp và đề xuất Gate 2 (`EPIC-037B`); không kiểm chứng tại bàn các giả thuyết De-risk (`H3`, `H4`, `H5`); không lập kênh, dựng video hay xây `Vocabulary Database`.
- **Invariants to preserve:** Đọc và lưu nguồn thật vào `Docs/Evidence/` trước khi ghi Fact; không sử dụng số liệu chưa kiểm của [SRC-544](../../../../Docs/README.md#7-source-register) làm Fact; giữ nguyên cấu trúc 10 mảng của `Niche-Criteria`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ bằng chứng cho 9 mảng | 9/9 mảng `DA-1..DA-9` có nguồn `SRC-n` đã đọc/đo hoặc lý do chuyển De-risk | PRB-1..6 |
| CR-2 | Kiểm chứng `H1`, `H2`, `H6` & bằng chứng `SRC-544` | Có số đo YouTube VN cho phân khúc chốt ở `Q-050` (*Natural English*, từ vựng chương trình nếu chọn, đối thủ hiện có) và đối chiếu bản quyền SGK nếu liên quan | PRB-1, PRB-2, PRB-5 |

## 3. Acceptance criteria
- [x] 1. Owner đã trả lời [Q-050](../../../../Docs/README.md#5-open-question-register) và kết quả được chốt vào phạm vi khảo sát.
- [x] 2. `DA-1` đến `DA-9` trong [Discover AMN-15](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) điền đủ kết luận có nguồn lưu tại `Docs/Evidence/` và ghi tại `Sources.md`, kèm bảng `AX-n` tại `DA-2`.
- [x] 3. Các số liệu của [SRC-544](../../../../Docs/README.md#7-source-register) đều đã được đối chiếu (xác nhận hoặc bác bỏ) và `check_docs.py` đạt `0` lỗi trên các tệp sửa đổi.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chờ owner chốt [Q-050](../../../../Docs/README.md#5-open-question-register) để khóa truy vấn đo và phạm vi đối tượng trước khi thực hiện khảo sát mỏng (`D-015`).
- **Rationale:** Tránh khảo sát lan man cả lớp 1–12 lẫn người lớn khi ranh giới *Made for Kids* và định dạng chính chưa chốt.
- **Decision / authority reference:** [D-202](../../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md` | §4 (`DA-1..DA-9` và bảng `AX-n`) |
| `Docs/Niches/AMN-15_English-Learning-System/Sources.md` & `Docs/Evidence/` | Danh mục và bản lưu các nguồn đo/đọc |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm trạng thái `Q-050` trong `Docs/README.md` §5 | Trạng thái `Closed` | [D-203](../../../../Docs/Decisions/D-203_amn15-discover-scope-q050.md) (2026-12-02) | Pass |
| 2 | Đọc `Discover.md` §4 & kiểm tệp lưu trong `Docs/Evidence/` | Đủ 9 mảng `DA-1..DA-9` và bảng `AX-n` có nguồn | [`SRC-546.tsv`](../../../../Docs/Evidence/SRC-546.tsv) (`124` dòng), `SRC-86`, `SRC-228`, `SRC-340`, `SRC-27` | Pass |
| 3 | Chạy `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi trên các tệp thay đổi | Kiểm tra cuối phiên (`2026-12-02`) | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md) cho tới khi owner chỉ định.

## Notes (written when done)
Hoàn tất 2026-12-02: `SRC-546.tsv` (`13` truy vấn VN, `124` dòng) bác hướng mũi nhọn từ vựng SGK THPT (`VietJack`/`OLM` phủ kín, video mới `25–923` lượt) và xác nhận nhu cầu `100k–3,6M` lượt kèm khoảng trống cho `SL-04` (kết hợp tình huống/truyện + sắc thái *Natural English* + *Active Recall* ở định dạng gọn). Đã ghi nhận `AX-1..AX-7` và đối chiếu nguồn chính thức `SRC-86`, `SRC-95`, `SRC-228`, `SRC-340`, `SRC-57`, `SRC-27`, `SRC-54`.
