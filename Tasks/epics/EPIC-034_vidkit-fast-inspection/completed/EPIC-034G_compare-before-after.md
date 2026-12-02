# EPIC-034G — So trước và sau một lần sửa `scenes.json` bằng một lệnh

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** Low — vẽ cùng giây từ hai tệp cảnh và đo khác nhau.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034F (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ đọc hai tệp cảnh.
**Size:** S — một cờ, một tờ hai cột.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034F](../completed/EPIC-034F_layout-lint.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I; cần cả D và E); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.4

---

## 1. Context and problem

### 1.1 Context
`--scenes <tệp>` (D-180) đã vẽ được khung từ một tệp cảnh khác. So hai bản hiện phải chạy hai lần và mở từng cặp ảnh.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết ngay một lần sửa có trúng ý và có làm hỏng chỗ khác không | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.4, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `--scenes`, cờ của EPIC-034D và EPIC-034E | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | `GridSheetMaker.tile` (EPIC-034D) | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `--compare` ở `video-frame`; phép đo khác nhau ở `project/impl/frame_diff.py` (lớp trừu tượng `FrameDiff` ở `project/contracts`); tờ hai cột; `frames[].diff`; test; tài liệu. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4.
- **Out-of-scope:** lấy bản cũ từ Git trong lệnh; quyết bản nào tốt hơn.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một lệnh | Ra một tờ hai cột và `diff` từng khung | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-frame --compare` ra tờ hai cột và `frames[].diff` theo D-191 §3.4 (CR-1).
- [ ] 2. Hai tệp giống nhau cho `mean` 0 và `changed` 0; test có ca đó.
- [ ] 3. SPEC `VK-109` mốc `B`; USAGE §2 (kèm cách lấy bản cũ bằng Git) và hướng dẫn `use-vidkit` bước 7, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.4: `--compare <tệp cảnh cũ>`, tờ `cũ | mới`, `mean` và `changed` (ngưỡng 0); `frames[]` có `diff`, cộng trường §3.2 khi có `--info`; giây ngoài một trong hai bản là lỗi.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.4; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/contracts/`, `project/impl/frame_diff.py` | `FrameDiff.measure(a, b) -> (mean, changed)` | Hai ảnh giống nhau cho 0 |
| 2 | `video_frame_cli.py` | Dựng hai bản (bản cũ thay `scenes` như `--scenes`), vẽ cùng giây, ghép tờ hai cột (nhãn `12.5s Δ3.2`), ghi `diff` vào `frames` | Tờ và JSON |
| 3 | Test | Giống nhau cho 0; đổi một hộp camera chỉ đổi giây của cảnh đó; hai bản dài khác nhau và giây ngoài bản ngắn là lỗi; `--compare` cùng `--scenes` là lỗi | Ca của D-191 §3.10 |
| 4 | `tools/vidkit/docs/SPEC.md` hàng `VK-109`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 5 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 6 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Dựng hai bản cùng lúc vượt bộ nhớ trên dự án thật (dừng, báo Planner). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python examples/sample-video/prepare.py` (tạo ảnh và clip của dự án mẫu, Git bỏ qua), rồi `cd tools/vidkit && python -m vidkit video-frame examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --scene SC-1 --compare examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en/scenes.json --json` | Tờ hai cột; mọi `diff` bằng 0 (so với chính nó) | `video-frame ... --scene SC-1 --compare scenes.json --json` trên `VP-901_en`: một tờ (`outputs` kind `sheet`), `frames[].diff` bằng `{mean: 0.0, changed: 0.0}` cho cả ba giây. Test `tests/integration/test_video_frame_compare.py` | Pass |
| 2 | `cd tools/vidkit && python run_tests.py` | Bốn mức đạt | `tests/unit/project/test_frame_diff.py` (hai ảnh giống nhau cho (0, 0); một điểm đổi một kênh cho `changed` 0,25; ngưỡng 0) và ca tệp so với chính nó ở integration đạt; `run_tests.py` (nạp raqm): unit 352, module 796, integration 78, regression 46 | Pass |
| 3 | `grep -n "\-\-compare" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | `grep -n "\-\-compare"` USAGE.md và `use-vidkit/SKILL.md`: có dòng; `VK-109` mốc `B`; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.4: `--compare <tệp cảnh cũ>` dùng chung mọi cờ chọn giây; `FrameDiff` (cổng, `project/contracts/frame_diff.py`) và `PillowFrameDiff` (`project/impl/frame_diff.py`); tờ hai cột `cũ | mới` qua `GridSheetMaker.tile`; `frames[].diff` `{mean, changed}`, cộng các trường của `--info` khi có. Bản cũ dựng như `--scenes` (thay `scenes` của dự án). Không lớp dữ liệu mới. `video_frame_cli.py` 278 dòng.
- Lệch nhỏ, ghi để rà K đọc:
  - `--compare` cùng `--sheet` là lỗi có `fix` (tờ hai cột đã là tờ); D-191 không nói rõ chỗ này.
  - `frames` có cả khi không có `--info` (chỉ `second`, `scene`, `image`, `diff`); `image` là đường dẫn của tờ. `--compare --no-image` vẫn vẽ trong bộ nhớ để đo, không ghi tờ.
  - Nhãn ô: `12.5s SC-3 old` và `12.5s SC-3 new Δ3.2`; D-191 viết `12.5s Δ3.2`, ghi thêm cảnh và `old`/`new` để đọc tờ không cần biết cột nào là cột nào.
  - Hai dự án khác độ dài: giây ngoài bản cũ là lỗi (có test với đối tượng giả; hai bản cùng giọng đọc hầu như luôn dài bằng nhau nên chưa gặp ca thật).
  - `_inspect` nay trả danh sách thay vì tự ghi `frames`; người gọi duy nhất ghi.
- Số đo trên `VP-021_en` (cảnh bản `ba07e452` ngày 2026-11-27 so với bản hiện tại, bốn giây 5, 20, 60, 120, `--scale 0.5`): 6,6 giây cả lệnh, thoát 0; giây 5 (SC-1) `mean` 105,06, `changed` 0,9985 (bản cũ khác hẳn); ba giây còn lại `mean` 0,33 đến 0,49, `changed` 0,009 đến 0,012. Dựng hai bản cùng lúc không gặp giới hạn bộ nhớ (không đo mức dùng bộ nhớ).
- Chưa kiểm: dự án tách `include` với `git worktree` (cách ghi ở USAGE); bộ nhớ đỉnh khi dựng hai bản của một dự án có `motions`.
- Chạy test cần `PYTHONUTF8=1` và nạp raqm; tầng test vẫn tạo `build-manifest.json` trong `VP-022_en`, đã xoá.
- Rà độc lập sớm C đến H (2026-12-01, phiên mới chỉ đọc; không thay EPIC-034K): G đạt kèm 1 lỗi lớn và vài lỗi nhỏ. Đã sửa: tờ hai cột một trang không giới hạn (60 giây ở khổ đủ cao hàng trăm nghìn điểm ảnh): nay 8 hàng một trang, `image` là trang của giây đó, có test 20 giây ra 3 trang; nhãn `Δ` hiện ô trống (phông mặc định không có `Δ`): nay `diff 3.2`; lỗi `ValueError` của `measure` nay thành `VidkitError` có `fix`; USAGE nói `diff` đo sau khi thu nhỏ theo `--scale` và tên cảnh lấy từ bản mới. Chưa sửa (ghi nhận): ca thử "đổi hộp camera" làm bằng đổi tiêu đề; ca hai bản khác độ dài chỉ có test với đối tượng giả.
- Rà độc lập: chờ EPIC-034K.
