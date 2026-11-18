# D-141 — Kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng, xây sạch trên thư mục đề xuất kèm mẫu và kịch bản khởi tạo video trước khi chuyển ngách `AMN-8`, `AMN-13`

**Scope:** Project, [EPIC-017](../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)
**Date:** 2026-11-18
**Status:** Accepted
**Decided by:** The owner: *"1, cứ để đạo diễn bay bỏng, tới khâu sản xuất sẽ cân nhăc. ko bóp cổ đạo diễn,. 2 tui chấp nhận, tuyệt đối ko bóp cổ đạo diễn... hiện tại chỉ có ngách 9 [8] và ngách 13 là còn sống thui"*; *"1 đúng, 2 đúng"*; *"không merge trước, merge với rule cũ là bước sau cùng, tui muốn xây các dir chuẩn trước, các file trong dir v.v... đang xây quy trinh, nên ko có cần suy nghĩ về ngách, các rule của ngách chỉ cần để file md templent là đưcọ, à tạo dir khác nha, sao khi làm xong thì xoá dir của ngách cu để merge qua dir của ngach mới, tui gợi ý, task đầu tiên nên là tạo common dir propose dir"*; *"cái này nên có templemt mẫu, khi làm video thì chỉ cần chạy scritp để tạo là dir cho video đó. hình như cần tracking vs decition log nữa , banjcos thể lập epic r"* (chat, 2026-11-18). Dịch: chấp thuận mô hình 3 quy trình × 8 tầng cho hai ngách đang sống là `AMN-8` và `AMN-13`; tuyệt đối không giới hạn đạo diễn bởi công cụ hiện có, khâu sản xuất tự cân nhắc cách hiện thực hóa và chấp nhận vòng lặp phản hồi; xây toàn bộ thư mục chuẩn (`common/` và `niche-template/`) ở thư mục đề xuất riêng trước, có mẫu thư mục video đủ `long`/`short`, `en`/`vi`, `TRACKING.md`, `DECISIONS.md` kèm kịch bản tạo tự động, làm xong mới chuyển hai ngách thật sang và xóa cấu trúc cũ; cho phép lập epic ngay.
**Supersedes / superseded by (optional):** Sẽ thay thế [D-026](D-026_amn8-video-workflow.md) và [D-129](D-129_amn8-video-workflow-3-and-batch-touchpoints.md) sau khi `EPIC-017F` hoàn tất chuyển đổi.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🔵 Proposed | phương án đang chờ quyết định |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | mức tự chủ B: trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |
| ❓ Open | câu hỏi còn mở, chặn giai đoạn liên quan |

## 1. Context
- Quy trình làm video hiện tại ([Video-Workflow AMN-8](../Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) bản 3.1) đi thẳng từ bảng dữ kiện (`Facts.md`) sang viết lời thoại (`S2_script`), thiếu hẳn tầng thiết kế trải nghiệm đạo diễn. Khi yêu cầu trợ lý viết kịch bản bằng một chỉ dẫn lớn, các tiêu chí (đúng dữ kiện, hấp dẫn, giàu cảm xúc, ngắn gọn, sâu sắc) bị làm phẳng ngang nhau, tạo ra kịch bản trung bình và hình ảnh chỉ minh họa câu vừa đọc (✅ Fact, quan sát khi làm lại kịch bản [cuộn Nam tuần](../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Director-Blueprint.md) ngày 2026-11-17).
- Thư mục của một video thực tế có cả bản dài (`long` 16:9) và bản ngắn (`short` 9:16), mỗi bản lại có tiếng Anh (`en`) và tiếng Việt (`vi`) như [`southern-tour-scrolls-2026`](../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026), hiện đang đặt lẫn các tệp kịch bản, phân cảnh, thiết kế âm thanh và gói đăng bài ở thư mục gốc nên rất dễ nhầm (✅ Fact).
- Nếu sửa trực tiếp và trộn ngay kiến trúc mới vào các tệp quy tắc và thư mục ngách cũ (`AMN-8`, `AMN-13`) ngay từ bước đầu, hệ thống sẽ bị lộn xộn giữa quy tắc quy trình chung và đặc thù ngách (🟢 Owner decision).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Sửa và gộp trực tiếp vào các tệp hướng dẫn hiện có và `Docs/Niches/AMN-8`, `AMN-13` ngay từ đầu | Không phải tạo thư mục trung gian | Trộn lẫn tư duy quy trình chung với quy tắc cũ của từng ngách; làm xáo trộn các video đang dựng dở | Owner bác bỏ trong chat 2026-11-18 |
| **B. Xây sạch trên thư mục đề xuất (`propose/`) gồm khối `common/` và `niche-template/` (có mẫu video đa định dạng/ngôn ngữ, `TRACKING.md`, `DECISIONS.md` và kịch bản khởi tạo), hoàn thiện xong mới chuyển `AMN-8` và `AMN-13` sang rồi xóa thư mục cũ (chọn)** | Tách bạch tuyệt đối quy trình lõi (`common/`) với luật ngách (`niche-template/`); chuẩn hóa cây thư mục video một lần; không làm hỏng công việc đang chạy cho tới bước chuyển đổi cuối | Cần bước chuyển đổi dữ liệu ở task cuối của epic (`EPIC-017F`) | Owner chỉ đạo trong chat 2026-11-18 |

## 3. Decision
Chọn **Phương án B** (🟢 Owner decision):
1. **Kiến trúc 3 Quy trình × 8 Tầng + Tầng 0 (Luật Ngách):**
   - **Tầng 0 (`00_PROJECT_CONSTITUTION` đến `03_STYLE_GUIDE` của từng ngách):** Khai báo bản sắc, 5 nguyên tắc triết lý biên tập, đạo đức bằng chứng và trải nghiệm người xem riêng của ngách.
   - **Quy trình 1 — Nội dung & Chứng cứ (Editorial & Evidence):** Tầng 1 (`01_EDITORIAL_DIRECTION.md`) và Tầng 2 (`02_EVIDENCE_LEDGER.md` phân loại `F-n`, `I-n`, `H-n`, `U-n`).
   - **Quy trình 2 — Đạo diễn & Sáng tác (Directing & Creation):** Tầng 3 (`03_DIRECTOR_BLUEPRINT.md` gồm 6 module đạo diễn), Tầng 4 (`04_STORY_ARCHITECTURE.md` gồm Sequence Map & Beat Sheet), Tầng 5 (`05_SCRIPT.md` viết qua 3 lượt Structural $\rightarrow$ Narrative $\rightarrow$ Compression), Tầng 6 (`06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`).
   - **Quy trình 3 — Sản xuất & Kiểm định (Production & QC):** Tầng 7 (`07_REVIEW_REPORT.md` với 5 vai phản biện độc lập, mỗi lỗi ghi đủ 6 trường kèm Trade-off, chấm cổng `PASS / REVISE / BLOCKED`), khâu hiện thực hóa kỹ thuật (`vidkit`, thu giọng, săn ảnh, vẽ đồ họa), và Tầng 8 (`08_FINAL_QC.md` nghiệm thu bản dựng thực tế).
2. **Hai nguyên tắc vận hành bất biến:**
   - **Không bóp cổ Đạo diễn:** Quy trình Đạo diễn được toàn quyền thiết kế trải nghiệm tối ưu nhất cho khán giả mà không bị giới hạn trước bởi công cụ dựng; khâu Sản xuất có trách nhiệm hiện thực hóa hoặc nâng cấp công cụ.
   - **Chấp nhận vòng lặp phản hồi (Backtrack):** Khi phát hiện thiếu bằng chứng hoặc hổng cấu trúc ở tầng sau, bắt buộc trả về tầng trước để xử lý tận gốc, cấm tự bịa chi tiết.
3. **Ba cổng phê duyệt của Owner (Human Gates):**
   - 🔴 **Gate 1:** Duyệt `03_DIRECTOR_BLUEPRINT.md` trước khi viết bất kỳ câu thoại nào.
   - 🔴 **Gate 2:** Duyệt Kịch bản đọc to + Storyboard/Kế hoạch hình âm trước khi thu giọng chính thức và dựng bản cuối.
   - 🔴 **Gate 3:** Nghiệm thu bản dựng thực tế (`.mp4`) trước khi xuất bản.
4. **Chuẩn hóa thư mục Video (`_video-template/`) và Kịch bản khởi tạo (`init_video.py`):**
   - Mỗi thư mục video có `TRACKING.md` (theo dõi các cổng kiểm chất lượng `QG-0` đến `QG-8` và giờ làm KPI-7), `DECISIONS.md` (nhật ký quyết định sáng tạo/sản xuất nội bộ của video đó), phần gốc dùng chung (`01`, `02`, `evidence/`, `assets/`), hai nhánh định dạng `long/` (16:9) và `short/` (9:16), và hai nhánh ngôn ngữ `en/`, `vi/` bên trong mỗi định dạng.
   - Có kịch bản dòng lệnh tạo tự động toàn bộ cây thư mục và tệp mẫu khi bắt đầu một video mới.
5. **Chiến lược triển khai sạch (Clean-room Staging):**
   - Xây dựng toàn bộ hệ thống trong thư mục đề xuất độc lập trước, chỉ dùng các tệp `.template.md` cho luật ngách.
   - Chỉ áp dụng cho hai ngách đang sống là **`AMN-8` (Objects of Asia)** và **`AMN-13` (Where They Stood)** ở bước cuối cùng (`EPIC-017F`): chuyển dữ liệu hai ngách sang cấu trúc mới và xóa thư mục cũ.

## 4. Consequences
- Mở [EPIC-017](../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md) gồm 6 task con (`EPIC-017A` đến `EPIC-017F`) để thực thi tuần tự.
- Trong thời gian làm `EPIC-017A` đến `EPIC-017E`, các thư mục hiện tại của `AMN-8`, `AMN-13` và bộ hướng dẫn của trợ lý được giữ nguyên để không làm gián đoạn công việc đang chạy; việc hợp nhất và xóa thư mục cũ chỉ diễn ra ở `EPIC-017F` sau khi owner duyệt bộ khung hoàn chỉnh.
