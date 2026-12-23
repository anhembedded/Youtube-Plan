# Agent 1/10 — Kiểm tra script + timing Lão Hạc bản 15 phút ảnh tĩnh

- Ngày kiểm tra: 2026-12-23 (Asia/Saigon)
- Phạm vi: chỉ kiểm tra script/timing/MP3 đối chiếu; **không sửa video, không ghép, không đăng**.
- Kết luận tổng: **PASS** cho các mục được giao (64 cảnh, show meme sau cảnh 27, cắt meme từ cảnh 45, quét nhạy cảm 0 từ gốc, timing khớp MP3 915,37s). Hai ghi chú không chặn ở cuối file.

## Tài liệu đã đọc (ghi theo rule đọc-trước-khi-làm)

1. `~/workspace/custom-skills/narrated_story_video_production/SKILL.md` — khóa brief/script, quét nhạy cảm trước giọng, meme taper/cắt ở bi kịch, đo giọng thật khóa timeline, agent tuần tự check chéo.
2. `workspace/your_files/Muc-luc-rule-goc.md` — điều khoản bám toàn bộ rule gốc, 7 cổng cứng, checklist cổng 1 (56–72 cảnh, hook giây đầu, cảnh khóa ≥3 lượt thoại, quét rule 08 = 0 từ gốc, NO-HUMOR ZONE/RED-04).
3. `workspace/your_files/Checklist-bam-rule-mau.md` — mẫu tick kèm bằng chứng.
4. `workspace/your_files/Lao-Hac/05-brief-script-v3-15-phut.md` (366 dòng, SHA-256 `27165ca71f220c998b41131e5adb1225ffc7e2bb318fcbf09a2a6af3a6cce11e`)
5. `workspace/your_files/Lao-Hac/giong-15-phut/timing.json` (SHA-256 `70075fabb77eb038485311bd9a6750a3260e37293772e30b982e45247f644c92`)
6. `workspace/your_files/Lao-Hac/giong-15-phut/lines.json` (SHA-256 `4b2e59886be58037fe954c8ee1e1f23a59d6f3aa8d119af2f0193bcbd7773144`)
7. Đối chiếu thêm: `giong-15-phut/meta.json` + ffprobe trực tiếp `Lao-Hac-giong-15-phut.mp3`; bảng gốc nhạy cảm `workspace/your_files/Tu-thay-the-nhay-cam.md` (phần nguyên tắc + checklist quét + mục lục từ gốc A/B/C).

## Kết quả từng mục

### 1. Script đủ 64 cảnh — PASS
- Đếm heading `### Cảnh NN`: **64 cảnh, số 01→64 liên tục, không trùng/thiếu** (cảnh 01 `[HOOK] Hai suất cơm` → cảnh 64 `Credits`). Nằm trong khung rule 56–72 cảnh.
- Hook có tiếng ngay dòng đầu (VO-001 onset 0,000s, không thẻ tiêu đề câm); khung kiến thức 3 cảnh `[KHUNG 1/2/3]` ở cảnh 03/10/59; credits cảnh 64.
- Cảnh khóa đều ≥3 lượt thoại thật (không tính lời dẫn): 05/07/15/30 có 3; 06/08/13/20/26/40/42/44/46 có 4; 24/34/45/47/50/55 có 5 lượt thoại.
- Script trích 145 dòng thoại trong ngoặc kép; `lines.json` cũng 145 dòng. Đối chiếu từng dòng: **0 lệch speaker/text** sau khi bỏ thẻ `[MEME]` khỏi text đọc (thẻ `[MEME]` còn trong text đọc = 0). Dòng duy nhất khác mã cảnh là dòng show: script `show` ↔ lines `27-show-meme` (đúng thiết kế).
- Phân bổ người nói lines.json: Ông giáo (dẫn) 63, Lão Hạc 43, Ông giáo 27, Binh Tư 5, Vợ ông giáo 3, Hàng xóm 2, Ông giáo (dẫn, trên nhạc) 1, Ông giáo (dẫn, rất nhẹ) 1. Không cảnh nào trong 1–64 thiếu dòng.

### 2. Show meme sau cảnh 27 — PASS
- Thứ tự trong script: cảnh 27 → `ĐOẠN SHOW MEME CẬU VÀNG — chèn sau cảnh 27, khoảng 12,6 giây` → cảnh 28. Nội dung khóa: 18 meme, nhạc synth tự tạo 124 BPM, duck dưới lời dẫn, tắt hẳn khi vào cảnh 28; dọc né rail phải/caption đáy, không cắt từ bản ngang.
- Trong timing: VO-061 (cảnh 27) 354,030–364,084s; **cửa sổ show 364,084–376,684s = đúng 12,600s**; VO-062 (show) onset 365,284s (lệch +1,2s nhạc mở), end 372,518s, dur 7,234s, gap đuôi 4,166s (nhạc kết/fade); VO-063 (cảnh 28) onset 376,684s.
- **Bàn giao cho agent ghép:** timeline có **65 khối hình** (64 cảnh + 1 show). Hình show phải bắt đầu ở **364,084s** (cuối giọng cảnh 27), không phải 365,284s (onset giọng show) — nếu khóa hình theo onset-to-onset thuần túy, 1,2s nhạc mở sẽ bị hình cảnh 27 chiếm.

### 3. Cắt meme từ cảnh 45 — PASS (thực tế cắt sớm hơn)
- Thẻ `[MEME]` trong script: đúng 1 thẻ/cảnh ở cảnh 01–32, cộng 1 thẻ ở dòng show sau cảnh 27 (tổng 33 thẻ), **tất cả đều ở lời Ông giáo (dẫn)** — không gán meme vào miệng nhân vật (khớp RED-03).
- Cảnh 33–64: **0 thẻ `[MEME]`**. Vậy yêu cầu "cắt hẳn meme từ cảnh 45" đạt với biên an toàn 12 cảnh; đồng thời khớp khóa "từ cảnh 33 hài rút mạnh" (thực tế rút về 0) và NO-HUMOR ZONE ở đoạn gửi tiền/Binh Tư/cửa mở (45–64).
- Gap timing cũng đổi nhịp bi: đổi cảnh đích ≥45 dùng gap 0,80s (20 lần) thay vì 0,65s — cảnh 45 bắt đầu 614,348s.

### 4. Quét từ nhạy cảm — PASS, 0 từ gốc
- Quét cả **text đọc** (`lines.json`, 145 dòng) và **toàn văn script** (gồm chỉ dẫn hình) với danh sách từ gốc trực diện rút từ bảng rule 08: tự tử/tự sát/tự kết liễu, chết, giết/sát hại/ám sát/hành quyết, máu, dao/đâm/chém/bắn, treo cổ, đuối nước, thiêu, độc/bả chó/thuốc độc, xác chết/thi thể, tang lễ, địa ngục, hiếp/cưỡng bức, làm đĩ/gái điếm, nghiện/ma túy, cờ bạc, trộm/cướp, lừa đảo, tham nhũng, buôn người, bạo lực/đánh đập/tra tấn/chiến tranh, điên loạn, trầm cảm, khuyết tật, ma quỷ, nô lệ/áp bức, phản bội/trả thù và nhóm chửi thề trực diện.
- Kết quả: **0 hit ở cả hai phạm vi.**
- Các khái niệm nhạy cảm của truyện đều đã thay bằng tu từ đúng sắc thái bi (đúng bảng thay thế): "ra đi mãi mãi" (cảnh 09), "bột đắng" (50/55, không nêu tên chất/cách dùng), "tự khép lại câu chuyện đời mình" (55/56), "lặng lẽ bước ra khỏi cuộc đời" + dừng ở ngưỡng cửa, không kể bên trong (54), "không còn đường về" (34, về cậu Vàng). Không mô tả cách thức gây hại.
- Từ theo dõi không phải từ gốc cấm, ghi để QC sau biết: "nghèo bền vững" (02, meme người dẫn), "ốm" (7 lần, tình tiết), "gàn" (5 lần, nhãn làng gọi lão — chủ đề truyện, được phản biện ở cảnh 17/55/62), "cắn" (30, dặn cậu ngoan), "nghĩ quẩn" (47). Không mục nào là từ gốc trong danh sách quét.

### 5. Timing khớp MP3 915,37s — PASS
- `timing.json`: vo_count 145, scenes 64, mã VO-001→VO-145 liên tục; onset tăng đơn điệu, không gap âm; `end-start` khớp `dur_s` từng dòng (lệch tối đa 0,001s do làm tròn).
- Tổng giọng đo thật: Σ dur = **836,004s** = `total_voice_dur_s`. Σ gap_after (gồm 1,0s cuối) = **79,366s** = `total_gap_s`. 836,004 + 79,366 = **915,370s** = `duration_s`. Dòng cuối VO-145: 908,418–914,370s + gap cuối 1,0s = 915,370s.
- Gap thực tế giữa các dòng khớp `gap_after_s` khai báo ở mọi điểm nối (lệch >0,002s: không có). Gap min 0,28s / max 4,166s (đuôi show).
- `lines.json` ↔ `timing.json`: 145/145 dòng khớp scene/speaker/text, 0 lệch.
- MP3 đo trực tiếp bằng ffprobe: duration **915,369958s** (≈915,37s, lệch 0,00004s), mp3 48kHz stereo, 192kbps, size 21.970.532 byte, SHA-256 `ab7bf4d74596ff872960511a2e2c316dee1c45e8b871b62df3d96d6d35e5298b` — khớp `meta.json` (duration_s 915.37, size, sha256_mp3). Meta ghi −14,0 LUFS, true peak −1,27 dBTP (agent này không đo lại loudness, chỉ đối chiếu khai báo).
- Mốc cảnh để agent sau khóa hình/sub (onset dòng đầu → onset cảnh kế; riêng show theo mục 2): cảnh 01 0,000s; 27 354,030s; show 364,084–376,684s; 28 376,684s; 32 420,919s; 33 427,638s; 44 587,939s; 45 614,348s; 54 774,405s; 64 908,418s → hết 915,370s. Cửa sổ cảnh dài nhất: 50 (32,381s), 47 (32,138s), 55 (31,190s) — agent hình cần zoom/inset giữ nhịp, không kéo dài hình lặp.

## Ghi chú không chặn (để agent/owner sau xử lý, không phải FAIL của mục được giao)

1. **Header script đã cũ:** `05-brief-script-v3-15-phut.md` còn ghi "CHỜ OWNER DUYỆT LẠI TRƯỚC GIỌNG/GHÉP. Chưa sinh giọng bản 15 phút" và checklist cuối script còn `[ ] Owner duyệt lại v3`, trong khi MP3 15 phút đã có (meta 2026-12-23, agent 6/10) và meta ghi owner nghe duyệt MP3 trước khi ghép video. Nội dung script khớp 1-1 với giọng đã sinh nên không ảnh hưởng timing; nhưng trạng thái duyệt chính thức cần owner/agent tổng hợp xác nhận lại trước cổng ghép/đăng — agent 1 không tự tick thay.
2. **Chưa QC nghe bằng tai người:** agent này kiểm tra bằng đo số/text, không nghe MP3. Meta cũng ghi rõ điều này. Lỗi phát âm/luyến láy/tách-tạch ở điểm nối (nếu có) thuộc cổng QC nghe sau.
3. `timing.json.stage` ghi "chua MP3 cuoi/loudnorm cuoi" vì timing lập ở bước joined-voice; MP3 cuối giữ nguyên duration nên timing vẫn dùng được nguyên vẹn cho ghép.

## Kết luận cổng 1 (script) cho bản 15 phút

**PASS** — đủ điều kiện bàn giao agent 2/10. Điều kiện kèm: dùng cửa sổ show 364,084–376,684s khi khóa hình; giữ 0 meme từ cảnh 33 (đặc biệt 45–64); không đổi text/timing nếu không quét nhạy cảm + đo lại từ đầu.
