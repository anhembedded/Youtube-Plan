# D-218 — Nâng cấp Tầng 5 (Narrative Connectivity, Expressive Scriptwriting, Cold/Expressive Read) & Persona Natural Amused Storyteller cho AMN-13

**Scope:** Toàn dự án ([`WORKFLOW_05`](../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md), [`WORKFLOW_07`](../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_07_EDITORIAL_REVIEW.md), [`GUIDE_VOICEOVER_WRITING.md`](../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md), [`05_SCRIPT.template.md`](../Documentary-System/common/artifact-templates/05_SCRIPT.template.md), `.agents/skills/{write-script,edit-narration,review-preproduction}`) cho phần tiêu chuẩn kịch bản & kiểm định `QG-5`/`QG-7`; phần persona **Natural Amused Storyteller** áp dụng riêng cho ngách [`AMN-13`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md) *Military Encyclopedia* ([`01_EDITORIAL_RULES.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/01_EDITORIAL_RULES.md), [`03_STYLE_GUIDE.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md)) — không áp đặt cá tính `AMN-13` lên các ngách khác.
**Date:** `2026-12-14`
**Status:** Accepted (`OWNER DIRECTION — Upgrade Layer 5 Scriptwriting & Review Standards`)
**Decided by:** The owner trong chat ngày `2026-12-14` ([`SRC-593`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Sources.md))
**Amends / Extends:** [D-141](D-141_three-process-8-layer-documentary-system.md), [D-160](D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md), [D-212](D-212_voice-split-per-line-for-all-niches.md), [D-215](D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | Kết quả truy vết lỗi hệ thống Tầng 5 và kết quả audition `[chuckles]` thực tế trên `Eleven v4` (`Chuck Miller`) |
| 🟢 Owner decision | Chỉ thị chính thức của Owner trong chat ngày `2026-12-14` (`SRC-593`) |

---

## 1. Root Cause Trace (Vì sao kịch bản từng qua `QG-5`/`QG-7` vẫn khô & thiếu cá tính)

✅ Kiểm tra quy trình và tiêu chí hiện hành cho thấy `4` nguyên nhân gốc:
1. `WORKFLOW_05` & `QG-5` trước đây chấm nặng tuân thủ cấu trúc, gắn thẻ sử liệu (`F/I/H/U`), định mức từ (`WPM`) và `AA-01..24`, nhưng **không bắt buộc** hai bước kiểm chứng nghệ thuật nói: **Cold Read** (đọc liên tục toàn văn bản bỏ qua tag/beat/shot) và **Expressive Read** (chấm khả năng diễn xuất của chính wording trước khi gắn Audio Tags).
2. Kết quả là nhiều câu văn vẫn mang dáng dấp tài liệu nghiên cứu tách rời từng block độc lập, dùng câu chuyển chương chung chung thay vì nối dòng suy nghĩ liên tục (*semantic bridge, callback, setup–payoff, contrast*), rồi lệ thuộc Audio Tags (như `[quietly]`) để "gánh" biểu cảm.
3. Một số chỉ dẫn cũ trong `.agents/skills/edit-narration/references/en.md` (`EN-8` giới hạn câu hỏi tu từ máy móc) vô tình bóp nghẹt câu hỏi khơi tò mò tự nhiên, phản ứng khô hóm và nhịp nói đời thường (*contractions*, *understated reactions*).
4. `WORKFLOW_07` (Role 2–3) chủ yếu kiểm retention/cấu trúc và dồn việc nghe diễn xuất sang `HG-2`/`HG-3`, không bắt buộc trả lại từ Tầng 5/7 kèm ví dụ sửa cụ thể trước khi xuất voice.

---

## 2. Decision & Boundaries

### 2.1. Nâng cấp Tầng 5 & QG-5 Dùng chung Toàn Hệ thống
1. **Narrative Connectivity (`Mạch suy nghĩ liên tục`):** Mỗi câu phải nối tự nhiên với câu trước qua ý nghĩa, câu hỏi khơi tò mò, tương phản thị giác/ý niệm, phát hiện, phản ứng hội thoại, *setup–payoff* hoặc *callback*. Không chấm mạch lạc bằng số lượng từ nối; bỏ câu chuyển slide chung chung.
2. **Expressive Scriptwriting (`Văn nói tự diễn được trước khi gắn tag`):** Wording tự tạo cơ hội diễn xuất (cho phép *contractions*, câu hỏi khơi tò mò, ngập ngừng tự nhiên, đổi trọng âm và phản ứng tiết chế — không biến thành công thức hay quota). *The script must sound alive before the voice model brings it to life.*
3. **Cold Read, Expressive Read & `8` Chiều Nghệ thuật ở `QG-5` & `QG-7`:** Bắt buộc chạy trước khi đóng `QG-5` (và kiểm độc lập ở `WORKFLOW_07` Role 2–3):
   `1. Narrative Connectivity · 2. Natural Spoken Language · 3. Narrator Personality · 4. Emotional Range · 5. Entertainment Value · 6. Humor & Wit Opportunities · 7. Setup, Payoff & Callback · 8. Performability`. Review phải chỉ rõ câu/đoạn yếu kèm đề xuất sửa thực chất; **cấm** chấm `PASS` chỉ vì đúng sử liệu, đúng schema, vừa từ và đủ Audio Tags.
4. **Phân tách Tầng Hệ thống vs. Tầng Ngách:** Tuyệt đối **không** áp đặt chất hài khô hay cá tính *Natural Amused Storyteller* của `AMN-13` lên các ngách khác (`AMN-8`, `AMN-14`, `AMN-15`, v.v.); mỗi ngách bám đúng `01_EDITORIAL_RULES.md` & `03_STYLE_GUIDE.md` riêng.

### 2.2. Bảo toàn Kiến trúc `D-212` & Quy trình Audition Tag Mới
1. **Giữ nguyên `D-212`:** Một file TTS mỗi `T-ID`, giữ nguyên cấu hình `ElevenLabs` (`Chuck Miller` / `Eleven v4`) và cơ chế bind `timeline.json`. Không đổi sang batch generation để che khuyết điểm wording.
2. **Audition `[chuckles]` (`2026-12-14`, `EP-01`):** ✅ Đã audition `[lightly amused] Well... [chuckles] that's quite a family tree, isn't it?` (`T51` Long `3.76 s`, 2 takes) và `[lightly amused] Well... [chuckles] that's quite a family tree!` (`T07` Short `3.52 s`, 2 takes) trên `Eleven v4` (`Chuck Miller` `HIGUfNOdjuWQwwapnTRW`); kiểm nghe xác nhận tiếng cười nhẹ tự nhiên, không đọc chữ `"chuckles"`. Chấp thuận thêm `chuckles` vào allowlist của `AMN-13` (`03_STYLE_GUIDE.md` & `EP-01 05b`) riêng cho khoảnh khắc thích thú phù hợp — cấm vĩnh viễn `[quietly]`/`[whisper*]`/`[softly]`/`[hushed]` và cấm mọi tiếng cười ở `B09`, `B17`, `B20–B21` hoặc cảnh đau khổ/nạn nhân.

### 2.3. Cá tính Riêng của `AMN-13` *Military Encyclopedia*
🟢 Ưu tiên phương án **C — Natural Amused Storyteller / Witty Historical Companion** cho `AMN-13` *Military Encyclopedia* (tò mò, thông minh, có duyên, tận dụng *observational humor, dry wit, deadpan, light irony, playful comparisons, humorous callbacks, audible amusement* khi tự nhiên — không đặt quota số câu cười/đùa và tuyệt đối giữ sự tôn trọng đối với thương vong, mất mát và con người trong chiến tranh). Dùng `EP-01 Long v1.5` và `EP-01 Short v1.2` do Owner cung cấp làm chuẩn tham chiếu kiểm tra quy tắc mới.
