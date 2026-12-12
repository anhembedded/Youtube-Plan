# TASK-028 — Đoạn thử chuyển động và nghiệm thu theo mẫu cho EP-01 long/en

**Status:** ✅ Done (2026-12-12)
**Task type:** Execution
**Reasoning demand:** High — đồng bộ hình, lời và quan hệ nguồn qua bốn cách trình bày.
**Readiness:** Ready — hướng chọn, sáu shot, ảnh nguồn, giọng và mẫu đối chiếu đã có.
**Priority:** P1
**Board:** Đã dựng bốn trích đoạn Vidkit và đối chiếu bảy mẫu Owner gửi.
**Source:** Owner, 2026-12-12, “OK.. vậy lậph task và làm nhé, nghiệm thu là phải có section khác so sánh với các mẫu tui gán vào”.
**Risk:** 🟡 — ảnh tách nền có thể mất chi tiết; nhãn có thể gán nhầm ngày của ảnh.
**Size:** M — bốn trích đoạn và một mục đối chiếu.
**Depends on:** [TASK-027](TASK-027_amn13-ep01-art-direction.md), D-215, D-174, storyboard v2.0 và lựa chọn kết hợp của Owner.

## 1. Context and problem

### 1.1 Context

Owner chọn C cho S03/S06, A cho S27/S51, B cho S29/S46 và Full-frame Documentary cho ảnh lưu trữ đủ sức kể chuyện. Quyết định mỹ thuật đã có. Nghiệm thu thành phẩm cần xem chính các cảnh đó chuyển động và đối chiếu riêng với bảy ảnh Owner gửi.

### 1.2 Core problems

| ID | Vấn đề | Cơ chế | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| PRB-1 | Khung tĩnh chưa chứng minh nhịp dẫn mắt và payoff | Quan hệ giữa hình, tiếng và các cú cắt chưa được thử | D-215, BP-01–04 |
| PRB-2 | Chưa thấy độ gần với mẫu duyệt | Gói TASK-027 chỉ đối chiếu với v2.0 | Yêu cầu nghiệm thu của Owner |

### 1.3 Required inputs

| Input | Phạm vi | Role | Mốc |
| :--- | :--- | :--- | :--- |
| [Storyboard](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06_VISUAL_STORYBOARD.md) và [Audio Design](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06b_AUDIO_DESIGN.md) | Sáu shot, cảnh nối, giọng khóa và nhạc fallback | Authoritative | v2.0 |
| [Manifest](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md) | Nguồn và điều kiện ảnh | Authoritative | 46 tệp |
| [TASK-027](TASK-027_amn13-ep01-art-direction.md), [D-174](../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) | Mốc so sánh và kỹ thuật VP-022_en | Reference | 2026-12-12 |
| Mẫu Owner gửi | Bảy ảnh đính kèm trong chat và chỉ đạo C/A/B kết hợp | Authoritative | 2026-12-12 |

### 1.4 Scope

- **In-scope:** Bản thử long/en, khung trích, lớp phụ đề thử A và mục so sánh riêng. Dùng MP3 đã khóa và nhạc fallback. Ghi các cảnh cần cập nhật sau duyệt.
- **Out-of-scope:** Dựng toàn tập, QG-7/HG-2, đổi lời, short/en, tạo nhạc mới, thay tài liệu/ảnh của AMN-15 hay EPIC-042.
- **Invariants to preserve:** Ảnh theo manifest và BAN-06. VA-07 giữ contain; VA-25 dùng phần dưới; VA-26 giữ dải ngang; VA-41 chỉ rọi 67.a, không phóng phần nhãn điều khiển. Không gán năm cho Type 50. Giữ phi thao tác, không skeletal animation, không retime MP3, dưới 50 MiB mỗi tệp. Mẫu đính kèm chỉ xuất hiện trong trang review.

## 2. Evaluation criteria

| ID | Tiêu chí | Chứng cứ | Vấn đề |
| :--- | :--- | :--- | :--- |
| CR-1 | Chuyển động có nhiệm vụ kể chuyện | Hiện theo lời, ánh sáng, cắt nối và payoff | PRB-1 |
| CR-2 | So sánh trực tiếp | Bảy ảnh gốc cạnh khung trích, có ghi điểm đạt và chênh | PRB-2 |

## 3. Acceptance criteria

- [x] 1. Giữ brief và nhịp thoại v2.0 trong các đoạn thử. Sáu shot có đoạn chuyển động kiểm được (D-215, BP-01–04).
- [x] 2. Có mục nghiệm thu riêng gồm bảy ảnh tham chiếu cạnh khung thực tế, video và tiêu chí chênh lệch (CR-2).
- [x] 3. Kiểm giải mã, thời lượng, kích thước, giới hạn ảnh và cấu trúc tài liệu (AX-6, BAN-06).

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Bốn trích đoạn gồm mở, hồ sơ, đổi quy mô và hồi đáp, dùng C/A/B và ảnh tràn khung theo lựa chọn Owner.
- **Rationale:** Các cảnh trọng điểm có đủ ngữ cảnh trước/sau để xem nhịp; bảng nghiệm thu so theo từng mẫu.
- **Decision / authority reference:** [TASK-027](TASK-027_amn13-ep01-art-direction.md) và chỉ đạo Owner, 2026-12-12.

### 4.2 Execution plan

| Bước | Đích | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | long/en/art-direction-review | Dựng lớp động, ghép giọng và nhạc fallback | Bốn MP4 thử |
| 2 | long/en/art-direction-review/acceptance.html | Trích khung từ MP4 và đối chiếu bảy ảnh Owner | Trang xem và tiêu chí |
| 3 | Tracking và board | Kiểm file, trạng thái, commit riêng trong worktree AMN-13 | Bản thử chờ Owner duyệt |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Nếu mặt nạ ảnh UH-1/B-52D làm mất chi tiết, dùng ảnh gốc và bố cục ánh sáng. Dùng nền giấy trung tính, không đưa sơ đồ kỹ thuật hoặc ảnh minh họa giả vào bằng chứng.
- **Stop conditions:** Dừng ở bước Owner duyệt mỹ thuật bản chuyển động. Gói toàn tập, QG-7 và HG-2 đi sau lần duyệt này.

## 5. Output

| File hoặc nơi | Thay đổi |
| :--- | :--- |
| `long/en/art-direction-review/` | Bốn MP4, khung trích và trang đối chiếu |
| `TRACKING.md`, board và index | Ghi bản thử và mốc chờ duyệt |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đối chiếu khung trích và cue thoại của sáu shot` | Sáu shot đủ mặt | 20 shot trong bốn trích đoạn, 34 MP3 gốc, đã xem khung trích | Pass |
| 2 | `Đếm bảy hàng đối chiếu và xác nhận mọi liên kết dẫn tới tệp có thật` | Bảy đối chiếu | Chrome 1280 và 390 px tải 20 ảnh, 7 hàng đối chiếu và metadata của cả 4 MP4 | Pass |
| 3 | `ffmpeg -v error -i <preview.mp4> -f null -` và `python .github/scripts/check_docs.py` | Không lỗi | 4 MP4 1280 × 720 ở 24 fps (`opening.mp4` 6.64 MiB, `lineage.mp4` 5.81 MiB, `scale.mp4` 3.91 MiB, `callback.mp4` 3.34 MiB), 4.176 khung hình, 0 lỗi `DL-1..3`, 0 lỗi giải mã | Pass |
| 4 (FX Redesign) | `vidkit video-cutout` (S06 M16 VA-26 hàng 3) + tái kết xuất `VP-037` + kiểm trực quan `S05/S06/S07/S23/S24/S45` từ MP4 | Hết phông xanh S06; hết nhãn nổi & lưới tối | Đã duyệt trực quan 6 khung trích sau sửa trong `#fx-redesign` cùng mẫu Owner & bản trước; `timeline.json` pass `video-timeline` & `video-build --lint-only`; không đổi mã `tools/vidkit/` | Pass |

- **Independent review:** QG-7 chạy trên gói tiền kỳ được cập nhật sau lần duyệt mỹ thuật.

## Notes

[Trang nghiệm thu](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/acceptance.html) có bốn trích đoạn và mục so riêng theo từng mẫu. Hai ảnh thử matte có hụt chi tiết nên dùng ảnh gốc trong đoạn trình. Owner duyệt mỹ thuật sau khi xem. Storyboard toàn tập v2.0 còn nguyên làm mốc trước khi cập nhật Tầng 6.

Theo phản hồi Owner, đã bổ sung ba asset UI ImageGen và mục so trước/sau vào [trang nghiệm thu](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/acceptance.html#ai-ui).

Vòng sửa FX trên pilot VP-037 (2026-12-12): dùng `vidkit video-cutout` (`birefnet-general`) tách sạch nền cây M16 hàng ba VA-26 cho `S06`, đồng bộ `S05`, `S07`, `S23`, `S24`, `S45` theo hệ Historical Editorial Cinema bằng `group`/keyframe/easing/FX-24 sẵn có trên nền 3 asset ImageGen đã khóa (không thêm/sửa FX trong `tools/vidkit/`), xuất 4 MP4 mới và bổ sung mục đối chiếu 3 cột (Mẫu Owner · Bản trước · Bản mới từ MP4) tại [mục Nghiệm thu sửa FX](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/acceptance.html#fx-redesign). `QG-7` và `HG-2` giữ nguyên trạng thái chờ.
