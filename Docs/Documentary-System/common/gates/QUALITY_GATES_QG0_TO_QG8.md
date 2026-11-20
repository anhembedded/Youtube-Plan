# Quy chuẩn 9 Cổng Kiểm Định Chất Lượng (Quality Gates QG-0 đến QG-8)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)) và các chuẩn mực bất biến của Tầng 0A ([`00_PROJECT_CONSTITUTION.md`](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/00_PROJECT_CONSTITUTION.md)).

---

## 1. Nguyên tắc Vận hành Cổng & Cơ chế Đánh giá Nhị phân

| Trạng thái | Biểu tượng | Điều kiện xác lập | Quyền hạn & Hành động |
| :--- | :---: | :--- | :--- |
| **PASS** | 🟢 | Đạt 100% tiêu chí bắt buộc (`[MUST]`). Không còn lỗi Critical hoặc Major. | Được phép bàn giao hồ sơ sang tầng kế tiếp. |
| **REVISE** | 🟡 | Cơ sở nền tảng vững nhưng có 1–2 tiêu chuẩn nhỏ cần bổ sung/nén chữ/chỉnh sửa tại chỗ. | Bổ sung trực tiếp trong tầng hiện tại, tự kiểm lại trước khi chuyển cổng. |
| **BLOCKED** | 🔴 | Vi phạm lằn ranh đỏ ngách, thiếu bằng chứng xác thực, hổng cấu trúc dẫn dắt hoặc bị Owner từ chối. | Đình chỉ công việc; kích hoạt cơ chế quay lui (Backtrack) về đúng tầng gốc. |

### 1.1. Ba Cổng Cứng của Người Phụ trách (Human Gates - HG)
Nhằm bảo vệ thời gian của Owner và bảo đảm chất lượng tác phẩm, có 3 cổng phê duyệt trực tiếp:
1. 🔴 **HG-1 (tại Cổng QG-3):** Owner duyệt Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi viết bất kỳ câu thoại kịch bản nào.
2. 🔴 **HG-2 (sau Cổng QG-7):** Owner duyệt **Gói Tiền kỳ hoàn chỉnh** (Kịch bản, Storyboard, Kế hoạch âm thanh và Bản đọc thử nháp `audio_dry_run`).
   - **Quy tắc D-053:** Owner chỉ duyệt `HG-2` **sau khi Hội đồng phản biện 5 vai ở Tầng 7 (`QG-7`) đã thẩm tra và ký PASS**. Cấm trình nộp sản phẩm chưa qua phản biện độc lập.
3. 🔴 **HG-3 (tại Cổng QG-8):** Owner nghiệm thu bản dựng video hoàn chỉnh (`.mp4`) trên thiết bị di động thật và duyệt gói xuất bản trước khi công chiếu.

### 1.2. Cơ chế Quay lui (Backtrack Matrix) & Quy tắc Hủy Hiệu lực (Reset Rule)
- Khi phát hiện lỗ hổng ở tầng sau, cấm tự ý vá víu cục bộ; bắt buộc quay lui về tầng chịu trách nhiệm gốc:

| Lỗ hổng phát hiện | Tầng cần quay lui | Cổng đích | Hành động bắt buộc |
| :--- | :---: | :---: | :--- |
| Thiếu dữ kiện / nguồn không độc lập / nghi ngờ ngụy tạo | Tầng 2 | `QG-2` | Cập nhật lại Sổ bằng chứng và tải tài liệu vào `Evidence/`. |
| Xung đột góc nhìn biên tập / nghịch lý không đứng vững | Tầng 1 | `QG-1` | Định nghĩa lại câu hỏi trọng tâm và ranh giới In/Out Scope. |
| Vỡ cảm xúc / hỏng nhịp / thừa beat | Tầng 4 hoặc 3 | `QG-4` / `QG-3` | Tái cấu trúc Sequence Map hoặc thiết kế lại Blueprint. |
| Thoại lê thê / lệch nhịp hình ảnh / suy diễn tâm lý | Tầng 5 | `QG-5` | Nén từ ngữ, rà soát lại căn cứ tư liệu của cảm xúc. |
| Lỗi phân cảnh / tư liệu vi phạm bản quyền / sai tỷ lệ | Tầng 6 | `QG-6` | Đổi phương án thị giác, thay thế ảnh hoặc chỉnh Spec mới. |

- **Quy tắc Reset Trạng thái:** Khi kích hoạt Backtrack về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.

---

## 2. Danh mục Chi tiết 9 Cổng Kiểm Định Nhị phân

### Cổng QG-0: Thẩm định Đề tài & Bản sắc Ngách (Topic & Niche Fit)
- **Tầng sở hữu:** Tầng 0 (Hiến pháp & Luật Ngách).
- **Hồ sơ đầu vào:** Đề tài trong `topic-pool/Topic-Pool.md` hoặc đề xuất mới.
- **Hồ sơ đầu ra:** Bản ghi đề tài được chấp thuận trong kế hoạch sản xuất.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG0-CRIT-1]` | Đề tài thuộc phạm vi thời kỳ lịch sử được phép (`[SCOPE-MAIN]` 1955–1975 hoặc `[SCOPE-PRE]` 1945–1954). | Trích dẫn mốc thời gian sự kiện. | [ ] | Loại bỏ đề tài hoặc ghi rõ nhãn tiền đề. |
| `[QG0-CRIT-2]` | Tồn tại nguồn tư liệu sơ cấp/thứ cấp khả thi có thể tiếp cận được. | Tối thiểu 2 nguồn lưu trữ hoặc công trình uy tín. | [ ] | Chuyển về danh sách chờ nghiên cứu thêm. |
| `[QG0-CRIT-3]` | Có nghịch lý nhận thức, góc khuất lịch sử hoặc giá trị tri thức mới mẻ. | Tóm tắt mâu thuẫn nhận thức trong 1 câu. | [ ] | Bác bỏ đề tài nếu chỉ là tóm tắt tiểu sử thông thường. |

---

### Cổng QG-1: Định hướng Biên tập (Editorial Direction)
- **Tầng sở hữu:** Tầng 1 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** Đề tài đã qua `QG-0` + Tài liệu khảo sát sơ bộ.
- **Hồ sơ đầu ra:** `01_EDITORIAL_DIRECTION.md` (theo mẫu chuẩn).

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_01](../workflows/P1_editorial-and-evidence/WORKFLOW_01_EDITORIAL_DIRECTION.md), mã `[QG1-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-2: Sổ Bằng chứng & Hồ sơ Nguồn (Evidence Ledger & Dossier)
- **Tầng sở hữu:** Tầng 2 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` đã PASS `QG-1`.
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md` và thư mục `Evidence/` của ngách.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_02](../workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md), mã `[QG2-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-3: Bản Thiết kế Đạo diễn (Director Blueprint) — 🔴 HUMAN GATE 1
- **Tầng sở hữu:** Tầng 3 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` (QG-1) + `02_SOURCE_DOSSIER.md` (QG-2).
- **Hồ sơ đầu ra:** `03_DIRECTOR_BLUEPRINT.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_03](../workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md), mã `[QG3-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-4: Cấu trúc Chuyện kể (Story Architecture)
- **Tầng sở hữu:** Tầng 4 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `03_DIRECTOR_BLUEPRINT.md` đã PASS `HG-1`.
- **Hồ sơ đầu ra:** `04_STORY_ARCHITECTURE.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_04](../workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md), mã `[QG4-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-5: Kịch bản Hoàn chỉnh & Chuẩn bị Thu âm (Script & Voice)
- **Tầng sở hữu:** Tầng 5 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `04_STORY_ARCHITECTURE.md` đã PASS `QG-4`.
- **Hồ sơ đầu ra:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_05](../workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md), mã `[QG5-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-6: Phân cảnh Hình & Âm (Storyboard & Audio Design)
- **Tầng sở hữu:** Tầng 6 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `05_SCRIPT.md` đã PASS `QG-5`.
- **Hồ sơ đầu ra:** `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_06](../workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md), mã `[QG6-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-7: Kiểm duyệt Phản biện 5 Vai (5-Role Review) $\rightarrow$ 🔴 HUMAN GATE 2
- **Tầng sở hữu:** Tầng 7 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Toàn bộ Gói Tiền kỳ (Kịch bản Tầng 5, Storyboard Tầng 6, File đọc thử nháp `05b`).
- **Hồ sơ đầu ra:** `07_REVIEW_REPORT.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_07](../workflows/P3_production-and-qc/WORKFLOW_07_EDITORIAL_REVIEW.md), mã `[QG7-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-8: Kiểm định Bản dựng Cuối & Xuất bản (Final QC) — 🔴 HUMAN GATE 3
- **Tầng sở hữu:** Tầng 8 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Video hoàn chỉnh (`produce/final_render.mp4`) + `Publish-Pack.md`.
- **Hồ sơ đầu ra:** `08_FINAL_QC.md` và gói phát hành sẵn sàng công chiếu.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_08](../workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md), mã `[QG8-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

## 3. Ma trận Tổng hợp Cổng, Trách nhiệm & Điểm Dừng Cứng

| Cổng | Tên cổng kiểm định | Quy trình | Trách nhiệm chính | Cổng cứng Owner | Hành vi bắt buộc khi BLOCKED |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | Tầng 0 | Biên tập viên / Niche Lead | — | Loại bỏ đề tài khỏi danh mục sản xuất. |
| **QG-1** | Định hướng Biên tập | Quy trình 1 | Biên tập viên chính | — | Định nghĩa lại câu hỏi trọng tâm & ranh giới In/Out Scope. |
| **QG-2** | Sổ Bằng chứng & Hồ sơ Nguồn | Quy trình 1 | Chuyên viên Nghiên cứu | — | Bổ sung nguồn sơ cấp lưu trữ hoặc hạ bậc Fact xuống Hypo/Unverified. |
| **QG-3** | Bản Thiết kế Đạo diễn | Quy trình 2 | Giám đốc Sáng tạo / Đạo diễn | 🔴 **HG-1** | Làm lại thiết kế cảm xúc và nhịp thở; cấm viết thoại khi chưa duyệt. |
| **QG-4** | Cấu trúc Chuyện kể | Quy trình 2 | Nhà biên kịch / Cấu trúc | — | Tái cấu trúc lại nhịp và thứ tự chuyển động tâm lý của Beat Sheet. |
| **QG-5** | Kịch bản Hoàn chỉnh | Quy trình 2 | Biên kịch thoại / Giọng đọc | — | Viết lại kịch bản; nén chữ Pass C; cấm suy diễn tâm lý nhân vật. |
| **QG-6** | Phân cảnh Hình & Âm | Quy trình 2 | Đạo diễn Hình ảnh & Âm thanh | — | Điều chỉnh storyboard; loại bỏ ảnh sai quy chuẩn Visual Integrity. |
| **QG-7** | Phản biện Độc lập 5 Vai | Quy trình 3 | Hội đồng Phản biện (5 vai) | 🔴 **HG-2 (sau QG-7)** | Backtrack về đúng tầng gốc; chỉ trình Owner duyệt HG-2 khi QG-7 PASS. |
| **QG-8** | Kiểm định Bản dựng Cuối | Quy trình 3 | Quản đốc Kỹ thuật & QA | 🔴 **HG-3** | Render lại bản khắc phục lỗi; cấm phát hành công khai nếu thiếu lệnh duyệt. |
