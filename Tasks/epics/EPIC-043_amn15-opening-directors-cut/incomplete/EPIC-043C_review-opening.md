# EPIC-043C — Opening được Owner duyệt trên video thật

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — Rà mạch diễn, tiếng và điểm chuyển cảnh trên video thật.
**Readiness:** Ready — Đã có MP4, hash, checklist QC và dấu mốc Owner duyệt hướng motion B.
**Risk:** 🟡 — Hình tĩnh đẹp nhưng trải nghiệm có tiếng chưa đạt.
**Size:** S
**Source:** [Tiêu chí Owner trong brief](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#5-trình-bản-nghe-nhìn-để-duyệt-hướng)
**Epic:** [EPIC-043](../README.md)
**Gate:** De-risk
**Depends on:** [043B](EPIC-043B_render-opening.md).

## 1. Context and scope

### 1.3 Required inputs

| Input | Phạm vi | Vai trò | Phiên bản |
| --- | --- | --- | --- |
| [QC opening](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md) | File, mốc review và giới hạn | Authoritative | SHA-256 rút gọn `32e8bd363310` |
| [Chỉ đạo chuyển động](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md) | Owner duyệt hướng B, bản sản xuất sau B | Reference | B `928154bdde18` |

### 1.4 Scope

- **In-scope:** Xem và nghe opening 45.502 s có viền trên điện thoại, ghi phản hồi Owner.
- **Out-of-scope:** Các cảnh sau opening và xuất bản tập.
- **Invariants to preserve:** Review đúng file có hash trong QC. Ghi rõ thiết bị và phân biệt số đo với phản hồi xem nghe.

- Review độc lập video `S00–S03` của 043B theo brief §Trình bản nghe nhìn để duyệt hướng. Đối chiếu với acceptance của 043B và dữ liệu `production-notes.md`.
- Kiểm bằng tai và màn hình nhỏ. Kiểm hướng mắt, nhận diện, đọc được từng panel, thoại không bị lấn, khoảng lặng có chủ đích và phản ứng khớp nội dung. EPIC-042 giữ phần còn lại của tập.

## 3. Acceptance criteria

- [ ] 1. (`C7`) Có bản QC ghi file, hash, mốc lỗi và kết quả xem. Các lỗi chặn được sửa hoặc đưa lại 043B kèm mốc và hành động.
- [x] 2. (`C7`) Owner nhận và chấp nhận đúng file opening có tiếng. Ghi ngày, phiên bản và bằng chứng duyệt. Giữ epic mở nếu Owner yêu cầu sửa.

## 4. Approach and verification

1. Xem liền mạch một lượt để đánh giá nhịp. Xem lại ở điểm gag, hero, ping, Cap vào và khoảng lặng của Gemma. Nghe lại trên loa thiết bị kiểm thực tế, ghi thiết bị đã dùng.
2. Viết `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md`. Khi có lỗi, ghi timecode, triệu chứng, mức ảnh hưởng và kiểm lại trên file sửa.
3. Trình link video đã kiểm và ghi phản hồi của Owner. Báo kết quả cho 042F/G để dùng khi tiếp tục tập. Review độc lập và Owner sign-off phải được ghi riêng trong QC.

## 5. Output

- `QC.md`, link video có audio, bản ghi quyết định của Owner. Đã có [bằng chứng Owner duyệt B](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md#owner-duyệt-hướng-chuyển-động) cho cổng chuyển động opening.

Bản cần xem là `opening-cinematic-paper-border.mp4`, hash `32e8bd363310`. [QC hiện tại](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| 1 | Đối chiếu SHA-256 và metadata file rồi ghi nhận từng lỗi có timecode sau khi xem nghe | QC gắn đúng bản xuất và ghi điểm cần sửa | Có hash, thời lượng, đo âm và kiểm viền trong QC | Pending device review |
| 2 | Ghi phản hồi của Owner kèm ngày và hash của phiên bản được xem | Có quyết định trên đúng bản có viền | Owner xác nhận “Bạn này chốt rùi” ngày 2026-12-06 trên bản `32e8bd363310` | Pass |

- **Independent review:** Pending. Ghi thiết bị và kết quả xem/nghe trên đúng file có viền.
