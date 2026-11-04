> **Cancelled 2026-11-04:** De-risk của AMN-1, ngách đã bỏ ([D-011](../../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)). Tư liệu giữ ở `Docs/Niches/AMN-1_Extreme-Survival/`.

# EPIC-001C1 — De-risk: Bảng dữ kiện có nguồn cho vụ Bạch Ngân 22/5/2021 (Spike S-1 v3)

**Status:** ❌ Cancelled (2026-11-04)
**Risk:** 🟡 — dữ kiện lấy từ báo cáo chính thức nhưng chưa mở được trang gốc của chính quyền tỉnh; các nguồn được đọc bằng công cụ tóm tắt nên con số có thể bị trích sai
**Size:** S — lập bảng từ nguồn có link và đối chiếu độc lập
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001B4](../completed/EPIC-001B4_youtube-policies.md) (Done), [D-005](../../../../Docs/Decisions/D-005_approve-baiyin-race-as-pilot.md) (Accepted)

---

## 1. Context and problem (Bối cảnh và Vấn đề)
Bảng dữ kiện đầu tiên cho pilot (vụ Ngao Thái 5/2021) do AI soạn không có nguồn có link và mâu thuẫn với báo chí, nên bị hủy ([S-1 v1–v2](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/ao-tai-2021-dropped/S1_ao-tai-fact-freeze.md)). Owner bỏ vụ đó ([D-004](../../../../Docs/Decisions/D-004_choose-new-pilot-case.md)) và duyệt vụ giải chạy 100 km Hoàng Hà Thạch Lâm, Bạch Ngân, 22/5/2021 ([D-005](../../../../Docs/Decisions/D-005_approve-baiyin-race-as-pilot.md)), vì có báo cáo điều tra chính thức. Task này lập bảng dữ kiện mới, bắt đầu từ nguồn có link.

## 2. Acceptance criteria (Tiêu chí nghiệm thu task)
- [x] **Tiêu chí 1 (Bảng có nguồn):** mỗi dòng dữ kiện có nhãn Fact hoặc Assumption và ít nhất một mã nguồn (SRC); không có dòng nào không truy được về nguồn. Kết quả: 37 dòng, F-15 đến F-51 ([S-1 v3 §2](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md)).
- [x] **Tiêu chí 2 (Đối chiếu độc lập):** số liệu chính khớp giữa báo cáo (hai lần đọc) và ít nhất một nguồn độc lập; mâu thuẫn được liệt kê. Kết quả: F-29 (mưa đá) và F-39 (giờ cứu hỏa xuất phát) được ghi là mâu thuẫn.
- [ ] **Tiêu chí 3 (Đối chiếu bản gốc) — owner miễn kiểm tra (chat 2026-11-02, "ko cần check SRC-45"); chưa có ai đối chiếu, các dòng giữ nhãn Sourced Draft:** owner mở trang báo cáo trên website chính quyền tỉnh (SRC-45) bằng trình duyệt và xác nhận các dòng nêu ở S-1 v3 §1 khớp. Chưa làm: máy chủ chặn công cụ tự động (HTTP 412).
- [ ] **Tiêu chí 4 (Kiểm tra trùng lặp):** owner xem video của Fascinating Horror và ít nhất một kênh khác (S-1 v3 §4), ghi lại góc nhìn riêng sẽ dùng.
- [x] **Tiêu chí 5 (Tài liệu hóa):** ban hành `S1_baiyin-fact-freeze.md`, cập nhật `De-risk.md`, index, và bảo đảm `python3 .github/scripts/check_docs.py` đạt 0 lỗi.

## 3. Approach (Cách tiếp cận)
1. Đọc toàn văn báo cáo qua bản đăng lại của một báo lớn (SRC-41) và một bản sao (SRC-42).
2. Đối chiếu số liệu chính với Sixth Tone (SRC-43) và Wikipedia (SRC-44); ghi mâu thuẫn.
3. Loại tên người và chủ đề nhạy cảm khỏi bảng (S-1 v3 §3).

## 4. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung |
| :--- | :--- |
| `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md` | Bảng dữ kiện có nguồn, kênh YouTube tham khảo, verdict |
| `Docs/Decisions/D-005_approve-baiyin-race-as-pilot.md` | Quyết định duyệt vụ |
| `Docs/README.md`, `De-risk.md` | Index, nguồn SRC-43 đến SRC-47, trạng thái spike |

## 5. Verification (Kiểm chứng)
| Tiêu chí | Cách kiểm | Kết quả |
| :--- | :--- | :--- |
| 1 | Mỗi dòng F-15..F-51 có nhãn và mã SRC tồn tại trong source register | Đạt 2026-11-02 (bộ check tài liệu kiểm các mã SRC) |
| 2 | So số liệu chính giữa SRC-41, SRC-42, SRC-43, SRC-44 | Đạt 2026-11-02; hai mâu thuẫn được ghi |
| 3 | Owner so với trang gốc | Chưa làm |
| 4 | Owner xem video | Chưa làm |
| 5 | `python3 .github/scripts/check_docs.py` | Đạt 2026-11-02 |

## Notes (Ghi chú)
- 2026-11-02: lần làm đầu cho vụ Ngao Thái bị hủy (Failed) rồi mở lại; owner đổi vụ (D-004), duyệt vụ Bạch Ngân (D-005).
- Số đo thời gian: không có, vì đây là việc tra nguồn, không có đồng hồ bấm của owner.

## Resume
- **Last verified:** S-1 v3 lập ngày 2026-11-02.
- **Next action:** owner mở bản gốc (tiêu chí 3) và xem video tham khảo (tiêu chí 4); sau đó S-1 chuyển Confirmed và viết lại kịch bản S-2.
