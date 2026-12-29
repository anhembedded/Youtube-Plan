# AMN-16 — `script-writer` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc viết và chỉnh sửa `05_SCRIPT.md` của ngách `AMN-16` (*World Tales Retold in Vietnamese*). Khi chạy `AMN-16`, **định dạng chuẩn dưới đây thắng mẫu cũ** (`Docs/Documentary-System/common/artifact-templates/05_SCRIPT.template.md` theo `Bnn`).

## 1. Quy chuẩn nội dung & tài liệu nền
- **Hiến chương & biên tập:** [00_PROJECT_CONSTITUTION.md](00_PROJECT_CONSTITUTION.md) · [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) · [02_EVIDENCE_RULES.md](02_EVIDENCE_RULES.md) · [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md).
- **Chống trùng lặp 3 ngôn ngữ & mã số kiểm soát:** [04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md](04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md) · [14_RULE_MA_SO_KIEM_SOAT.md](14_RULE_MA_SO_KIEM_SOAT.md).
- **Phễu Shorts `9:16` (khi viết bản ngắn):** [16_RULE_PHEU_SHORTS_60_GIAY.md](16_RULE_PHEU_SHORTS_60_GIAY.md) (`SHORT-FUNNEL-01`).
- **Tóm lược quy tắc giọng & `05b`:** [13_RULE_SCRIPT_05_VOICE.md](13_RULE_SCRIPT_05_VOICE.md) · [voice-director.md](voice-director.md).
- **An toàn nội dung & từ nhạy cảm:** áp theo **`YouTube EDSA`** tại [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) *(mục §6)* và kiểm bằng `check_script_safety.py`; **không** dùng bảng thay từ né thuật toán cũ `08_RULE_TU_THAY_THE_NHAY_CAM.md`.

## 2. Định dạng `05_SCRIPT.md` bắt buộc của `AMN-16` (an toàn cho bộ tách lời đọc & timeline)

Mở đầu bằng `## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN`, tách cảnh bằng `## Cảnh NN — <Tên cảnh>` (có thể dùng số thập phân như `## Cảnh 03.01 — <Tên cảnh>` và đường kẻ `---` giữa các cảnh). Phần kết không lời dùng `## Đoạn kết (Epilogue) — <Tên> [HÌNH/ÂM — KHÔNG ĐỌC]`. **Mọi dòng chỉ thuộc đúng 1 trong 2 loại block sau:**

1. **Dòng VOICE (duy nhất được đọc / sinh giọng):**
   - Header: `- **<T-ID> · <NGƯỜI NÓI> · [<ghi chú biên tập/đạo diễn tùy chọn>] · nghỉ <X,XX> s**` *(bỏ luôn cả dấu `·` đi kèm nếu không có ghi chú)*
   - Ngay dòng sau là **blockquote thụt đúng 2 dấu cách (`  > `)** chứa duy nhất lời sẽ đọc thành tiếng.
   - **Quy tắc bộ tách lời đọc (bắt buộc):** **chỉ** trích dòng `  > ` nằm ngay dưới dòng `- **T<id> · ...**`; **tuyệt đối KHÔNG** trích dòng `>` không thụt lề trong phần `## Đoạn kết (Epilogue) ... [HÌNH/ÂM — KHÔNG ĐỌC]` hay các ghi chú ngoài mã `T-ID`.
   - **Mã `T-ID` ổn định:** không đánh số lại câu đã khóa; chèn câu mới dùng hậu tố thập phân 2–3 tầng (`T001.01`, `T001.01.01`, `T009.026.901`) hoặc chữ cái (`T248.01a`–`e`, `T248.02a`–`f`).
   - **Phân biệt thẻ `[...]`:** nhãn `[...]` trong `05_SCRIPT.md` (vd `[CH-9 tả cảnh]`, `[Chuyển cảnh văn học]`, `[Lời bình]`) là **ghi chú biên tập / ngữ cảnh**, **KHÔNG** đẩy thẳng vào TTS; chỉ dẫn diễn xuất cho ElevenLabs nằm riêng tại `05b_VOICE_PRODUCTION.md` theo [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) và [voice-director.md](voice-director.md).
   - **Tên vai & phân giọng:** ghi rõ `NGƯỜI DẪN` hoặc tên nhân vật; **1 giọng kể hay phân vai đa giọng** chốt theo từng tập tại `05b_VOICE_PRODUCTION.md` (không tự mở rộng chi phí giọng phụ khi chưa duyệt).
   - Mọi cảm xúc, tâm lý, chi tiết khán giả cần *nghe* đều nằm trong lời `  > ` — không giấu trong ngoặc vuông.

2. **Block HÌNH / ÂM (tuyệt đối KHÔNG đọc, KHÔNG sinh giọng):**
   - **Dạng đầy đủ (bắt buộc cho script mới):** `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số nguyên hoặc thập phân, vd 2,5> s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: <mô tả ngắn> | AMB: <nền chạy qua cut> | FOLEY: <tiếng động đồng bộ> | NHẠC: <tùy chọn> | J/L-CUT: <tùy chọn> | LẶNG: <ghi chú nếu có>]`
   - *(Ghi nhận biến thể cũ trong *Làm Đĩ* hiện hành: `22` block ngắn `[HÌNH/ÂM — KHÔNG ĐỌC: ...]` chưa ghi `GIỮ HÌNH` vẫn hợp lệ lịch sử; script viết mới ưu tiên dạng đầy đủ có `GIỮ HÌNH`.)*
   - Phải là visual beat riêng trên timeline đúng số giây ghi trong block — **không** gộp vào câu thoại trước/sau.
   - Mọi âm thanh (ambience, Foley, SFX, nhạc có nguồn) chỉ nằm trong block này; không đặt âm thanh vào block `  > `.

### Khung mẫu copy-paste cho 1 cảnh

```markdown
## Cảnh 01 — Tên cảnh

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Hành động/khung mở đầu ngắn | AMB: nền địa điểm chạy qua cut | FOLEY: tiếng động chính]

- **T001 · NGƯỜI DẪN · [Bình thản, nhìn thẳng] · nghỉ 1,00 s**
  > Câu mở đầu tự nhiên cho tai nghe.
- **T002 · TÊN NHÂN VẬT · nghỉ 0,45 s**
  > Lời thoại trực tiếp ngắn gọn.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Nhịp giữ hình / chuyển cảnh bằng J-cut hoặc L-cut | AMB: nền chuyển sang cảnh kế | LẶNG: giữ nhịp cảm xúc]
```

## 3. Bảng nhịp nghỉ dự kiến (ghi sau `T-ID`)

| Ngữ cảnh | Khoảng nghỉ sau `T` |
| :--- | :---: |
| Thoại qua lại nhanh | `0,35–0,45 s` |
| Montage nén thời gian giữa các beat | `0,45–0,65 s` |
| Thoại chậm/đau hoặc người dẫn chuyển ý | `0,65–0,85 s` |
| Chuyển nhỏ cùng mạch | `0,85–1,20 s` |
| Hook cuối cảnh | `1,20–1,60 s` |
| Chuyển chương lớn / mốc đời (dùng tiết chế) | `1,60–2,00 s` |
| Khoảng lặng đau đặc biệt (hiếm) | `2,00–3,00 s` |

- Ghi nghỉ sau `T` là **toàn bộ khoảng lặng voice** trước `T` kế — **không** cộng thêm khoảng nghỉ đầu cảnh riêng.
- Establishing hình, màn đen ngắn và `J/L-cut` ambience nằm **trong** khoảng nghỉ đó, không cộng dồn thành khoảng chết.
- Ambience chạy xuyên cut; vùng lặng giữ room tone nhẹ (chỉ im tuyệt đối ở màn đen/trang trắng ngắn).

## 4. Cổng kiểm tra trước khi chuyển sang `05b` & tạo giọng
- Không sao chép văn phong tác phẩm mẫu sang truyện khác; rà an toàn theo **`YouTube EDSA`** ([01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md)) + `python .github/scripts/check_script_safety.py <05> --voice <05b> --lang vi`.
- Kiểm bộ tách lời đọc: mọi câu thoại phải nằm ở `  > ` ngay dưới `- **T...**`, không dính `>` của Epilogue, không đưa ghi chú `[...]` biên tập vào TTS, không dùng mã `VO-001` cũ trong file mới.
- Trước khi tạo giọng toàn tập: cắt mẫu **`~5` phút đầu (`~1.000` tiếng)** để chủ dự án nghe duyệt. Sau khi tạo thật, **khóa thời lượng theo file giọng đo thực tế**, loudness cuối `~−14 LUFS`.
