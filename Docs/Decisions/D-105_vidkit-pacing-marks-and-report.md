# D-105 — vidkit: dấu nhịp trong kịch bản và lệnh `video-pacing` để đánh giá nhịp video dài

**Scope:** `tools/vidkit/` (`audio`, `project`); [SPEC](../../tools/vidkit/docs/SPEC.md) VK-65; video Vịnh Bắc Bộ 1964 của AMN-13 ([Editing-Plan.md](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Editing-Plan.md))
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"làm 1 và 2 đi, cái tui nói tới là về mặt biên tập đó, ví dụ mỗi chương sẽ có đoan nghỉ, rùi nhạc v.v... tui ko rành vụ này nhưng tui hiểu phải đánh giá cái này"* (SRC-409), trả lời đề xuất: (1) đánh dấu nhịp trong kịch bản, (2) báo cáo nhịp tự động.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo hay chưa kiểm |

## 1. Context
Video dài (khoảng 18 phút) cần nhịp có chủ ý: chỗ thở, chỗ lặng, chương mới, nhạc vào ra, không đọc liền như Shorts. vidkit chỉ có một mức nghỉ cố định ([VoiceSettings.plan](../../tools/vidkit/docs/modules/audio.md)) và không đo nhịp. Owner không rành biên tập nhưng cần một cách đánh giá được.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| **A. Dấu nhịp trong kịch bản, bốn loại, và báo cáo đo từ phụ đề (chọn)** | Ý định nhịp nằm cạnh lời; đo được ngay khi có giọng, không cần công cụ mới; số giây do gói ngách chỉnh bằng tai | Đo từ khoảng hở của phụ đề: chỉ ở cuối câu; chưa nghe được chất lượng giọng hay nhạc |
| B. Chỉ viết hướng dẫn biên tập bằng chữ | Không cần mã | Không kiểm được, quên là mất |

## 3. Decision
🟢 Chọn A.
1. **Dấu nhịp:** `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]` trong ô lời của cảnh, sau chữ cuối của câu. Không phải lời đọc.
2. **Gói ngách** có `pacing`: số giây từng loại, `longest_speech` (đoạn nói liền dài nhất), `run_break`. Mặc định là giá trị thử (nghỉ ngắn 0,3 đến 0,8 giây; vừa 0,8 đến 1,6; dài 1,6 đến 3,5; lặng 2,5 đến 8; đoạn nói liền tối đa 25 giây; hơi thở từ 0,8 giây).
3. **Lệnh `video-pacing`** in bảng từng cảnh và `FLAG` `PACE-SHORT`, `PACE-LONG`, `PACE-RUN`, `PACE-MARK`; không sửa tệp.
4. **Biên tập chương, nghỉ, nhạc** của AMN-13 viết ở Editing-Plan.md và kiểm bằng lệnh trên khi có giọng; đánh giá cuối bằng tai của owner.

## 4. Consequences
- 🟡 Mọi số giây là giá trị thử, chưa chỉnh bằng tai trên giọng thật; báo cáo chưa chạy trên giọng thật (chưa có giọng).
- 🟡 Khoảng nghỉ giữa các cảnh do `voice.plan.scene_gap` (một số chung), chưa có dấu riêng cho từng chương: nếu cần chương dài hơn thì thêm sau.
- Chưa rà soát độc lập mã mới.
- Ảnh hưởng (mã): D-076, D-098, D-103, VK-65.
