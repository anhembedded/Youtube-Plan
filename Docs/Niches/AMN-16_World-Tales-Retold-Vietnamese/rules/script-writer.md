# AMN-16 — `script-writer` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc viết và chỉnh sửa `05_SCRIPT.md` của ngách `AMN-16` (*World Tales Retold in Vietnamese*). `script-writer` sở hữu **chất kể chuyện, `Scene Engine`, subtext, giọng nhân vật, `05_SCRIPT.md` và bản đồ nhịp nghỉ sơ bộ** — **KHÔNG** chọn `Voice ID`, **KHÔNG** gắn Audio Tags ElevenLabs, và **KHÔNG** lập bảng phiên âm (bàn giao toàn bộ phần đó cho [voice-director.md](voice-director.md) làm `05b_VOICE_PRODUCTION.md`).

## 1. Linh hồn kênh & Công tắc Tông (ĐỌC TRƯỚC KHI VIẾT)

Mọi tập `AMN-16` **phải chốt rõ ngay 10 dòng đầu `05_SCRIPT.md`** xem tập đi theo **`Tone Mode` nào** (cấm trộn nửa hài nhảm nửa gồng bi):

| Mode | Định vị kể chuyện | Giọng `NGƯỜI DẪN` & Hài |
| :--- | :--- | :--- |
| **`Mode A`** *(Truyện cổ / dân gian kể hài có chiều sâu)* | *"Người bạn mê truyện"* kể cho người lớn nghe — giải trí nhưng sắc sảo, không giảng bài | Châm biếm tình huống + liên tưởng đời thường/meme có kiểm chứng (`Meme Pass`, không nhồi slang) |
| **`Mode B`** *(Hiện thực / Bi kịch tiết chế — mẫu *Làm Đĩ*)* | Người chứng sắc lạnh, trầm tĩnh, tôn trọng nhân vật đến tận cùng | Hài khô/châm biếm xã hội rất tiết chế ở phần đầu; bi kịch đi thẳng, câu ngắn, phẳng, không gồng |

### 3 Rào đỏ bản sắc bắt buộc (áp thẳng ở `05_SCRIPT.md`)
1. **`[RED-03]` Phân ranh ngôn ngữ hiện đại:** slang, meme hoặc ví von công sở/hiện đại **CHỈ** được đặt ở `NGƯỜI DẪN`; **tuyệt đối cấm** lọt vào miệng nhân vật trong thế giới truyện.
2. **`[NO-HUMOR ZONE]` Vùng cấm đùa:** chạm tới chết chóc, tang lễ, áp bức nặng, tự hại, xâm hại — **bắt buộc có đệm chuyển giọng** và **0 câu đùa/meme** trong toàn bộ vùng đánh dấu.
3. **Cấm bài giảng & phân biệt `Long 16:9` vs `Short 9:16`:** cấm kết cảnh/kết tập kiểu đúc kết đạo lý (*"Bài học là..."*). Riêng **`Short 9:16`** (trailer phễu) tuân theo [16_RULE_PHEU_SHORTS_60_GIAY.md](16_RULE_PHEU_SHORTS_60_GIAY.md) — **tuyệt đối không lộ kết cục**.

- **Tài liệu nền:** [00_PROJECT_CONSTITUTION.md](00_PROJECT_CONSTITUTION.md) · [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) *(mục §6 **`YouTube EDSA`** thay thế hoàn toàn bảng né từ cũ `08`)* · [02_EVIDENCE_RULES.md](02_EVIDENCE_RULES.md) · [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) · [04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md](04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md) · [14_RULE_MA_SO_KIEM_SOAT.md](14_RULE_MA_SO_KIEM_SOAT.md) · [13_RULE_SCRIPT_05_VOICE.md](13_RULE_SCRIPT_05_VOICE.md).

## 2. Định dạng `05_SCRIPT.md` bắt buộc (thắng mẫu cũ `05_SCRIPT.template.md`)

Mở đầu bằng `## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN` (khai rõ **`Mode A` / `Mode B`** và các vùng **`[NO-HUMOR ZONE]`**). Tách cảnh bằng `## Cảnh NN — <Tên cảnh>` (có thể dùng số thập phân `## Cảnh 03.01 — <Tên cảnh>` và `---`). Phần kết không lời dùng `## Đoạn kết (Epilogue) — <Tên> [HÌNH/ÂM — KHÔNG ĐỌC]`. **Mọi dòng chỉ thuộc đúng 1 trong 2 loại block sau:**

1. **Dòng VOICE (duy nhất được đọc / sinh giọng):**
   - Header: `- **<T-ID> · <NGƯỜI NÓI> · [<ghi chú biên tập/đạo diễn tùy chọn>] · nghỉ <X,XX> s**` *(bỏ luôn cả dấu `·` đi kèm nếu không có ghi chú)*
   - Ngay dòng sau là **blockquote thụt đúng 2 dấu cách (`  > `)** chứa duy nhất lời sẽ đọc thành tiếng.
   - **Quy tắc bộ tách lời đọc:** **chỉ** trích dòng `  > ` nằm ngay dưới dòng `- **T<id> · ...**`; **tuyệt đối KHÔNG** trích dòng `>` không thụt lề trong phần `## Đoạn kết (Epilogue) ... [HÌNH/ÂM — KHÔNG ĐỌC]`.
   - **Mã `T-ID` ổn định:** không đánh số lại câu đã khóa; chèn câu mới dùng hậu tố thập phân 2–3 tầng (`T001.01`, `T001.01.01`, `T009.026.901`) hoặc chữ cái (`T248.01a`–`e`, `T248.02a`–`f`).
   - **Phân biệt thẻ `[...]`:** nhãn `[...]` trong `05_SCRIPT.md` (vd `[CH-9 tả cảnh]`, `[Chuyển cảnh văn học]`, `[Lời bình]`) **chỉ ghi ngữ cảnh cấu trúc/biên tập** — **cấm** nhét chỉ dẫn giọng/cảm xúc (`[run rẩy]`, `[nghẹn]`, `[thì thầm]`) vào đây và **KHÔNG** đẩy thẳng vào TTS; chỉ dẫn diễn xuất cho ElevenLabs nằm độc quyền tại `05b_VOICE_PRODUCTION.md`.
   - **Quy tắc viết lời `  > ` (tiết chế văn học):** Không giấu tình tiết hay cú chuyển quan trọng trong `[...]`. Cảm xúc phải **cảm được** qua lựa chọn từ ngữ, nhịp câu, hành động và khoảng nghỉ trong `  > ` — **không gọi tên cảm xúc thay nhân vật**. Ở **đỉnh đau**, ưu tiên đối lập **câu dài dồn nén → câu cụt đánh rơi** (không băm đều cả cảnh thành chùm câu ngắn khô cứng).
   - **Tên vai:** ghi rõ `NGƯỜI DẪN` hoặc tên nhân vật (cảnh khóa xung đột tối thiểu `3` lượt thoại thật, không tóm tắt mất thoại); chọn **1 giọng kể hay phân vai đa giọng** do [voice-director.md](voice-director.md) chốt ở `05b`.

2. **Block HÌNH / ÂM (tuyệt đối KHÔNG đọc, KHÔNG sinh giọng):**
   - **Dạng đầy đủ (bắt buộc cho script mới):** `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số nguyên hoặc thập phân, vd 2,5> s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: <mô tả ngắn> | AMB: <nền chạy qua cut> | FOLEY: <tiếng động đồng bộ> | NHẠC: <tùy chọn> | J/L-CUT: <tùy chọn> | LẶNG: <ghi chú nếu có>]`
   - *(Biến thể cũ trong *Làm Đĩ* hiện hành: `22` block ngắn `[HÌNH/ÂM — KHÔNG ĐỌC: ...]` chưa ghi `GIỮ HÌNH` vẫn hợp lệ lịch sử.)*
   - Phải là visual beat riêng trên timeline đúng số giây ghi trong block — **không** gộp vào câu thoại trước/sau.
   - Mọi âm thanh chỉ nằm trong block này; **không lặp lại nguyên xi** thứ hình/tiếng đã diễn sang lời `  > ` (*Show OR Tell*).

### Khung mẫu copy-paste cho 1 cảnh

```markdown
## Cảnh 01 — Tên cảnh

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Hành động/khung mở đầu ngắn | AMB: nền địa điểm chạy qua cut | FOLEY: tiếng động chính]

- **T001 · NGƯỜI DẪN · nghỉ 1,00 s**
  > Câu mở đầu tự nhiên cho tai nghe, không tả lại hình trên.
- **T002 · TÊN NHÂN VẬT · nghỉ 0,45 s**
  > Lời thoại trực tiếp ngắn gọn, có hàm ý riêng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Nhịp giữ hình / chuyển cảnh bằng J-cut hoặc L-cut | AMB: nền chuyển sang cảnh kế | LẶNG: giữ nhịp cảm xúc]
```

## 3. Bảng nhịp nghỉ sơ bộ (ghi sau `T-ID`)

| Ngữ cảnh | Khoảng nghỉ sau `T` |
| :--- | :---: |
| Thoại qua lại nhanh | `0,35–0,45 s` |
| Montage nén thời gian giữa các beat | `0,45–0,65 s` |
| Thoại chậm/đau hoặc người dẫn chuyển ý | `0,65–0,85 s` |
| Chuyển nhỏ cùng mạch | `0,85–1,20 s` |
| Hook cuối cảnh | `1,20–1,60 s` |
| Chuyển chương lớn / mốc đời (dùng tiết chế) | `1,60–2,00 s` |
| Khoảng lặng đau đặc biệt (hiếm) | `2,00–3,00 s` |

- Ghi nghỉ sau `T` là **toàn bộ khoảng lặng voice** trước `T` kế — **không** cộng thêm nghỉ đầu cảnh riêng; `J/L-cut` và màn đen ngắn nằm **trong** khoảng nghỉ đó.
- Ambience chạy xuyên cut; vùng lặng giữ room tone nhẹ (chỉ im tuyệt đối ở màn đen/trang trắng ngắn).

## 4. Cổng kiểm tra trước khi bàn giao sang `script-polisher` & `voice-director`
- **Kiểm chất lượng kể chuyện:** mọi cảnh đều có xoay chuyển giá trị (`A → B`); đọc cảnh bi kịch ở giọng phẳng (*flat read*) vẫn thấy nặng; test che tên nhân vật phân biệt được vai **nhờ cách nghĩ/nhịp nói/từ vựng (không tính đại từ xưng hô)**; `3` câu cuối tập không giảng đạo.
- **Kiểm an toàn & bộ tách lời đọc:** rà theo **`YouTube EDSA`** ([01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md)) + `python .github/scripts/check_script_safety.py <05> --lang vi`; mọi câu thoại nằm ở `  > ` ngay dưới `- **T...**`, không dính `>` Epilogue, không có mã `VO-001` cũ.
- **Bàn giao:** [script-polisher.md](script-polisher.md) *(gọt văn nói Việt, AI-slop, che tên, `[RED-03]`, `Meme Pass`)* → [voice-director.md](voice-director.md) *(độc quyền `05b_VOICE_PRODUCTION.md`, cắt mẫu `~5` phút đầu `~1.000` tiếng trước khi gen full, khóa timing thật `~−14 LUFS`)*.
