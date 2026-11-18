# EPIC-017A — Tạo khung thư mục `propose/documentary-system/` (`common/`, `niche-template/`), mẫu thư mục video (`long`/`short`, `en`/`vi`, `TRACKING.md`, `DECISIONS.md`), bảng cổng `QG-0` đến `QG-8` và kịch bản khởi tạo `init_video.py`

**Status:** 🟢 Completed
**Source:** Owner, chat 2026-11-18, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🟢 — tạo mới trên thư mục `propose/` độc lập, không chạm tới dữ liệu đang chạy
**Size:** M — cây thư mục chuẩn, các tệp mẫu `.template.md` và một kịch bản Python khởi tạo thư mục video
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Trước khi viết nội dung chi tiết cho từng quy trình và chuyển đổi các ngách đang sống (`AMN-8`, `AMN-13`), cần có một khung thư mục chuẩn trong `propose/documentary-system/` để định hình rõ giao diện giữa khối quy trình dùng chung (`common/`) và khối quy tắc của từng ngách (`niche-template/`). Đồng thời, thực tế sản xuất tại [`southern-tour-scrolls-2026`](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026) cho thấy một đề tài video gồm phần nghiên cứu/tư liệu dùng chung và tới 4 bản dựng (`long/en`, `long/vi`, `short/en`, `short/vi`) kèm theo nhu cầu theo dõi tiến độ (`TRACKING.md`) và nhật ký quyết định nội bộ của video (`DECISIONS.md`).

### 1.2 Core problems (PRB-1, PRB-2)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các tệp của bản dài (`long` 16:9) và bản ngắn (`short` 9:16), tiếng Anh (`en`) và tiếng Việt (`vi`) đặt lẫn ở gốc thư mục video gây nhầm lẫn phân cảnh, kịch bản và gói xuất bản | Chưa có cây thư mục mẫu phân cấp rõ 3 tầng: Đề tài dùng chung $\rightarrow$ Định dạng (`long`/`short`) $\rightarrow$ Ngôn ngữ (`en`/`vi`) | C3, O2, AC3 |
| PRB-2 | Tạo thủ công hàng chục tệp và thư mục con cho mỗi video mới tốn thời gian và dễ thiếu tệp bắt buộc (`TRACKING.md`, `DECISIONS.md`, `01`..`08`) | Chưa có mẫu `_video-template/` chuẩn và kịch bản khởi tạo tự động bằng một lệnh | C3, KPI-7 |

## 2. Evaluation criteria (CR-1, CR-2)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tách bạch quy trình chung và luật ngách; phân cấp thư mục video không trùng lặp dữ liệu gốc | 100% tài nguyên gốc (`evidence/`, `assets/images/`) nằm ở cấp đề tài; 100% thiết kế đạo diễn/phân cảnh nằm ở cấp định dạng (`long/`, `short/`); 100% kịch bản, giọng đọc, dự án `vidkit` và gói đăng nằm ở cấp ngôn ngữ (`en/`, `vi/`) | PRB-1 |
| CR-2 | Khởi tạo thư mục video tự động bằng 1 lệnh | Chạy `python3 propose/documentary-system/scripts/init_video.py` tạo đầy đủ cây thư mục và điền sẵn các trường tiêu đề, ngày, mã video trong dưới 2 giây | PRB-2 |

## 3. Acceptance criteria
- [x] 1. Tạo cây thư mục `propose/documentary-system/` gồm `README.md` (bản đồ kiến trúc 3 quy trình × 8 tầng và cơ chế trỏ luật ngách), `common/` (`gates/`, `workflows/P1_editorial-and-evidence/`, `workflows/P2_directing-and-creation/`, `workflows/P3_production-and-qc/`, `guides/`, `artifact-templates/`) và `niche-template/` (`rules/`, `videos/_video-template/`). (CR-1; O2, AC3)
- [x] 2. Viết hoàn chỉnh `propose/documentary-system/common/gates/QUALITY_GATES_QG0_TO_QG8.md` định nghĩa 9 cổng (`QG-0` đến `QG-8`), 3 mức trạng thái (`PASS`, `REVISE`, `BLOCKED`), các cổng cứng (Hard Gates) và quy tắc quay lui (Backtrack). (CR-1; O2)
- [x] 3. Tạo bộ 4 tệp mẫu luật ngách trong `niche-template/rules/` (`00_PROJECT_CONSTITUTION.template.md`, `01_EDITORIAL_RULES.template.md`, `02_EVIDENCE_RULES.template.md`, `03_STYLE_GUIDE.template.md`) và bộ mẫu hồ sơ bàn giao của một video (`01_EDITORIAL_DIRECTION` đến `08_FINAL_QC`, `TRACKING.md`, `DECISIONS.md`, `Results.md`, `05b_VOICE_PRODUCTION.md`, `06b_AUDIO_DESIGN.md`). (CR-1; C3, O2)
- [x] 4. Thiết lập mẫu `niche-template/videos/_video-template/` có đủ cấp gốc dùng chung (`TRACKING.md`, `DECISIONS.md`, `Results.md`, `01`, `02`, `evidence/`, `assets/images/`, `assets/audio/`, `proposals/`, `owner-review/`), cấp định dạng (`long/`, `short/` với `03`, `04`, `06`, `06b`, `storyboard/`, `07`, `08`) và cấp ngôn ngữ (`en/`, `vi/` với `05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `clips/{screen,scenes-original,scenes}`, `produce/{preview,build/sheets}`, `publish/photo-set/`). (CR-1; C3, AC3)
- [x] 5. Viết kịch bản `propose/documentary-system/scripts/init_video.py` cho phép tạo thư mục video mới từ `_video-template/` bằng một lệnh (hỗ trợ chọn `--formats long,short` và `--langs en,vi`), kèm kiểm thử chạy thật tạo ra một thư mục mẫu rồi dọn sạch. (CR-2; C3, KPI-7)

## 4. Approach
- Xây dựng hoàn toàn trong `propose/documentary-system/` theo [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), không chỉnh sửa bất kỳ tệp nào trong `Docs/Niches/` hay thư mục hướng dẫn hiện tại.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `propose/documentary-system/README.md` | Bản đồ kiến trúc tổng thể |
| `propose/documentary-system/common/gates/QUALITY_GATES_QG0_TO_QG8.md` | Quy chuẩn 9 cổng kiểm định `QG-0`..`QG-8` và cơ chế Backtrack |
| `propose/documentary-system/common/artifact-templates/` | Bộ mẫu tệp bàn giao từ Tầng 1 đến Tầng 8, `TRACKING.template.md`, `DECISIONS.template.md`, `Results.template.md`, `Publish-Pack.template.md` |
| `propose/documentary-system/niche-template/` | Bộ 4 mẫu luật ngách (`00`..`03`), cấu hình kênh, bể đề tài, nghiên cứu và cây thư mục mẫu `_video-template/` |
| `propose/documentary-system/scripts/init_video.py` | Kịch bản dòng lệnh khởi tạo thư mục video mới từ mẫu |
| `propose/documentary-system/scripts/init_niche.py` | Kịch bản dòng lệnh khởi tạo thư mục ngách mới từ mẫu |

## 6. Verification
Kiểm tra cây thư mục bằng lệnh liệt kê tệp; chạy thử `python3 propose/documentary-system/scripts/init_video.py` và `init_niche.py`; chạy `python3 .github/scripts/check_docs.py`.

## Notes (written when done)
- Đã tạo hoàn chỉnh cấu trúc cây thư mục `propose/documentary-system/` độc lập.
- Thiết lập đầy đủ quy chuẩn 9 cổng kiểm định `QG-0` đến `QG-8` với 3 cổng cứng của Owner (`HG-1`, `HG-2`, `HG-3`) và cơ chế Backtrack.
- Hoàn thiện trọn bộ 14 tệp mẫu hồ sơ bàn giao trong `common/artifact-templates/` và bộ 4 luật ngách trong `niche-template/rules/`.
- Cấu trúc thư mục mẫu video phân cấp 3 tầng chuẩn: Đề tài dùng chung (`_root-files/`) $\rightarrow$ Định dạng (`_format-template/`) $\rightarrow$ Ngôn ngữ (`_lang-template/`).
- Cài đặt và kiểm thử thành công hai kịch bản tự động hóa `init_video.py` và `init_niche.py`.
- Toàn bộ 636 tệp tài liệu dự án vượt qua kiểm tra `check_docs.py`.
