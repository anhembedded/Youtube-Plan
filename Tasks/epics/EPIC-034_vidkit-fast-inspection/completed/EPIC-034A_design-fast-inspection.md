# EPIC-034A — Thiết kế bảy tính năng kiểm nhanh của `vidkit`, kèm danh sách thiết kế cũ phải sửa

**Status:** ✅ Done (2026-11-30)
**Task type:** Design
**Reasoning demand:** High — bảy tính năng chạm vào mô hình cảnh, lint, tờ ảnh, âm thanh, môi trường và lịch dựng; phải nối vào thứ đã có thay vì làm bản thứ hai.
**Readiness:** Ready — phạm vi do owner duyệt (SRC-530); đầu vào liệt kê đủ; không phụ thuộc task nào.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"*; thiết kế cũ nào phải đổi vì tính năng mới thì sửa luôn (SRC-530).
**Risk:** 🟡 — thiết kế sinh lệnh trùng với lệnh đã có, hoặc lint bắt nhầm nhiều đến mức người dùng tắt đi.
**Size:** L — bảy tính năng, một bản ghi quyết định, sửa vài thiết kế cũ.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Ngày 2026-11-30, `video-frame <dự án> --at 12.5 40 --json` đã vẽ được khung PNG từ `project.json` mà không dựng video: 3 khung dự án mẫu trong 1,2 giây, 2 khung 1920×1080 của `VP-021_en` trong 3,7 giây. Chưa có: dải khung, gọi theo cảnh, tờ ghép, dữ liệu của khung, so trước sau, âm thanh dạng chữ, kiểm môi trường, ước lượng thời gian. `VP-022_en` hỏng sau 5,6 giây vì thiếu `node_modules` của Remotion trong khi `video-check` báo `complete`. Danh sách bảy tính năng ở [EPIC-034](../README.md) §1.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người kiểm phải nhìn ảnh để biết trên khung có gì | Công cụ chỉ trả ảnh, không trả mô tả khung | Tính năng 1, 2 |
| PRB-2 | Lỗi bố cục lọt qua nếu người nhìn lướt | Lint chỉ bắt chữ đè chữ và chữ đè dải phụ đề | Tính năng 2 |
| PRB-3 | Xem một đoạn hay một chuyển động tốn nhiều ảnh lớn | Mỗi khung một tệp đủ khổ; không có lưới, không có bước thời gian | Tính năng 3, 4 |
| PRB-4 | Không nghe được thì không kiểm được âm thanh trước khi dựng | Số đo âm thanh chỉ có sau khi dựng cả video | Tính năng 5 |
| PRB-5 | Lỗi môi trường và lệnh chạy lâu chỉ lộ ra giữa chừng | Không có bước kiểm trước, không có ước lượng | Tính năng 6, 7 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [EPIC-034 README](../README.md) | §1 bảy tính năng, §2 mục tiêu đo được | Authoritative | 2026-11-30 |
| `Docs/Decisions/D-179_vidkit-json-output-envelope.md` | §3.1 khung, §3.3 lệnh nhận `--json` | Authoritative | `936f8664` |
| `Docs/Decisions/D-076_vidkit-no-hard-assumptions.md` | toàn bộ (luật ngách mặc định tắt, số phải có nguồn) | Authoritative | `936f8664` |
| `Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md` | toàn bộ (lớp trừu tượng, danh sách ngoại lệ `VK-49` cần owner) | Authoritative | `936f8664` |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `add_frame_arguments`, `StandardFrameCommand.run` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | `GridSheetMaker` | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_bench_cli.py`, `video_pacing_cli.py`, `video_project_cli.py` (`run_video_check`), `project_audio_planner.py` | lệnh và cổng chúng dùng | Reference | `936f8664` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`, `tools/vidkit/vidkit/qa/impl/meter_video_checks.py` | đo độ to, hàng `AU-` | Reference | `936f8664` |
| `tools/vidkit/docs/USAGE.md` | §2 các lệnh, §4 khóa cảnh | Reference | `936f8664` |
| `.agents/skills/use-vidkit/SKILL.md`, `.agents/skills/use-vidkit/references/scene-design.md`, `.agents/skills/write-storyboard/SKILL.md`, `.agents/skills/review-video/SKILL.md`, `.agents/skills/validate-production/SKILL.md`, `.agents/skills/develop-vidkit/SKILL.md` | các bước nhắc `video-frame`, `video-storyboard`, `video-check`, `video-build --lint-only`, `video-review` | Reference | `936f8664` |
| `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md`, `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | các bước dùng `vidkit` | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** một bản ghi [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) có, cho từng tính năng: lệnh hay cờ, đầu vào, dạng JSON, lớp trừu tượng và lớp cài đặt, giá trị mới, giới hạn, mã lỗi, ca test; số `VK-nnn` mới trong `tools/vidkit/docs/SPEC.md`; câu hỏi `Q-nnn` cho mọi giá trị mới cần vào danh sách ngoại lệ `VK-49`; bảng "thiết kế cũ phải sửa" và chính các bản sửa đó (bản ghi quyết định có lịch sử sửa); hợp đồng đủ DoR cho C đến J.
- **Out-of-scope:** viết mã (C đến I); sửa các hướng dẫn và quy trình dùng `vidkit` (J làm theo bảng của task này).
- **Invariants to preserve:** khung JSON giản đồ 1 (D-179) chỉ được thêm khóa, không đổi khóa cũ; luật ngách mặc định tắt và mọi ngưỡng có nguồn hoặc là giả định `A-n` (D-076); ảnh vàng không đổi; tính năng mới không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng, lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`; không công cụ hay dịch vụ trả phí.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Dùng lại thứ đã có | Mỗi tính năng nêu thứ nó mở rộng; không có lệnh thứ hai làm cùng việc | PRB-1..5 |
| CR-2 | Nhanh | Đọc khung dưới 5 giây trên `VP-021_en`; tờ ghép 20 khung có giới hạn thời gian ghi trong thiết kế | PRB-1, PRB-3 |
| CR-3 | Ít bắt nhầm | Mỗi luật lint mới có ngưỡng có nguồn, ca dương và ca âm; luật nào chưa có nguồn thì mặc định tắt | PRB-2 |
| CR-4 | AI dùng được ngay | Kết quả trong khung D-179; mỗi lỗi có đường dẫn JSON và `fix` | PRB-1..5 |

## 3. Acceptance criteria
- [x] 1. Bản ghi D-191 thiết kế đủ bảy tính năng theo phạm vi ở §1.4, nêu thứ mỗi tính năng mở rộng (CR-1), có ngưỡng và ca test (CR-2, CR-3), dạng JSON (CR-4).
- [x] 2. Bảng "thiết kế cũ phải sửa": mỗi hàng một bản ghi quyết định, quy trình hay hướng dẫn bị đổi, mục bị đổi và lý do. Bản ghi quyết định cũ được sửa trong task này (có lịch sử sửa); hướng dẫn và quy trình giao cho J với câu cần thêm.
- [x] 3. Mọi giá trị mới cần vào danh sách ngoại lệ `VK-49` có câu hỏi `Q-nnn` cho owner trong `Docs/README.md` §5; task phụ thuộc giữ `Blocked` tới khi owner trả lời.
- [x] 4. C đến J có đủ DoR-1 đến DoR-7 và được đặt `Ready` (trừ task chờ `Q-nnn`); README và TRACKING của epic cập nhật.
- [x] 5. Số `VK-nnn` mới trong `tools/vidkit/docs/SPEC.md`, mỗi số trỏ về D-191.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** khảo sát mã ở §1.3 trước, rồi với từng tính năng so ít nhất hai phương án (`OPT-A`, `OPT-B`) theo CR-1 đến CR-4 và chọn một. Những câu hỏi thiết kế phải trả lời:
  - Tính năng 1: hộp của lớp lấy từ đâu (lớp đặt trong cảnh, hộp camera, chuyển động, lớp Remotion); khóa JSON mới trong khung D-179 hay dùng `rows`.
  - Tính năng 2: "hình chính" là gì trong dữ liệu cảnh; vùng an toàn của Shorts lấy số từ đâu (nguồn chính thức hay giả định `A-n` để owner đo); tương phản đo ở đâu dưới nét chữ; phát hiện ký tự không có trong phông. Mở rộng `LINT-OVERLAP` hay thêm luật.
  - Tính năng 3: cờ của `video-frame` (`--from`, `--to`, `--every`, `--scene`, `--scale`, tờ ghép, dải chuyển động), trần số khung, dùng `GridSheetMaker`.
  - Tính năng 4: đầu vào bản cũ (`--scenes` cũ hay một commit), số đo khác nhau.
  - Tính năng 5: đo từ kế hoạch trộn (không dựng) hay từ tệp trộn; dùng `FfmpegMeter` và `video-pacing` thế nào.
  - Tính năng 6: thứ cần kiểm (ffmpeg, libraqm, OpenCV, Node và `node_modules` của Remotion, phông của gói, bộ mã hóa); `video-check` báo theo nhu cầu của dự án.
  - Tính năng 7: ước lượng từ `video-bench`, từ lần dựng trước hay cả hai; sai số chấp nhận được và cách đo.
- **Rationale:** thiết kế trước khi chia việc để các task mã nhẹ, như EPIC-031 và EPIC-033 (D-180, D-188).
- **Decision / authority reference:** SRC-530; D-179; D-076; D-072.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tệp ở §1.3 | Đọc; ghi thứ đã có cho từng tính năng | Bảng "đã có / còn thiếu" trong D-191 §1 |
| 2 | `Docs/Decisions/D-191_vidkit-fast-inspection.md` | Viết từ `.agents/templates/decision.md`: phương án, lựa chọn, dạng JSON, lớp, ca test | Tiêu chí 1 |
| 3 | Bản ghi quyết định cũ, quy trình, hướng dẫn ở §1.3 | Lập bảng "thiết kế cũ phải sửa"; sửa bản ghi quyết định cũ | Tiêu chí 2 |
| 4 | `Docs/README.md` §4, §5; `tools/vidkit/docs/SPEC.md` | Ghi D-191, `Q-nnn`, `VK-nnn` | Tiêu chí 3, 5 |
| 5 | `incomplete/EPIC-034C..J` | Điền DoR, đặt `Ready` hoặc `Blocked` | Tiêu chí 4 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tính năng nào cần công cụ, thư viện hay dịch vụ mới thì ghi phương án không cần nó trước; nếu không có, ghi câu hỏi cho owner và để task đó `Blocked`.
- **Stop conditions:** một tính năng chỉ làm được bằng cách đổi khóa cũ của khung D-179, đổi ảnh vàng, hay ghi vào đầu vào của dự án; một ngưỡng không có nguồn mà lại phải bật mặc định.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | Mới |
| Bản ghi quyết định cũ bị ảnh hưởng | Sửa, có lịch sử sửa |
| `Docs/README.md` §4, §5; `tools/vidkit/docs/SPEC.md` | Thêm hàng |
| `Tasks/epics/EPIC-034_vidkit-fast-inspection/` | Hợp đồng C đến J, README, TRACKING |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc D-191 đối chiếu §4.1 và CR-1 đến CR-4 | Mỗi câu hỏi thiết kế có câu trả lời | 2026-11-30: [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §1 (đã có và còn thiếu), §2 (phương án), §3.1 đến §3.7, §3.10 | Pass |
| 2 | Đọc bảng "thiết kế cũ phải sửa"; `git diff` các bản ghi cũ | Mỗi hàng có bản sửa hoặc câu giao cho J | 2026-11-30: D-191 §3.9 (12 hàng); [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) §4 ghi phần thêm khóa; hướng dẫn và quy trình giao EPIC-034J | Pass |
| 3 | `grep -n "Q-" Docs/README.md` | Có câu hỏi cho mỗi giá trị mới | 2026-11-30: Q-045 trong `Docs/README.md` §5 (bảy lớp, D-191 §3.8); C, E, F, G, H, I đặt `Blocked` | Pass |
| 4 | `python3 .github/scripts/check_docs.py` | Không lỗi DoR ở task `Ready` | 2026-11-30: C đến J đủ DoR; D và J `Ready`, sáu task `Blocked` vì Q-045; `check_docs.py` OK | Pass |
| 5 | `grep -n "VK-1" tools/vidkit/docs/SPEC.md` | Số mới trỏ về D-191 | 2026-11-30: `VK-106` đến `VK-112` mốc `S`, mỗi hàng trỏ D-191 | Pass |

- **Independent review:** Pending — [EPIC-034B](../incomplete/EPIC-034B_review-design.md) (task rà riêng, ngữ cảnh mới).

## Notes (2026-11-30)
- Thiết kế ở [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md). Đọc mã `main` `25e4c695`: hộp mực của lớp (`Layer.bounds`), hộp nhãn bản đồ, `Layer.protected_regions` (có trong hợp đồng, chưa ai cài), `GridSheetMaker`, `SoundMixer.mix`, `FfmpegMeter`, `RemotionMotionRenderer` đều đã có; thiết kế nối vào chúng, không thêm lệnh vẽ khung thứ hai.
- Ngưỡng tương phản 4.5:1 (WCAG 2.2 SC 1.4.3) đọc từ kho nguồn `w3c/wcag` (SRC-531) vì trang w3.org chặn truy cập tự động; WCAG viết cho trang web, nên trong gói chỉ là điểm bắt đầu, luật mặc định tắt.
- Vùng an toàn của Shorts không có số mặc định: không tìm thấy số chính thức; owner đo rồi ghi vào gói.
- Bảy lớp dữ liệu mới cần owner duyệt (Q-045). D (dải khung, tờ ghép) và J (hướng dẫn) không cần, nên D làm được ngay sau rà B.
