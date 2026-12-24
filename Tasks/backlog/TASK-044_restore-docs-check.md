# TASK-044 — Kiểm tra tài liệu toàn kho chạy sạch

**Status:** ✅ Done (2026-12-24)
**Task type:** Execution
**Reasoning demand:** Medium — phân biệt lỗi hồ sơ với lỗi nhận dạng định dạng
**Readiness:** Ready — có danh sách lỗi, phạm vi và lệnh nghiệm thu
**Priority:** P2
**Board:** Xử lý 34 phát hiện và khôi phục bộ kiểm tra tài liệu toàn kho.
**Source:** Owner, 2026-12-24, yêu cầu giải thích, sửa và đưa 34 lỗi còn lại lên `main`.
**Risk:** 🟡 — hồ sơ biên tập và kiểm tra giọng có thể sai nghĩa nếu chỉ sửa để qua bộ kiểm tra
**Size:** M
**Depends on:** None

## 1. Context and problem

### 1.1 Context

[CI của `main`](https://github.com/anhembedded/Youtube-Plan/actions/runs/51531505142) ghi 34 phát hiện trước khi sửa VidKit.

### 1.2 Core problems

| ID | Vấn đề | Nguyên nhân | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| PRB-1 | Kho không vượt qua kiểm tra tài liệu | Link bản dựng cục bộ, mã cảnh/ảnh trùng mẫu mã dự án, ngôn ngữ hồ sơ, thiếu truy vết, hai hướng dẫn quá dài và lỗi kiểm giọng | CI của `main` |

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Kết quả CI](https://github.com/anhembedded/Youtube-Plan/actions/runs/51531505142/job/159258724761) | 34 phát hiện và tệp được chỉ tên | Authoritative | `ccb484c5` |
| [Clarify](../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) | Mục tiêu và tiêu chí nghiệm thu đang hiệu lực | Authoritative | Trạng thái trên `main` |
| [AMN-16 Editorial and Trust](../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/Editorial-and-Trust.md) | AX-1 đến AX-8 | Authoritative | Trạng thái trên `main` |
| `.github/scripts/check_voice_sync.py` và `.github/scripts/check_voice_acting.py` | Nhận dạng mã câu ở §3b, §4 và §4b | Authoritative | `b6318c0c` |

### 1.4 Scope

- **In-scope:** Các tệp có phát hiện trong CI, chỉ mục hồ sơ bị đổi tên, mã và test nhận dạng ID câu phụ.
- **Out-of-scope:** Sản xuất lại video, sửa tệp media và các thay đổi sản xuất đang làm riêng.
- **Invariants to preserve:** Giữ lời kịch bản và nội dung đọc, ID media, ngưỡng kiểm tra và các quyết định duyệt.

## 2. Evaluation criteria

| ID | Tiêu chí | Đo | Vấn đề |
| :--- | :--- | :--- | :--- |
| CR-1 | Bộ kiểm tra chạy sạch | 0 phát hiện | PRB-1 |
| CR-2 | Mã câu phụ được kiểm như câu chính | Test đồng bộ và kiểm diễn phát hiện sai lệch lời và thẻ | PRB-1 |

## 3. Acceptance criteria

- [x] 1. Bộ kiểm tra toàn kho chạy thành công.
- [x] 2. Mã câu phụ của Làm Đĩ được kiểm trong khi giữ nguyên lời và media.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Sửa từng nguồn của phát hiện, phân loại hồ sơ QC giọng theo vai trò thật, và nhận dạng hậu tố số của ID câu.
- **Rationale:** Giữ nguyên mức kiểm tra và hồ sơ nội dung.
- **Decision / authority reference:** Yêu cầu sửa trực tiếp của owner và các hợp đồng hiện hành.

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tài liệu và hướng dẫn nêu trong CI | Sửa link, mã cảnh và ảnh, ngôn ngữ, truy vết và dung lượng | Các lỗi hồ sơ được giải quyết tại nguồn |
| 2 | Các bộ kiểm tra giọng và test | Kiểm cả ID câu có hậu tố số | Các câu phụ không bị bỏ qua |
| 3 | Bộ kiểm tra toàn kho | Sinh lại trang trạng thái và kiểm toàn bộ | 0 phát hiện |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Với đầu ra ở thư mục build không được Git theo dõi, liên kết tới hồ sơ dự án và giữ đường dẫn gốc cùng SHA. Với checklist QC, giữ hồ sơ và liên kết rõ vai trò của nó.
- **Stop conditions:** Cần thay lời đã duyệt, quyết định biên tập mới hoặc tệp media để giải quyết một phát hiện.

## 5. Output

Các hồ sơ đã sửa và test hồi quy cho ID câu phụ trên `main`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py` | 0 phát hiện | 2256 tài liệu qua kiểm | Pass |
| 2 | `python -m unittest test_check_voice_sync test_check_voice_acting test_gen_elevenlabs_tts test_check_script_safety` từ `.github/scripts/` | Test đồng bộ và kiểm diễn xanh | 26 test qua, bộ kiểm trực tiếp đọc đủ 236 câu Làm Đĩ và không báo lỗi | Pass |

- **Independent review:** Not required.

## Notes

Đã sửa 1 liên kết đầu ra cục bộ, 8 mã cảnh và ảnh bị đọc nhầm, 17 cách gọi trong tài liệu, 3 mục truy vết và 2 hướng dẫn vượt kích thước. Hai phát hiện kiểm giọng Lão Hạc đến từ checklist QC đặt nhầm tên hồ sơ 05b. Phát hiện còn lại do bộ kiểm tra bỏ qua bốn mã câu phụ hợp lệ của Làm Đĩ.
