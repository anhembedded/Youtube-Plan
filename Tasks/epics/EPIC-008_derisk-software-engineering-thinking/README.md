# EPIC-008 — De-risk AMN-11: kiểm các giả định có thể làm ngách thất bại trước khi sản xuất nhiều

- **Status:** ⏸ Tạm dừng từ 2026-11-13 ([D-085](../../../Docs/Decisions/D-085_pause-amn11-for-amn12.md)); trước đó: bước 1 (xác nhận biên tập, ngưỡng KPI) chờ owner
- **Origin:** Gate 2 của AMN-11, PASS vào De-risk có điều kiện ([D-041](../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); lộ trình sáu bước theo bản review owner dán (SRC-264)
- **North star:** [Discover AMN-11](../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md); hồ sơ chính thức [Channel/README](../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6, AX-1 đến AX-9)
- **Phases:** Charter: skipped — D-041 cho phạm vi · De-risk: sáu task con; output ở thư mục ngách
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** D-040, D-041
- **Dependencies:** EPIC-007 (Discover, xong); D-012 (định dạng video ngắn); AMN-9 tạm hoãn

---

## 1. Decisions already made
1. Không bắt đầu bằng sản xuất nhiều video; kiểm giả định có thể giết ngách trước (D-041).
2. Video thử đầu là một chủ đề kỹ thuật thuần, không phụ thuộc phiên bản AI: deep copy và shallow copy (D-042, thay race condition); không mở cả ba video bằng một hiểu lầm về AI.
3. Không xây hệ thống sản xuất lớn trước khi có tín hiệu; chỉ mở rộng khi đồng thời có khán giả phù hợp, giá trị học và kinh tế sản xuất.

## 2. Goals — measurable
| Metric | Today (2026-11-10) | When the epic is done |
| :--- | :-: | :-: |
| Giả định của AMN-11 có kết quả đo (A13, A14, A15, A17, A19) | 0 / 5 | 5 / 5 (Holds, False, hoặc ghi lý do) |
| Ngưỡng KPI và tiêu chí dừng owner duyệt | Chưa | Có, trước video đầu |
| Video thử đã đăng và đọc số liệu | 0 | 3 |
| Quyết định đầu tư (mở rộng, thu hẹp, đổi định dạng, dừng) | Chưa | Một decision record |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-008A](completed/EPIC-008A_editorial-validation-kpi.md) | Xác nhận biên tập; ngưỡng KPI và tiêu chí dừng; thời điểm tạo kênh | None | 🔴 | 🟡 Chờ owner |
| [EPIC-008B](completed/EPIC-008B_production-spike.md) | Kiểm thử kỹ thuật hoạt hình: deep copy và shallow copy (D-042), hai nguyên mẫu, chi phí lần đầu và chi phí biên | None | 🔴 | 🟡 In progress |
| [EPIC-008C](incomplete/EPIC-008C_voice-trust-spike.md) | Kiểm thử giọng tiếng Việt có thuật ngữ tiếng Anh, 5–10 người làm kỹ thuật nghe | None | 🟡 | ⬜ Not started |
| [EPIC-008D](incomplete/EPIC-008D_content-pilot.md) | Ba video thử: deep copy và shallow copy; AI và nút thắt kiểm chứng; logic nghiệp vụ và GPIO | A, B, C | 🔴 | ⬜ Not started |
| [EPIC-008E](incomplete/EPIC-008E_audience-validation.md) | Đọc khán giả theo tín hiệu thất bại (câu mở, mạch kể, giải thích, niềm tin, sản xuất) | D | 🔴 | ⬜ Not started |
| [EPIC-008F](incomplete/EPIC-008F_investment-decision.md) | Quyết định đầu tư: mở rộng, thu hẹp, đổi định dạng, dừng | E | 🟡 | ⬜ Not started |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk (Gate 3 của AMN-11) | A13, A14, A15, A17, A19 có kết quả; ba video thử đọc theo ngưỡng đã duyệt; quyết định đầu tư có decision record | Results.md của từng video; decision record của EPIC-008F |

## 5. Out of scope
Song ngữ hoặc tiếng Anh; video dài; hệ thống sản xuất hoàn chỉnh; AMN-9.

## Notes (newest first)
- **2026-11-10** — Lập epic sau Gate 2 (D-041).
