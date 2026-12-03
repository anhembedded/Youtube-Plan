# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9
- **Ngôn ngữ:** Tiếng Anh (English)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03
- **Trạng thái:** 🟢 Pass (sẵn sàng cho Owner gen ElevenLabs)
- **Phiên bản kịch bản đối chiếu:** `05_SCRIPT.md v1.0`

---

## 1. Phương án & Cấu hình Giọng đọc (ElevenLabs Text-to-Dialogue)

- [x] Giọng đọc AI đã duyệt ở `S-1` (`SRC-554`):
  - **Gemma:** `Jessica - Playful, Bright, Warm`
  - **Cap / Đồng nghiệp POV:** `Mark - Natural Conversations`
- **Ghi chú công khai (`C5 d`):** Khai báo `"Narration: AI voice"` trong phần mô tả video.

## 2. Bản Text Copy-Paste Chuẩn ElevenLabs (`CH-4`, `CH-6`)
*(Tên giọng đặt NGOÀI khung; trong khung chỉ chứa `[tag cảm xúc]` và lời thoại.)*

### Block 1 — `SEQ-01` (`B01–B03`: Vỡ kèo thứ Sáu)

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[upbeat, excited] Five fifty-five! [playful] Ready for coffee and cake— [curious] Huh? A text from Cap?
```

**Cap (`Mark - Natural Conversations`):**
```text
[stressed, apologetic] Hey Gemma... [sincere, slightly rushed] I'm so sorry—[apologetic] something came up at work right before I logged off. [hopeful, warm] Can we take a rain check on tonight?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[disappointed sigh] Oh... seriously? [softening, understanding] Okay, wait—is everything alright?
```

**Cap (`Mark - Natural Conversations`):**
```text
[reassuring, warm] Just a messy bug. [brightening slightly] How about tomorrow morning at ten? My treat.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[relieved, playful] Tomorrow at ten works! [teasing] You owe me a pastry.
```

### Block 2 — `SEQ-02` (`B04–B05`: Sáng thứ Bảy tại *The Corner Café*)

**Cap (`Mark - Natural Conversations`):**
```text
[warm, genuinely curious] Morning! Sorry again about last night. What did you end up doing?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[bright, laughing] Honestly? [cozy, relaxed] With that rain outside, I ended up staying in and watching a whole show in my pajamas. [content] It was pretty chill.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[sympathetic] What about you? Did you get out on time?
```

**Cap (`Mark - Natural Conversations`):**
```text
[matter-of-fact, deadpan] Nope. [calmly] I ended up fixing that bug at eleven, then ate cold cereal for dinner.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[amused gasp] Cold cereal?! [warm] So what's the plan after coffee?
```

**Cap (`Mark - Natural Conversations`):**
```text
[effortlessly calm] No strict plan. [relaxed] Let's just play it by ear.
```

### Block 3 — `SEQ-03` & `PHASE-04` (`B06–B07`: Củng cố & *Transfer*)

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[cheerful] Look—an outdoor art market! [playful] Good thing we didn't stick to a rigid schedule.
```

**Cap (`Mark - Natural Conversations`):**
```text
[easygoing] Right? [warm] Playing it by ear actually worked out.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[teasing] Hey, if another bug comes up next Friday—
```

**Cap (`Mark - Natural Conversations`):**
```text
[dryly] I'll take a rain check in advance.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[laughing] Fair enough! Honestly, this whole morning feels pretty chill.
```

**Đồng nghiệp POV (`Mark - Natural Conversations`):**
```text
[friendly, upbeat] Hey! A few of us are grabbing lunch downstairs. Wanna join?
```

**Gemma (`Jessica - Playful, Bright, Warm` — sau khoảng lặng `4.0s`):**
```text
[warm, natural] Sorry, something came up with this report! Can I take a rain check for tomorrow?
```

---

## 3. Quy ước Khoảng lặng (`CH-6`)
- Khoảng lặng `0.6s` (B01/B02), `1.0s deadpan` (B05), và `4.0s Transfer` (B07) **điều khiển bằng timeline `vidkit`**, không ép trong ElevenLabs. Đo độ dài thực tế từng file `.mp3` sau khi tạo giọng.
