# 19 — Prompt kịch bản + prompt neo cải thiện (mắt người tự nhiên, không đỏ quỷ)

> **Cập nhật 31/12/2026 (rule 20):** mục B dưới đây (prompt neo cải thiện) đã được thay bằng `20_RULE_PROMPT_NEO_CHARACTER_CHOT.md` theo hình character Chí Phèo bổ sung owner duyệt; khóa mắt người tự nhiên ở file này vẫn bắt buộc và đã nằm trong rule 20. Prompt kịch bản mục A giữ nguyên hiệu lực.
>
> Owner chốt 31/12/2026 sau lỗi neo Chí Phèo mắt đỏ như quỷ: **viết lại cả prompt kịch bản lẫn prompt neo**. Nguyên nhân gốc: kịch bản/prompt dùng chữ "say dữ / quỷ dữ / dữ chửi" mà không khóa ngoại hình, AI hiểu theo nghĩa đen và vẽ mắt đỏ phát sáng. Từ nay hai prompt dưới đây là bản hiện hành; rule 18 vẫn giữ prompt identity gốc của owner nhưng phải cộng thêm khóa mắt ở rule này (đã đồng bộ vào rule 18).
>
> Liên quan bắt buộc: rule 10 (bảng nhận diện + vật phẩm), rule 12 (hình điện ảnh), rule 17 (tâm lý hành vi giọng), rule 18 (neo identity + vật phẩm kèm theo).

## Khóa cứng chung cho mọi prompt (kịch bản, neo, hình cảnh, inset, thumbnail)

1. **Mắt người tự nhiên ở MỌI trạng thái:** tròng nâu sẫm (hoặc màu mắt đã khóa trong neo), lòng trắng trắng tự nhiên, không đỏ, không hồng, không vằn máu, không phát sáng — kể cả lúc say, say dữ, chửi, giận, khóc, thức đêm. Biểu cảm dữ thể hiện bằng mày, miệng, hàm, tư thế, tay, khoảng cách máy quay — **không bao giờ bằng màu mắt**.
2. **"Quỷ dữ / dữ / say" là nhãn xã hội và hành vi, không phải ngoại hình:** cấm vẽ nhân vật thành quỷ, quái vật, mắt đỏ, răng nanh, sừng, da xám/xanh, hào quang. Nhân vật luôn là người thật đời, da và mắt tự nhiên.
3. Trong mô tả hình của kịch bản **cấm** các cụm gây hiểu đen: "mắt đỏ", "mắt long lên", "mắt trợn đỏ", "mặt đỏ gay", "quỷ dữ hiện hình". Thay bằng hành vi nhìn thấy được: "mày nhíu, hàm siết, tay run cầm chai, giọng lè nhè, bước loạng choạng".
4. QC: bất kỳ panel/shot nào có mắt đỏ/hồng/phát sáng = **FAIL**, tạo lại nguyên bức, không sửa vá. Kiểm cận cảnh mắt trái/phải riêng trước khi duyệt neo.

---

## A. Prompt kịch bản cải thiện (dùng nguyên văn, điền chỗ [ ])

```text
Bạn là biên kịch phim kể chuyện bằng lời dẫn. Viết kịch bản [TÁC PHẨM — TÁC GIẢ] cho kênh [KÊNH], ngôn ngữ [VI/JA/EN], video dài [NGANG 1920x1080 / DỌC 1080x1920], thời lượng mục tiêu [>60 PHÚT], khán giả người lớn, không dành cho trẻ em.

THỨ TỰ BẮT BUỘC: (1) cốt truyện → (2) kịch bản → (3) biên kịch/shot breakdown. Không nhảy bước.

CỐT TRUYỆN TRƯỚC: tiền đề, nhân vật (giới tính/tuổi/xưng hô/quan hệ), 3 hồi, các nút truyện, sole hài–bi, đoạn cảm động thật, kết cục đúng nguyên tác. Đối chiếu nguyên tác từng nút; chỗ mở rộng phải ghi rõ "mở rộng biên kịch", không bịa sự kiện làm lệch nguyên tác.

KỊCH BẢN = NGUYÊN VĂN + LỜI BÌNH, KHÔNG CHẾ CHÁO:
- Đọc nguyên văn tác phẩm, chia chương rõ ràng; cuối mỗi chương thêm lời bình ngắn (tối đa ~15% chương) thâm thúy, không moralising, không giảng đạo lý thay khán giả.
- Nhân vật VẪN GIAO TIẾP: giữ thoại/giao tiếp nguyên tác, cảnh nút tối thiểu 3 lượt thoại qua lại như hội thoại thật, giữ từ nối đời thường. Lời dẫn không thay thế giao tiếp, không rải giải thích cảm xúc mọi cảnh.
- Không phỏng tác chế thoại toàn bộ, không thêm tuyến hoàn lương/hậu bi kịch dài làm loãng kết nguyên tác, không đổi kết cục nhân vật khi chưa được owner duyệt.
- Hook nói ngay giây đầu, giật mà đúng truyện, không thẻ tiêu đề im lặng; cuối hỏi ý kiến khán giả.
- Hài thâm thúy + hài trong bi, sole hài–bi: hài giảm dần khi bi tăng, cắt hẳn meme/inset hài ở bi cuối. Chất miền Nam nhẹ trong cách kể/xưng hô, Bắc–Trung–Nam đều hiểu, không giả giọng vùng, không phương ngữ khó.
- Hàm ý người lớn (nếu owner yêu cầu): nhiều tình tiết tinh tế — ánh nhìn, tay chạm, khoảng lặng, bóng lưng, vật kể chuyện — tuyệt đối không lộ liễu, không mô tả chi tiết.
- Quét từ nhạy cảm trước khi viết giọng; thay bằng đồng nghĩa/tu từ/meme GenZ vui trước, không để lọt từ cấm vào thoại/sub.

GIỌNG TỪNG NHÂN VẬT (ghi trong kịch bản, mỗi nhân vật một giọng riêng):
- Bảng giọng: nhân vật | giới tính | tuổi | xưng hô | chất giọng | trạng thái.
- Trạng thái giọng theo tâm lý hành vi (rule 17): ví dụ Chí Phèo — say dữ lè nhè rõ (yếu đuối mà mạnh mẽ đáng thương), vừa say mềm ngập ngừng, tỉnh rõ chữ nghẹn điểm dừng nặng; ba trạng thái cùng một người, không lúc nào cũng một giọng. Say thể hiện bằng lè nhè/kéo âm/nuốt chữ/lặp/ngắt/cười nghẹn trong THOẠI, không bằng ngoại hình quỷ.
- Sinh giọng theo đoạn liên tục, không từng câu rời; thẻ biểu cảm phải vào TTS; không "hức" TTS, nấc thật rất nhẹ ở lặng bi; nhạc tự tạo chìm dưới giọng.

MÔ TẢ HÌNH TRONG KỊCH BẢN (mỗi cảnh/shot):
- Tuyệt đối điện ảnh, hiện thực đúng thời, mỗi shot một hình riêng 10–15 giây, nhân vật được nhắc phải xuất hiện, bám neo identity + vật phẩm kèm theo.
- KHÓA MẮT NGƯỜI: mọi nhân vật mắt nâu tự nhiên, lòng trắng trắng tự nhiên ở mọi trạng thái kể cả say/chửi/giận/khóc. Cấm "mắt đỏ/mắt long/mặt đỏ gay/quỷ dữ hiện hình" trong mô tả hình; "quỷ dữ" chỉ là lời làng gọi, ghi rõ là nhãn xã hội.
- Không che mặt bằng inset/banner/karaoke/header/badge; inset đúng cụm thoại 1,4–2,8 giây, tắt trước punchline, vùng trống, đọc được trên điện thoại.
- Karaoke/sub từ giây 0, một dòng vùng trên, nền tối bo hẹp. Không ghi "Minh họa do AI vẽ" trên khung; khai AI ở mô tả + credits cuối hai cột.
- Hiệu ứng/âm thanh/nhạc thiết kế ngay trong kịch bản, hợp thoại/cảnh, comic-scrapbook chỉ ở cao trào và không che mặt.

ĐẦU RA: mã PA2 <TÁC PHẨM>-<NGÔN NGỮ>-SCRIPT-<SỐ>; đếm đúng cảnh khác shot; bảng nhân vật/giọng/vật phẩm; checklist QC tick bằng chứng. Chưa qua QC độc lập + owner duyệt thì không neo/giọng/render bản dài.
```

## B. Prompt neo cải thiện (Character Identity + khóa mắt + vật phẩm)

Dùng prompt identity rule 18, **thay** phần mắt/biểu cảm bằng khóa cứng dưới đây; nếu xung đột, khóa này thắng.

```json
{
  "prompt": {
    "positive": "Create a 'Character Identity Fixed Reference Chart' from the attached approved character image, horizontal 16:10, light gray-white background, professional reference board. Every panel is the EXACT SAME ordinary human character, never multiple similar people and never a monster. Lock identity: face shape, cheekbones, jaw, chin, eye contour/spacing/eyelids, eyebrow shape, nose, lips, natural skin tone and pores, hairline/parting/hair flow, age impression, body type, original clothing and art style. EYE LOCK (hard constraint, all panels, all expressions): natural human eyes only — dark brown iris, clean natural white sclera, normal catchlight; eyes stay the same natural color when neutral, smiling, serious, angry, shouting, drunk, crying or tired. Show anger/drunkenness only through eyebrows, mouth, jaw tension, posture and hands, NEVER through eye color. Center: full body front/side/back, face front, left profile, right profile, three-quarter left/right, back of head, same skull and proportions at every angle. Right: expression matrix Neutral, Smile, Serious, Angry shouting, Drunk slurring, Sober choked, Surprised, Thinking, Calm — identical pupils, eye size and natural eye color in every expression. Bottom: identity anchors left eye, right eye, eyebrows, nose front/side, lips, ears, jawline, skin texture, hair structure, hands. Left: 5-7 color swatches including 'Mắt nâu tự nhiên'. SIGNATURE PROPS PANEL (mandatory, drawn separately, never only text): 2-4 signature props from the script/brief, each large and phone-readable, isolated view plus small in-hand view, locked shape/size/material/color/wear and how it is held; Vietnamese pill label beside/under each prop, never covering the face. Identity table on the chart in Vietnamese: name, gender, age, forms of address, voice, height, fixed marks, costume states, relationships, do-not-change rules. ALL TEXT ON IMAGE STRICTLY VIETNAMESE ONLY, moderate size, never covering the character. Clean background, soft even lighting, no cinematic lighting or decoration. Fictional character, no real-life likeness, no beautification, no age change.",
    "negative": "red eyes, pink eyes, bloodshot eyes, glowing eyes, demon eyes, monster, devil, ghost, fangs, horns, grey or green skin, possessed look, horror face, different individuals, identity drift, face shape drift, eye spacing changes, pupil changes, eyebrow/nose/lip/chin changes, hairline or hair color changes, body type or age changes, clothing variations, excessive beautification, plastic skin, baby-faced, sexualization, random or anachronistic props, props only written as text, props covering the face, English or Chinese text, garbled text, watermarks, logos, extra or missing fingers, deformed hands, collapsed side profiles, overlapping faces, cluttered background",
    "facial_extraction_details": {
      "instructions": "Extract strictly from the reference image and preserve exact identity, proportions, skin texture, age and facial structure in every panel. Eye color is locked natural dark brown with natural white sclera in ALL panels and expressions; if the reference shows any redness, correct it to natural human eyes, do not copy redness. Do not redesign, beautify, stylize or turn the character into a monster.",
      "features": {
        "face_shape": "Exact match to reference image",
        "eyes": "Natural human eyes, dark brown iris, natural white sclera, no red/pink/glow in any panel",
        "nose": "Exact match to reference image",
        "lips": "Exact match to reference image",
        "skin": "Exact match to reference image, natural human skin",
        "hair": "Exact match to reference image base color and style"
      }
    }
  }
}
```

## QC bắt buộc trước khi duyệt

- [ ] Cận cảnh mắt trái/phải + mọi ô biểu cảm: mắt nâu tự nhiên, lòng trắng trắng, không đỏ/hồng/phát sáng — kể cả ô dữ chửi/say.
- [ ] Kịch bản không còn cụm mô tả hình gây mắt đỏ/quỷ; "quỷ dữ" chỉ là nhãn xã hội trong lời kể/thoại.
- [ ] Đủ bảng nhận diện + vật phẩm vẽ riêng + nhãn tiếng Việt, không che mặt, không mũi tên/đường kẻ.
- [ ] Test nhân vật nhiều bối cảnh/ánh sáng vẫn mắt tự nhiên, đúng một người, trước khi nhân rộng cảnh.
- [ ] Một shot mắt đỏ = FAIL toàn bộ, tạo lại nguyên bức.
