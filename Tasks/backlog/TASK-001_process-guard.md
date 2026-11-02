# TASK-001 — Mọi session đều tuân thủ quy trình; tự động phát hiện vi phạm quy tắc

**Status:** ✅ Done (2026-10-30)
**Board:** Tải các rules trong mọi session; kiểm tra tự động trên mọi Pull Request và báo lỗi khi có quy tắc tài liệu bị vi phạm.
**Source:** The owner, 2026-10-30: *"PRO-001, có được hệ thống AI nhận thức không? Nếu một lúc nào đó làm trái quy trình thì AI có nhận thức được không?"* — Liệu PRO-001 có được nhận biết trong mọi session, và khi vi phạm quy trình thì có bị phát hiện không? Sau đó owner đồng ý: *"oki ní, làm đi"*.
**Risk:** 🟢 — Một script kiểm tra quá khắt khe có thể chặn nhầm PR hợp lệ; script liệt kê chi tiết từng lỗi, và các trường hợp ngoại lệ đã biết đều có lý do ghi nhận
**Size:** S — 1 file hướng dẫn, 1 script kiểm tra, 1 GitHub workflow
**Depends on:** [PRO-001](../proposal/PRO-001.md)

---

## 1. Context and problem (Bối cảnh và Vấn đề)
Trước đây các quy tắc chỉ được nạp thụ động khi có chỉ dẫn. Mọi kiểm tra tính nhất quán đều phải đọc thủ công bằng mắt, nên một mục log bị thiếu hay một liên kết bị hỏng rất dễ bị lọt vào nhánh `main` mà không ai hay biết.

## 2. Acceptance criteria (Tiêu chí nghiệm thu)
- [x] Mọi session làm việc đều nạp các quy tắc chính và tóm tắt của PRO-001.
- [x] Một công cụ kiểm tra tự động chạy trên mọi Pull Request và báo lỗi nếu: liên kết hoặc anchor bị hỏng, mã ID được trích dẫn nhưng chưa được định nghĩa, giả định thiếu trong log, nguồn thiếu trong register, tài liệu hoặc Epic thiếu trên Index/Board, xuất hiện từ ngữ quy trình nội bộ trong tài liệu dự án, lộ thông tin cá nhân/bí mật, hoặc biểu đồ Mermaid bị lỗi render.
- [x] Script kiểm tra vượt qua trên bộ tài liệu hiện tại và phát hiện chính xác mọi lỗi vi phạm cố tình cài cắm thử nghiệm.

## 3. Approach (Cách tiếp cận triển khai)
Thiết lập file hướng dẫn ở thư mục gốc để nạp các rules; viết một script kiểm tra Python gọn nhẹ không phụ thuộc thư viện ngoài; cấu hình GitHub Actions workflow để tự động chạy kiểm tra và render mọi biểu đồ.

## 4. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `GEMINI.md` / `CLAUDE.md` | Nạp các rules, tóm tắt quy trình cốt lõi |
| `.github/scripts/check_docs.py` | Script thực hiện toàn bộ các bước kiểm tra cơ học |
| `.github/workflows/docs-check.yml` | Workflow chạy script tự động trên mọi PR và trên `main` |
| Rules và Procedures | Yêu cầu chạy script kiểm tra trước khi hoàn tất thay đổi |

## 5. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Kết quả |
| :--- | :--- | :--- |
| 1 | File hướng dẫn tồn tại ở thư mục gốc và nạp file rules | Hoàn thành 2026-10-30 |
| 2 | Cài cắm 11 lỗi vi phạm thử nghiệm trong bản copy (link hỏng, anchor hỏng, ID chưa định nghĩa, giả định chưa log, process words, email) | Hoàn thành 2026-10-30: Báo cáo đầy đủ cả 11 lỗi, exit code 1 |
| 3 | Kiểm tra trên bộ tài liệu thật; chạy bước render diagram cục bộ | Hoàn thành 2026-10-30: "OK: 46 Markdown files checked"; render thành công 12/12 diagram. Chạy trên GitHub Actions PR #4 thành công |

## Notes
Lần chạy đầu tiên phát hiện một ngoại lệ thực tế: PRO-001 mô tả quy trình của chính repository nên được đưa vào danh sách ngoại lệ có lý do đi kèm (`TWO_LAYER_ALLOWLIST`). Đã thảo luận và thống nhất trong chat ngày 2026-10-30.
