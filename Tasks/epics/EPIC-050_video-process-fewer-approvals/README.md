# EPIC-050 — Kiểm tự động của vidkit để mỗi video chỉ còn ba điểm owner duyệt

- **Status:** 🔵 Backlog (2026-12-15) — bốn việc còn là bản nháp; chưa việc nào sẵn sàng làm
- **Origin:** [PRO-023](../../proposal/PRO-023.md) §4 (kiểm tự động), duyệt bởi [D-227](../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
- **North star:** [PRO-023](../../proposal/PRO-023.md) · [quy ước hình tờ ghép](../../../Docs/Resources/Images/README.md)
- **Phases:** Charter: skipped — PRO-023 là hiến chương · Discover: skipped — số đo đã có ở phiên Aladdin (PRO-023 §1) · De-risk: skipped — mỗi việc kiểm bằng task thường · Decisions: D-227
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-227](../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
- **Dependencies:** mã vidkit theo [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md) và [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md), [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md)

---

## 1. Decisions already made
1. Owner chỉ duyệt kịch bản, bản dựng cuối và đăng; kiểm lỗi chuyển sang máy ([D-227](../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)).
2. Không hạ tiêu chí chất lượng; kiểm chuyển từ người sang máy.
3. Mã vidkit theo quy tắc mã của dự án; không thêm công cụ ngoài vidkit khi chưa đo lý do.

## 2. Goals — measurable
| Metric | Today (2026-12-15) | When the epic is done |
| :--- | :-: | :-: |
| Số lỗi mà owner phát hiện ở bản dựng nhưng máy lẽ ra bắt được (tiếng ngân đầu câu, hình trùng, hình thiếu, tệp bị khóa) | 4 trong video Aladdin | 0 ở video kế tiếp |
| Số điểm owner duyệt mỗi video | hơn 15 | tối đa 3 (`AC1`) |
| Số phút owner cho một video | khoảng 480 phút (một ngày, lời owner; chưa đo từng phần) | số đo thật ghi ở `KPI-7`; chưa đặt mục tiêu |

`AC1`: video kế tiếp qua đúng ba điểm duyệt. `AC2`: bốn lỗi kể trên bị máy chặn trước khi owner thấy. `AC3`: Publish-Pack, danh sách câu thoại và số tờ ảnh tự sinh từ kịch bản.

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-050A](completed/EPIC-050A_preflight-picture-checks.md) | Kiểm trước khi dựng: hình trùng, hình thiếu, hình chưa đăng ký, thiếu chú thích hình AI (`Execution` · `Medium`) | `D-227` | 🟡 | ✅ Done (2026-12-15) |
| [EPIC-050B](completed/EPIC-050B_voice-leading-artifact-trim.md) | Phát hiện và cắt tiếng ngân đầu câu của tệp giọng (`Execution` · `Medium`) | `D-227` | 🟡 | ✅ Done (2026-12-15) |
| [EPIC-050C](completed/EPIC-050C_output-file-lock-check.md) | Báo sớm khi tệp xuất đang bị chương trình khác mở (`Execution` · `Low`) | `D-227` | 🟢 | ✅ Done (2026-12-15) |
| [EPIC-050D](completed/EPIC-050D_generate-voice-lines-publish-pack-image-plan.md) | Tự sinh danh sách câu thoại, khung Publish-Pack và kế hoạch số tờ ảnh từ kịch bản (`Design` rồi `Execution` · `Medium`) | `D-227` | 🟡 | ✅ Done (2026-12-15) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Implement | `AC1`, `AC2`, `AC3` đạt trên một video thật | Một video chạy qua ba điểm duyệt, số phút owner ghi ở `KPI-7`, `check_docs.py` 0 lỗi |

## 5. Out of scope
- Đăng, chi tiền, công cụ AI hay tài khoản mới, tư liệu chưa rõ giấy phép: vẫn do owner duyệt từng lần.
- Sửa bảng cấp quyết định của hiến pháp (owner tự sửa); cho phép commit và push không hỏi (owner chưa trả lời).

## Notes (newest first)
- **2026-12-15** — Lập epic sau [D-227](../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md).
