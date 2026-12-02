# EPIC-034 — Kiểm video nhanh bằng dữ liệu và tờ ghép, không cần dựng cả video

- **Status:** ✅ Done (2026-12-02) · 11/11 task (A đến K); bảy tính năng cài xong, rà độc lập hai vòng đạt; bốn mức test sạch (356 / 828 / 88 / 47). Đóng theo lời owner, còn các lỗi nhỏ đã ghi ở §4a, không chặn.
- **Origin:** Owner, 2026-11-30: hỏi `video-frame` có xuất được một khung hay một dải khung từ JSON để kiểm nhanh không; hỏi một AI dùng `vidkit` mong có tính năng gì; rồi *"Ok, viết Epic triển khai 7 ý đó"*, kèm yêu cầu các hướng dẫn dùng `vidkit` phải biết các tính năng mới, và khi thiết kế, phần thiết kế cũ nào phải đổi vì tính năng mới thì sửa luôn ([SRC-530](../../../Docs/README.md#7-source-register)).
- **North star:** [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md) (bộ công cụ trong repo), khung JSON chung [D-179](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md), cổng storyboard [D-119](../../../Docs/Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md).
- **Phases:** Charter: bỏ, owner duyệt thẳng phạm vi bảy tính năng (SRC-530) · Discover: bỏ, mọi dữ kiện nằm trong mã `tools/vidkit` và số đo 2026-11-30 ở mục 2 · De-risk: bỏ, hai giả định rủi ro (lint bắt nhầm, ước lượng thời gian lệch) được đo trong chính task F và I · Decisions: [D-191](../../../Docs/Decisions/D-191_vidkit-fast-inspection.md), do [EPIC-034A](completed/EPIC-034A_design-fast-inspection.md) viết.
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-191](../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) — `video-frame` thêm chọn giây, tờ ghép, `--info`, `--compare`; bốn luật lint; `video-sound`, `video-doctor`; ước lượng thời gian (`VK-106` đến `VK-112`). Câu hỏi [Q-045](../../../Docs/README.md#5-open-question-register): bảy lớp dữ liệu mới.
- **Dependencies:** dùng khung `--json` của [EPIC-030](../EPIC-030_vidkit-json-output/README.md), tờ lưới `GridSheetMaker` của `video-review`, `video-storyboard` của [EPIC-031](../EPIC-031_vidkit-storyboard-without-voice/README.md), luật `LINT-OVERLAP` hiện có, `video-bench` (`VK-79`) và `video-pacing` (`VK-65`).

---

## 1. Decisions already made
1. Bảy tính năng, theo thứ tự quan trọng (owner duyệt, SRC-530):
   1. **Đọc khung bằng dữ liệu:** ở một giây cho biết cảnh, beat, các lớp đang hiện kèm hộp điểm ảnh, chữ đang in và câu phụ đề đang bật.
   2. **Tự bắt lỗi bố cục:** chữ đè hình chính, chữ ra ngoài vùng an toàn của Shorts, tương phản thấp, ký tự rơi sang phông dự phòng. Mỗi lỗi chỉ ra đường dẫn JSON và cách sửa.
   3. **Xem nhanh, ít ảnh:** dải khung theo khoảng thời gian, gọi theo cảnh, thu nhỏ, tờ ghép một ảnh, dải chuyển động.
   4. **So trước và sau** một lần sửa `scenes.json`: hai cột kèm số đo khác nhau.
   5. **Âm thanh thành bảng chữ** theo cảnh: độ to, khoảng lặng, tiếng động ở giây nào, giọng có bị lấn không.
   6. **Kiểm môi trường bằng một lệnh**, và `video-check` báo thiếu thứ một dự án cần.
   7. **Báo trước thời gian chạy** của lệnh dựng.
2. Mọi tính năng in kết quả trong khung JSON chung (D-179). Lỗi có `file`, `scene`, `second` và `fix`.
3. Tính năng mới mở rộng thứ đã có, không làm bản thứ hai: tờ lưới của `video-review`, `LINT-OVERLAP`, `video-bench`, `video-pacing`, cờ `--scenes`.
4. Task nào thêm lệnh hay cờ thì sửa `tools/vidkit/docs/USAGE.md` và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit, để AI dùng được ngay khi tính năng có. [EPIC-034J](completed/EPIC-034J_guides-and-workflows.md) đưa các tính năng vào quy trình của các hướng dẫn khác.
5. Thiết kế cũ nào phải đổi vì tính năng mới thì EPIC-034A ghi rõ và sửa: bản ghi quyết định, quy trình, hướng dẫn.

## 2. Goals — measurable
| Metric | Today (đo 2026-11-30) | When the epic is done |
| :--- | :-: | :-: |
| Xem một đoạn 10 giây, cứ 0,5 giây một khung | 1 lệnh với 20 số giây gõ tay, ra 20 tệp PNG | 1 lệnh, 1 tờ PNG |
| Biết ở giây t có cảnh nào, lớp nào, hộp nào, chữ nào | Đọc `scenes.json` và tính tay | 1 lệnh in JSON, dưới 5 giây trên `VP-021_en` (`video-frame` 2 khung đo 3,7 giây) |
| Loại lỗi bố cục công cụ tự bắt | Chữ đè chữ, chữ đè dải phụ đề (`LINT-OVERLAP`, gói ngách phải bật) | Thêm chữ đè hình chính, vùng an toàn, tương phản, phông dự phòng |
| So một lần sửa `scenes.json` | Chạy hai lần rồi mở từng cặp ảnh | 1 lệnh, 1 tờ hai cột kèm số đo |
| Âm thanh ở dạng chữ theo cảnh | Hàng `AU-` của `video-review` cho cả video, cần video đã dựng; `video-pacing` chỉ đo nhịp giọng | Bảng JSON theo cảnh |
| Thiếu phụ thuộc được biết trước khi dựng | Không: `VP-022_en` hỏng sau 5,6 giây vì thiếu `node_modules` của Remotion trong khi `video-check` báo `complete` | 1 lệnh liệt kê mọi thứ thiếu; `video-check` báo |
| Thời gian dựng biết trước | Không | Lệnh dựng in ước lượng; sai số do EPIC-034A đặt, đo trên hai dự án thật |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-034A](completed/EPIC-034A_design-fast-inspection.md) | Thiết kế bảy tính năng; liệt kê và sửa thiết kế cũ bị ảnh hưởng (`Design` · Reasoning: `High`) | None | 🟡 | ✅ Done (2026-11-30) |
| [EPIC-034B](completed/EPIC-034B_review-design.md) | Rà độc lập thiết kế A (`Review` · Reasoning: `High`) | A | 🟡 | ✅ Done (2026-11-30; vòng 3 PASS) |
| [EPIC-034E](completed/EPIC-034E_frame-inspect-data.md) | Đọc khung bằng dữ liệu (tính năng 1) (`Execution` · Reasoning: `Medium`) | D | 🟡 | ✅ Done (2026-12-01) |
| [EPIC-034F](completed/EPIC-034F_layout-lint.md) | Lint bố cục: hình chính, vùng an toàn, tương phản, phông (tính năng 2) (`Execution` · Reasoning: `High`) | E | 🟡 | ✅ Done (2026-12-01) |
| [EPIC-034H](completed/EPIC-034H_audio-as-text.md) | Âm thanh thành bảng chữ theo cảnh (tính năng 5) (`Execution` · Reasoning: `Medium`) | C | 🟡 | ✅ Done (2026-12-01) |
| [EPIC-034I](completed/EPIC-034I_run-time-estimate.md) | Báo trước thời gian dựng (tính năng 7) (`Execution` · Reasoning: `Medium`) | H | 🟡 | ✅ Done (2026-12-01) |
| [EPIC-034K](completed/EPIC-034K_review-c-to-j.md) | Rà độc lập mã và hướng dẫn C đến J (`Review` · Reasoning: `Medium`) | C to J | 🟡 | ✅ Done (2026-12-01) |
| [EPIC-034D](completed/EPIC-034D_frame-ranges-and-sheets.md) | Dải khung, gọi theo cảnh, thu nhỏ, tờ ghép, dải chuyển động (tính năng 3) (`Execution` · Reasoning: `Medium`) | B | 🟢 | ✅ Done (2026-12-01) |
| [EPIC-034G](completed/EPIC-034G_compare-before-after.md) | So trước và sau (tính năng 4) (`Execution` · Reasoning: `Low`) | F | 🟢 | ✅ Done (2026-12-01) |
| [EPIC-034C](completed/EPIC-034C_environment-doctor.md) | Kiểm môi trường; `video-check` báo thiếu phụ thuộc (tính năng 6) (`Execution` · Reasoning: `Low`) | G | 🟢 | ✅ Done (2026-12-01) |
| [EPIC-034J](completed/EPIC-034J_guides-and-workflows.md) | Đưa tính năng vào các hướng dẫn và quy trình dùng `vidkit` (`Execution` · Reasoning: `Medium`) | C to I | 🟢 | ✅ Done (2026-12-01) |

Các task sửa chung nhiều tệp mã, nên chạy một chuỗi, lần lượt (D-191 §3.0): D → E → F → G → C → H → I, rồi J, rồi K.

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | D-191 đạt rà độc lập; giá trị mới cần owner duyệt đã có câu hỏi `Q-nnn` và câu trả lời; các task C đến J được đặt `Ready` | Biên bản B; DoR của từng task |
| Triển khai | Bảy tính năng chạy được trên một dự án dọc và một dự án ngang thật; ảnh vàng không đổi; USAGE và hướng dẫn `use-vidkit` có từng lệnh | Test và số đo trong mục 6 của C đến I |
| Đưa vào quy trình | Mỗi hướng dẫn dùng `vidkit` nêu tính năng ở đúng bước của nó | Mục 6 của J |
| Rà | K không còn lỗi chặn | Biên bản K |

## 4a. Lỗi đã biết, chưa sửa (rà sớm D, C đến H, 2026-12-01)
Không lỗi chặn; mọi lỗi lớn đã sửa (chi tiết ở `Notes` của từng task). Còn lại là lỗi nhỏ, đã được ghi để rà chính thức [EPIC-034K](completed/EPIC-034K_review-c-to-j.md) đọc lại; C-1 đã quyết ([D-193](../../../Docs/Decisions/D-193_vidkit-doctor-node-info.md)); F-1 owner giữ nguyên (`error`).

| ID | Task | Lỗi | Mức | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| D-1 | D | Nhãn ô của một chỗ nối có chuyển cảnh chỉ ghi cảnh sau | Nhỏ | `--join` qua chuyển cảnh ghi cùng tên cảnh sau cho mọi ô |
| D-2 | D | `--to` đi với `--at`, `--every` đi với `--scene` hay `--join` bị bỏ qua không báo | Nhỏ | Cờ thừa không báo lỗi |
| D-3 | D | `--sheet` đủ khổ với 60 khung tạo tờ rất lớn | Nhỏ | Dễ vượt 50 MiB mỗi tệp và cảnh báo của Pillow khi mở |
| D-4 | D | Doctest của `Reporter.record_data` chỉ kiểm tên phương thức; `--at 1 99` báo lỗi trước khi vẽ nên không để lại PNG giây 1 | Nhỏ | Test yếu; thay đổi nhỏ so với lệnh cũ |
| C-1 | C | `ENV-3` (raqm) và `ENV-7` (Node.js) luôn là `FLAG`, kể cả với người không dùng `motions` | Nhỏ | Đã xử lý 2026-12-01 ([D-193](../../../Docs/Decisions/D-193_vidkit-doctor-node-info.md)): `ENV-7` và `ENV-8` thành `INFO`; `ENV-3` giữ `FLAG` theo owner |
| C-2 | C | Chữ cách sửa của `ENV-3` nhắc ảnh vàng (mối quan tâm của người phát triển) | Nhỏ | Viết lại cho người dùng |
| C-3 | C | Chưa thử `video-doctor` ngoài một repo (không `--repo`, cwd ngoài Git) | Nhỏ | Chưa kiểm |
| E-1 | E | Hộp phụ đề sai số 4 điểm ảnh (bóng đổ), D-191 §3.10 nói 2 | Nhỏ | Đã nêu trong USAGE và Notes |
| E-2 | E | `ink_rects` chưa có ca dương trên lớp bản đồ thật | Nhỏ | Chỉ có ca âm |
| F-1 | F | `LINT-SUBJECT` và `LINT-SAFE-AREA` mức `error` mặc định, có thể chặn dựng; D-191 §3.3 không nêu mức | Nhỏ | Owner quyết có hạ xuống `warning` không |
| F-2 | F | Vùng an toàn dùng tỉ lệ bề rộng khung cho cả hai trục | Nhỏ | Đúng khi khung có cùng tỉ lệ với khung tham chiếu |
| F-3 | F | `PanTiltReveal.protected_regions` chỉ test với camera giả; test pointer `$lang` chỉ kiểm cờ | Nhỏ | Thêm test trên camera thật và pointer thật |
| F-4 | F | `LINT-CONTRAST` chưa kiểm trên khung thật khi có lớp chuyển động; ba luật còn lại chưa có ca dương trên dự án thật | Nhỏ | Cần dự án khai `subjects` và số `lint.*` của owner |
| G-1 | G | Ca thử "đổi hộp camera" làm bằng đổi tiêu đề; ca hai bản khác độ dài chỉ có test với đối tượng giả | Nhỏ | Thêm ca thật |
| H-1 | H | `SOUND-SILENCE` cho 5 cảnh báo ở đuôi cảnh của `VP-001_en` (khoảng 0,9 giây) | Nhỏ | Có thể là nhịp bình thường; owner xem |
| H-2 | H | `SOUND-UNDER` gần như không bắt gì với hai gói thật (cận dưới `bed_below_db` là -10 dB) | Nhỏ | Số của gói, việc của owner; đã ghi ở USAGE |
| X-1 | C đến H | Mọi số đo thời gian chỉ đo trên máy Windows này; chưa chạy trên Linux hay macOS; chạy test cần nạp raqm và `PYTHONUTF8=1` | Nhỏ | Đưa raqm vào môi trường thường trực cần quyền (hook bị chặn); xem `video-doctor` |

## 5. Out of scope
Sửa nội dung video (kể cả lỗi nhãn đè trên khung `VP-021_en` giây 20 thấy lúc đo); nhận diện giọng nói hay nghe thay người (`VO-1` vẫn là việc của người, D-186); lệnh tự sửa `scenes.json`; thay cổng duyệt của owner (D-119); dịch vụ hay công cụ trả phí.

## Notes (newest first)
- **2026-12-01** — Cập nhật trạng thái: lập bảng lỗi đã biết chưa sửa (§4a, 17 mục nhỏ, không lỗi chặn); sổ theo dõi và bảng task cập nhật; I và J chưa làm, K chờ hai task đó.
- **2026-12-01** — Rà sớm C đến H (phiên mới chỉ đọc, owner yêu cầu; không thay EPIC-034K): không lỗi chặn; C và E đạt; F, G, H đạt kèm lỗi lớn, đã sửa cùng ngày (xem Notes từng task); các lỗi nhỏ còn lại nằm trong Notes, rà chính thức K đọc lại.
- **2026-12-01** — Tìm và sửa nguyên nhân `DL-3` (extractor phụ đề thiếu `-copyts`, lệch +21 ms do AAC khởi động): bốn mức test sạch lần đầu (356 / 828 / 88 / 47).
- **2026-12-01** — Owner quyết sau rà K ([D-193](../../../Docs/Decisions/D-193_vidkit-doctor-node-info.md)): `ENV-7`, `ENV-8` thành `INFO`; giữ nguyên F-1, F-06, `sample` của ước lượng.
- **2026-12-01** — EPIC-034K xong: rà độc lập hai vòng (vòng 1: 0 chặn, 1 lớn, 12 nhỏ; vòng 2: PASS). Còn chờ owner: C-1, F-1, F-06; bốn test `DL-3` có sẵn. Epic chưa đóng.
- **2026-12-01** — EPIC-034J xong: mười tệp hướng dẫn, quy trình và mẫu trỏ về `inspection.md` và USAGE ở đúng bước. Kế tiếp: EPIC-034K (rà độc lập C đến J).
- **2026-12-01** — EPIC-034I xong: `--estimate-only`, `estimate`, `run-times.jsonl`; `history` lệch dưới 9% trên hai dự án thật, hai mức; `sample` lệch +54% đến +743%. Kế tiếp: EPIC-034J.
- **2026-12-01** — EPIC-034H xong: `video-sound` (bảng âm thanh theo cảnh, khóa `sound`, `SOUND-UNDER`, `SOUND-SILENCE`), `MediaMeter.levels_between`, `mean_between`. Kế tiếp: EPIC-034I.
- **2026-12-01** — EPIC-034C xong: `video-doctor` (`ENV-1` đến `ENV-12`) và `CHECK-MOTION-DEPS` của `video-check`. Kế tiếp: EPIC-034H.
- **2026-12-01** — EPIC-034G xong: `video-frame --compare` (tờ hai cột `cũ | mới`, `frames[].diff`). Kế tiếp: EPIC-034C.
- **2026-12-01** — EPIC-034F xong: bốn luật lint bố cục (`LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`), `Finding.pointer`/`fix`, khóa `subjects`. Kế tiếp: EPIC-034G.
- **2026-12-01** — EPIC-034E xong: `video-frame --info [--no-image]` cho khóa `frames` (lớp, hộp, chữ, `pointer`, phụ đề); `origins` và `qa.ink_rects` sẵn cho F. Kế tiếp: EPIC-034F.
- **2026-12-01** — EPIC-034D xong: `video-frame` có dải, cảnh, chỗ nối, `--scale`, `--sheet`; `record_data` và `pointer` sẵn cho E. Kế tiếp: EPIC-034E.
- **2026-11-30** — Rà vòng 3 (owner cho chạy): PASS, 11 lỗi nhỏ đã sửa ở D-191 bản 1.3. EPIC-034B xong. Kế tiếp: EPIC-034D, đầu chuỗi D → E → F → G → C → H → I.
- **2026-11-30** — Rà vòng 2: FAIL, 1 lỗi chặn (phân loại cue theo thư mục), 4 lỗi lớn; đã sửa ở D-191 bản 1.2; thứ tự làm đổi thành một chuỗi. Hết hai vòng rà; phần sửa của vòng 2 chưa được rà.
- **2026-11-30** — Rà thiết kế vòng 1 (EPIC-034B): FAIL, 2 lỗi chặn, 9 lỗi lớn; đã sửa ở D-191 bản 1.1 (thêm §3.0 thứ tự làm, §3.2a) và các hợp đồng; chờ rà lại phần sửa.
- **2026-11-30** — Owner duyệt Q-045 (SRC-532); C, E, F, G, H, I chuyển `Ready`.
- **2026-11-30** — EPIC-034A xong: thiết kế [D-191](../../../Docs/Decisions/D-191_vidkit-fast-inspection.md), ghi phần thêm khóa ở D-179 §4, `VK-106` đến `VK-112` (mốc `S`), câu hỏi Q-045. D và J `Ready`; C, E, F, G, H, I `Blocked` tới khi owner trả lời Q-045.
- **2026-11-30** — Lập epic. Số đo ban đầu: test unit 334, module 750, integration 59 đều đạt; `video-frame` 3 khung trên dự án mẫu mất 1,2 giây, 2 khung trên `VP-021_en` mất 3,7 giây; `VP-022_en` hỏng trong một worktree không có `node_modules` của Remotion.
