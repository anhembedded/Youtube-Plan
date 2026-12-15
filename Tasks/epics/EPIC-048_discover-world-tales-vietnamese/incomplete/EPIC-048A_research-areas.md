# EPIC-048A — Đo và đọc DA-1 đến DA-9 cho AMN-16

**Status:** 🟡 In progress
**Task type:** Research
**Reasoning demand:** High — cần đọc chính sách YouTube, số liệu RPM và tình trạng bản quyền của từng bản dịch cổ, không suy từ trí nhớ
**Readiness:** Ready — phạm vi đã chốt ở [D-221](../../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md)
**Source:** [PRO-022](../../../proposal/PRO-022.md), owner 2026-12-15
**Risk:** 🔴 — có thể loại ngách ở các mảng RPM, nhãn trẻ em hoặc nguồn
**Size:** M — Discover mỏng ([D-015](../../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md)), tối đa một ngày làm việc của trợ lý
**Epic:** [EPIC-048](../README.md)
**Gate:** Discover
**Depends on:** [D-221](../../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md)

---

## 1. Context and problem
### 1.1 Context
Owner mở AMN-16 ([D-220](../../../../Docs/Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md)). Bốn câu hỏi chưa biết của [PRO-022 §1](../../../proposal/PRO-022.md) quyết định ngách có đứng được không.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §1, §4 | Authoritative | hiện hành |
| [Discover AMN-16](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md) | §4 | Authoritative | v0.1 |
| [YouTube-Policies-Compliance](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md) | nhãn trẻ em, nội dung lặp lại | Reference | hiện hành |

### 1.4 Scope
- **In-scope:** U-2 (RPM của khán giả Việt, từ số liệu công bố hoặc số đo của owner), U-3 (chính sách nhãn "made for kids" và nội dung lặp lại, đọc trang chính thức, ghi ngày), U-4 (danh mục nguồn: người dịch, năm, tình trạng quyền của bản Galland, Lane, Burton, *Metamorphoses*, *Prose Edda*, *Lĩnh Nam chích quái*), U-1 hoàn tất (thêm truy vấn vùng `vi/VN` nếu công cụ cho phép), và các mảng DA còn lại ở mức mỏng.
- **Out-of-scope:** `DA-10`, chấm và đề xuất Gate 2 ([EPIC-048B](EPIC-048B_synthesis.md)); mọi việc De-risk; mọi hành động công khai.
- **Invariants to preserve:** đọc và lưu nguồn vào `Docs/Evidence/` trước khi ghi Fact; số RPM không lấy từ trí nhớ; bản dịch tiếng Việt hiện đại không dùng làm nguồn.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement |
| :--- | :--- | :--- |
| CR-1 | Đủ bằng chứng | 9 / 9 mảng `DA-1..DA-9` có SRC đã đọc hoặc đo, hoặc lý do chuyển De-risk |
| CR-2 | Bốn câu hỏi U có câu trả lời | U-1 đến U-4 có số đo hoặc trích dẫn có ngày |

## 3. Acceptance criteria
- [x] 1. U-2: ít nhất một nguồn đã đọc và lưu cho RPM của khán giả Việt, hoặc ghi rõ "chưa có số công bố, chuyển De-risk" với lý do (2026-12-15, `SRC-571..573`, Discover `DA-5`; số chính xác của kênh thật chuyển De-risk).
- [x] 2. U-3: trang chính sách YouTube về nội dung dành cho trẻ em và nội dung lặp lại đã đọc, lưu và ghi ngày; kết luận cách định vị cho người lớn (2026-12-15, `SRC-559..561`, [Discover DA-8](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md)).
- [x] 3. U-4: bảng nguồn có người dịch, năm, tình trạng quyền; không dùng bản dịch tiếng Việt hiện đại (2026-12-15, `SRC-562..570`, Discover `DA-6`; còn `TODO` chọn bản số hóa cụ thể).
- [ ] 4. `DA-1` đến `DA-9` trong Discover có kết luận có nguồn; `check_docs.py` đạt 0 lỗi.
- [x] 5. U-1: đo 12 truy vấn, lưu `SRC-558.tsv` và ghi `DA-5`, `DA-7` (2026-12-15).

## 4. Approach
### 4.1 Selected solution
- **Locked option:** Discover mỏng theo D-015: tìm điều có thể giết ngách, ít nhất một nguồn đã đọc cho mỗi mảng.
- **Authority:** [D-221](../../../../Docs/Decisions/D-221_amn16-discover-only-cap-exception.md)

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md` | §4 `DA-1..DA-9` |
| `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Sources.md`, `Docs/Evidence/`, `Docs/README.md` §7 | Nguồn mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc nguồn RPM đã lưu ở `Docs/Evidence/` và Discover §4 `DA-5` | Có nguồn hoặc lý do chuyển De-risk | `SRC-571`, `SRC-572`, `SRC-573` (đọc 2026-12-15) | Pass |
| 2 | Đọc trang chính sách đã lưu ở `Docs/Evidence/` và Discover §4 `DA-8` | Trang đã đọc, ghi ngày | `SRC-559`, `SRC-560`, `SRC-561` (đọc 2026-12-15) | Pass |
| 3 | Đọc bảng nguồn ở Discover §4 `DA-6` | Có người dịch, năm, tình trạng quyền | `SRC-562` đến `SRC-570` (đọc 2026-12-15) | Pass, còn `TODO` bản số hóa |
| 4 | Chạy `python .github/scripts/check_docs.py` | 0 lỗi | Chưa có | Chưa chạy |
| 5 | Đọc `Docs/Evidence/SRC-558.tsv` và Discover §4 | 12 truy vấn, 215 dòng | `SRC-558.tsv` | Pass |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md) cho tới khi owner chỉ định.

## Resume
- **Last verified:** U-1 đo xong 2026-12-15 (`SRC-558.tsv`, 215 dòng), tìm kiếm dùng vùng `en/US`. U-3 đọc xong 2026-12-15 (`SRC-559..561`), ghi ở Discover `DA-8`, `DS-5`, `DS-6`: D-222 đúng hướng nhưng chưa bảo đảm, thiếu lý do khai từng video và phần nội dung lặp lại.
U-4 và U-2 xong 2026-12-15 (`SRC-562..573`): nguồn tư liệu ở miền công cộng; Aladdin và Hanna Diyab có hai nguồn đã đọc; RPM Việt Nam khoảng $0,136 mỗi 1.000 lượt xem (mẫu một nhà cung cấp).
- **Unchecked criteria:** 4 (`DA-1`, `DA-2`, `DA-3`, `DA-9` chưa có kết luận; `check_docs.py` đạt 0 lỗi trên phần đã viết).
- **Blocker:** không. Chưa đọc trang liệt kê tính năng bị tắt khi gắn nhãn trẻ em. Chưa chọn bản số hóa cụ thể cho từng nguồn. Chưa đọc được bài học thuật gốc (bài Marzolph trả về HTTP 403).
- **Next action:** viết `DA-1`, `DA-2`, `DA-3`, `DA-9` ở mức mỏng (khán giả người lớn nghe truyện cổ, văn hóa, chi phí sản xuất), rồi đóng 048A và mở [EPIC-048B](EPIC-048B_synthesis.md).
