# AMN-16 — `script-writer` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc viết và chỉnh sửa `05_SCRIPT.md` của ngách `AMN-16` (*World Tales Retold in Vietnamese*). Khi chạy `AMN-16`, **format bản chuẩn dưới đây thắng template cũ** (`Docs/Documentary-System/common/artifact-templates/05_SCRIPT.template.md` theo `Bnn`).

## 1. Quy chuẩn nội dung & tài liệu nền
- **Hiến chương & biên tập:** [00_PROJECT_CONSTITUTION.md](00_PROJECT_CONSTITUTION.md) · [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) · [02_EVIDENCE_RULES.md](02_EVIDENCE_RULES.md) · [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md).
- **Chống trùng lặp 3 ngôn ngữ & mã số kiểm soát:** [04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md](04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md) · [14_RULE_MA_SO_KIEM_SOAT.md](14_RULE_MA_SO_KIEM_SOAT.md).
- **Phễu Shorts `9:16` (khi viết bản ngắn):** [16_RULE_PHEU_SHORTS_60_GIAY.md](16_RULE_PHEU_SHORTS_60_GIAY.md) (`SHORT-FUNNEL-01`).
- **Tóm lược quy tắc giọng & `05b`:** [13_RULE_SCRIPT_05_VOICE.md](13_RULE_SCRIPT_05_VOICE.md) · [voice-director.md](voice-director.md).
- **Từ nhạy cảm:** tra mục cần dùng tại [08_RULE_TU_THAY_THE_NHAY_CAM.md](08_RULE_TU_THAY_THE_NHAY_CAM.md) *(không nạp toàn bộ file `249 KB`)*.

## 2. Format `05_SCRIPT.md` bắt buộc của `AMN-16` (chuẩn parser voice & timeline)

Mỗi file `05_SCRIPT.md` mở đầu bằng khối `## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN`, sau đó tách từng cảnh `## Cảnh NN — <Tên cảnh>`. **Mọi dòng chỉ thuộc đúng 1 trong 2 loại block sau:**

1. **Dòng VOICE (duy nhất được đọc / sinh giọng):**
   - Header: `- **<T-ID> · <NGƯỜI NÓI> · [<chỉ dẫn diễn ngắn, tùy chọn>] · nghỉ <X,XX> s**`
   - Ngay dòng sau là **blockquote (`>`)** chứa duy nhất lời sẽ đọc thành tiếng.
   - Parser voice **chỉ trích đúng dòng `>`**; tuyệt đối không đọc `T-ID`, tên vai, thẻ `[...]`, hay số giây nghỉ.
   - Dùng mã ổn định (`T001`, `T001.01`, `T002`… — không đánh số lại câu đã khóa; chèn câu mới dùng hậu tố `.01`, `.901`).
   - Tên vai ghi rõ (`NGƯỜI DẪN`, hoặc tên nhân vật đúng truyện); **một giọng kể hay phân vai** chốt theo từng tập tại `05b_VOICE_PRODUCTION.md` (mặc định khi chưa duyệt phân vai: không tự ý tạo chi phí giọng phụ).
   - Mọi cảm xúc, tâm lý, chi tiết khán giả cần *nghe* đều nằm trong lời `>` — không giấu trong ngoặc vuông.

2. **Block HÌNH / ÂM (tuyệt đối KHÔNG đọc, KHÔNG sinh giọng):**
   - Cú pháp cố định: `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: <mô tả camera/hành động ngắn> | AMB: <nền chạy qua cut> | FOLEY: <tiếng động đồng bộ> | LẶNG: <ghi chú nếu có>]`
   - Phải là visual beat riêng trên timeline đúng số giây ghi trong block — **không** gộp vào câu thoại trước/sau.
   - Mọi âm thanh (ambience, Foley, SFX, nhạc có nguồn) chỉ nằm trong block này; không đặt âm thanh vào block `>`.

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
- Không sao chép văn phong tác phẩm mẫu sang truyện khác; không đưa từ nhạy cảm chưa thay thế theo mục tra cứu tại [08_RULE_TU_THAY_THE_NHAY_CAM.md](08_RULE_TU_THAY_THE_NHAY_CAM.md).
- Rà lại parser: mọi câu thoại phải nằm trong `>`, mọi chỉ dẫn không đọc phải mở bằng `[HÌNH/ÂM — KHÔNG ĐỌC`, không còn mã `VO-001` kiểu cũ trong file mới.
- Trước khi tạo giọng toàn tập: cắt mẫu **`~5` phút đầu (`~1.000` tiếng)** để chủ dự án nghe duyệt. Sau khi tạo thật, **khóa thời lượng theo file giọng đo thực tế**, loudness cuối `~−14 LUFS`.
