# 20 — Prompt neo character bản chốt (theo hình Chí Phèo CP-VI-HINH-42 bổ sung, owner duyệt 31/12/2026)

> Owner duyệt hình neo Chí Phèo bổ sung tối 31/12/2026 ("duyệt. đạt đấy. những hình ảnh kia cũng vậy nhé") và lệnh: **chỉnh sửa theo đúng hình character đã chốt, viết lại prompt**. File này là **prompt neo hiện hành duy nhất** cho mọi nhân vật mọi tác phẩm. Rule 18 (prompt identity gốc) và mục B rule 19 (khóa mắt) là nền; **xung đột bố cục/nội dung ô thì rule 20 thắng**.
>
> Bài học bắt buộc: bản neo trước bị owner bắt **thiếu trạng thái** (không có giận dữ, say) vì prompt dùng ma trận biểu cảm chung chung (neutral/smile/shy/thinking) thay vì **trạng thái kịch bản thật của nhân vật**. Từ nay: **không bám kịch bản để lập danh sách trạng thái thì không được gen neo**.

## 1. Chuẩn bị trước khi gen (bắt buộc, ghi vào document neo)

Trích từ kịch bản/brief đã duyệt, điền đủ bảng này rồi mới đưa vào prompt. Thiếu mục nào = chưa gen.

| Mục | Cách lấy |
|---|---|
| Nhận diện | Tên, giới tính, tuổi, xưng hô, chiều cao/dáng, mắt, kiểu tóc, dấu cố định (sẹo/nốt ruồi…), giọng nói, trạng thái giọng, quan hệ, cấm đổi |
| **9 trạng thái mặt** | 9 trạng thái kịch bản thật dùng nhiều/đỉnh nhất, gồm cả cực đoan (giận dữ, say, chửi…) và cực lặng (tỉnh nghẹn, bình thản). Không thay bằng biểu cảm mẫu chung chung |
| **4 dáng/cử chỉ toàn thân** | Dáng đi + cử chỉ đặc trưng theo kịch bản (đi tỉnh, đi say, cử chỉ chửi, ôm vật nút truyện…) |
| **4 đạo cụ** | Vật phẩm kèm theo vẽ riêng (rule 10/18); vai phụ cũng đủ, suy từ kịch bản nếu brief thiếu |
| **6 ô bảng màu/chất liệu** | Mắt, da, tóc + 3 chất liệu trang phục/vật cố định |
| Trang phục | Trang phục chính khóa cứng; nếu kịch bản có ≥2 trạng thái trang phục, ghi rõ và làm sheet bổ sung cùng bố cục, không bỏ |

Ví dụ đã chốt — Chí Phèo: 9 trạng thái = Dữ chửi / Giận dữ / Say mềm / Say dữ / Tỉnh nghẹn / Cười cay / Buồn / Ngạc nhiên / Bình thản; 4 dáng = Dáng đi tỉnh / Dáng đi say / Cử chỉ chửi / Ôm bát cháo; 4 đạo cụ = Chai rượu nút lá chuối / Bát cháo hành / Khăn vải cũ / Mảnh sành; bảng màu = Mắt nâu tự nhiên / Da ngăm tự nhiên / Tóc đen / Áo nâu sẫm / Quần chàm bạc / Khăn vải cũ.

## 2. Bố cục khóa cứng (đúng hình đã chốt, ngang 16:10, tối thiểu 2560×1600)

- Nền trắng ngà/xám-trắng sáng, ánh sáng studio mềm đều, nhân vật **photorealistic tuyệt đối điện ảnh, người thật đời** (lỗ chân lông, da/mắt tự nhiên), không minh họa phẳng, không làm đẹp/trẻ hóa, không giống người thật/diễn viên ngoài đời.
- **Góc trên trái:** tên nhân vật chữ lớn + dòng "BẢNG THAM CHIẾU NHÂN VẬT". **Góc trên phải:** "NHÂN VẬT: [TÊN] — BẢN CHUẨN NHẤT QUÁN". Đường kẻ mảnh phân vùng được phép; cấm mũi tên/đường chỉ/nhãn đè mặt.
- **Cột trái:** bảng nhận diện 11 dòng đúng thứ tự: Tên nhân vật / Giới tính, Tuổi / Xưng hô / Chiều cao / Mắt / Kiểu tóc / Đặc điểm nhận diện / Giọng nói / Trạng thái giọng / Quan hệ / Cấm đổi. Dưới bảng: "BẢNG MÀU" 6 ô texture có nhãn.
- **Giữa trên:** toàn thân 3 ô (Chính diện / Nghiêng / Sau lưng, nhãn "Toàn thân — …") + mặt 4 ô (Mặt Chính diện / Mặt Ba phần tư phía dấu cố định / Mặt Nghiêng phía dấu cố định / Sau đầu). Cùng một người, cùng sọ/mặt/tóc/dáng/trang phục mọi góc; nghiêng phải nối đúng sống mũi–môi–cằm–trán của chính diện.
- **Giữa dưới:** dải cận cảnh 9 ô đúng thứ tự: Mắt trái / Mắt phải / Lông mày / Mũi / Môi / Tai / [Dấu cố định] / Tóc / Bàn tay, nhãn pill dưới từng ô.
- **Phải:** ma trận **3×3 = 9 trạng thái kịch bản** (mục 1), mỗi ô nhãn pill tiếng Việt dưới ô. Cùng một người, cùng màu mắt tự nhiên mọi ô; dữ/say/giận thể hiện bằng mày–miệng–hàm–mí–tư thế–tay, **không bao giờ bằng màu mắt** (khóa mắt rule 19: tròng nâu sẫm, lòng trắng trắng tự nhiên, không đỏ/hồng/vằn máu/phát sáng; quỷ mới mắt đỏ, người thì không).
- **Dải đáy trái–giữa:** 4 ô toàn thân dáng đi/cử chỉ kịch bản, nhãn pill dưới ô.
- **Đáy phải:** "ĐẠO CỤ LIÊN QUAN" — 4 đạo cụ vẽ riêng lớn rõ, nhãn pill dưới từng món, khóa hình dáng/kích thước/chất liệu/màu/vết mòn; không chỉ ghi chữ, không che mặt.
- **Chữ trên hình chỉ tiếng Việt**, đúng chính tả/dấu, cỡ vừa đọc được, nhãn pill bo tròn nền sáng viền mảnh đặt dưới/sát ô, không che nhân vật.

**Đếm ô khóa cứng:** 3 toàn thân + 4 mặt/đầu + 9 trạng thái + 9 cận cảnh + 4 dáng/cử chỉ + 4 đạo cụ + 6 bảng màu + bảng 11 dòng. Thiếu/trùng nhãn/sai trạng thái kịch bản = FAIL, tạo lại.

## 3. Prompt chuẩn (điền chỗ [ ] từ bảng mục 1, dùng nguyên văn)

```json
{
  "prompt": {
    "positive": "Create ONE horizontal 16:10 photorealistic cinematic 'Character Identity Fixed Reference Chart' (minimum 2560x1600) on a clean off-white background with soft even studio lighting, exactly in this approved layout. The character is [NAME], [GENDER, AGE], [HEIGHT/BUILD], [HAIR], [FIXED MARK], wearing [LOCKED COSTUME]. Every panel shows the EXACT SAME ordinary human person, never similar different people, never a monster: lock face shape, cheekbones, jaw, chin, eye contour/spacing/eyelids, eyebrows, nose bridge/tip/nostrils, lips, natural skin tone with pores, hairline and hair flow, age impression, body proportions and costume in all panels. EYE LOCK in every panel and every state: natural human dark-brown iris, clean natural white sclera, no red, no pink, no bloodshot veins, no glow; anger, shouting and drunkenness are shown only through eyebrows, mouth, jaw, eyelids, posture and hands, never through eye color. TOP LEFT: large title '[NAME IN VIETNAMESE CAPITALS]' and subtitle 'BẢNG THAM CHIẾU NHÂN VẬT'. TOP RIGHT small line: 'NHÂN VẬT: [NAME] — BẢN CHUẨN NHẤT QUÁN'. LEFT COLUMN: an 11-row Vietnamese identity table with exactly these rows in order: 'Tên nhân vật: [ ]', 'Giới tính / Tuổi: [ ]', 'Xưng hô: [ ]', 'Chiều cao: [ ]', 'Mắt: [ ]', 'Kiểu tóc: [ ]', 'Đặc điểm nhận diện: [ ]', 'Giọng nói: [ ]', 'Trạng thái giọng: [ ]', 'Quan hệ: [ ]', 'Cấm đổi: [ ]'. Below it 'BẢNG MÀU' with exactly 6 labeled texture swatches: [EYE], [SKIN], [HAIR], [COSTUME MATERIAL 1], [COSTUME MATERIAL 2], [FIXED CLOTH/PROP MATERIAL]. CENTER TOP: exactly 3 full-body panels labeled 'Toàn thân — Chính diện', 'Toàn thân — Nghiêng', 'Toàn thân — Sau lưng', plus exactly 4 head panels labeled 'Mặt Chính diện', 'Mặt Ba phần tư [SIDE OF FIXED MARK]', 'Mặt Nghiêng [SIDE OF FIXED MARK]', 'Sau đầu'; side views must extend the front view's forehead, nose, lips and chin exactly. CENTER BOTTOM: exactly 9 close-up anchor panels in this order with pill labels under each: 'Mắt trái', 'Mắt phải', 'Lông mày', 'Mũi', 'Môi', 'Tai', '[FIXED MARK LABEL]', 'Tóc', 'Bàn tay'. RIGHT SIDE: exactly a 3x3 matrix of the character's 9 SCRIPT STATES (not generic expressions), head-and-shoulders, pill label under each cell, in this order: [STATE 1], [STATE 2], [STATE 3], [STATE 4], [STATE 5], [STATE 6], [STATE 7], [STATE 8], [STATE 9]; each state must read clearly from brows, mouth, jaw, eyelids, head tilt and hands while identity and natural eye color stay identical. BOTTOM LEFT-CENTER STRIP: exactly 4 full-body gait/gesture panels from the script with pill labels: [GAIT/GESTURE 1], [GAIT/GESTURE 2], [GAIT/GESTURE 3], [GAIT/GESTURE 4]. BOTTOM RIGHT: heading 'ĐẠO CỤ LIÊN QUAN' and exactly 4 signature props drawn separately, large and phone-readable, pill label under each: [PROP 1], [PROP 2], [PROP 3], [PROP 4]; lock each prop's shape, size, material, color and wear. ALL TEXT ON THE IMAGE STRICTLY VIETNAMESE ONLY with correct diacritics, moderate size, pill labels placed under/beside panels, never covering the face or body; thin divider lines allowed, no arrows, no leader lines. Fictional character with no real-life likeness, no beautification, no age change, no flat illustration.",
    "negative": "missing panels, wrong panel count, generic expression matrix instead of script states, duplicated labels, different individuals, identity drift, face/eye-spacing/eyebrow/nose/lip/chin/hairline changes, red eyes, pink eyes, bloodshot eyes, glowing eyes, demon or monster look, fangs, horns, grey/green skin, horror face, beautification, plastic skin, baby face, age or body-type change, costume change, props only written as text, random or anachronistic props, labels covering the face, arrows, leader lines, English or Chinese text, garbled text, watermarks, logos, extra or missing fingers, deformed hands, collapsed profile, overlapping faces, cluttered background, flat illustration, cartoon style",
    "facial_extraction_details": {
      "instructions": "If a reference image is attached, extract and preserve the exact identity, proportions, skin texture, age and facial structure in every panel; correct any eye redness in the reference to natural human eyes, never copy redness. If no reference is attached, create the character strictly from the filled identity table. Do not redesign, beautify, stylize or turn the character into a monster.",
      "features": {
        "face_shape": "Exact match to identity table / reference",
        "eyes": "Natural human eyes, dark brown iris, natural white sclera, no red/pink/glow in any panel or state",
        "nose": "Exact match to identity table / reference",
        "lips": "Exact match to identity table / reference",
        "skin": "Natural human skin with pores, exact tone from identity table",
        "hair": "Exact hairstyle and color from identity table"
      }
    }
  }
}
```

## 4. QC độc lập bắt buộc trước khi giao/duyệt

- [ ] Đếm đủ ô theo mục 2 (3+4+9+9+4+4+6+11); thiếu một ô/trạng thái = FAIL.
- [ ] 9 trạng thái + 4 dáng/cử chỉ đối chiếu đúng danh sách trích từ kịch bản mục 1, đọc ra được từng trạng thái, không biểu cảm chung chung thay thế.
- [ ] Zoom cận mắt trái/phải + mọi ô trạng thái: mắt nâu tự nhiên, lòng trắng sạch, không đỏ/hồng/phát sáng kể cả giận dữ/say/chửi.
- [ ] Đúng một người mọi ô: mặt, dấu cố định đúng phía, tóc, tuổi, dáng, trang phục không trôi.
- [ ] Bảng 11 dòng + bảng màu 6 ô + đạo cụ 4 món vẽ riêng, chữ tiếng Việt đúng dấu, nhãn không che mặt, không mũi tên.
- [ ] Tuyệt đối điện ảnh photorealistic, không minh họa phẳng, không quỷ hóa người.
- [ ] FAIL thì tạo lại nguyên bức/sửa đúng ô lỗi rồi QC lại; không giao bản chưa QC, không để owner bắt lỗi mắt/thiếu trạng thái thay QC.
- [ ] Duyệt xong mới thay vào Drive project + cập nhật document neo; test nhân vật nhiều bối cảnh/ánh sáng trước khi nhân rộng cảnh (rule 10/18).
