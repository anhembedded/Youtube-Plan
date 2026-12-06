# EPIC-043B — Video opening có hình và sound design thật

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — Giữ đúng nhịp đã thử khi thay hình và mix thật.
**Readiness:** Draft — Đã nhận đủ artwork và có bản ráp xem thử; còn chốt mix bản chính.
**Risk:** 🟡 — Crop nhỏ mất nét hoặc cue âm chen vào thoại.
**Size:** M
**Source:** [Brief và mục tiêu epic](../README.md)
**Epic:** [EPIC-043](../README.md)
**Gate:** De-risk
**Depends on:** [043A](../completed/EPIC-043A_opening-animatic.md).

## 1. Context and scope

- Dùng [brief](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06a_OPENING_DIRECTORS_CUT_BRIEF.md) §Yêu cầu theo shot và §Kế hoạch 2–5, project và `production-notes.md` từ 043A. [Ghi chú 043A và danh sách hình/âm còn thiếu](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/production-notes.md).
- Dựng đúng `S00–S03`. Giữ asset hoàn chỉnh; dùng crop/inset hoặc ba layout tĩnh tích lũy như 043A đã thử. Dùng artwork và hiệu ứng đồ họa gen theo brief khi cần. Giữ giọng gốc, không skeletal, giữ v2 làm mốc. Dùng khả năng Vidkit đã kiểm, bao gồm phần được phát triển theo spec nếu đã nghiệm thu.

## 2. Evaluation criteria

- **CR-1** — Bản render khớp brief, có hình và âm đã chọn cho mọi beat quan trọng. Gag, ping, lời xin dời hẹn và phản ứng khớp nhịp.

## 3. Acceptance criteria

- [ ] 1. (`CR-1`) Video riêng có tiếng đi từ phố chiều đến hết lời đáp của Gemma, có outfit montage, phụ kiện, gag nước hoa, hero, xem giờ, ping và Cap.
- [ ] 2. (`CR-1`, `C1`) Ghi file, hash, thời lượng, tiêu chí âm/hình và điểm còn cần Owner xem. Các hình/âm tạm dùng ở 043A được thay hoặc có phương án đã kiểm đủ để kể chuyện.

## 4. Approach

1. Thay nguồn tạm trong project của 043A bằng art/âm đã đối chiếu, kiểm continuity tóc, sao má phải, outfit và chủ thể ở cỡ điện thoại.
2. Trộn lại nhạc, Foley và thoại trên cue thực tế. Giữ khoảng lặng ở gag và điểm ngắt nhạc ở ping. Xếp hiệu ứng có mục đích quanh cue và kiểm không che câu.
3. Chạy `vidkit video-check <project>`, `vidkit video-sound <project>` và `vidkit video-make <project>`. Giữ file render ở `build/` và ghi manifest/đường dẫn bản mở được.
4. Nếu cue trang trí nghe lấn thoại, bỏ cue đó hoặc giảm gain. Nếu tính năng bắt buộc còn chờ phát triển hoặc asset bắt buộc chưa sẵn sàng, giữ đoạn liên quan ở bản nháp và tiếp tục các phần đã đủ. Chỉ dùng phương án thay thế trong bản trình duyệt nếu đạt cùng mục đích kể chuyện của brief.

## 5. Output

- Một video opening 16:9 có tiếng và ghi chú kỹ thuật cập nhật trong `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/production-notes.md`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| 1 | `vidkit video-make <project>`, xem toàn clip và đối chiếu brief | Đủ mạch và giữ nhịp; có tiếng, không dùng placeholder làm hình chính | Chưa dựng | Not done |
| 2 | `ffprobe` trên file render; so ghi chú với đầu vào và kết quả `video-sound` | Có metadata và file truy nguyên được, các cảnh có thoại nghe rõ | Chưa đo | Not done |

- **Independent review:** 043C.

## Resume

- **Last verified result:** Có bản ráp 42.815 s với nhịp chậm hơn, đủ 10 take Foley ElevenLabs Owner giao và khung thoại hai bên. [Ghi chú bản dựng](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/production-notes.md).
- **Unchecked criteria:** Lồng ba take Jessica mới. Sau đó kiểm nghe thoại, khoảng lặng và cân âm đầu ra.
- **Blocker:** Ba file thoại được giao mang tên Mark. Cần file giọng Jessica theo [prompt ElevenLabs](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/elevenlabs-opening-prompts.md).
- **Next action:** Khi có take, đặt thoại vào các beat đầu, đặt riêng hai lần xịt, dựng lại mix và trình 043C.
