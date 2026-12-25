# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ (K2 · Single-Stream · Audio Tags)

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`), bản dài 16:9, tiếng Việt
- **Ngách:** AMN-16 World Tales Retold — Vietnamese
- **Ngày lập:** 2026-12-24 · **Fix hậu-gen theo skill `direct-voice-acting`:** 2026-12-25 (chỉ sửa metadata/trạng thái/cast/duration/handoff; không đổi payload §3b/§4 đã gen)
- **Trạng thái:** 🟡 **Full batch đã gen 348/348** (`eleven_v4`, manifest-run trên main `0a3ad60`) — **real-ear Voice Quality Gate: PENDING owner nghe 1×**; STT screen và loudness report: **PENDING** (chưa có file chứng minh trong repo). Không tuyên bố Scratch PASS/Tier C approval/owner nghe PASS khi chưa có bằng chứng ghi trong repo.
- **Cảnh báo canonical:** `05_SCRIPT.md` trong repo **chưa** canonical bản khóa (vẫn 64 cảnh/236 câu cũ). PC **đã gen mới đủ 348/348 T** theo **05b này + `SCRIPT-REVISION-2026-12-24.md` khóa cùng thư mục + `voice-manifest/` baseline khóa**, không reuse voice cũ, không gen theo `05_SCRIPT.md` cũ. Không sửa `05_SCRIPT.md` trong đợt này; canonical hóa script khóa là cổng owner riêng.
- **Kịch bản đối chiếu:** `SCRIPT-REVISION-2026-12-24.md` (cùng thư mục với 05b này; `05_SCRIPT.md` cũ chưa được ghi đè/canonical hóa) bản khóa 22 cảnh/T001–T348, 12.636 từ, nghỉ 237,85s, runtime ước tính cũ 88:12 ở 150 từ/phút; **duration thật: VO 66:22 + pause khóa 237,85s = 70:20** (xem §5).
- **Script SHA-256:** `e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15`.
- **Voice manifest:** `voice-manifest/voice-manifest-baseline.json` + `voice-manifest/voice-manifest-baseline.csv`; diff tại mốc khóa `unchanged=348, text_changed=0, speaker_changed=0, added=0, removed=0, pause_only_changed=0, needs_regen=0`.
- **Voice run đã gen (main `0a3ad60`):** `voices.json` (24 key/23 role speaker thực dùng + key generic `BÀ CHỦ`), `voice/locked-2026-12-24/manifest-run.json` (348 entry, hash/expected filename khớp baseline 348/348, 348 request_id, tổng 56.107 ký tự payload khai, 351.218.376 bytes ≈351MB), `voice/locked-2026-12-24/durations.json` (`count=348`, `total_vo_s=3981.76`). **WAV 348/348 đã nằm trong repo** từ commit `14ed9f9`, đúng đường dẫn `voice/locked-2026-12-24/<SPEAKER_SLUG>/<expected_voice_file>` khai trong manifest-run; BGM-43..45 + SFX-86..112 đã trên main từ `0b39aae`.
- **Quy ước đọc:** chỉ gen block VOICE dưới mã `Txxx` trong §4; không đọc mã T, speaker, pause_seconds, block `[HÌNH/ÂM — KHÔNG ĐỌC]`, chỉ dẫn diễn xuất hay âm nền ngoài khung text.
- **Nguồn format đã đọc:** skill `direct-voice-acting`, template `05b_VOICE_PRODUCTION.template.md`, bản AMN-16 cũ trong chính file này trước khi ghi đè (Rev 5, 64 cảnh/236 câu, target `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/05b_VOICE_PRODUCTION.md`) và bản Rev 3 ở working tree đối chiếu, `voices.json`, `Khoa-giong.md`, `01_EDITORIAL_DIRECTION.md`, `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md`, `TRACKING.md`, `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`, rule `elevenlabs-audio.md`, `GUIDE_VOICE_ACTING_QA.md`, `GUIDE_VOICEOVER_WRITING.md`.
- **Missing/deviation:** không tìm thấy `rules/01_EDITORIAL_RULES.md` và `rules/03_STYLE_GUIDE.md` riêng trong thư mục AMN-16 hiện tại; blueprint cũ còn nhắc cuốn vở/64 cảnh/232 câu và một số giả định đã bị script khóa 22 cảnh/348T thay thế. Ưu tiên script khóa + owner direction mới nhất; blueprint chỉ dùng cho tone K2/deadpan/NO-HUMOR và trạng thái voice spike cũ.
- **Deviation D-212 (quan trọng):** template/skill muốn một câu ngắn ≤15–18 từ = một file, nhưng script khóa lấy **1 T = 1 đơn vị sản xuất/file** và nhiều T người dẫn dài nhiều câu. Baseline này **không tự tách, không renumber, không đổi manifest**. T dài đã gen nguyên 1 T = 1 file; duration thật dài nhất T347 57,44s, 49 clip >20s, 20 clip >30s (xem §5). Sub-split nếu owner muốn sau real-ear QC là thay đổi production unit: phải duyệt riêng, cập nhật manifest + §5a + production map và regen T liên quan + neighbors, không ghi đè baseline âm thầm. Handoff hình cho clip dài: refresh mắt mỗi 3–5s, master điện ảnh sống 8–12s bằng camera/inset/focal, không giữ ảnh tĩnh quá 12s — đây là rule hình/timeline, không phải Audio Tag.

---

## 1. Cấu hình giọng

- **Kiểu kể:** K2 nhiều vai; speaker thực dùng 23 role trong manifest-run. `HUYỀN · ĐỌC NHẬT KÝ` là nhãn diễn của cùng voice Huyền (cùng Voice ID, đúng chủ đích). Một số vai phụ **dùng chung Voice ID** theo `voices.json` thực tế đã gen — ghi rõ ở voice map dưới đây, không tự đổi cast sau khi đã gen; tách giọng = regen các T liên quan + neighbors theo §5a, cần owner chốt sau real-ear QC.
- **Model đã gen:** `eleven_v4` cho 348/348 clip theo manifest-run, `language_code="vi"` theo cấu hình 05b. Chỉ gửi `stability` + `similarity_boost` theo rule; không `style`/`speed`/`speaker_boost`/SSML `<break>`/`[pause]`.
- **Stability/similarity thực tế:** **manifest-run không ghi** hai thông số này. Giá trị `stability=0.42`, `similarity_boost=0.78` trong bản trước chỉ là đề xuất kế thừa AMN-16 cũ, **không được ghi như thông số đã dùng** cho tới khi PC bổ sung bằng chứng (lệnh gen/config/log). Mọi regen sau này phải dùng đúng settings thực tế PC xác nhận, nếu không sẽ lệch năng lượng với câu kề.
- **Kênh gen đã thực hiện:** full batch 348 T (>10) thuộc kênh Python REST API + Request Stitching theo skill/rule; manifest-run có request_id riêng từng T. Repo **không có** bằng chứng Scratch A/B, dry-run/credit estimate hay Tier C approval cho đợt gen này — trạng thái ghi là **evidence pending**, không suy diễn đã duyệt. Scratch list cũ nay chuyển thành **real-ear QC list hậu-gen** ở §5.
- **Output thực tế:** WAV theo đường dẫn manifest-run `voice/locked-2026-12-24/<SPEAKER_SLUG>/Txxx_SPEAKER_voicehash.wav`, filename khớp expected baseline 348/348. Bytes/duration ≈88.201–88.339 B/s, tương thích WAV PCM mono 44,1kHz/16-bit (88.200 B/s + header) — **suy từ số liệu manifest, PC xác nhận header/sample rate/bit depth khi bàn giao WAV**; manifest-run không ghi sample rate/bit depth/loudness; WAV thật đã trong repo từ `14ed9f9`, PC/timeline đọc header trực tiếp khi QC.
- **Loudness handoff (chưa đo):** chưa có loudness report trong repo. Khi mix: đo từng clip/vai, chuẩn hóa diễn viên về median người dẫn khoảng −19,8 LUFS, giữ khoảng 50% deviation từng clip để không giết thì thầm/hét, true peak an toàn; master phim −14 LUFS, BGM/diegetic duck dưới thoại. Không bắt diễn viên đọc to hơn để sửa loudness; vai nào đo lệch thì flag ở handoff mix.
- **Audio Tags allowlist đã gen:** `dryly`, `thoughtful`, `sober`, `measured`, `confident` — 74/348 T có tag (21,3%). Tag chỉ cho delivery shift, không tag mọi câu, không tag surface emotion mặc định. Banned giữ nguyên: `inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed`, `[pause]`, `<break>`, tag SFX/ambience, tag gợi dục/rên/thở, laugh track. **Không tăng tag máy móc** để đuổi advisory ratio 25–50% của profile amn16 sau khi audio đã gen; tag nào owner nghe thấy sai thì ghi §5a và regen đúng T + neighbors.
- **Tốc độ thật:** 12.636 từ / VO 3.981,76s ≈ **190 từ/phút**; gồm pause khóa 237,85s ≈ **180 từ/phút**, runtime **70:20**. Nhanh hơn hẳn mốc kế hoạch 150 từ/phút (88:12) — timeline/hình/nhạc phải dựng theo duration thật từng T, không theo ước tính cũ.

### Voice map K2 — cast thực tế đã gen theo `voices.json` + manifest-run

Cast dưới đây là **thực tế đã gen** trên main `0a3ad60`, thay cho trạng thái “kế thừa có điều kiện / unassigned / xung đột Ngoc Ngan–Momo” của bản trước. Người dẫn và Huyền đã gen bằng Voice ID mới (`qLk6yIwQI3GT5JfYLzBU` / `oSjzh2xOXJATIHKQka9H`); tên voice của hai ID này **không ghi trong `voices.json`** — PC bổ sung tên voice khi bàn giao, không tự gán tên Minh Khoi/Ngọc Huyền/Ngoc Ngan/Momo cho ID mới. Quý giữ `iR5k1BKfxyFKNJ628A79`, Mẹ Huyền giữ `W1EobEchs73BviCXuqmA`. Key generic `BÀ CHỦ` (`uvbatWHVYbcsrr3H6hIy`) trong `voices.json` không có speaker riêng trong manifest-run; nó trùng ID BÀ CHỦ HÀ NỘI — coi là alias, không phải vai thứ 24 thực dùng.

Rủi ro nhận diện do dùng chung ID (không tự đổi sau gen, owner nghe rồi chốt ở §5a): **BÀ HAI dùng ID voice Ngọc Huyền cũ** trong khi Huyền nay giọng khác; **BẠN TRỌ dùng ID Minh Khoi cũ** trong khi người dẫn nay giọng khác; **KHÁCH LÀM THƠ = THẦY THUỐC** cùng ID hai nhân vật; KHÁCH = KHÁCH HÀ NỘI; BẠN GÁI = BẠN GÁI CŨ (cùng nhân vật, ít rủi ro hơn); HUYỀN = HUYỀN · ĐỌC NHẬT KÝ (chủ đích). Skill yêu cầu mỗi speaker một dòng role riêng (VA-C01) — bảng dưới giữ 23 dòng riêng kể cả khi trùng ID, không gộp vai.

| Vai | Số T | Số từ | VO thật | Voice ID đã gen | Dùng chung ID / lưu ý |
|---|---:|---:|---:|---|---|
| NGƯỜI DẪN | 104 | 6691 | 35:48.24 | `qLk6yIwQI3GT5JfYLzBU` | — |
| HUYỀN | 100 | 2098 | 11:10.88 | `oSjzh2xOXJATIHKQka9H` | cùng ID với HUYỀN · ĐỌC NHẬT KÝ (chủ đích) |
| KIM | 20 | 691 | 3:24.40 | `VkftF4RyfVI5yIYa6wFa` | — |
| BÀ CHỦ SÀI GÒN | 15 | 605 | 3:02.00 | `ZHNefcmi8LCMsmvG0wLA` | khác ID bà chủ Hà Nội |
| LƯU | 23 | 492 | 2:37.36 | `Lsc171NcFs5XTSQSs65p` | — |
| HUYỀN · ĐỌC NHẬT KÝ | 5 | 306 | 1:38.56 | `oSjzh2xOXJATIHKQka9H` | cùng ID với HUYỀN (chủ đích) |
| BÀ CHỦ HÀ NỘI | 10 | 280 | 1:36.56 | `uvbatWHVYbcsrr3H6hIy` | cùng ID key generic `BÀ CHỦ`; khác ID bà chủ Sài Gòn (đúng tách hai bà chủ) |
| TÂN | 11 | 364 | 1:32.96 | `K7ewtjKRNtwwt3lKQ6M0` | — |
| CHA HUYỀN | 13 | 271 | 1:16.40 | `Vp4b9bJAJtQ0y5rS5UUQ` | — |
| MẸ HUYỀN | 15 | 205 | 1:02.40 | `W1EobEchs73BviCXuqmA` | — |
| DUYÊN | 7 | 123 | 0:38.00 | `wNIlvivdKWrH2EYecesx` | — |
| QUÝ | 6 | 99 | 0:30.88 | `iR5k1BKfxyFKNJ628A79` | — |
| BẠN GÁI | 5 | 97 | 0:27.68 | `pz0gj8dO9QMrQeD0KDR2` | cùng ID BẠN GÁI CŨ (cùng nhân vật lớn tuổi hơn — hợp lý nếu nghe không trẻ quá) |
| BÀ HAI | 3 | 84 | 0:24.08 | `SlIbvAdjmZF2ISXRI3SJ` | ⚠ ID này là voice Ngọc Huyền ứng viên Huyền bản cũ — nguy cơ khán giả nhận diện lẫn Huyền; real-ear QC bắt buộc |
| KHÁCH GIẢNG LUÂN LÝ | 2 | 50 | 0:14.08 | `suTVCcP9E3x5q1uX2iMu` | — |
| KHÁCH | 2 | 42 | 0:12.64 | `cKxI7IOUsPeiDfNgV1cE` | cùng ID KHÁCH HÀ NỘI |
| BẠN TRỌ | 1 | 30 | 0:08.88 | `dav7nvaxqXX8sgyuguxt` | ⚠ ID này là voice Minh Khoi ứng viên người dẫn bản cũ — 1 câu, kiểm lẫn giọng người dẫn |
| THẦY THUỐC | 1 | 21 | 0:08.32 | `TSQmL8GUTyX83rgaewuP` | ⚠ cùng ID KHÁCH LÀM THƠ (hai nhân vật khác nhau) |
| KHÁCH LÀM THƠ | 1 | 26 | 0:07.92 | `TSQmL8GUTyX83rgaewuP` | ⚠ cùng ID THẦY THUỐC (hai nhân vật khác nhau) |
| NGƯỜI HẦU | 1 | 25 | 0:07.20 | `ecOmaY6YYMyfn8pJK8S2` | — |
| KHÁCH HÀ NỘI | 1 | 17 | 0:04.96 | `cKxI7IOUsPeiDfNgV1cE` | cùng ID KHÁCH |
| VỢ NGƯỜI KỂ | 1 | 13 | 0:04.08 | `IYYlalNyqpU6NoT06HMv` | — |
| BẠN GÁI CŨ | 1 | 6 | 0:03.28 | `pz0gj8dO9QMrQeD0KDR2` | cùng ID BẠN GÁI (cùng nhân vật — kiểm tuổi giọng ở T302) |

#### NGƯỜI DẪN
- **Số lượng:** 104 T · 6.691 từ · VO thật 35:48.24 + pause 98.35s = 37:26.59.
- **Tuổi/giới/vùng:** Nam ~25–27, Bắc tự nhiên.
- **Tính cách:** Bạn học cũ của Quý, nghề văn; tự thú, châm biếm khô, thương người không giảng đạo.
- **Nhịp/cảm xúc:** Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Điều cấm diễn:** Không MC chuyên nghiệp, không thuyết minh lịch sử, không kết luận thay khán giả.
- **Màu phụ đề đề xuất:** trắng, nhấn vàng (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `qLk6yIwQI3GT5JfYLzBU` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T002, T007, T149, T347.

#### HUYỀN
- **Số lượng:** 100 T · 2.098 từ · VO thật 11:10.88 + pause 56.55s = 12:07.43.
- **Tuổi/giới/vùng:** Nữ 16→22, Bắc.
- **Tính cách:** Trong trẻo tò mò → tân thời → vụng yêu Lưu → tủi cưới → tự biện hộ với Tân → cay đắng nhà chứa → phẩm giá khung cuối.
- **Nhịp/cảm xúc:** Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Điều cấm diễn:** Không sexy hóa tuổi 16, không rên/thở gợi dục, không diễn nạn nhân sạch bong.
- **Màu phụ đề đề xuất:** hồng (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `oSjzh2xOXJATIHKQka9H` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID với HUYỀN · ĐỌC NHẬT KÝ (chủ đích)
- **Real-ear QC ưu tiên (hậu-gen):** T001, T101, T199, T265, T341.

#### HUYỀN · ĐỌC NHẬT KÝ
- **Số lượng:** 5 T · 306 từ · VO thật 1:38.56 + pause 5.15s = 1:43.71.
- **Tuổi/giới/vùng:** Nữ ~22, cùng voice Huyền.
- **Tính cách:** Giành quyền kể, ráo mắt, tỉnh táo; đọc như viết cho người sau, không diễn giả.
- **Nhịp/cảm xúc:** Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu.
- **Điều cấm diễn:** Không khóc, không giảng đạo, không đổi voice khác Huyền.
- **Màu phụ đề đề xuất:** hồng đậm (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `oSjzh2xOXJATIHKQka9H` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID với HUYỀN (chủ đích)
- **Real-ear QC ưu tiên (hậu-gen):** T319, T326, T345.

#### LƯU
- **Số lượng:** 23 T · 492 từ · VO thật 2:37.36 + pause 12.60s = 2:49.96.
- **Tuổi/giới/vùng:** Nam ~24, Bắc sinh viên nghèo.
- **Tính cách:** Hiền lặng, tự trọng nghèo, vụng, tự giễu; nghe hết câu.
- **Nhịp/cảm xúc:** Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Điều cấm diễn:** Không thánh mẫu, không đẹp trai cạnh tranh bằng giọng, không yếu đuối lãng mạn hóa.
- **Màu phụ đề đề xuất:** xanh lá (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `Lsc171NcFs5XTSQSs65p` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T057, T084, T101 đối đáp, T147.

#### QUÝ
- **Số lượng:** 6 T · 99 từ · VO thật 0:30.88 + pause 4.00s = 0:34.88.
- **Tuổi/giới/vùng:** Nam 19→25, Bắc thầy giáo.
- **Tính cách:** Mô phạm đạo đức giả, si tình hình bóng, ngập ngừng khi gặp lại.
- **Nhịp/cảm xúc:** Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Điều cấm diễn:** Không hề hề, không già, không biến thành người hùng thức tỉnh hoàn hảo.
- **Màu phụ đề đề xuất:** xanh dương (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `iR5k1BKfxyFKNJ628A79` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T004, T010, T337.

#### KIM
- **Số lượng:** 20 T · 691 từ · VO thật 3:24.40 + pause 11.90s = 3:36.30.
- **Tuổi/giới/vùng:** Nam ~35→40, Bắc giàu Âu hóa.
- **Tính cách:** Sĩ diện, khoe vợ/mối làm ăn, chăm vợ vụng, lạnh/đau khi bị lừa.
- **Nhịp/cảm xúc:** Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Điều cấm diễn:** Không ác quỷ một chiều, không hét liên tục, không rửa tội.
- **Màu phụ đề đề xuất:** cam (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `VkftF4RyfVI5yIYa6wFa` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T156, T177 đối chiếu narrator, T200, T231.

#### TÂN
- **Số lượng:** 11 T · 364 từ · VO thật 1:32.96 + pause 6.95s = 1:39.91.
- **Tuổi/giới/vùng:** Nam 40–45, Bắc hào hoa.
- **Tính cách:** Ngọt trơn, triết lý hôn nhân, biết tạo niềm tin rồi thoái thác.
- **Nhịp/cảm xúc:** Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Điều cấm diễn:** Không tài tử quyến rũ quá mức, không villain lộ liễu.
- **Màu phụ đề đề xuất:** tím (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `K7ewtjKRNtwwt3lKQ6M0` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T183, T203/T204, T219, T242 đối đáp.

#### CHA HUYỀN
- **Số lượng:** 13 T · 271 từ · VO thật 1:16.40 + pause 6.65s = 1:23.05.
- **Tuổi/giới/vùng:** Nam trung niên/lớn tuổi, Bắc gia trưởng.
- **Tính cách:** Uy quyền lễ giáo/thể thống, ít nghe con.
- **Nhịp/cảm xúc:** Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Điều cấm diễn:** Không ông già caricature.
- **Màu phụ đề đề xuất:** nâu (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `Vp4b9bJAJtQ0y5rS5UUQ` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T031, T135, T160.

#### MẸ HUYỀN
- **Số lượng:** 15 T · 205 từ · VO thật 1:02.40 + pause 7.50s = 1:09.90.
- **Tuổi/giới/vùng:** Nữ ~48, Bắc.
- **Tính cách:** Hiền buồn cam chịu, tránh câu hỏi, thương con trong giới hạn lễ giáo.
- **Nhịp/cảm xúc:** Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Điều cấm diễn:** Không ác, không già yếu quá, không giảng đạo đức.
- **Màu phụ đề đề xuất:** xám (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `W1EobEchs73BviCXuqmA` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T026, T071, T153 đối chiếu, T164.

#### BÀ HAI
- **Số lượng:** 3 T · 84 từ · VO thật 0:24.08 + pause 1.75s = 0:25.83.
- **Tuổi/giới/vùng:** Nữ ~28, Bắc.
- **Tính cách:** Trẻ sắc sảo, được cưng, châm chọc nhẹ.
- **Nhịp/cảm xúc:** Nhanh, ngọt sắc; không the thé.
- **Điều cấm diễn:** Không đẹp cạnh Huyền bằng giọng, không villain lố.
- **Màu phụ đề đề xuất:** hồng phấn nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `SlIbvAdjmZF2ISXRI3SJ` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · ⚠ ID này là voice Ngọc Huyền ứng viên Huyền bản cũ — nguy cơ khán giả nhận diện lẫn Huyền; real-ear QC bắt buộc
- **Real-ear QC ưu tiên (hậu-gen):** T034, T137.

#### BÀ CHỦ SÀI GÒN
- **Số lượng:** 15 T · 605 từ · VO thật 3:02.00 + pause 9.30s = 3:11.30.
- **Tuổi/giới/vùng:** Nữ ~45, giọng Bắc rõ khi nói với Huyền.
- **Tính cách:** Lạnh, tính toán, sòng phẳng bề mặt, bóc lột bằng sổ nợ.
- **Nhịp/cảm xúc:** Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Điều cấm diễn:** Không mẹ hiền, không ác quỷ hét, không triết gia cứu rỗi.
- **Màu phụ đề đề xuất:** đỏ (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `ZHNefcmi8LCMsmvG0wLA` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · khác ID bà chủ Hà Nội
- **Real-ear QC ưu tiên (hậu-gen):** T249, T252, T263, T283.

#### BÀ CHỦ HÀ NỘI
- **Số lượng:** 10 T · 280 từ · VO thật 1:36.56 + pause 5.50s = 1:42.06.
- **Tuổi/giới/vùng:** Nữ ~45, Bắc.
- **Tính cách:** Giữ sổ kỹ, nhắc nợ/địa chỉ, cười bằng mắt là lao động.
- **Nhịp/cảm xúc:** Đều, lạnh, câu mệnh lệnh ngắn.
- **Điều cấm diễn:** Không hét. Thực tế đã gen khác ID bà chủ Sài Gòn — giữ tách hai bà chủ khi regen.
- **Màu phụ đề đề xuất:** đỏ sẫm (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `uvbatWHVYbcsrr3H6hIy` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID key generic `BÀ CHỦ`; khác ID bà chủ Sài Gòn (đúng tách hai bà chủ)
- **Real-ear QC ưu tiên (hậu-gen):** T282, T290 đối chiếu, T315, T329.

#### DUYÊN
- **Số lượng:** 7 T · 123 từ · VO thật 0:38.00 + pause 3.35s = 0:41.35.
- **Tuổi/giới/vùng:** Nữ trẻ gái mới, Bắc.
- **Tính cách:** Sợ, khóc, được Huyền bảo vệ; hỏi thật.
- **Nhịp/cảm xúc:** Nhỏ, run vừa; cảnh chè chân thành.
- **Điều cấm diễn:** Không hài, không sexy, không đẹp cạnh Huyền.
- **Màu phụ đề đề xuất:** hồng nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `wNIlvivdKWrH2EYecesx` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T291, T327.

#### BẠN GÁI
- **Số lượng:** 5 T · 97 từ · VO thật 0:27.68 + pause 2.15s = 0:29.83.
- **Tuổi/giới/vùng:** Nữ 16–19, Bắc.
- **Tính cách:** Bạn học/tân thời lanh, trêu đời thường.
- **Nhịp/cảm xúc:** Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Điều cấm diễn:** Không tuyên ngôn nữ quyền hiện đại, không sexy hóa học trò.
- **Màu phụ đề đề xuất:** xanh ngọc (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `pz0gj8dO9QMrQeD0KDR2` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID BẠN GÁI CŨ (cùng nhân vật lớn tuổi hơn — hợp lý nếu nghe không trẻ quá)
- **Real-ear QC ưu tiên (hậu-gen):** T017, T051.

#### BẠN GÁI CŨ
- **Số lượng:** 1 T · 6 từ · VO thật 0:03.28 + pause 0.85s = 0:04.13.
- **Tuổi/giới/vùng:** Nữ ~22, Bắc tân thời.
- **Tính cách:** Nhận ra Huyền rồi tự sửa thành nhầm người.
- **Nhịp/cảm xúc:** Sững, rút lui lịch sự lạnh.
- **Điều cấm diễn:** Không ác ý phô trương.
- **Màu phụ đề đề xuất:** xanh ngọc nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `pz0gj8dO9QMrQeD0KDR2` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID BẠN GÁI (cùng nhân vật — kiểm tuổi giọng ở T302)
- **Real-ear QC ưu tiên (hậu-gen):** T302.

#### KHÁCH
- **Số lượng:** 2 T · 42 từ · VO thật 0:12.64 + pause 1.10s = 0:13.74.
- **Tuổi/giới/vùng:** Nam trung niên.
- **Tính cách:** Khách cưới/khách quen đạo mạo, khen xã giao.
- **Nhịp/cảm xúc:** Rộn ràng bề mặt.
- **Điều cấm diễn:** Không lấn vai chính.
- **Màu phụ đề đề xuất:** xám nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `cKxI7IOUsPeiDfNgV1cE` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID KHÁCH HÀ NỘI
- **Real-ear QC ưu tiên (hậu-gen):** T159, T167.

#### KHÁCH GIẢNG LUÂN LÝ
- **Số lượng:** 2 T · 50 từ · VO thật 0:14.08 + pause 0.90s = 0:14.98.
- **Tuổi/giới/vùng:** Nam trung niên đạo mạo.
- **Tính cách:** Giảng phong hóa trong nhà chứa, tự lộ đạo đức giả.
- **Nhịp/cảm xúc:** Nghiêm trang, tự mãn; punchline để Huyền đáp.
- **Điều cấm diễn:** Không cười hộ, không caricature quá lố.
- **Màu phụ đề đề xuất:** xám vàng (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `suTVCcP9E3x5q1uX2iMu` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T264, T266.

#### KHÁCH LÀM THƠ
- **Số lượng:** 1 T · 26 từ · VO thật 0:07.92 + pause 0.65s = 0:08.57.
- **Tuổi/giới/vùng:** Nam trung niên mơ mộng.
- **Tính cách:** Ca ngợi trinh tiết trong nhà chứa.
- **Nhịp/cảm xúc:** Say thơ, tự mãn nhẹ.
- **Điều cấm diễn:** Không lãng mạn hóa mua bán.
- **Màu phụ đề đề xuất:** xám tím nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `TSQmL8GUTyX83rgaewuP` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · ⚠ cùng ID THẦY THUỐC (hai nhân vật khác nhau)
- **Real-ear QC ưu tiên (hậu-gen):** T268.

#### KHÁCH HÀ NỘI
- **Số lượng:** 1 T · 17 từ · VO thật 0:04.96 + pause 0.45s = 0:05.41.
- **Tuổi/giới/vùng:** Nam khách quen.
- **Tính cách:** Khen cô Hồng giọng Bắc, quen thuộc chiếm hữu nhẹ.
- **Nhịp/cảm xúc:** Ngọt xã giao.
- **Điều cấm diễn:** Không gợi dục.
- **Màu phụ đề đề xuất:** xám nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `cKxI7IOUsPeiDfNgV1cE` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · cùng ID KHÁCH
- **Real-ear QC ưu tiên (hậu-gen):** T287.

#### VỢ NGƯỜI KỂ
- **Số lượng:** 1 T · 13 từ · VO thật 0:04.08 + pause 0.45s = 0:04.53.
- **Tuổi/giới/vùng:** Nữ trưởng thành, Bắc.
- **Tính cách:** Vợ người kể dưới bếp, thực tế, hẹn mười giờ.
- **Nhịp/cảm xúc:** Ngắn, rõ, đời thường.
- **Điều cấm diễn:** Không the thé/ghen tuông caricature.
- **Màu phụ đề đề xuất:** be (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `IYYlalNyqpU6NoT06HMv` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T006.

#### NGƯỜI HẦU
- **Số lượng:** 1 T · 25 từ · VO thật 0:07.20 + pause 0.45s = 0:07.65.
- **Tuổi/giới/vùng:** Nữ ~40.
- **Tính cách:** Người hầu nhà Kim làm đúng lệnh trình thư, rụt rè.
- **Nhịp/cảm xúc:** Nhỏ, rõ, sợ chủ.
- **Điều cấm diễn:** Không hài, không đẹp cạnh Huyền.
- **Màu phụ đề đề xuất:** nâu nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `ecOmaY6YYMyfn8pJK8S2` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung)
- **Real-ear QC ưu tiên (hậu-gen):** T223.

#### BẠN TRỌ
- **Số lượng:** 1 T · 30 từ · VO thật 0:08.88 + pause 0.65s = 0:09.53.
- **Tuổi/giới/vùng:** Nam sinh viên nghèo.
- **Tính cách:** Báo tin cổng/sính lễ, khuyên Lưu tìm thầy cũ.
- **Nhịp/cảm xúc:** Lo lắng, thực tế.
- **Điều cấm diễn:** Không giảng bi kịch thay Lưu.
- **Màu phụ đề đề xuất:** xanh lá nhạt (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `dav7nvaxqXX8sgyuguxt` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · ⚠ ID này là voice Minh Khoi ứng viên người dẫn bản cũ — 1 câu, kiểm lẫn giọng người dẫn
- **Real-ear QC ưu tiên (hậu-gen):** T148.

#### THẦY THUỐC
- **Số lượng:** 1 T · 21 từ · VO thật 0:08.32 + pause 0.65s = 0:08.97.
- **Tuổi/giới/vùng:** Nam trung niên.
- **Tính cách:** Kê đơn, tránh nhìn mắt Huyền, nói bệnh phải kiêng.
- **Nhịp/cảm xúc:** Chuyên môn lạnh, né tránh.
- **Điều cấm diễn:** Không kết luận y khoa/trừng phạt, không ác ý lộ.
- **Màu phụ đề đề xuất:** xám xanh (overlay, không burn-in mặc định; kiểm tương phản/điện thoại).
- **Cast/model/settings:** Voice ID `TSQmL8GUTyX83rgaewuP` đã gen · eleven_v4/vi · stability/similarity thực tế chưa ghi trong manifest-run (PC bổ sung) · ⚠ cùng ID KHÁCH LÀM THƠ (hai nhân vật khác nhau)
- **Real-ear QC ưu tiên (hậu-gen):** T299.

### 1b. Director brief

> Voice-driven narrator là nhân vật tự thú: miệng nói xem trình độ mãi dâm, chân tìm thú nguyệt hoa; châm biếm khô nhắm đạo đức giả/lễ giáo/trưởng giả/Âu hóa/tiền định nghĩa đạo đức và chính mình, không giảng đạo, không cười hộ. Hài để nhân vật tự đáp nghiêm túc với điều vô lý của họ. Huyền phân tầng 16 tò mò, 19 tân thời, yêu Lưu vụng, cưới tủi, Tân tự biện hộ, nhà chứa cay đắng, nhật ký giành quyền kể. Lưu tự trọng nghèo, vụng và tự giễu; Kim sĩ diện/Âu hóa nhưng chăm vợ vụng; Tân ngọt trơn; Quý mô phạm đạo đức giả; bà chủ lạnh tính toán. [NO-HUMOR ZONE] cảnh 06 gần gũi, 08 bi kịch Lưu, 12 đối chất, 13 ga, 14 mắc nợ, 17 chè Duyên, 18 bệnh, 20–22 kết: restraint, silence có mục đích, không tag cười. Cảnh 06 gợi tình tinh tế, không rên/thở gợi dục; cảnh 08 tự hại sober/measured, không lãng mạn hóa; T347 sắc lạnh thức tỉnh, hỏi khán giả chứ không bài giảng.

---

## 2. Từ điển phát âm và phiên âm

Quy tắc eleven_v4 VI: không IPA inline `"/.../"`; từ ngoại ngữ/viết tắt dùng phiên âm Việt trong payload TTS, phụ đề hiển thị dạng gốc khi cần. §3b giữ lời sạch nguyên văn script khóa; §4 chỉ được thay dạng đọc ngoại ngữ đã khai ở đây, sau khi bóc tag/phiên âm phải khớp AA-22. Nếu PC thấy TTS đọc đúng dạng gốc ổn định hơn, báo owner trước khi đổi glossary.

### Vũ Trọng Phụng
- **Dạng đọc TTS:** Vũ Trọng Phụng
- **Hướng dẫn/kiểm nghe:** Đọc đủ ba tiếng, rõ thanh; T015/T348 nghe kiểm. Phụ đề giữ nguyên.

### Huyền / Hồng / Duyên
- **Dạng đọc TTS:** Huyền / Hồng / Duyên
- **Hướng dẫn/kiểm nghe:** Phân biệt tên thật Huyền, alias sổ nợ Hồng, gái mới Duyên; không đọc lẫn.

### Quý / Lưu / Kim / Tân
- **Dạng đọc TTS:** Quý / Lưu / Kim / Tân
- **Hướng dẫn/kiểm nghe:** Tân là tên người, không nhấn như “tân thời”; Lưu thanh ngang rõ.

### Hà Nội / Sài Gòn / Hải Phòng
- **Dạng đọc TTS:** Hà Nội / Sài Gòn / Hải Phòng
- **Hướng dẫn/kiểm nghe:** Địa danh chuẩn; Sài Gòn trong bối cảnh 1930s giữ nguyên.

### Hàng Cỏ
- **Dạng đọc TTS:** Hàng Cỏ
- **Hướng dẫn/kiểm nghe:** Ga Hàng Cỏ; đọc rõ “Cỏ”, không thành Hàng Có. T219/T242 nghe kiểm.

### Tam Thanh / Lạng Sơn
- **Dạng đọc TTS:** Tam Thanh / Lạng Sơn
- **Hướng dẫn/kiểm nghe:** Địa danh chuyến picnic; đọc rõ, không nuốt âm cuối.

### thượng du
- **Dạng đọc TTS:** thượng du
- **Hướng dẫn/kiểm nghe:** Nơi Quý dạy học; đọc liền, không nhấn như thuật ngữ hiện đại.

### tham tá
- **Dạng đọc TTS:** tham tá
- **Hướng dẫn/kiểm nghe:** Chức Kim; đọc rõ, phụ đề giữ nguyên; không đọc “thăm tá”.

### phong tình
- **Dạng đọc TTS:** phong tình
- **Hướng dẫn/kiểm nghe:** Bệnh Kim/Huyền chỉ ám chỉ; đọc plain, không nhấn giật gân.

### thể thống
- **Dạng đọc TTS:** thể thống
- **Hướng dẫn/kiểm nghe:** Motif lễ giáo; nhấn nhẹ khi cha/Kim nói, narrator khô.

### nguyệt hoa
- **Dạng đọc TTS:** nguyệt hoa
- **Hướng dẫn/kiểm nghe:** Thú nguyệt hoa; đọc văn chương vừa đủ, không phô.

### mô phạm
- **Dạng đọc TTS:** mô phạm
- **Hướng dẫn/kiểm nghe:** Nhà mô phạm Quý; hài từ sự nghiêm trang, không kéo dài.

### ông phán
- **Dạng đọc TTS:** ông phán
- **Hướng dẫn/kiểm nghe:** Chức cha Huyền; chữ thường trong thoại, phụ đề theo script.

### đồng / hào
- **Dạng đọc TTS:** đồng / hào
- **Hướng dẫn/kiểm nghe:** Số tiền đọc rõ: ba mươi tám đồng, ba mươi bảy đồng rưỡi, ba đồng tiền riêng, mấy hào. Không đổi số.

### mười giờ / năm giờ sáng / ngày mười lăm
- **Dạng đọc TTS:** mười giờ / năm giờ sáng / ngày mười lăm
- **Hướng dẫn/kiểm nghe:** Mốc thời gian motif; đọc rõ, pause sau mốc nếu câu dài.

### một chín ba sáu / một chín ba chín
- **Dạng đọc TTS:** một chín ba sáu / một chín ba chín
- **Hướng dẫn/kiểm nghe:** Nếu text khóa ghi 1936/1939, TTS đọc từng số như bản cũ; phụ đề hiển thị 1936/1939. Kiểm T015/T348.

### vest
- **Dạng đọc TTS:** vét
- **Hướng dẫn/kiểm nghe:** Chỉ khi payload có vest; phụ đề hiển thị vest. Script khóa chủ yếu dùng “vét” sẵn.

### Paris
- **Dạng đọc TTS:** Pa-ri
- **Hướng dẫn/kiểm nghe:** Chỉ nếu xuất hiện ở bản sửa sau; phụ đề Paris. Không tự thêm vào text khóa.

### Tu es devenue très femme du monde
- **Dạng đọc TTS đã gen:** Tuy e đơ-vơ-nuy tre pham đuy mông-đờ (phiên âm Việt gần đúng trong payload §4 T202; §3b giữ câu Pháp gốc cho phụ đề/AA-22)
- **Hướng dẫn/kiểm nghe:** Câu Pháp của Kim T202 đã gen 8,24s, file `T202_KIM_5abd5e7c3efd.wav`, voice_hash khớp baseline. `check_voice_sync.py` báo “T202 text drift §3b↔§4” vì checker so chữ trực tiếp và **không hoàn nguyên glossary phiên âm §2** — đây là drift có chủ đích theo rule phiên âm Việt, không phải lỗi sync thật. Real-ear QC T202 bắt buộc: nếu nghe méo/không ra vẻ Âu hóa của Kim, ghi §5a đề xuất phiên âm khác + regen T202 + neighbors Kim cùng cảnh T200/T209, owner duyệt mới đổi payload; không sửa §3b.

### Ai
- **Dạng đọc TTS:** Ai
- **Hướng dẫn/kiểm nghe:** Đại từ “ai” đọc như tiếng Việt, không đọc AI tiếng Anh.

### dấu ba chấm / câu cụt
- **Dạng đọc TTS:** Giữ nguyên dấu câu trong payload
- **Hướng dẫn/kiểm nghe:** Ngập ngừng bằng nhịp và pause ngoài file; không đọc tên dấu, không thêm [pause].

---

## 3. Pause, scene direction và Audio Tags

- Pause nằm ngoài TTS text: dùng đúng `pause_seconds` script khóa/manifest cho timeline; không nhúng `[pause]`, `<break>`, SSML vào §4.
- Restraint là mặc định: câu đau đọc plain, im lặng trước/sau câu có mục đích; tag chỉ khi delivery shift thật sự cần, kiểm flow cụm 3–6 T liên tục.
- Hài giữ dry/deadpan, nhân vật nghiêm túc bảo vệ điều vô lý; narrator không cười hộ, không laugh track. Tag hài chỉ `dryly` chọn lọc trong baseline này; `sarcastic/mischievously/warmly/curious` không dùng để Scratch ≤10 phủ đủ VA-C07.
- NO-HUMOR ZONE: cảnh 06, 08, 12, 13, 14, 17, 18, 20–22. Chỉ `sober/measured/thoughtful` rất chọn lọc hoặc không tag.
- Cảnh nóng: không tag gợi dục, không `whisper/softly/hushed/sighs`, không rên/thở. Tự hại: `sober/measured` hoặc không tag.
- Request Stitching full batch: previous/next cùng vai/cùng cảnh; khi đổi một T, neighbors cùng vai/cảnh trong §5a phải nghe lại vì năng lượng có thể lệch. Manifest-run không ghi previous/next/request stitching settings — PC bổ sung bằng chứng kênh gen nếu cần truy vết regen.
- **Hậu-gen (fix 2026-12-25):** direction §1b/§3 giữ nguyên làm chuẩn nghe QC, không viết lại payload đã gen. Restraint/no-humor/hài deadpan chỉ kết luận được bằng tai owner trên audio thật + STT screen; máy/guardrail không thay Voice Quality Gate. Clip dài duration thật (49 clip >20s) là rủi ro nhịp thở/năng lượng tụt giữa câu — real-ear QC nghe trọn các clip >30s, hình refresh 3–5s/master 8–12s ở timeline.

### Shared scene analysis theo cảnh

#### Cảnh 01 — Hai người đàn ông tử tế · T001–T015
- **Dramatic question:** Hai người đàn ông tử tế có dám nghe hết không?
- **Want/conceal:** Huyền muốn được đọc từ đầu; người kể/Quý muốn thú vui mà vẫn giữ nhãn tử tế
- **Knowledge shift:** Nhật ký là nguồn, câu hỏi chọn một bên là sai
- **Emotional turn:** Hài xin phép → hẫng gặp Huyền → trao nhật ký
- **Redundancy ban / restraint:** Không narrator cười hộ; hook sạch; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 02 — Câu hỏi không ai trả lời · T016–T029
- **Dramatic question:** Điều người lớn giấu sau cửa buồng là gì?
- **Want/conceal:** Huyền muốn hiểu; mẹ/Quý giấu sợ hãi/tình cảm
- **Knowledge shift:** Thơ tám khổ và câu hỏi mẹ buồn được gieo
- **Emotional turn:** Tò mò trong trẻo → bị gạt
- **Redundancy ban / restraint:** Huyền 16 không sexy; Quý không tỏ tình thành công; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 03 — Đôi đũa của mẹ · T030–T042
- **Dramatic question:** Ai được ngồi đâu và ai phải nhường?
- **Want/conceal:** Cha giữ thể thống; mẹ giấu buồn; Huyền đòi nửa còn lại lễ nghĩa
- **Knowledge shift:** Đôi đũa cho thấy quyền lực
- **Emotional turn:** Hài lễ giáo → cửa phòng trong khép
- **Redundancy ban / restraint:** Không giảng motif ba lớp; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 04 — Đôi giày đầu tiên · T043–T068
- **Dramatic question:** Giày mới có làm Huyền hư không, ai nghe cô?
- **Want/conceal:** Huyền muốn tự chọn; Lưu muốn nghe mà không phán xét
- **Knowledge shift:** Lưu nghe ra mẹ buồn
- **Emotional turn:** Hài giày → rung động vì được nghe
- **Redundancy ban / restraint:** Không tuyên ngôn tự do quá sớm; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 05 — Những câu hỏi kẹp trong sách · T069–T091
- **Dramatic question:** Muốn được thương mà chưa muốn lấy chồng có hư không?
- **Want/conceal:** Huyền thử lòng; Lưu muốn gần nhưng sợ mang tiếng/lợi dụng
- **Knowledge shift:** Đồng thuận vụng, Kim sắp tới, giấy bị mẹ nhặt
- **Emotional turn:** Hài trà → âu lo
- **Redundancy ban / restraint:** Lưu không diễn thuyết đồng thuận hiện đại; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 06 — Cánh cửa Huyền tự mở · T092–T112
- **Dramatic question:** Huyền tự bước qua cửa vì sợ gả hay vì muốn ở lại?
- **Want/conceal:** Cả hai muốn gần và sợ hậu quả; Huyền chọn
- **Knowledge shift:** Đồng thuận và trang nhật ký bỏ trống
- **Emotional turn:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá
- **Redundancy ban / restraint:** NO-HUMOR; không rên/thở gợi dục; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 07 — Giấu giếm và bàn trốn · T113–T132
- **Dramatic question:** Trốn bằng tiền ai và ai quyết thay ai?
- **Want/conceal:** Huyền muốn thoát đời mẹ; Lưu tự trọng tiền ít, quyết kế hoạch
- **Knowledge shift:** Khăn tay Huyền phần lớn + dành dụm Lưu; cha tuyên bố gả
- **Emotional turn:** Hài giấu giếm → cửa nhà đóng
- **Redundancy ban / restraint:** Không biến Lưu hoàn hảo; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 08 — Thứ Bảy không đến · T133–T155
- **Dramatic question:** Vì sao thứ Bảy không đến?
- **Want/conceal:** Huyền muốn trốn; Lưu muốn cứu mà tự trọng/không nguồn lực; mẹ sợ
- **Knowledge shift:** Nhiều cửa đóng, thư muộn, sách mẹ trao
- **Emotional turn:** Phản kháng nghẹn → im lặng tang tóc
- **Redundancy ban / restraint:** NO-HUMOR; tự hại sober, không phương thức/lãng mạn hóa; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 09 — Đám cưới không chú rể · T156–T181
- **Dramatic question:** Hôn nhân tử tế trên giấy thiếu điều gì?
- **Want/conceal:** Kim muốn mặt mũi; Huyền muốn được hỏi/thấy; cha duyệt hồ sơ
- **Knowledge shift:** Bệnh phong tình, cháo hành, nhẫn rộng
- **Emotional turn:** Hài cưới trưởng giả → phòng ngủ lạnh
- **Redundancy ban / restraint:** Không cười bệnh/Huyền; Kim đa chiều; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 10 — Tiếp đãi mặn mà hơn nữa · T182–T211
- **Dramatic question:** Kim cấp phép tự do đến đâu?
- **Want/conceal:** Kim muốn mối làm ăn; Huyền muốn được nhìn như đàn bà; Tân tạo niềm tin
- **Knowledge shift:** Sex-appeal nói sơ, Tân trả sách không mở
- **Emotional turn:** Hài Âu hóa → nguy hiểm ngọt
- **Redundancy ban / restraint:** Tân không tài tử; không sheer focal trong voice/hình; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng · T212–T222
- **Dramatic question:** Lời hứa trong xe tối có thật ngoài ga sáng?
- **Want/conceal:** Huyền muốn được muốn đến cùng; Tân hứa cụ thể
- **Knowledge shift:** Ngày 15/5 giờ/ga Hàng Cỏ/vòng ngọc
- **Emotional turn:** Picnic nhẹ → xe cánh đồng → hook thư
- **Redundancy ban / restraint:** NO-HUMOR gợi tình; reach-safe; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 12 — Lá thư trình lên buổi sáng · T223–T241
- **Dramatic question:** Ai mở cửa, ai bước qua, ai bỏ mặc?
- **Want/conceal:** Kim đau mất mặt/bị lừa; Huyền nhận phần mình; Tân vắng mặt
- **Knowledge shift:** Thư bị đọc, rương đáy, giáng bếp
- **Emotional turn:** Đối chất khô, không punchline
- **Redundancy ban / restraint:** NO-HUMOR; trách nhiệm không chia đều nhưng đọc plain; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 13 — Ngày mười lăm và chuyến tàu vào Nam · T242–T247
- **Dramatic question:** Lời hứa ga đáng giá bao nhiêu?
- **Want/conceal:** Huyền muốn đối chất, không níu; Tân thoái thác; cha mẹ đóng cổng
- **Knowledge shift:** Một vé, phòng đợi cả ngày, bán hồi môn, giữ vòng ngọc
- **Emotional turn:** Ga lạnh → cổng đóng → tàu Nam
- **Redundancy ban / restraint:** NO-HUMOR; montage rõ timeline; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng · T248–T263
- **Dramatic question:** Sổ nợ tên Hồng khóa người thế nào?
- **Want/conceal:** Huyền hết tiền/sốt; bà chủ ứng nợ và bán nụ cười
- **Knowledge shift:** 38 đồng có cơ cấu, alias Hồng, đêm đầu một dòng
- **Emotional turn:** Mười ngày cạn tiền → lạnh sổ nợ
- **Redundancy ban / restraint:** NO-HUMOR mắc nợ; bà chủ không cứu rỗi; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 15 — Cô Hồng ngoan lắm · T264–T275
- **Dramatic question:** Ai đạo đức giả trong phòng khách đèn đỏ?
- **Want/conceal:** Khách muốn giảng và được phục vụ; Huyền học luật cười
- **Knowledge shift:** Tên Hồng được gọi ngọt, nợ khóa bằng địa chỉ/vòng
- **Emotional turn:** Hài đen khách → cơ chế khóa người
- **Redundancy ban / restraint:** Hài chỉ khách có quyền; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 16 — Cười lên, mắt cũng phải cười · T276–T286
- **Dramatic question:** Nụ cười nào là thật sau nửa năm?
- **Want/conceal:** Bà chủ dạy cười mắt; Huyền giữ tên thật trong nhật ký
- **Knowledge shift:** Nợ 35 đồng sang tay Hà Nội
- **Emotional turn:** Montage cười → tàu về Hà Nội
- **Redundancy ban / restraint:** Không điểm danh vật chứng; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 17 — Ba đồng và bát chè của Duyên · T287–T297
- **Dramatic question:** Còn điều gì không ghi vào sổ?
- **Want/conceal:** Duyên khóc; Huyền dùng tiền riêng cuối bảo vệ người khác
- **Knowledge shift:** Ba đồng tiền riêng, nợ hơn ba mươi
- **Emotional turn:** Phòng khách cười → bát chè chân thành
- **Redundancy ban / restraint:** NO-HUMOR bát chè; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 18 — Thầy thuốc không nhìn thẳng mắt · T298–T308
- **Dramatic question:** Bệnh và kỳ thị làm Huyền quyết định gì?
- **Want/conceal:** Huyền sốt, bạn cũ quay đi, bà chủ tính nợ
- **Knowledge shift:** Bệnh ám chỉ đạo đức xã hội; viết để không bị cắt đoạn giữa
- **Emotional turn:** Phòng bệnh/phố → gương tập cười
- **Redundancy ban / restraint:** NO-HUMOR; không kết luận lây truyền; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 19 — Áo trắng ngả vàng · T309–T318
- **Dramatic question:** Vật chứng nào còn giữ tên thật?
- **Want/conceal:** Duyên hỏi; bà chủ cộng nợ; Huyền giữ áo/sách/giày
- **Knowledge shift:** Nợ 34 đồng, trang trống mở ra
- **Emotional turn:** Sau nửa đêm lặng → quyết viết
- **Redundancy ban / restraint:** Không inventory motif; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 20 — Mười bảy đêm viết tên thật · T319–T331
- **Dramatic question:** Ai sẽ đọc hết đời Huyền?
- **Want/conceal:** Huyền viết mười bảy đêm, Duyên hỏi gửi ai, bà chủ tính tiền dầu
- **Knowledge shift:** Nhật ký tên thật, đêm mưa bỏ trống, lời dặn kể từ đầu
- **Emotional turn:** Đèn dầu/montage → bình minh ra phòng khách
- **Redundancy ban / restraint:** NO-HUMOR; không diễn giả; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 21 — Người đàn ông tử tế quá mười giờ · T332–T342
- **Dramatic question:** Hai người đàn ông đến muộn nhận ra gì?
- **Want/conceal:** Huyền không xin thương/sửa; Quý thơ sổ tay; người kể tự thú
- **Knowledge shift:** Mũ không nhặt, quá mười giờ, tên Huyền
- **Emotional turn:** Khung cuối ráo mắt
- **Redundancy ban / restraint:** Không hài phá dư âm; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

#### Cảnh 22 — Bình minh người lương thiện · T343–T348
- **Dramatic question:** Khán giả từng im lặng/quay lưng ở khoảnh khắc nào?
- **Want/conceal:** Người kể đọc trang cuối; thành phố lương thiện tiếp tục
- **Knowledge shift:** Epilogue sổ nợ Hồng, T347 nhìn Huyền như con người
- **Emotional turn:** Bình minh lạnh → câu hỏi → màn đen/credits
- **Redundancy ban / restraint:** T347 sắc lạnh, không bài giảng; thoại đã nói thì voice không giảng lại, để pause/hình/âm làm phần còn lại.

---

## 3b. Clean text baseline — 1 T khóa = 1 file (deviation D-212)

- Mỗi T là một mục parser-friendly: tiêu đề `### \`Txxx\``, **Lời** nguyên văn VOICE sạch 0 tag, **Tệp** đúng `expected_voice_file` manifest.
- Nhãn **LONG-T** trong Chỉ dẫn/QC là dấu QC từ mốc ước tính trước gen (>45 từ hoặc >20s ước tính, 101 T); duration thật hậu-gen: 49 clip >20s, 20 clip >30s — nghe QC theo duration thật ở §5/`durations.json`. Không tự sub-split baseline khóa.
- Pause ghi ngoài Lời; direction/QC không đưa vào TTS.

### Cảnh 01 — Hai người đàn ông tử tế · T001–T015

### `T001`
- **Beat:** `SC01-VB001` · Cảnh 01
- **Người nói:** HUYỀN
- **Lời:** Đừng kết tội em khi chưa đọc hết.
- **Tệp:** `T001_HUYEN_43fb58f006a6.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T002`
- **Beat:** `SC01-VB001` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đó là câu Huyền nói khi đặt nhật ký lên bàn trong phòng đèn đỏ. Tôi chưa đọc hết ngay đêm ấy; chuyện này kể sau khi tôi đọc trọn nhật ký. Đời cô bắt đầu từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng. Họ không trả lời, chỉ mắng, dạy cô xấu hổ vì tò mò. Lúc ấy tôi cứ tưởng đọc hết là chọn được một bên để kết tội: Huyền, hay những người chỉ dạy cô sợ hãi mà không dạy cô hiểu, kể cả hai người đàn ông trước mặt cô. Muốn biết vì sao câu hỏi ấy sai, phải kể từ đầu.
- **Tệp:** `T002_NGUOI_DAN_8722ff8a5aee.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T003`
- **Beat:** `SC01-VB002` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Chừng một giờ trước, khoảng tám giờ tối, Quý còn ngồi trong nhà tôi, thở dài như một nhà mô phạm bị đời bắt nạt. Vợ tôi ở dưới bếp. Tôi rủ anh đi chơi. Đi chơi nhé? Tửu, sắc, yên, đổ. Quý trợn mắt nhìn tôi như tôi vừa đề nghị đốt trường học.
- **Tệp:** `T003_NGUOI_DAN_1754a6f81d80.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T004`
- **Beat:** `SC01-VB003` · Cảnh 01
- **Người nói:** QUÝ
- **Lời:** Tối bất khả! Mày phải biết chứ, tao bây giờ ít ra cũng là một nhà mô phạm hẳn hoi rồi.
- **Tệp:** `T004_QUY_bcfd46f3e81b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T005`
- **Beat:** `SC01-VB004` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Tôi đáp ngay: ông ghét nhất những quân đạo đức giả. Quý im một lúc, rồi xuống bếp xin phép vợ tôi cho hai đứa đi chơi phiếm. Anh rất có nguyên tắc: trước khi làm một việc không đứng đắn, nhất thiết phải xin phép cho đứng đắn đã.
- **Tệp:** `T005_NGUOI_DAN_fbbcbd2dda2c.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T006`
- **Beat:** `SC01-VB005` · Cảnh 01
- **Người nói:** VỢ NGƯỜI KỂ
- **Lời:** Đi thì đi, nhưng mười giờ phải về đấy. Đừng có la cà.
- **Tệp:** `T006_VO_NGUOI_KE_737028acbcdc.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Ngắn, rõ, đời thường.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T007`
- **Beat:** `SC01-VB006` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Quý vâng ngay: “Mười giờ thì mười giờ. Đi chơi phiếm chứ có đi làm điều gì thất đức đâu!” Đạo đức anh rất nghiêm: vợ tôi bảo mười giờ thì nhớ, vợ con ở thượng du thì tạm quên. Tôi bỏ học sớm, lăn vào nghề văn, đã có vợ. Quý hơn Huyền ba tuổi, học sư phạm, dạy ở thượng du, bị cha bắt lấy vợ, có hai con gái; đợt này về Hà Nội ít hôm. Miệng mô phạm, chân theo tôi xem Hà Nội văn minh. Nói sang là quan sát xã hội; nói thật là xem trình độ mãi dâm.
- **Tệp:** `T007_NGUOI_DAN_10368895f713.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T008`
- **Beat:** `SC01-VB007` · Cảnh 01
- **Người nói:** QUÝ
- **Lời:** Hay thôi mày ạ. Vợ tao mà biết tao vào đây thì chết.
- **Tệp:** `T008_QUY_46e685a55c13.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T009`
- **Beat:** `SC01-VB008` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Tôi bảo vợ mày ở thượng du. Vợ tao mới là người hẹn mười giờ. Rồi tôi đẩy cửa bước vào, chủ động xin bà chủ cho gặp một cô. Quý đi sau, mặt nghiêm như sắp dự hội đồng kỷ luật. Đừng rửa chúng tôi thành hai nhà quan sát vô tội. Chúng tôi đến đây vì muốn đến. Chỉ khác nhau ở chỗ tôi dám nhận, còn Quý thì cần một cái nhãn đạo đức để che mặt.
- **Tệp:** `T009_NGUOI_DAN_3933fb3826fb.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T010`
- **Beat:** `SC01-VB009` · Cảnh 01
- **Người nói:** QUÝ
- **Lời:** Huyền?
- **Tệp:** `T010_QUY_7fa242ea3fbf.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T011`
- **Beat:** `SC01-VB009` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Quý gọi tên cô như gọi một người đã chết. Gần sáu năm sau sân trường, Huyền hai mươi hai tuổi, Quý hai mươi lăm. Ngày ấy anh học lớp trên, hơn cô ba tuổi; giờ anh là thầy giáo có vợ con, đang đứng trong căn phòng này, nên không dám cúi xuống nhặt chiếc mũ của mình. Nhặt mũ thì phải thừa nhận mình đang ở đây.
- **Tệp:** `T011_NGUOI_DAN_833c027bb89c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T012`
- **Beat:** `SC01-VB010` · Cảnh 01
- **Người nói:** HUYỀN
- **Lời:** Bà chủ bảo anh viết báo. Anh vẫn tin đàn bà chỉ đáng trọng khi không ai biết cô ta đã từng muốn gì, phải không?
- **Tệp:** `T012_HUYEN_0b9b611231c7.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T013`
- **Beat:** `SC01-VB011` · Cảnh 01
- **Người nói:** HUYỀN
- **Lời:** Anh Quý biết em ngày xưa, nên càng dễ kết tội em hôm nay.
- **Tệp:** `T013_HUYEN_d4e67224d4bf.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T014`
- **Beat:** `SC01-VB012` · Cảnh 01
- **Người nói:** HUYỀN
- **Lời:** Anh cầm lấy, đọc từ đầu. Em không xin anh thương. Em chỉ không để anh viết về một người đàn bà như thể cô ta sinh ra chỉ để được tha thứ.
- **Tệp:** `T014_HUYEN_7f20bb76f7f4.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T015`
- **Beat:** `SC01-VB013` · Cảnh 01
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trong phòng đêm ấy không có tiểu thuyết nào, chỉ có nhật ký một người đàn bà tự viết lại đời mình. Nhật ký là của Huyền. Những điều cô không tận mắt thấy, tôi dựng lại từ lời những người còn sống kể sau này. Có những khoảng trống, ngay cả nhật ký cũng không lấp được. Đó là *Làm Đĩ* của Vũ Trọng Phụng, đăng báo năm 1936, in sách năm 1939. Tôi mở trang đầu.
- **Tệp:** `T015_NGUOI_DAN_ffa6f565007f.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài xin phép → hẫng gặp Huyền → trao nhật ký; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 02 — Câu hỏi không ai trả lời · T016–T029

### `T016`
- **Beat:** `SC02-VB014` · Cảnh 02
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trang nhật ký mở ra một sân trường. Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên. Ở trường, thầy dạy lễ nghĩa rất kỹ: con gái phải ngoan, phải nhường, phải xấu hổ đúng chỗ. Chỉ có một điều không sách nào dạy: sau cánh cửa buồng, khi đèn đã tắt, người lớn làm gì với nhau.
- **Tệp:** `T016_NGUOI_DAN_52455be69fdb.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T017`
- **Beat:** `SC02-VB015` · Cảnh 02
- **Người nói:** BẠN GÁI
- **Lời:** Nghe nói chị lớp trên sắp lấy chồng rồi đấy. Đêm tân hôn người ta làm gì, mày biết không?
- **Tệp:** `T017_BAN_GAI_7531bc468b62.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T018`
- **Beat:** `SC02-VB016` · Cảnh 02
- **Người nói:** HUYỀN
- **Lời:** Làm gì là làm gì?
- **Tệp:** `T018_HUYEN_d018258839bb.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T019`
- **Beat:** `SC02-VB016` · Cảnh 02
- **Người nói:** BẠN GÁI
- **Lời:** Chuyện người lớn. Hỏi nữa là hư đấy.
- **Tệp:** `T019_BAN_GAI_85308f5d45ad.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T020`
- **Beat:** `SC02-VB017` · Cảnh 02
- **Người nói:** NGƯỜI DẪN
- **Lời:** Quý học lớp trên, hơn Huyền ba tuổi. Anh viết một bài thơ tám khổ tặng cô trong cuốn sổ tay nhỏ vẫn mang theo, sửa từng chữ, rồi gấp lại kẹp ở trang cuối, chưa dám đưa. Sau này đổi sổ, anh lại kẹp bài thơ sang cuốn mới. Tám khổ thơ mà không đủ can đảm đưa một khổ.
- **Tệp:** `T020_NGUOI_DAN_3cbbab34f1bc.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T021`
- **Beat:** `SC02-VB018` · Cảnh 02
- **Người nói:** HUYỀN
- **Lời:** Quý ơi, cho tớ mượn thước kẻ một lát.
- **Tệp:** `T021_HUYEN_830c81ae5058.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T022`
- **Beat:** `SC02-VB018` · Cảnh 02
- **Người nói:** QUÝ
- **Lời:** Thước... thước tớ để ở nhà rồi.
- **Tệp:** `T022_QUY_1d857ffeb654.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T023`
- **Beat:** `SC02-VB019` · Cảnh 02
- **Người nói:** HUYỀN
- **Lời:** Thế cái cậu đang cầm là gì?
- **Tệp:** `T023_HUYEN_fd97c8268529.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T024`
- **Beat:** `SC02-VB019` · Cảnh 02
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trống vào lớp cứu Quý khỏi phải trả lời. Chiều hôm ấy Huyền về nhà, mẹ ngồi khâu áo bên cửa sổ, trong buồng bà hai cười khẽ, cha chưa về. Câu hỏi ở trường theo cô về tận nhà.
- **Tệp:** `T024_NGUOI_DAN_dcb6d0b91296.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T025`
- **Beat:** `SC02-VB020` · Cảnh 02
- **Người nói:** HUYỀN
- **Lời:** Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
- **Tệp:** `T025_HUYEN_55aee6e2bd24.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T026`
- **Beat:** `SC02-VB020` · Cảnh 02
- **Người nói:** MẸ HUYỀN
- **Lời:** Con gái con đứa! Hỏi những chuyện ấy làm gì?
- **Tệp:** `T026_ME_HUYEN_ddac003db9eb.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T027`
- **Beat:** `SC02-VB021` · Cảnh 02
- **Người nói:** HUYỀN
- **Lời:** Con chỉ muốn biết vì sao cha được, còn mẹ thì không. Mẹ có buồn không?
- **Tệp:** `T027_HUYEN_adc7f560cfcb.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T028`
- **Beat:** `SC02-VB022` · Cảnh 02
- **Người nói:** MẸ HUYỀN
- **Lời:** Bao giờ lấy chồng khắc rõ. Vào buồng học bài đi.
- **Tệp:** `T028_ME_HUYEN_455eb483e0e8.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T029`
- **Beat:** `SC02-VB022` · Cảnh 02
- **Người nói:** NGƯỜI DẪN
- **Lời:** “Khắc rõ” nghĩa là đợi đi, rồi tự hiểu, đừng hỏi nữa. Tối hôm ấy, câu trả lời ngồi ngay trước mắt Huyền ở bàn ăn: cha ở đầu bàn, mẹ một bên, bà hai một bên. Chỉ có Huyền là không được hỏi vì sao.
- **Tệp:** `T029_NGUOI_DAN_5cea1dfd7aff.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Tò mò trong trẻo → bị gạt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 03 — Đôi đũa của mẹ · T030–T042

### `T030`
- **Beat:** `SC03-VB023` · Cảnh 03
- **Người nói:** NGƯỜI DẪN
- **Lời:** Bữa cơm nhà ông phán bắt đầu bằng thứ tự chén cơm. Chén đầu cho cha. Chén thứ hai cho bà hai. Chén thứ ba cho Huyền. Chén cuối cùng mới đến mẹ. Đũa của mẹ định gắp miếng thịt ngon cho cha, dừng giữa chừng, rồi tự gắp rau cho mình. Không ai nói gì. Trong nhà này, trật tự không cần tuyên bố. Nó nằm ngay trên mặt bàn.
- **Tệp:** `T030_NGUOI_DAN_a64ee3a8a3d7.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T031`
- **Beat:** `SC03-VB024` · Cảnh 03
- **Người nói:** CHA HUYỀN
- **Lời:** Hôm nay quan Tây khen giấy tờ của tôi làm rất sạch. Ông ấy bảo nhà mình có nền nếp, con cái biết lễ nghĩa.
- **Tệp:** `T031_CHA_HUYEN_ea42472babc7.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T032`
- **Beat:** `SC03-VB025` · Cảnh 03
- **Người nói:** MẸ HUYỀN
- **Lời:** Canh hôm nay hơi nhạt. Mai tôi bảo con sen nêm kỹ hơn.
- **Tệp:** `T032_ME_HUYEN_fe8f03e3aa47.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T033`
- **Beat:** `SC03-VB026` · Cảnh 03
- **Người nói:** CHA HUYỀN
- **Lời:** Ừ, bảo nó nêm kỹ vào. Nhà có khách mà canh nhạt thì mất mặt.
- **Tệp:** `T033_CHA_HUYEN_b6afd870469b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T034`
- **Beat:** `SC03-VB027` · Cảnh 03
- **Người nói:** BÀ HAI
- **Lời:** Hôm nay em đi qua phố Hàng Gai, thấy người ta mặc áo dài ôm eo, đi giày cao gót, trông cũng tân thời lắm. Con gái nhà ai cũng uốn tóc, tô son, đi phố như Tây.
- **Tệp:** `T034_BA_HAI_08fabb77e9fc.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhanh, ngọt sắc; không the thé.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T035`
- **Beat:** `SC03-VB028` · Cảnh 03
- **Người nói:** CHA HUYỀN
- **Lời:** Đàn bà phô trương như thế là mất thể thống. Nhà mình không theo cái thói ấy.
- **Tệp:** `T035_CHA_HUYEN_ab535695ae4c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T036`
- **Beat:** `SC03-VB029` · Cảnh 03
- **Người nói:** BÀ HAI
- **Lời:** Em chỉ xem thôi, có dám mặc đâu. Ông yên tâm.
- **Tệp:** `T036_BA_HAI_a96378242b26.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhanh, ngọt sắc; không the thé.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T037`
- **Beat:** `SC03-VB030` · Cảnh 03
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền nhìn ba đôi đũa trên bàn. Đũa của cha chỉ đâu, đũa của bà hai theo đó. Đũa của mẹ luôn dừng giữa chừng, như một câu hỏi không dám đi hết đường. Cô mười sáu tuổi, chưa biết gọi tên điều mình thấy. Cô chỉ biết trong bữa cơm này, ai cũng có chỗ ngồi, trừ câu hỏi của cô.
- **Tệp:** `T037_NGUOI_DAN_546d35dd6c30.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T038`
- **Beat:** `SC03-VB031` · Cảnh 03
- **Người nói:** CHA HUYỀN
- **Lời:** Huyền, con nhớ lấy: đàn bà quý nhất là biết nhường nhịn. Sau này lấy chồng, nhà chồng mới trọng.
- **Tệp:** `T038_CHA_HUYEN_940283b591d0.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T039`
- **Beat:** `SC03-VB032` · Cảnh 03
- **Người nói:** HUYỀN
- **Lời:** Thưa cha, thế đàn ông quý nhất là gì ạ?
- **Tệp:** `T039_HUYEN_c0fb359554a0.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T040`
- **Beat:** `SC03-VB032` · Cảnh 03
- **Người nói:** NGƯỜI DẪN
- **Lời:** Câu hỏi ấy không hỗn. Nó chỉ đòi một nửa còn lại của bài học lễ nghĩa. Mẹ ngẩng lên. Bà hai che miệng. Cha nhìn Huyền như nhìn một lỗi chính tả trong giấy tờ quan Tây vừa khen.
- **Tệp:** `T040_NGUOI_DAN_4591593f90d2.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T041`
- **Beat:** `SC03-VB033` · Cảnh 03
- **Người nói:** CHA HUYỀN
- **Lời:** Ăn đi.
- **Tệp:** `T041_CHA_HUYEN_6f0ac4ef2de3.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T042`
- **Beat:** `SC03-VB033` · Cảnh 03
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cha gắp cho bà hai miếng ngon. Bà hai gắp thịt cho Huyền. Mẹ đưa đũa lên rồi rút về, gắp rau cho mình. Lễ giáo nhà ông phán rất công bằng: ai cũng phải nhường, trừ người ngồi đầu bàn. Bữa cơm tan, bà hai theo cha vào phòng trong, cửa khép trước mặt Huyền. Ngoài cổng vọng nhạc khiêu vũ và tiếng giày trên phố. Huyền đứng giữa sân tối, nhìn phòng trong đã khép, rồi nhìn cổng ngoài. Trong nhà dạy cô nhường nhịn; ngoài phố, Hà Nội đang dạy đàn bà bước ra ánh sáng.
- **Tệp:** `T042_NGUOI_DAN_de1aa9a8c4b8.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài lễ giáo → cửa phòng trong khép; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 04 — Đôi giày đầu tiên · T043–T068

### `T043`
- **Beat:** `SC04-VB034` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ba năm sau, Huyền mười chín tuổi và nói dối lần đầu tiên. Không phải vì một người đàn ông. Vì một đôi giày cao gót. Người yêu còn giấu được, chứ giày cao gót đi tới đâu, nó gõ cộp cộp báo cáo vị trí tới đó.
- **Tệp:** `T043_NGUOI_DAN_51be1908d4b1.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T044`
- **Beat:** `SC04-VB035` · Cảnh 04
- **Người nói:** BẠN GÁI
- **Lời:** Đứng nhìn nữa là đôi giày nó tự đi mất đấy. Vào thử đi, Huyền.
- **Tệp:** `T044_BAN_GAI_cedaf9555540.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T045`
- **Beat:** `SC04-VB036` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Cha em mà biết thì chết. Ông bảo đàn bà ra phố phô trương là mất thể thống.
- **Tệp:** `T045_HUYEN_1e7cb09d29b8.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T046`
- **Beat:** `SC04-VB037` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** “Thể thống” là bộ mặt nhà ông phán treo ngoài cổng. Con gái đi giày cao gót thì mất thể thống. Cha lấy hai vợ, mẹ ngồi cuối bàn, bà hai ngồi cạnh cha thì thể thống vẫn còn nguyên.
- **Tệp:** `T046_NGUOI_DAN_1e84a66752d2.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T047`
- **Beat:** `SC04-VB038` · Cảnh 04
- **Người nói:** BẠN GÁI
- **Lời:** Cha mày cấm mày, chứ có cấm bà hai ngắm giày đâu. Vào thử đi. Cùng lắm về nhà mày xách tay, đi như ăn trộm ấy.
- **Tệp:** `T047_BAN_GAI_cf13bebcb86f.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T048`
- **Beat:** `SC04-VB039` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Tiền mừng tuổi em để dành ba năm đấy. Mày đừng cười nếu em đi loạng choạng nhé.
- **Tệp:** `T048_HUYEN_8c15f24ffddb.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T049`
- **Beat:** `SC04-VB040` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trong tiệm may, kéo cắt vải lách cách, phấn may vạch lên lụa hồng, bạn gái uốn mái tóc đen dài của Huyền thành sóng và chấm son đỏ lên môi cô. Không ai hỏi cha cô có cho phép không. Lần đầu tiên, cơ thể Huyền không bị đem ra bàn như một món đồ của nhà ông phán; nó chỉ được đo để vừa với chính cô.
- **Tệp:** `T049_NGUOI_DAN_0ea35ce39414.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T050`
- **Beat:** `SC04-VB041` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Trông em có hư không?
- **Tệp:** `T050_HUYEN_8af6fa9346ca.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T051`
- **Beat:** `SC04-VB041` · Cảnh 04
- **Người nói:** BẠN GÁI
- **Lời:** Hư chỗ nào? Chỉ là lần đầu người ta nhìn thấy mày thôi. Đi chậm thôi, giày mới mà mày bước như cha đang đuổi sau lưng.
- **Tệp:** `T051_BAN_GAI_8eabf7a68ecb.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhanh, tinh nghịch; giày cao gót hài thể chất.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T052`
- **Beat:** `SC04-VB042` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Cha chưa đuổi. Giày đuổi trước. Ở nhà hỏi gì cha cũng bảo “ăn đi”. Gương còn chịu nhìn em một lúc.
- **Tệp:** `T052_HUYEN_da601afac0e8.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T053`
- **Beat:** `SC04-VB043` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ra phố, đàn ông ngoái lại. Quý nép sau cột điện, ôm sổ tay nhỏ, bài thơ tám khổ kẹp trang cuối chưa dám đưa. Huyền bước nhanh, vừa thích vừa sợ gặp người quen. Anh đã viết đủ tám khổ về đôi mắt cô, nhưng đến lúc cô đi ngang thì chỉ biết nhìn đôi giày.
- **Tệp:** `T053_NGUOI_DAN_58593b16d0b7.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T054`
- **Beat:** `SC04-VB044` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trước cổng nhà, Huyền tháo đôi giày cao gót, xách trong tay rồi mới bước vào sân. Nhưng cô không lau son, cũng không thay áo. Cô chỉ đi chậm lại, như người vừa học một cách bước đi mới mà chưa muốn ai trong nhà nghe thấy.
- **Tệp:** `T054_NGUOI_DAN_efadcaac2ab1.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T055`
- **Beat:** `SC04-VB045` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trong phòng khách có một người đàn ông lạ, khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, ôm cuốn sách cũ. Anh ngẩng lên, thấy áo hồng thì vội nhìn xuống sách, làm mất dấu trang.
- **Tệp:** `T055_NGUOI_DAN_1ed1ba5249ea.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T056`
- **Beat:** `SC04-VB046` · Cảnh 04
- **Người nói:** MẸ HUYỀN
- **Lời:** Huyền về rồi à? Đây là Lưu, anh họ xa nhà mình. Anh ấy lên Hà Nội ôn thi, cha con cho ở trọ trong nhà một thời gian, phòng cạnh phòng học.
- **Tệp:** `T056_ME_HUYEN_64f3f609f0b4.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T057`
- **Beat:** `SC04-VB047` · Cảnh 04
- **Người nói:** LƯU
- **Lời:** Cô mới đi phố về, giày mới chắc đau chân. Cô ngồi nghỉ một lát đã.
- **Tệp:** `T057_LUU_b667b4d3bda3.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T058`
- **Beat:** `SC04-VB048` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Anh không hỏi em đi đâu à? Cha em bảo đàn bà tô son, đi giày cao gót là mất thể thống. Anh thấy em có hư không?
- **Tệp:** `T058_HUYEN_eec8698e7a88.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T059`
- **Beat:** `SC04-VB049` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền hỏi như ném một viên đá xuống nước, chỉ để xem mặt nước có nổi sóng không. Cô đã chuẩn bị sẵn một câu nói dối, chỉ chờ có người mắng. Lưu nhìn đôi giày trên tay cô, không nhìn vào áo cô.
- **Tệp:** `T059_NGUOI_DAN_c94d0dc00337.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T060`
- **Beat:** `SC04-VB050` · Cảnh 04
- **Người nói:** LƯU
- **Lời:** Giày mới đi đau chân thật. Còn hư hay không... tôi không biết. Chắc một đôi giày chưa nói được chuyện ấy.
- **Tệp:** `T060_LUU_1dab34af2244.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T061`
- **Beat:** `SC04-VB051` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Mẹ em cũng không nói thế. Hồi em mười sáu tuổi, em hỏi mẹ sao cha có hai vợ, còn mẹ chỉ có một chồng. Mẹ bảo bao giờ lấy chồng khắc rõ.
- **Tệp:** `T061_HUYEN_3bd20c477a84.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T062`
- **Beat:** `SC04-VB052` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Nói xong Huyền giật mình, muốn rút câu hỏi lại như người trẻ lỡ gửi một tin nhắn quá thật. Ai từng hỏi bố mẹ điều rất thật rồi nhận câu “lớn lên khắc rõ” sẽ hiểu. Cô không cần người hùng, chỉ cần một người đừng đổi chủ đề.
- **Tệp:** `T062_NGUOI_DAN_d9b38d6a58a2.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T063`
- **Beat:** `SC04-VB053` · Cảnh 04
- **Người nói:** LƯU
- **Lời:** Cô hỏi cha cô... hay hỏi mẹ cô? Tôi nghe câu sau rõ hơn.
- **Tệp:** `T063_LUU_bc887f658f7d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T064`
- **Beat:** `SC04-VB053` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Em hỏi cả hai. Nhưng mẹ chỉ nghe câu đầu.
- **Tệp:** `T064_HUYEN_4c46811806a0.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T065`
- **Beat:** `SC04-VB054` · Cảnh 04
- **Người nói:** LƯU
- **Lời:** Mẹ cô... chắc có buồn. Buồn mà không được nói thì vẫn là buồn thôi.
- **Tệp:** `T065_LUU_13b0a1d1ece6.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T066`
- **Beat:** `SC04-VB055` · Cảnh 04
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền nhìn Lưu rất lâu, hơi sợ vì anh nghe ra điều cô giấu. Cả phố hôm ấy khen cô đẹp, nhưng chưa ai hỏi mẹ cô có buồn không.
- **Tệp:** `T066_NGUOI_DAN_7aba782151ef.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T067`
- **Beat:** `SC04-VB056` · Cảnh 04
- **Người nói:** HUYỀN
- **Lời:** Thế anh có nghĩ bao giờ lấy chồng, em sẽ rõ không?
- **Tệp:** `T067_HUYEN_f19cc805ac7d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T068`
- **Beat:** `SC04-VB056` · Cảnh 04
- **Người nói:** LƯU
- **Lời:** Tôi không biết hết đâu. Cô hỏi thì tôi cố trả lời. Không biết, tôi nói không biết. Đừng... đừng sợ tôi bảo cô im.
- **Tệp:** `T068_LUU_f11b2b078a2c.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giày → rung động vì được nghe; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 05 — Những câu hỏi kẹp trong sách · T069–T091

### `T069`
- **Beat:** `SC05-VB057` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Anh đọc xong thì xé đi.
- **Tệp:** `T069_HUYEN_9130912f9275.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T070`
- **Beat:** `SC05-VB057` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Cô viết gì mà phải xé?
- **Tệp:** `T070_LUU_9782c92a8974.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T071`
- **Beat:** `SC05-VB057` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Mẹ mà đọc được thì chết em. Anh xé hộ đi.
- **Tệp:** `T071_HUYEN_e81617722b11.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T072`
- **Beat:** `SC05-VB058` · Cảnh 05
- **Người nói:** MẸ HUYỀN
- **Lời:** Huyền, con ở trong ấy à?
- **Tệp:** `T072_ME_HUYEN_9e1cc0ea0bba.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T073`
- **Beat:** `SC05-VB058` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Con trả sách cho anh Lưu thôi mẹ.
- **Tệp:** `T073_HUYEN_fba2586c32bc.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T074`
- **Beat:** `SC05-VB059` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** “Nếu một người đàn bà muốn được thương, nhưng chưa muốn lấy chồng, thế có hư không?”
- **Tệp:** `T074_LUU_31e006c11549.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T075`
- **Beat:** `SC05-VB060` · Cảnh 05
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ai từng gửi một tin nhắn rất thật rồi ngồi nhìn màn hình, sợ người kia đã đọc mà không trả lời, sẽ hiểu mấy giây ấy dài thế nào. Huyền không có điện thoại. Cô chỉ có một mảnh giấy, và một người đàn ông đang đọc nó ngay trước mặt mình.
- **Tệp:** `T075_NGUOI_DAN_f44376a09c09.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T076`
- **Beat:** `SC05-VB061` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Không hư. Muốn có người thương mình, ai chẳng muốn. Chỉ đừng coi nhau như của đem đổi chác... tôi nói thế có vụng không?
- **Tệp:** `T076_LUU_a0e2193992c7.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T077`
- **Beat:** `SC05-VB062` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Thế còn chuyện sau cánh cửa buồng? Người lớn bảo em bao giờ lấy chồng khắc rõ. Nếu chưa lấy chồng mà đã muốn biết, có phải em hư không?
- **Tệp:** `T077_HUYEN_d960223ff036.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T078`
- **Beat:** `SC05-VB063` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Một người chị họ tôi lấy chồng năm mười bảy, về nhà mẹ khóc bảo chẳng ai nói trước điều gì, chỉ dặn phải ngoan. Tôi nghe rồi nhớ mãi. Muốn biết không phải hư. Chuyện ấy... nếu một người không muốn, người kia phải thôi. Tôi chỉ biết đến thế.
- **Tệp:** `T078_LUU_5aafacfc1b2b.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T079`
- **Beat:** `SC05-VB064` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Anh nói nhỏ thôi. Cha em nghe được lại bảo anh dạy hư em.
- **Tệp:** `T079_HUYEN_f76291737acf.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T080`
- **Beat:** `SC05-VB065` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Tôi không... tôi cũng muốn gần cô, nói dối thì hèn. Nhưng cô không muốn thì cứ đóng cửa. Tôi ở ngoài. Tôi không giận đâu — có buồn, nhưng không giận.
- **Tệp:** `T080_LUU_735310af217f.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T081`
- **Beat:** `SC05-VB066` · Cảnh 05
- **Người nói:** NGƯỜI DẪN
- **Lời:** Lưu nói xong tự thấy mình vụng, cúi xuống gấp mảnh giấy làm tư rồi lại mở ra. Huyền nhìn cửa phòng mình. Lần đầu cô nghĩ cánh cửa ấy có thể khép vì cô muốn, không phải vì cha bảo.
- **Tệp:** `T081_NGUOI_DAN_3ef367102226.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T082`
- **Beat:** `SC05-VB067` · Cảnh 05
- **Người nói:** MẸ HUYỀN
- **Lời:** Dạo này con chăm pha trà thế? Khách ở nhà mình cũng lâu rồi, con gái con đứa phải giữ ý một chút.
- **Tệp:** `T082_ME_HUYEN_22506e50bbff.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T083`
- **Beat:** `SC05-VB068` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Con pha thử thôi mẹ. Trà này chát lắm, anh Lưu uống được thì uống. Uống hết em pha thêm.
- **Tệp:** `T083_HUYEN_a5ff03cde7d9.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T084`
- **Beat:** `SC05-VB069` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Thôi... khổ cũng phải có chừng mực.
- **Tệp:** `T084_LUU_c789b6a70e25.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T085`
- **Beat:** `SC05-VB069` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Anh Lưu này, nếu cha em gả em cho một người giàu, anh có bảo em cứ lấy đi cho sướng không?
- **Tệp:** `T085_HUYEN_0a538fd932b8.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T086`
- **Beat:** `SC05-VB070` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Cậu Kim có ô tô, có nhà. Tôi nghe cha cô nói mà khó chịu lắm, nói thật. Tôi không có những thứ ấy, cũng không dám hứa thắng được cha cô. Nhưng cô không thương cậu ấy thì đừng nhắm mắt lấy. Tôi nghèo, nhưng không muốn người ta bảo tôi xúi cô bỏ nhà giàu để theo mình.
- **Tệp:** `T086_LUU_3ba0264055aa.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T087`
- **Beat:** `SC05-VB071` · Cảnh 05
- **Người nói:** HUYỀN
- **Lời:** Thế anh có gì?
- **Tệp:** `T087_HUYEN_c13e525e3e59.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T088`
- **Beat:** `SC05-VB071` · Cảnh 05
- **Người nói:** LƯU
- **Lời:** Có ít tiền dành dụm. Với... tôi thương cô. Không phải cái nhà này, không phải hồi môn. Cô nói, tôi nghe. Nghe hết.
- **Tệp:** `T088_LUU_5bae5dcf525f.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T089`
- **Beat:** `SC05-VB072` · Cảnh 05
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền chưa biết mình yêu Lưu, hay chỉ quý những buổi trà chát và mảnh giấy kẹp trong sách. Cô chỉ sợ một hôm cha đuổi anh đi, hành lang lại yên như trước.
- **Tệp:** `T089_NGUOI_DAN_e2c209685020.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T090`
- **Beat:** `SC05-VB073` · Cảnh 05
- **Người nói:** CHA HUYỀN
- **Lời:** Cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng. Huyền chuẩn bị áo xống cho tử tế, đừng làm mất thể thống nhà này.
- **Tệp:** `T090_CHA_HUYEN_65970dfe1259.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T091`
- **Beat:** `SC05-VB074` · Cảnh 05
- **Người nói:** MẸ HUYỀN
- **Lời:** Giấy gì đây, Huyền?
- **Tệp:** `T091_ME_HUYEN_f38fadfee977.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài trà → âu lo; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 06 — Cánh cửa Huyền tự mở · T092–T112

### `T092`
- **Beat:** `SC06-VB075` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Ai đấy?
- **Tệp:** `T092_LUU_5ad0ef9deff9.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T093`
- **Beat:** `SC06-VB075` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Em. Mẹ nhặt được mảnh giấy rồi.
- **Tệp:** `T093_HUYEN_ef3e2b089629.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T094`
- **Beat:** `SC06-VB075` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Mưa gõ mái ngói không ngừng. Hành lang tối chỉ còn ánh đèn dầu từ phòng Lưu, đủ thấy Huyền ngoài ngưỡng cửa: giày cao gót cầm tay, chân trần trên gạch lạnh, gấu áo hồng thấm mưa, tóc đen dài vài sợi dính vào má, son phai một nửa. Cô vẫn đẹp đến mức Lưu phải nhìn đi chỗ khác, sợ nhìn lâu sẽ không giữ được lời hứa không bước qua nếu cô không muốn.
- **Tệp:** `T094_NGUOI_DAN_68274fc0d501.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T095`
- **Beat:** `SC06-VB076` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Mẹ cô đọc mảnh giấy chưa?
- **Tệp:** `T095_LUU_66e3790c1036.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T096`
- **Beat:** `SC06-VB076` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Em không biết. Cha bảo cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng.
- **Tệp:** `T096_HUYEN_c9e6ba1696be.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T097`
- **Beat:** `SC06-VB077` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Cô về phòng đi. Mẹ cô mà thấy cô ở đây, tôi bị đuổi là một chuyện, cô bị gả ngay là chuyện khác.
- **Tệp:** `T097_LUU_e59cc751456d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T098`
- **Beat:** `SC06-VB078` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Anh bảo nếu em không muốn thì cứ đóng cửa lại. Bây giờ em đang đứng ngoài cửa phòng anh. Anh có đóng lại không?
- **Tệp:** `T098_HUYEN_e0e4947d4a53.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T099`
- **Beat:** `SC06-VB079` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Hai người đứng qua ngưỡng cửa, chỉ một bước chân mà như cả lễ giáo đứng giữa. Huyền kể chuyện cậu Kim, ô tô, cha đã nhận lời người ta, mắt không rời bàn tay Lưu giữ mép cửa. Lưu hỏi mẹ có đọc mảnh giấy không, tai chỉ nghe mưa nhỏ giọt từ gấu áo cô xuống gạch, đều như tiếng tim đang cố tỏ ra bình tĩnh.
- **Tệp:** `T099_NGUOI_DAN_35f347ba0697.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T100`
- **Beat:** `SC06-VB080` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Tôi hỏi cô một câu thôi. Cô tới đây vì sợ bị gả cho Kim, hay vì cô thật sự muốn ở lại?
- **Tệp:** `T100_LUU_a611c69e10a8.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T101`
- **Beat:** `SC06-VB081` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Cả hai. Em sợ bị gả. Nhưng em cũng muốn ở lại. Anh đừng bắt em phải nói cho thật đẹp mới được chọn.
- **Tệp:** `T101_HUYEN_342fd92d3b66.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T102`
- **Beat:** `SC06-VB082` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Người trẻ thường bị hỏi một câu rất oan: “Mày yêu thật hay chỉ đang nổi loạn?” Huyền không phân biệt được. Cô chỉ biết lần đầu tiên trong đời, cánh cửa trước mặt không phải do cha mở, mẹ mở hay lễ giáo mở. Cô tự bước qua.
- **Tệp:** `T102_NGUOI_DAN_0087d2864f5b.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T103`
- **Beat:** `SC06-VB083` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Tay cô lạnh quá.
- **Tệp:** `T103_LUU_920571c43f78.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T104`
- **Beat:** `SC06-VB083` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Anh làm ấm đi.
- **Tệp:** `T104_HUYEN_1c2c3c246982.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T105`
- **Beat:** `SC06-VB083` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Lưu giữ cổ tay Huyền như giữ một trang sách mỏng sợ gió thổi rách, ngón tay chạm chỗ mạch đập nhanh. Hơi ấm tay anh đối lập cái lạnh mưa trên da cô. Ánh đèn dầu hắt qua áo hồng mỏng thấm hơi mưa, chạy trên cổ, bờ vai vừa lộ khi tóc đen dài trượt xuống một bên, ôm đường cong từ eo thon xuống hông và tà áo ướt dính nhẹ vào đùi khi cô bước thêm nửa bước. Son phai một nửa, hơi thở nóng và gần. Lưu nhìn Huyền như quyển sách không dám mở, cũng chẳng muốn đóng: mở sợ rách những trang đầu đời cô, đóng thì cả đời không biết trong ấy viết gì.
- **Tệp:** `T105_NGUOI_DAN_b87fb4e9b8ce.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T106`
- **Beat:** `SC06-VB084` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền biết anh đang nhìn. Lần đầu cô không cúi đầu, không kéo tà áo che lại, không xin lỗi vì mình đẹp. Cô đứng trong vệt sáng đèn dầu, đỏ mặt xấu hổ nhưng vẫn bước gần hơn, để mùi tóc ướt mưa, son phai và trà nguội quyện vào nhau. Trán cô chạm cằm Lưu; tay cô đặt lên ngực áo the đen nghe tim anh đập mạnh. Tay Lưu trượt từ cổ tay xuống eo, dừng trên lớp áo mỏng, cảm hơi ấm thân thể cô qua vải ướt. Ngón tay anh run, định rút về. Huyền giữ tay anh lại.
- **Tệp:** `T106_NGUOI_DAN_8c4f1567835f.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T107`
- **Beat:** `SC06-VB085` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Anh đừng nhìn em như nhìn một quyển sách nữa. Em không phải sách. Em đang ở đây.
- **Tệp:** `T107_HUYEN_c3ff852d86db.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T108`
- **Beat:** `SC06-VB086` · Cảnh 06
- **Người nói:** LƯU
- **Lời:** Được không?
- **Tệp:** `T108_LUU_9d3376be1690.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T109`
- **Beat:** `SC06-VB086` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Em biết anh sẽ hỏi câu ấy nên em mới dám ở lại.
- **Tệp:** `T109_HUYEN_83e4923a8543.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T110`
- **Beat:** `SC06-VB087` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đèn dầu nghiêng theo hơi thở, bóng Huyền lớn hơn người thật trên vách: tóc dài xõa lưng, đường cong eo thon trong vòng tay Lưu, tà áo hồng mỏng bay nhẹ rồi yên. Mưa lớn hơn, che tiếng thở không còn đều, để cả nhà ông phán không nghe thấy một cô gái lần đầu được nhìn như đàn bà và tự chọn người đàn ông nhìn mình như thế. Đèn cháy thấp, bóng hai người nhập làm một. Trong nhật ký, chỗ ấy Huyền bỏ trống, không phải vì xấu hổ, mà vì có điều thuộc về riêng cô, chưa muốn ai đọc, kể cả người đang kể chuyện này.
- **Tệp:** `T110_NGUOI_DAN_0253a6af2c2f.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T111`
- **Beat:** `SC06-VB088` · Cảnh 06
- **Người nói:** NGƯỜI DẪN
- **Lời:** Sáng hôm sau mưa tạnh. Nắng lên vai Huyền, mái tóc rối, vệt son đỏ còn trên cổ áo the đen của Lưu. Huyền soi gương: son phai, tóc chưa chải, nhưng cô không thấy người đàn bà hư như cha dọa. Cô không muốn quay lại làm cô gái cúi đầu nghe “ăn đi”.
- **Tệp:** `T111_NGUOI_DAN_e3d9bc0069d3.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T112`
- **Beat:** `SC06-VB089` · Cảnh 06
- **Người nói:** HUYỀN
- **Lời:** Anh Lưu này, đêm qua... em không quay lại như trước được nữa. Anh đừng để em một mình nghĩ cách. Mình tính với nhau, trước khi nhà em biết.
- **Tệp:** `T112_HUYEN_5932b9fc6290.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 07 — Giấu giếm và bàn trốn · T113–T132

### `T113`
- **Beat:** `SC07-VB090` · Cảnh 07
- **Người nói:** MẸ HUYỀN
- **Lời:** Giấy của con đây.
- **Tệp:** `T113_ME_HUYEN_26c84167f2d8.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T114`
- **Beat:** `SC07-VB090` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Mẹ không đọc à?
- **Tệp:** `T114_HUYEN_cf41482f4adb.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T115`
- **Beat:** `SC07-VB090` · Cảnh 07
- **Người nói:** MẸ HUYỀN
- **Lời:** Mẹ không đọc. Nhưng cuối tuần nhà cậu Kim sang, cha con đã nhận lời người ta rồi. Con đừng làm mẹ khó xử.
- **Tệp:** `T115_ME_HUYEN_1007c39541f3.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T116`
- **Beat:** `SC07-VB091` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Mẹ ơi, nếu con không thương cậu Kim thì sao?
- **Tệp:** `T116_HUYEN_d906ffd3fa2b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T117`
- **Beat:** `SC07-VB091` · Cảnh 07
- **Người nói:** MẸ HUYỀN
- **Lời:** Bao giờ lấy chồng khắc rõ, con ạ.
- **Tệp:** `T117_ME_HUYEN_5bdedc71288e.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T118`
- **Beat:** `SC07-VB092` · Cảnh 07
- **Người nói:** NGƯỜI DẪN
- **Lời:** Mẹ Huyền không ác. Bà trả lại mảnh giấy chưa đọc, nhưng không trả quyền chọn chồng. “Bao giờ lấy chồng khắc rõ” là cách bà tránh nhìn thẳng vào câu hỏi của con gái, như năm mười sáu tuổi bà cũng từng tránh câu hỏi của chính mình.
- **Tệp:** `T118_NGUOI_DAN_8c6a0f226a6d.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T119`
- **Beat:** `SC07-VB093` · Cảnh 07
- **Người nói:** MẸ HUYỀN
- **Lời:** Sách gì mà con đọc mãi một trang, mặt đỏ cả lên thế? Đưa mẹ xem nào.
- **Tệp:** `T119_ME_HUYEN_2380c000ce71.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T120`
- **Beat:** `SC07-VB094` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Dạ, trang này khó ạ. Con đọc mãi chưa hiểu. Mẹ đừng lo, con tự đọc được.
- **Tệp:** `T120_HUYEN_820837a2eec1.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T121`
- **Beat:** `SC07-VB095` · Cảnh 07
- **Người nói:** NGƯỜI DẪN
- **Lời:** Mẹ nhìn sách, rồi cổ áo the đen của Lưu, nơi vệt son đỏ đêm mưa vẫn còn như dấu tay không phai. Huyền đưa tách trà, ngón tay chạm tay anh lâu hơn cần thiết; Lưu kéo cổ áo, mặt đỏ tận tai. Yêu lén thời nay là giấu story, tắt định vị, đổi tên người yêu thành “anh họ”. Huyền có anh họ thật, chỉ tiếc anh họ ấy để son của cô trên cổ áo. Lễ giáo canh con gái rất kỹ, nhưng quên dạy đàn ông giặt áo.
- **Tệp:** `T121_NGUOI_DAN_0b3c20b38397.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T122`
- **Beat:** `SC07-VB096` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Em đếm rồi. Khăn tay tiền mừng tuổi của em là phần lớn; cộng khoản anh dành dụm riêng thì đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, và ăn được một tháng. Anh giữ tiền của anh, em giữ khăn tay này, thứ Bảy mình góp lại ở ga. Anh dạy học, em may vá. Mình sống được.
- **Tệp:** `T122_HUYEN_eacf0dae13de.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T123`
- **Beat:** `SC07-VB097` · Cảnh 07
- **Người nói:** LƯU
- **Lời:** Tiền của anh ít thế này, người ta lại bảo anh dụ con gái nhà ông phán, ăn theo tiền mừng tuổi của em.
- **Tệp:** `T123_LUU_8632de2ba8a1.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T124`
- **Beat:** `SC07-VB098` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Anh ăn ít một chút là đủ cả hai. Người ta bảo gì mặc người ta.
- **Tệp:** `T124_HUYEN_9300b7788f3a.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T125`
- **Beat:** `SC07-VB099` · Cảnh 07
- **Người nói:** LƯU
- **Lời:** Anh đã tính rồi: thứ Bảy chuyến sớm nhất, vào Nam, anh xin dạy học, em may vá. Anh nghèo thật, không ô tô, không nhà lầu. Có khi cha mẹ từ mặt em. Anh nói hết rồi đấy — em còn muốn đi không?
- **Tệp:** `T125_LUU_34ad40f726a1.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T126`
- **Beat:** `SC07-VB100` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Em sợ nghèo. Sợ đói nữa. Sợ sau này anh nhìn em rồi hối hận. Nhưng ở nhà... mẹ ngồi cuối bàn, gắp rau, rồi lại bảo em lấy chồng khắc rõ. Em không muốn thế. Anh ăn ít một chút, em may vá, mình thử sống xem.
- **Tệp:** `T126_HUYEN_3eb4ebd18066.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T127`
- **Beat:** `SC07-VB101` · Cảnh 07
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền đã đếm tiền, tính phòng, tính cả bữa ăn. Cha cô tính chuyện gả vào nhà giàu, mẹ tính sao cho yên nhà. Chẳng ai hỏi cô muốn sống với ai.
- **Tệp:** `T127_NGUOI_DAN_6182784c05bd.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T128`
- **Beat:** `SC07-VB102` · Cảnh 07
- **Người nói:** LƯU
- **Lời:** Thứ Bảy nhé. Chuyến sớm nhất, anh đã hỏi giờ tàu rồi. Anh ra ga trước, tiền của anh giữ chỗ; em mang khăn tay tới góp phần còn lại. Ít áo thôi. Đôi giày kia... để lại đi, chạy không kịp.
- **Tệp:** `T128_LUU_eb72b16fccde.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T129`
- **Beat:** `SC07-VB103` · Cảnh 07
- **Người nói:** HUYỀN
- **Lời:** Em mang theo chứ. Đôi giày ấy là thứ đầu tiên em tự chọn. Anh không được bỏ nó lại.
- **Tệp:** `T129_HUYEN_cb9650ae57a6.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T130`
- **Beat:** `SC07-VB104` · Cảnh 07
- **Người nói:** NGƯỜI DẪN
- **Lời:** Hai vé tàu, một gian phòng nhỏ, một tháng ăn ít, một đôi giày không nỡ bỏ lại. Họ chỉ còn chờ qua thứ Năm, thứ Sáu. Nhưng cha Huyền đã chọn ngày trước họ.
- **Tệp:** `T130_NGUOI_DAN_4f0862c04e84.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T131`
- **Beat:** `SC07-VB105` · Cảnh 07
- **Người nói:** CHA HUYỀN
- **Lời:** Cuối tháng này, con về làm dâu nhà cậu Kim. Việc đã định rồi, không bàn nữa.
- **Tệp:** `T131_CHA_HUYEN_b5aedba64438.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T132`
- **Beat:** `SC07-VB106` · Cảnh 07
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đũa Huyền rơi xuống bàn. Mẹ cúi xuống, bà hai che miệng. Ngoài hành lang, Lưu nhặt mảnh giấy “Thứ Bảy”, gấp lại rồi đứng yên. Anh muốn bước vào nói một câu, lại sợ người ta bảo kẻ ở trọ nghèo dụ dỗ con gái chủ nhà. Câu ấy nghẹn lại.
- **Tệp:** `T132_NGUOI_DAN_ebf6ff09da58.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài giấu giếm → cửa nhà đóng; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 08 — Thứ Bảy không đến · T133–T155

### `T133`
- **Beat:** `SC08-VB107` · Cảnh 08
- **Người nói:** HUYỀN
- **Lời:** Con không lấy cậu Kim.
- **Tệp:** `T133_HUYEN_bfb2ccc1f80a.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T134`
- **Beat:** `SC08-VB107` · Cảnh 08
- **Người nói:** CHA HUYỀN
- **Lời:** Mày nói lại xem?
- **Tệp:** `T134_CHA_HUYEN_bf9bbfa956fa.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T135`
- **Beat:** `SC08-VB107` · Cảnh 08
- **Người nói:** HUYỀN
- **Lời:** Con không thương cậu ấy. Cha chưa hỏi con một câu nào, sao cha đã nhận lời người ta?
- **Tệp:** `T135_HUYEN_c60cf4c8d3c1.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T136`
- **Beat:** `SC08-VB108` · Cảnh 08
- **Người nói:** CHA HUYỀN
- **Lời:** Con gái nhà này không cần thương trước. Lấy chồng rồi khắc thương. Nhà cậu Kim là tham tá, có ô tô, có của ăn của để. Mày định làm mất thể thống nhà này đến bao giờ?
- **Tệp:** `T136_CHA_HUYEN_d7e70987384d.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T137`
- **Beat:** `SC08-VB109` · Cảnh 08
- **Người nói:** BÀ HAI
- **Lời:** Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.
- **Tệp:** `T137_BA_HAI_df7f1c1b6192.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhanh, ngọt sắc; không the thé.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T138`
- **Beat:** `SC08-VB110` · Cảnh 08
- **Người nói:** HUYỀN
- **Lời:** Dì... dì thích nhà giàu thì dì... Con không nói nữa. Con chỉ xin cha mẹ hỏi con một câu thôi. Con có muốn không? Sao không ai hỏi con?
- **Tệp:** `T138_HUYEN_2d81071e1269.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T139`
- **Beat:** `SC08-VB111` · Cảnh 08
- **Người nói:** CHA HUYỀN
- **Lời:** Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.
- **Tệp:** `T139_CHA_HUYEN_8bb42832b18e.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T140`
- **Beat:** `SC08-VB112` · Cảnh 08
- **Người nói:** CHA HUYỀN
- **Lời:** Còn cậu Lưu, nhà tôi không tiện giữ khách nữa. Sáng mai cậu thu xếp đi nơi khác ôn thi.
- **Tệp:** `T140_CHA_HUYEN_ec3538c2398c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T141`
- **Beat:** `SC08-VB113` · Cảnh 08
- **Người nói:** HUYỀN
- **Lời:** Cha đuổi anh ấy vì anh ấy nghèo phải không? Anh ấy chỉ... anh ấy chịu nghe con nói thôi mà.
- **Tệp:** `T141_HUYEN_ba152f42f3eb.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T142`
- **Beat:** `SC08-VB114` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền chỉ nói được một câu: “Con không lấy.” Mẹ cô cúi xuống chén cơm. Bà chưa từng được nói câu ấy với ai.
- **Tệp:** `T142_NGUOI_DAN_da991f635ea0.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T143`
- **Beat:** `SC08-VB115` · Cảnh 08
- **Người nói:** HUYỀN
- **Lời:** Mẹ ơi, con xin mẹ một lần thôi. Mẹ đưa mảnh giấy này cho anh Lưu. Mẹ không đọc cũng được. Mẹ chỉ đưa thôi.
- **Tệp:** `T143_HUYEN_e700b498c07a.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T144`
- **Beat:** `SC08-VB116` · Cảnh 08
- **Người nói:** MẸ HUYỀN
- **Lời:** Sáng mai mẹ đưa. Đêm nay cha con còn thức. Con ngủ đi, đừng làm mẹ khó xử nữa.
- **Tệp:** `T144_ME_HUYEN_a94c481da48c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T145`
- **Beat:** `SC08-VB117` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền ngồi bên cánh cửa gỗ lạnh, ôm khăn tay tiền. Mưa gõ mái ngói, nhưng phòng đối diện không còn tiếng lật sách. Lá thư đến muộn không vì người viết chậm, mà vì người cầm thư sợ: mẹ sợ cha, sợ mất thể thống, sợ con khổ, sợ điều mình không dám làm năm mười sáu tuổi. Bà giữ giấy trong tay áo suốt đêm, tự nhủ sáng mai đưa cũng chưa muộn.
- **Tệp:** `T145_NGUOI_DAN_e4c372fd6387.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T146`
- **Beat:** `SC08-VB118` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cùng đêm ấy, trong phòng trọ gần ga, đèn dầu cháy cạn bên sách sờn gáy. Chiều tối Lưu đã quay lại cổng nhà ông phán; cổng đóng, người gác bảo nhà có việc cưới xin, khách trọ cũ không được vào. Bạn trọ báo nhà Kim đã đưa sính lễ, Huyền bị nhốt, áo cưới đã đặt may. Lưu nhớ tiếng cô cười, khăn tay tiền cô vẫn giữ, câu “cả hai, nếu anh ăn ít”, vệt son trên cổ áo mình. Anh không có tiền chuộc, không quen ai mở được cổng ấy, quê xa, chỗ trọ học vừa bị đuổi.
- **Tệp:** `T146_NGUOI_DAN_b73647cd8403.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T147`
- **Beat:** `SC08-VB119` · Cảnh 08
- **Người nói:** LƯU
- **Lời:** Cô ấy có nhắn gì không?
- **Tệp:** `T147_LUU_db76004db8d5.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nói nhỏ vừa, ngập ngừng/sửa lời; hài khô ở trà.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T148`
- **Beat:** `SC08-VB119` · Cảnh 08
- **Người nói:** BẠN TRỌ
- **Lời:** Không. Cổng nhà ông phán đóng từ tối, có người canh. Sính lễ đưa rồi, người ta bảo cuối tháng cưới. Anh đừng quay lại cổng nữa, họ đuổi đấy.
- **Tệp:** `T148_BAN_TRO_a7e87ea70ed8.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Lo lắng, thực tế.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T149`
- **Beat:** `SC08-VB120` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Lưu nhìn mảnh giấy “Thứ Bảy” trong sách, đếm tiền dành dụm của mình, rồi nhìn chỗ Huyền sẽ đặt khăn tay tiền. Bạn trọ bảo sang nhờ thầy cũ nói một câu. Lưu lắc đầu: người ta sẽ bảo kẻ ở trọ nghèo dụ con gái ông phán bỏ nhà, anh không muốn Huyền mang tiếng vì mình. Anh biết cô bị nhốt, bị ép cưới, không phải đổi ý. Thứ Bảy chưa tới, nhưng sính lễ đã đưa, cổng có người canh, thư không tới. Lưu mở cuốn sổ, nhìn địa chỉ nhà thầy cũ đã ghi từ ngày mới lên Hà Nội. Anh gấp sổ lại. Chuyện học hành, anh từng dám xin thầy giúp. Chuyện này, anh không dám. Anh ngồi nghe còi tàu xa, không nghĩ ra nếu không trốn được thì học tiếp để làm gì.
- **Tệp:** `T149_NGUOI_DAN_90f01a7b575c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T150`
- **Beat:** `SC08-VB121` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đừng lãng mạn hóa sự ra đi của một người trẻ. Không phải một lá thư muộn giết Lưu, cũng không phải Huyền im lặng đồng ý. Anh bị đuổi, cổng có người canh, sính lễ chạy trước thứ Bảy, tiền và quan hệ đều không có, quê xa, chỗ trọ học và kỳ thi sụp xuống, thư bị giữ trong tay áo mẹ Huyền. Tự trọng lại khiến anh không chịu gõ cửa nhà thầy cũ xin giúp. Nếu thư đến kịp, nếu anh chịu xin một người giữ mình lại một đêm, có lẽ đã khác.
- **Tệp:** `T150_NGUOI_DAN_50687ca89855.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T151`
- **Beat:** `SC08-VB122` · Cảnh 08
- **Người nói:** MẸ HUYỀN
- **Lời:** Tôi đến muộn mất rồi.
- **Tệp:** `T151_ME_HUYEN_49265076a9c2.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T152`
- **Beat:** `SC08-VB122` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Phòng trọ vẫn mùi dầu đèn, sách mở trang cũ như anh chỉ vừa bước ra ngoài. Mẹ đặt mảnh giấy Huyền lên bàn cạnh sách, vẫn gấp nguyên chưa ai bóc: “Đêm nay. Ga tàu. Em sẽ tới. Anh đừng đi một mình.” Rồi bà cầm cuốn sách sờn gáy của Lưu lên, mảnh giấy hẹn “Thứ Bảy” vẫn kẹp giữa những trang sách, mang về nhà ông phán. Chỉ chậm một đêm. Đời người đôi khi chỉ chậm một đêm là không còn đường quay lại.
- **Tệp:** `T152_NGUOI_DAN_32c73371e9fc.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T153`
- **Beat:** `SC08-VB123` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Về nhà, mẹ đặt cuốn sách sờn gáy của Lưu vào tay Huyền, mảnh giấy “Thứ Bảy” vẫn nằm giữa trang. Trong phòng khách, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi. Hoa cưới ngọt đến ngạt. Huyền ôm sách, mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận. Người ta đo áo cho cô, không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.
- **Tệp:** `T153_NGUOI_DAN_4999c54df404.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T154`
- **Beat:** `SC08-VB124` · Cảnh 08
- **Người nói:** CHA HUYỀN
- **Lời:** Khóc xong rồi thì chuẩn bị cưới. Nhà người ta không chờ được đâu. Đừng làm mất thể thống nữa.
- **Tệp:** `T154_CHA_HUYEN_d1340f960df9.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T155`
- **Beat:** `SC08-VB125` · Cảnh 08
- **Người nói:** NGƯỜI DẪN
- **Lời:** Thứ Bảy không đến. Hai vé tàu không ai mua. Giày cao gót Huyền không nỡ bỏ nằm góc phòng cạnh khăn tay tiền buộc chặt. Đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống, chỉ thiếu một điều: cô dâu có muốn lấy chồng không. Huyền không khóc nữa. Im lặng của cô đáng sợ hơn tiếng khóc.
- **Tệp:** `T155_NGUOI_DAN_7aead1016a2a.wav`
- **Pause sau T:** 2,5 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phản kháng nghẹn → im lặng tang tóc; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 09 — Đám cưới không chú rể · T156–T181

### `T156`
- **Beat:** `SC09-VB126` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Em cười lên. Người ta đang nhìn vợ anh đấy.
- **Tệp:** `T156_KIM_75c87a9bd90d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T157`
- **Beat:** `SC09-VB126` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Họ nhìn em... hay nhìn cái áo, cái nhẫn anh vừa khoe? Em cười không nổi.
- **Tệp:** `T157_HUYEN_a72b4715c8c6.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T158`
- **Beat:** `SC09-VB127` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Khách cười, tưởng cô dâu đùa. Huyền cũng cười gượng, tay nắm chặt chiếc nhẫn rộng. Kim vẫn giữ cổ tay cô, quay sang nâng ly với khách. Áo gấm đỏ, tóc xõa, cả phòng nhìn cô; cô chỉ muốn ngồi xuống đâu đó khuất mắt.
- **Tệp:** `T158_NGUOI_DAN_55c5c80fd618.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T159`
- **Beat:** `SC09-VB128` · Cảnh 09
- **Người nói:** KHÁCH
- **Lời:** Đẹp đôi quá! Cô dâu xinh, chú rể tham tá, có ô tô riêng, nhà riêng, răng vàng sáng cả bàn tiệc. Ông phán gả con vào chỗ tử tế rồi.
- **Tệp:** `T159_KHACH_df3763737f01.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Rộn ràng bề mặt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T160`
- **Beat:** `SC09-VB129` · Cảnh 09
- **Người nói:** CHA HUYỀN
- **Lời:** Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.
- **Tệp:** `T160_CHA_HUYEN_8e5cba11e145.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Ngắn, phán quyết; đập bàn bằng nhịp, không gào mọi câu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T161`
- **Beat:** `SC09-VB130` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cha Huyền đã xem kỹ chức, xe và nhà của Kim. Ông chỉ không hỏi con gái mình một câu: con có muốn không?
- **Tệp:** `T161_NGUOI_DAN_2c364bb1af14.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T162`
- **Beat:** `SC09-VB131` · Cảnh 09
- **Người nói:** MẸ HUYỀN
- **Lời:** Nắm tay lại kẻo nhẫn rơi con ạ. Về nhà chồng, cái gì không vừa cũng phải nhẫn nhịn cho vừa.
- **Tệp:** `T162_ME_HUYEN_083df6cf3960.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T163`
- **Beat:** `SC09-VB132` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Mẹ ơi, ngày cưới cha, mẹ có cười không?
- **Tệp:** `T163_HUYEN_522693ba499a.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T164`
- **Beat:** `SC09-VB132` · Cảnh 09
- **Người nói:** MẸ HUYỀN
- **Lời:** Mẹ không nhớ nữa. Lâu quá rồi.
- **Tệp:** `T164_ME_HUYEN_c1a3db891431.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhỏ, nén, câu cụt; khóc sau cửa không sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T165`
- **Beat:** `SC09-VB133` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Người ta đã đo áo gấm, sính lễ và thể thống. Chỉ chiếc nhẫn trên tay Huyền là không ai đo cho vừa. Một sơ suất nhỏ trong cuộc hôn nhân được tính toán rất kỹ.
- **Tệp:** `T165_NGUOI_DAN_310469bb693e.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T166`
- **Beat:** `SC09-VB134` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Vợ tôi là người đẹp nhất Hà Nội đấy. Tân thời, biết giao thiệp, đi đâu cũng nở mặt chồng. Sau này các ông cứ nhìn vợ tôi mà biết nhà tôi ra sao.
- **Tệp:** `T166_KIM_a0c58c4f2e32.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T167`
- **Beat:** `SC09-VB135` · Cảnh 09
- **Người nói:** KHÁCH
- **Lời:** Mang đi đâu cũng thắng! Cậu Kim chọn vợ khéo thật.
- **Tệp:** `T167_KHACH_cab8e97a130e.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Rộn ràng bề mặt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T168`
- **Beat:** `SC09-VB135` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Anh Kim này, anh biết em thích gì không?
- **Tệp:** `T168_HUYEN_0b1a1b5a3b67.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T169`
- **Beat:** `SC09-VB136` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Em thích làm đẹp chứ gì. Sáng uốn tóc, chiều thử áo, tối tiếp khách. Vợ tham tá phải ra dáng phu nhân, thế là sướng nhất rồi còn gì.
- **Tệp:** `T169_KIM_6fc153ffb062.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T170`
- **Beat:** `SC09-VB137` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Kim biết áo nào làm vợ đẹp, cười sao khách vui. Cô thích gì, anh chưa hỏi.
- **Tệp:** `T170_NGUOI_DAN_50a04bc52e1e.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T171`
- **Beat:** `SC09-VB138` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đêm tân hôn, Huyền tháo trang sức trước gương. Đáy rương mẹ gấp áo trắng thơm mùi long não, đặt cạnh đôi vòng và cái kiềng hồi môn cha mẹ trao ngày cưới. Huyền giấu sách của Lưu và cuốn nhật ký xuống dưới. Kim chưa từng nhìn thấy mấy thứ ấy.
- **Tệp:** `T171_NGUOI_DAN_2709dda4f60e.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T172`
- **Beat:** `SC09-VB139` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Sao em tháo nhẫn ra rồi? Mai họ hàng sang chơi, em đeo vào cho người ta thấy. Vợ anh mà tay không, người ta lại tưởng nhà anh keo kiệt.
- **Tệp:** `T172_KIM_9b95a7da7c89.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T173`
- **Beat:** `SC09-VB140` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Nhẫn rộng lắm. Em đeo vào cứ sợ rơi.
- **Tệp:** `T173_HUYEN_70ceba9016d9.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T174`
- **Beat:** `SC09-VB140` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Rộng thì mai anh bảo thợ sửa. Còn đêm nay... anh không động vào em đâu. Em đừng sợ.
- **Tệp:** `T174_KIM_3a61e6e95f13.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T175`
- **Beat:** `SC09-VB141` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Anh... tôn trọng em à?
- **Tệp:** `T175_HUYEN_3836ff546952.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T176`
- **Beat:** `SC09-VB141` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Bác sĩ dặn anh phải kiêng một thời gian. Anh đang chữa bệnh phong tình. Đàn ông bây giờ mắc bệnh ấy là chuyện thường, người ta còn năm lần bảy lượt. Anh thế này là ngoan lắm rồi, mợ biết chưa?
- **Tệp:** `T176_KIM_f9623454e0e0.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T177`
- **Beat:** `SC09-VB142` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cha Huyền duyệt kỹ chức, xe và nhà của Kim, chỉ quên sức khỏe chú rể. Kim tự hào vì bác sĩ dặn kiêng thì kiêng. Trong đầu anh, đàn ông mắc bệnh mà chịu nghe lời bác sĩ đã là người chồng có đạo đức. Huyền lấy chồng mới biết đạo đức cũng có loại cần đơn thuốc.
- **Tệp:** `T177_NGUOI_DAN_47aa92ed01d9.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T178`
- **Beat:** `SC09-VB143` · Cảnh 09
- **Người nói:** KIM
- **Lời:** Nhưng anh nhớ vợ anh lắm. Kiêng thì kiêng, ôm một lát chắc không sao.
- **Tệp:** `T178_KIM_7344f5c1d322.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T179`
- **Beat:** `SC09-VB144` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Rồi đêm nào cũng thế. Kim ôm Huyền, khêu dậy ham muốn của vợ, nhớ bác sĩ dặn kiêng bệnh phong tình, rồi quay lưng ngáy. Huyền vừa ghê mùi rượu, bệnh tật, vừa xấu hổ vì cơ thể vẫn muốn được ôm tiếp. Cô không xấu hổ vì ham muốn, mà vì nó bị người mình không yêu đánh thức rồi bỏ mặc giữa chừng, như món đồ hứng lên nghịch một lát rồi chán. Lễ giáo dạy cô khao khát là hư. Nằm nghe chồng ngáy, cô tự hỏi: vậy kẻ khêu dậy nó rồi bỏ mặc sao lại là chồng tử tế?
- **Tệp:** `T179_NGUOI_DAN_86f36ea649d9.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T180`
- **Beat:** `SC09-VB145` · Cảnh 09
- **Người nói:** HUYỀN
- **Lời:** Anh Kim, nếu em không đẹp nữa, anh còn cưới em không?
- **Tệp:** `T180_HUYEN_f5c0c099f1f5.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T181`
- **Beat:** `SC09-VB145` · Cảnh 09
- **Người nói:** NGƯỜI DẪN
- **Lời:** Không ai trả lời Huyền. Mấy hôm sau cô đau đầu, bỏ cơm. Kim sai nấu cháo hành, tự bưng lên, đắp chăn vụng đến che cả mặt; Huyền bật cười, lòng mềm đi một lúc. Sáng sau anh lại giao việc: tối tiếp khách quan trọng, mặc áo ôm eo, cười nhiều, người này gật đầu thì mối làm ăn thành. Cô không biết nên nhớ bát cháo hay câu dặn ấy. Vị khách sắp tới là Tân.
- **Tệp:** `T181_NGUOI_DAN_c34185aea7a4.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài cưới trưởng giả → phòng ngủ lạnh; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 10 — Tiếp đãi mặn mà hơn nữa · T182–T211

### `T182`
- **Beat:** `SC10-VB146` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, nhà ở Hà Nội hai mươi nóc cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. Người sung sướng nhất đời đấy.
- **Tệp:** `T182_KIM_66992fe58cca.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T183`
- **Beat:** `SC10-VB147` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên phải tự tìm việc vui thôi. Chị nhà hôm nay đẹp hơn cả trường đua này.
- **Tệp:** `T183_TAN_f216560b7c78.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T184`
- **Beat:** `SC10-VB148` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Anh Tân nói thế, chồng em lại tưởng anh đang khen ngựa của anh ấy.
- **Tệp:** `T184_HUYEN_0282e8f31c37.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T185`
- **Beat:** `SC10-VB149` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền nghe kỹ một mục trong lời giới thiệu: Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sống một mình hưởng lạc thú. Kim gọi thế là sung sướng. Huyền, người bị chồng khêu dậy rồi bỏ mặc mỗi đêm, nghe khác hẳn.
- **Tệp:** `T185_NGUOI_DAN_a5396f208224.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T186`
- **Beat:** `SC10-VB150` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Ngồi nhờ xe anh Tân mà về đến nhà mới biết mình còn sống đây.
- **Tệp:** `T186_HUYEN_86c69ce8af52.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T187`
- **Beat:** `SC10-VB151` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Nếu không để đi nhanh thì dùng xe hơi làm gì, thưa chị? Tuy vậy tôi luôn rất cẩn thận. Nhất là khi trên xe có người đẹp.
- **Tệp:** `T187_TAN_b4b14d2ca531.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T188`
- **Beat:** `SC10-VB152` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Anh vào chơi một lát đã. Bạn cũ với nhau, sao lại thế? Huyền, pha chè, lấy thuốc mời anh Tân đi. Tiếp khách cho ra dáng phu nhân vào.
- **Tệp:** `T188_KIM_e135938199e9.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T189`
- **Beat:** `SC10-VB153` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đêm hôm ấy, Kim lại khêu dậy rồi bỏ mặc vợ. Huyền nằm cạnh chồng mà tưởng tượng đó là Tân, xấu hổ vì ý nghĩ ấy, nhưng không xua nó đi được.
- **Tệp:** `T189_NGUOI_DAN_ec71812d14ac.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T190`
- **Beat:** `SC10-VB154` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Mình hỏng thật rồi sao?
- **Tệp:** `T190_HUYEN_2e09f292c0e6.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T191`
- **Beat:** `SC10-VB154` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Chủ nhật sau, Kim về quê. Tân đem xe đến đón hai vợ chồng, không biết Kim vắng nhà, bắt gặp Huyền trước tủ gương trong áo cánh mỏng, tóc xõa xuống lưng. Cô biết hắn nhìn, cố tình dềnh dàng vài giây. Ở nhà, Kim chỉ nhìn xem vợ có làm anh nở mặt không. Tân nhìn lâu đến mức cô phải quay đi trước.
- **Tệp:** `T191_NGUOI_DAN_f2b69a9ad67c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T192`
- **Beat:** `SC10-VB155` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Bẩm... thế ra anh Kim không có nhà?
- **Tệp:** `T192_TAN_50f11d93199c.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T193`
- **Beat:** `SC10-VB155` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.
- **Tệp:** `T193_HUYEN_4f0d111f496d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T194`
- **Beat:** `SC10-VB156` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Thôi, chị cho phép... Tôi đi một mình vậy.
- **Tệp:** `T194_TAN_b2e484233655.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T195`
- **Beat:** `SC10-VB156` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Tân đi rồi, Huyền vừa vui vừa xấu hổ. Chiều ấy cô soi gương hai lần, tự mắng mình, rồi lại nhớ ánh mắt hắn ở ngưỡng cửa.
- **Tệp:** `T195_NGUOI_DAN_29a2d16cbb99.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T196`
- **Beat:** `SC10-VB157` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.
- **Tệp:** `T196_KIM_58a607c6a404.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T197`
- **Beat:** `SC10-VB158` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.
- **Tệp:** `T197_HUYEN_585a1f354f3f.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T198`
- **Beat:** `SC10-VB159` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.
- **Tệp:** `T198_KIM_4b53392d1b79.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T199`
- **Beat:** `SC10-VB160` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Em tiếp mặn mà hơn, nhỡ người ta hiểu lầm thì sao?
- **Tệp:** `T199_HUYEN_68febe8e8d4f.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T200`
- **Beat:** `SC10-VB160` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Ai hiểu lầm? Tôi là chồng mợ, tôi còn không hiểu lầm, thiên hạ lấy quyền gì mà hiểu lầm? Đến đâu là việc của mợ. Đừng làm anh mất mặt. Tân là thần tài của nhà này, mối làm ăn của anh nằm trong tay anh ấy. Mợ tiếp cho chu đáo, nhà mình mới phất lên được.
- **Tệp:** `T200_KIM_bdbfee37bb1c.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T201`
- **Beat:** `SC10-VB161` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền cúi mặt, trong bụng nhẹ hẳn. Từ lần sau Tân đến, cô tiếp hắn thân mật hơn, chồng còn khen văn minh. Một buổi, Kim sai người hầu dọn đáy rương lấy chỗ để áo mới; sách sờn gáy của Lưu và cuốn nhật ký bị mang xuống phòng khách, Kim bảo đồ cũ thì bỏ đi. Tân cúi nhặt, không mở một trang, đặt lại vào tay Huyền: “Đồ của chị nhà, giữ lâu thế chắc quý.” Kim cười, tưởng bạn lịch sự. Huyền ôm sách, nhớ mãi hắn không lật trang nào. Tân ra về, không đòi cô cảm ơn, không hẹn gặp riêng.
- **Tệp:** `T201_NGUOI_DAN_281328234e31.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T202`
- **Beat:** `SC10-VB162` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Tốt lắm, thế mới phải. Tu es devenue très femme du monde. Vợ anh giờ ra dáng phu nhân tân thời rồi.
- **Tệp:** `T202_KIM_5abd5e7c3efd.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T203`
- **Beat:** `SC10-VB163` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Chị xét đoán tôi nhầm cả. Tôi chưa lấy vợ nữa vì quan niệm ái tình khác thiên hạ. Mục đích của ái tình không phải hôn sự. Bao nhiêu người say mê nhau, cưới nhau rồi chán nhau. Hôn nhân làm hại ái tình. Thà không lấy nhau, cứ mãi khổ vì nhau, nghĩa là yêu nhau.
- **Tệp:** `T203_TAN_39fca5a52c5e.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T204`
- **Beat:** `SC10-VB164` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Anh nghĩ thế thì còn ai dám yêu anh nữa? Mà hôm ấy... sao anh không mở sách của em?
- **Tệp:** `T204_HUYEN_d1e5efc59ae9.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T205`
- **Beat:** `SC10-VB165` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Vì nó không phải của tôi. Còn lấy vợ... tôi có tiền, gia thế, học thức mà chẳng vui. Cái thiếu là lòng yêu. Người mình muốn yêu lại không được yêu mình. Hiểu nhau đâu dễ như thiên hạ tưởng.
- **Tệp:** `T205_TAN_28aed1f0c510.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T206`
- **Beat:** `SC10-VB166` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Sau buổi ấy Tân đến luôn, mời tiệc luôn. Kim chỉ thấy vợ tiếp bạn thân mật và mối làm ăn đang đẹp dần.
- **Tệp:** `T206_NGUOI_DAN_dfb99b5df993.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T207`
- **Beat:** `SC10-VB167` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Anh Kim này, bà Hội là vợ một người bạn quá cố của tôi, góa chồng mấy năm nay, muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng, hai người đàn bà có bạn đường cho vui, tôi cũng khỏi mang tiếng thị phi.
- **Tệp:** `T207_TAN_f9a1dcbe30d4.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T208`
- **Beat:** `SC10-VB168` · Cảnh 10
- **Người nói:** HUYỀN
- **Lời:** Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.
- **Tệp:** `T208_HUYEN_1d31a986ee3d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T209`
- **Beat:** `SC10-VB169` · Cảnh 10
- **Người nói:** KIM
- **Lời:** Bất tiện cái gì? Ba người đi với nhau, có bà Hội làm chứng, ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới, Âu hóa, mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân, anh nhớ lái cẩn thận, đường Lạng Sơn rừng núi, đừng phóng bạt mạng.
- **Tệp:** `T209_KIM_deb2798ee9de.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T210`
- **Beat:** `SC10-VB170` · Cảnh 10
- **Người nói:** TÂN
- **Lời:** Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến, chị nhà sửa soạn sẵn, mời bà Hội uống chén nước rồi đi ngay. Chiều tối mai đã về Hà Nội rồi.
- **Tệp:** `T210_TAN_46fc36ebb62d.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T211`
- **Beat:** `SC10-VB171` · Cảnh 10
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền cãi một câu cho phải phép, trong bụng sướng mê tơi. Sáng mai ô tô ấy đưa vợ lên Tam Thanh, bà Hội ngủ gật dưới gốc cây, Tân cầm tay cô nói: tôi yêu Huyền mất rồi.
- **Tệp:** `T211_NGUOI_DAN_6945add9257b.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài Âu hóa → nguy hiểm ngọt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng · T212–T222

### `T212`
- **Beat:** `SC11-VB172` · Cảnh 11
- **Người nói:** NGƯỜI DẪN
- **Lời:** Sáng hôm sau, Tân lái xe đưa Huyền và bà Hội đi Tam Thanh. Bà Hội ngủ gật trên xe, tới đồi cỏ lại nằm ngủ dưới gốc cây sau bữa picnic. Có mặt để Kim yên tâm, rồi ngủ để hai người kia được riêng.
- **Tệp:** `T212_NGUOI_DAN_9468e0572df0.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T213`
- **Beat:** `SC11-VB173` · Cảnh 11
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền và Tân đi riêng tới một hòn đá nhìn xuống thung lũng. Hắn cầm tay cô, hôn cô rất lâu. Huyền biết thế là sai với Kim, nhưng vẫn không rút tay lại.
- **Tệp:** `T213_NGUOI_DAN_9406f49af664.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T214`
- **Beat:** `SC11-VB174` · Cảnh 11
- **Người nói:** HUYỀN
- **Lời:** Anh Tân, mình đang làm gì thế này?
- **Tệp:** `T214_HUYEN_bf2b1bcbdafd.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T215`
- **Beat:** `SC11-VB174` · Cảnh 11
- **Người nói:** TÂN
- **Lời:** Làm điều Kim không biết làm với em. Nhìn em như một người đàn bà, và muốn em như một người đàn bà.
- **Tệp:** `T215_TAN_cbd22cb0134d.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T216`
- **Beat:** `SC11-VB175` · Cảnh 11
- **Người nói:** NGƯỜI DẪN
- **Lời:** Sau chuyến Lạng Sơn, ô tô của Tân thành căn phòng kín đáo nhất Hà Nội. Nhiều đêm hắn đỗ bên vệ đường thuộc địa, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, đèn nhỏ xanh mờ, kính phủ hơi nước. Ánh đèn lướt trên cổ Huyền, tóc đen trượt xuống một bên, áo dài mỏng đã nới cổ; son cô lem lên cổ áo vét trắng, vòng tay qua cổ hắn, hơi thở quyện mùi da ghế và cỏ đêm. Chuyện trong xe không còn dừng ở nụ hôn. Huyền biết mình phản bội chồng, cũng biết lần đầu sau Lưu có người muốn cô đến cùng, không khêu dậy rồi quay lưng như Kim.
- **Tệp:** `T216_NGUOI_DAN_822a68a75a2e.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T217`
- **Beat:** `SC11-VB176` · Cảnh 11
- **Người nói:** TÂN
- **Lời:** Ngày mười lăm này, năm giờ sáng, em ra ga Hàng Cỏ. Anh lấy hai vé vào Sài Gòn, từ đó mình sang Pháp. Đeo vòng ngọc anh tặng, anh sẽ nhận ra em giữa sân ga.
- **Tệp:** `T217_TAN_e92c271d42dd.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T218`
- **Beat:** `SC11-VB177` · Cảnh 11
- **Người nói:** HUYỀN
- **Lời:** Anh hứa thật không? Hôm anh trả sách, anh không mở một trang, em tin anh vì thế. Nhưng hứa trong xe tối thì khác.
- **Tệp:** `T218_HUYEN_cb5d34a1fc8a.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T219`
- **Beat:** `SC11-VB178` · Cảnh 11
- **Người nói:** TÂN
- **Lời:** Anh sẽ viết thư, ghi rõ ngày, ga, giờ. Anh đã dặn người quen ở Hải Phòng giữ một phòng đêm mười lăm, xuống tàu có chỗ nghỉ rồi mới tính vé Sài Gòn. Vòng ngọc để anh nhận ra em. Thế đủ thật chưa?
- **Tệp:** `T219_TAN_aba45bfeccd1.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Êm, chậm, chắc; lời hứa nghe thật, ga tránh né.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T220`
- **Beat:** `SC11-VB179` · Cảnh 11
- **Người nói:** NGƯỜI DẪN
- **Lời:** Xe về Hà Nội, Huyền tóc rối, son phai một nửa, tay nắm vòng ngọc lạnh. Cô biết Tân trăng hoa, đã bỏ vợ, nói hôn nhân hại ái tình. Nhưng hắn từng trả sách không mở một trang, nay hứa có ngày, ga, giờ, cả phòng nghỉ ở Hải Phòng. Cô tự nhủ với người khác hắn thế, với mình chắc khác. Tân chưa hỏi cô buồn như Lưu; được giữ bí mật và được muốn đến cùng, cô dễ nhầm với được yêu.
- **Tệp:** `T220_NGUOI_DAN_5df6642efd1c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T221`
- **Beat:** `SC11-VB180` · Cảnh 11
- **Người nói:** KIM
- **Lời:** Ngần ấy việc mà đi chóng nhỉ. Nói chứ có xe cũng tiện thật.
- **Tệp:** `T221_KIM_d9da0e26fab6.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T222`
- **Beat:** `SC11-VB181` · Cảnh 11
- **Người nói:** NGƯỜI DẪN
- **Lời:** Kim không biết chiếc xe ấy vừa đưa vợ mình đi đâu. Anh ta chỉ biết từ hôm ấy, người ta ở quán cà phê bắt đầu nhắc tên Huyền rồi cười. Và anh ta dặn người hầu một câu: thư lạ gửi cho bà, phải trình ông trước.
- **Tệp:** `T222_NGUOI_DAN_6ea30fedae7b.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Picnic nhẹ → xe cánh đồng → hook thư; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 12 — Lá thư trình lên buổi sáng · T223–T241

### `T223`
- **Beat:** `SC12-VB182` · Cảnh 12
- **Người nói:** NGƯỜI HẦU
- **Lời:** Thưa ông, người của ông Tân đưa thư cho bà. Ông dặn thư lạ gửi bà phải trình ông trước, nên con đem lên ngay.
- **Tệp:** `T223_NGUOI_HAU_5c01e4c777be.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhỏ, rõ, sợ chủ.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T224`
- **Beat:** `SC12-VB183` · Cảnh 12
- **Người nói:** NGƯỜI DẪN
- **Lời:** Kim đọc thư lần đầu ngay buổi sáng ấy. Thư Tân ghi ngày mười lăm, năm giờ sáng, ga Hàng Cỏ, hai vé vào Sài Gòn nối chuyến sang Pháp, người quen ở Hải Phòng đã giữ phòng một đêm, dặn Huyền mang áo trắng, nhật ký, đeo vòng ngọc để hắn nhận ra, đừng để Kim biết. Chỉ một lá thư, một người hầu làm đúng lệnh, và người chồng đọc lời hẹn trước khi vợ chạm vào phong bì.
- **Tệp:** `T224_NGUOI_DAN_3dd03ebe20ad.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T225`
- **Beat:** `SC12-VB184` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Anh đọc thư của em à?
- **Tệp:** `T225_HUYEN_cbda8782f7a6.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T226`
- **Beat:** `SC12-VB184` · Cảnh 12
- **Người nói:** KIM
- **Lời:** Thư của Tân hẹn vợ tôi ngày mười lăm ra ga Hàng Cỏ, đeo vòng ngọc để hắn nhận ra. Vòng đâu?
- **Tệp:** `T226_KIM_f0130aa3d55c.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T227`
- **Beat:** `SC12-VB185` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Đây. Em không chối.
- **Tệp:** `T227_HUYEN_55026ed34cd7.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T228`
- **Beat:** `SC12-VB185` · Cảnh 12
- **Người nói:** KIM
- **Lời:** Tôi bảo mợ tiếp bạn tôi cho chu đáo. Tôi không bảo mợ nhận vòng, nhận thư, hẹn ngày bỏ trốn với hắn.
- **Tệp:** `T228_KIM_0c1d29e117b4.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T229`
- **Beat:** `SC12-VB186` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Anh bảo em tiếp anh ấy cho chu đáo... em nghe lời anh, rồi em... không, phần sau là em. Em biết anh Tân không phải người chỉ có mình em. Câu anh ấy nói em là người đầu tiên, em cũng nửa tin nửa không. Vậy mà em vẫn giữ hẹn. Em không đổ hết cho anh được.
- **Tệp:** `T229_HUYEN_a7a50d92dbc0.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T230`
- **Beat:** `SC12-VB187` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Ở nhà, anh chỉ nhìn xem em có làm anh nở mặt không. Anh Tân nhìn em... khác. Em muốn có người muốn em thật. Em cũng giận anh, muốn anh mất mặt một lần xem sao. Rồi em tự bảo ra ga là còn đường đi. Em nói thế thôi, chứ lúc ấy em có hiểu hết mình đâu.
- **Tệp:** `T230_HUYEN_baeb6b2721bc.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T231`
- **Beat:** `SC12-VB188` · Cảnh 12
- **Người nói:** KIM
- **Lời:** Mợ tưởng tôi chỉ giận mất mặt à? Khoe vợ, nịnh Tân vì mối làm ăn, tôi có làm. Nhưng tôi cũng tưởng cưới rồi vợ sẽ ở lại. Đêm mợ đau đầu bỏ cơm, tôi bưng cháo hành lên, đắp chăn vụng che cả mặt, mợ còn cười. Tôi nghĩ nhà này, xe này, tôi kiêng bệnh ngoan thế là đủ tốt rồi. Giờ hắn hẹn mợ ra ga, cả phố cười, mối làm ăn tan. Vợ không thương tôi, tôi còn chịu được. Bị vợ với bạn cùng lừa thì không.
- **Tệp:** `T231_KIM_1431614e2e1e.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T232`
- **Beat:** `SC12-VB189` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Anh giận vì mất em... hay vì người ta sắp cười anh? Đêm em đau đầu, anh bưng cháo lên, em nhớ chứ. Nhưng anh cũng bảo em tiếp anh ấy mặn mà hơn nữa. Anh nói thật đi.
- **Tệp:** `T232_HUYEN_592486ca295e.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T233`
- **Beat:** `SC12-VB190` · Cảnh 12
- **Người nói:** NGƯỜI DẪN
- **Lời:** Kim không nói được. Anh đã mở cửa, bảo vợ tiếp bạn cho chu đáo; Huyền biết Tân trăng hoa vẫn giữ hẹn; Tân trả sách không đọc, hứa có ngày giờ, phòng nghỉ, rồi để cô đeo vòng ngọc tự chịu trận. Không ai vô tội, nhưng tội không chia đều.
- **Tệp:** `T233_NGUOI_DAN_1b49d5997ad4.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T234`
- **Beat:** `SC12-VB191` · Cảnh 12
- **Người nói:** KIM
- **Lời:** Từ hôm nay mợ xuống bếp ở. Áo gấm, trang sức, phòng lầu, tôi thu lại hết. Tôi chưa đuổi mợ đi vì không muốn thiên hạ cười thêm. Nhưng nhà này không còn bà tham tá nữa.
- **Tệp:** `T234_KIM_d008bcf99187.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T235`
- **Beat:** `SC12-VB192` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Nhẫn này từ ngày cưới đã không vừa. Anh giữ mà sửa cho người sau. Nhớ đo kỹ hơn.
- **Tệp:** `T235_HUYEN_f75ffe25805c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T236`
- **Beat:** `SC12-VB193` · Cảnh 12
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trên phòng lầu, Huyền để áo gấm và trang sức cưới riêng một bên, mở đáy rương. Kim bảo rương phải ở lại, xuống bếp thì tay không.
- **Tệp:** `T236_NGUOI_DAN_aee3a23e8518.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T237`
- **Beat:** `SC12-VB194` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Áo trắng mẹ gói, đôi vòng cái kiềng hồi môn của cha mẹ cho em, giày đầu tiên em tự mua, khăn tay tiền mừng tuổi, sách của em trước khi vào nhà anh, nhật ký của em. Anh mua đám cưới, áo gấm, tiếng cười trước khách. Mấy thứ đáy rương này anh chưa từng mua.
- **Tệp:** `T237_HUYEN_e6eb9534b116.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T238`
- **Beat:** `SC12-VB195` · Cảnh 12
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền tháo vòng ngọc, gói cùng số tiền còn lại, đặt vào rương rồi khóa lại. Cô tự kéo rương qua mặt Kim xuống bếp, không nhờ người hầu, không khóc. Trên lầu, Kim cầm lá thư và chiếc nhẫn cưới rộng.
- **Tệp:** `T238_NGUOI_DAN_09d7644f5db5.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T239`
- **Beat:** `SC12-VB196` · Cảnh 12
- **Người nói:** KIM
- **Lời:** Ngày mười lăm mà mợ ra ga thì đừng mong quay lại nhà này nữa.
- **Tệp:** `T239_KIM_97e34fdde19e.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Tự tin, câu lệnh; hài trớ trêu đọc nghiêm túc; đối chất đứt đoạn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T240`
- **Beat:** `SC12-VB197` · Cảnh 12
- **Người nói:** HUYỀN
- **Lời:** Em biết. Vì thế em phải tự quyết mình ra ga để làm gì.
- **Tệp:** `T240_HUYEN_028f8841b4f2.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T241`
- **Beat:** `SC12-VB198` · Cảnh 12
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ngày mười lăm còn ba ngày. Thư đã bị đọc, Huyền đã bị giáng xuống bếp. Cô chưa biết mình sẽ ra ga để đi cùng Tân, hay để hỏi hắn lời hứa ấy đáng giá bao nhiêu.
- **Tệp:** `T241_NGUOI_DAN_8e7597b0d487.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đối chất khô, không punchline; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 13 — Ngày mười lăm và chuyến tàu vào Nam · T242–T247

### `T242`
- **Beat:** `SC13-VB199` · Cảnh 13
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ngày mười lăm, năm giờ sáng, Huyền kéo rương ra ga Hàng Cỏ, vòng ngọc lạnh trên cổ tay. Tân tới muộn, hành lý chất sẵn, chỉ một vé đi Hải Phòng kẹp trong tay. Huyền hỏi: “Vé của em đâu? Phòng ở Hải Phòng anh nói giữ cho hai đứa mà?” Hắn tránh mắt cô: “Anh đi trước thu xếp. Em về tạm nhà Kim ít hôm.” Cô nhắc thư hắn viết hai vé, ngày, ga, giờ rõ ràng. Tân cười gượng, nói say tình nên hứa bừa, hôn nhân làm hại ái tình, hắn lúc nào cũng có dăm bảy nhân tình. Rồi hắn đặt hai nhẫn kim cương lên bàn, nhẹ như trả tiền một bữa ăn.
- **Tệp:** `T242_NGUOI_DAN_7b9e19f50358.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T243`
- **Beat:** `SC13-VB200` · Cảnh 13
- **Người nói:** HUYỀN
- **Lời:** Anh cất đi. Em không lấy tiền để anh đi cho yên. Hôm ấy anh trả sách em, không mở một trang, em tưởng mình khác. Phòng Hải Phòng anh giữ cho một mình anh. Ra sân ga, anh cũng chỉ còn một vé.
- **Tệp:** `T243_HUYEN_515799cc5d06.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T244`
- **Beat:** `SC13-VB201` · Cảnh 13
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cả ngày Huyền ngồi phòng đợi ga, rương dưới chân, nhìn hết chuyến tàu này đến chuyến khác rời bến. Về nhà Kim ban ngày, cả phố sẽ thấy vợ tham tá kéo rương theo bạn chồng rồi bị bỏ lại; về nhà cha, cổng chưa chắc mở. Cô đợi đêm mưa, túi còn mấy hào, mới vòng cửa bếp vào nhà Kim, bị ép ký thú tội đem tiền chồng tiêu hoang với nhân tình, để hắn giữ mặt và mối làm ăn. Sáng sau cô kéo rương tới cổng nhà cha. Gọi một tiếng “mẹ ơi” rồi thôi. Sau khe cửa, mẹ khóc: “Huyền đấy à? Cha con còn giận...” Then cổng không mở. Tiếng khóc nhỏ dần. Cô tự kéo rương đi. Ở phòng trọ gần ga, tiền khăn tay vơi dần. Cô mang vòng ngọc đi cầm lấy tiền phòng; chủ tiệm bảo không giấy tờ, không chắc ngọc thật, chỉ trả mấy đồng. Cô đeo lại: bán rẻ đi, Tân càng dễ chối lời hứa ở ga.
- **Tệp:** `T244_NGUOI_DAN_d44baa36c09f.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T245`
- **Beat:** `SC13-VB202` · Cảnh 13
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ít lâu sau, báo đăng ảnh Tân chấm thi hoa hậu ở Sài Gòn, được tung hô là nhà đạo đức trọng phụ nữ. Hóa ra hắn chưa sang Pháp. Huyền gấp tờ báo làm tư, nhét vào rương, không khóc.
- **Tệp:** `T245_NGUOI_DAN_9b85cc12496f.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T246`
- **Beat:** `SC13-VB203` · Cảnh 13
- **Người nói:** HUYỀN
- **Lời:** Anh chưa đi. Anh còn ngồi chấm hoa hậu, để người ta khen anh trọng phụ nữ. Được. Em vào Sài Gòn hỏi anh trước mặt người ta: lời hứa ở ga, anh trả bằng hai chiếc nhẫn này thật à? Em không níu anh đâu.
- **Tệp:** `T246_HUYEN_de74d7a21d1f.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T247`
- **Beat:** `SC13-VB204` · Cảnh 13
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ở tiệm cầm đồ, chủ tiệm đặt đôi vòng và cái kiềng hồi môn lên cân, trả giá thấp hơn Huyền tưởng. Cô giữ tay trên chiếc kiềng mẹ gói ngày cưới một nhịp, rồi buông ra: “Bán.” Tiền đủ vé vào Sài Gòn, mười ngày phòng trọ rẻ và cơm dè sẻn nếu không ốm, không bị lừa. Khăn tay từng đựng phần lớn tiền trốn với Lưu, nay rỗng, cô gấp lại cất vào rương. Tàu chuyển bánh lúc trời chưa sáng. Mười ngày ngắn hơn lời hứa ở ga, tiền trong túi cạn nhanh hơn cô tưởng.
- **Tệp:** `T247_NGUOI_DAN_425580c236b8.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Ga lạnh → cổng đóng → tàu Nam; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng · T248–T263

### `T248`
- **Beat:** `SC14-VB205` · Cảnh 14
- **Người nói:** NGƯỜI DẪN
- **Lời:** Vào Sài Gòn, Huyền hỏi khách sạn ban giám khảo hoa hậu, người ta bảo ông Tân rời đi hôm qua; đến tòa báo, ảnh đã chụp mấy hôm, không ai biết hắn đi đâu. Một buổi chiều cô lần ra nhà Tân ở tạm, nhắn có người từ Hà Nội vào đợi. Người hầu nói ông chủ đi vắng; trên cửa sổ gác hai, một bàn tay vội kéo sập rèm. Mười ngày tiền phòng và cơm dè sẻn cạn nhanh: ngày thứ ba còn một nửa, ngày thứ sáu chỉ đủ cháo, ngày thứ tám chủ trọ đòi tiền trước, ngày thứ mười Huyền sốt trong phòng trọ thường, túi không còn đồng trả tiền buồng. Chủ trọ dọa sáng mai dọn rương ra sân. Dãy phòng sau sân cùng khu là chỗ một bà chủ thuê cho gái tiếp khách; nghe chủ trọ chửi, bà sang xem.
- **Tệp:** `T248_NGUOI_DAN_1805eb55d63c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T249`
- **Beat:** `SC14-VB206` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cháu đói thì ăn đi đã. Tôi vừa ứng tiền buồng cũ cho chủ trọ, bát cơm với thuốc này tôi cũng ứng, tiền tính sau. Tôi thuê dãy phòng sau sân cho các cô tiếp khách; cháu chưa phải vào đó ngay, nhưng nợ thì phải có cách trả.
- **Tệp:** `T249_BA_CHU_SAI_GON_eba8830924e3.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T250`
- **Beat:** `SC14-VB207` · Cảnh 14
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền ăn rất nhanh rồi xấu hổ chậm lại. Cơm nóng ngon vì cô đói và sốt ba hôm; bà chủ để cháo nóng bên giường, nhớ cô hay đau đầu khi mưa. Tình người có thật, nhưng luôn nằm trong sổ tính toán. Khi sốt hạ, bà tính thật: tiền buồng cũ ứng trả chủ trọ, ba hôm phòng dãy sau, cơm cháo, thuốc men, áo dài mới, phấn son, giày cao gót. Tổng ba mươi tám đồng ghi bút chì vào sổ nợ. Bà là chủ dãy sau: cơm nóng thật, sổ nợ cũng thật. Mỗi ngày cộng phòng và cơm; khách trả bao nhiêu bà giữ phần lớn, trừ nợ một phần nhỏ.
- **Tệp:** `T250_NGUOI_DAN_9ed33dd5795a.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T251`
- **Beat:** `SC14-VB208` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Giờ cô lấy gì trả tôi? Chồng đóng cổng, cha mẹ đóng cổng, túi không còn đồng nào. Thôi, chuyển sang dãy sau ở với các cô. Cơm, áo, giường nằm có cả. Cô tiếp một khách, tôi trừ nợ một phần. Cô không tiếp, mỗi ngày tiền phòng, tiền cơm, tiền thuốc lại cộng vào sổ. Nợ ứng trước không tự nhỏ đi đâu, cô ạ.
- **Tệp:** `T251_BA_CHU_SAI_GON_da48a1055d0c.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T252`
- **Beat:** `SC14-VB209` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Đời này ai chẳng bán một thứ gì. Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu. Mà biển hiệu của tôi ít ra còn ghi đúng nghề.
- **Tệp:** `T252_BA_CHU_SAI_GON_22623e6c262c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T253`
- **Beat:** `SC14-VB210` · Cảnh 14
- **Người nói:** HUYỀN
- **Lời:** Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.
- **Tệp:** `T253_HUYEN_68f03d0e7f20.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T254`
- **Beat:** `SC14-VB211` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Ở đây ít ra cô biết rõ giá của mình.
- **Tệp:** `T254_BA_CHU_SAI_GON_2f14ca1f45ee.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T255`
- **Beat:** `SC14-VB211` · Cảnh 14
- **Người nói:** NGƯỜI DẪN
- **Lời:** Câu nói của bà chủ đau nhất ở chỗ nó đúng một nửa. Ngoài kia, người ta dùng Huyền mà còn chẳng cần sòng phẳng. Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ ứng trước không trả nổi là đủ giữ cô ở lại.
- **Tệp:** `T255_NGUOI_DAN_e1ab2d5bccea.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T256`
- **Beat:** `SC14-VB212` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Tên cô là gì để tôi ghi sổ? Tên thật thì khách hỏi, người quen ở Hà Nội nghe được lại phiền cho cô.
- **Tệp:** `T256_BA_CHU_SAI_GON_b66ad4a13831.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T257`
- **Beat:** `SC14-VB213` · Cảnh 14
- **Người nói:** HUYỀN
- **Lời:** Bà ghi sổ đi. Đừng ghi tên thật. Ghi là Hồng.
- **Tệp:** `T257_HUYEN_87a22be5118d.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T258`
- **Beat:** `SC14-VB214` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Vòng ngọc này tôi giữ làm tin. Bán ra ngoài chẳng được bao nhiêu, giữ trong hộp của tôi thì cô còn nhớ mình nợ ai. Khi nào cô trả hết ba mươi tám đồng, tôi trả lại. Còn rương của cô tôi không lấy, trong ấy chẳng có gì đáng tiền.
- **Tệp:** `T258_BA_CHU_SAI_GON_12b0d7f24855.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T259`
- **Beat:** `SC14-VB215` · Cảnh 14
- **Người nói:** NGƯỜI DẪN
- **Lời:** Từ đêm ấy, trong sổ chỉ còn cô Hồng, ba mươi tám đồng, mỗi ngày cộng phòng và cơm. Nợ ghi bút chì, tẩy đi viết lại rất dễ; đời Huyền thì không tẩy được. Bà chủ không biết câu hỏi thời thơ ấu của cô với mẹ, cũng không cần biết. Huyền nhớ mẹ từng bảo bao giờ lấy chồng khắc rõ. Nay điều rõ nhất là sổ nợ ghi tên người khác, còn nhật ký giấu trong rương vẫn ghi tên cô.
- **Tệp:** `T259_NGUOI_DAN_02c76773cf2c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T260`
- **Beat:** `SC14-VB216` · Cảnh 14
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đêm đầu tiên ở dãy phòng sau sân, Huyền mở cuốn nhật ký, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.
- **Tệp:** `T260_NGUOI_DAN_b32ae42744cc.wav`
- **Pause sau T:** 2,5 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T261`
- **Beat:** `SC14-VB217` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Đêm qua khách khen cô Hồng đẹp, biết nói chuyện. Tôi trừ cho cô hai đồng. Nhưng hôm nay tiền phòng và tiền cơm cộng thêm một đồng rưỡi. Nợ còn ba mươi bảy đồng rưỡi. Cô nghỉ một lát, tối nay có khách khác hỏi cô rồi.
- **Tệp:** `T261_BA_CHU_SAI_GON_1c51f07969f8.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T262`
- **Beat:** `SC14-VB218` · Cảnh 14
- **Người nói:** HUYỀN
- **Lời:** Tiếp khách cả đêm chỉ trừ được nửa đồng sao?
- **Tệp:** `T262_HUYEN_d783f7af466e.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T263`
- **Beat:** `SC14-VB218` · Cảnh 14
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cô tưởng khách trả tiền là tiền của cô hết à? Phòng này của tôi, áo phấn của tôi, khách do tôi kiếm. Cô chỉ có cái mặt đẹp và món nợ hơn ba mươi bảy đồng. Muốn hết nợ thì phải ở lại mà trả dần. Muốn bỏ đi thì tay không mà đi, rương của cô cũng không đáng mười đồng đâu.
- **Tệp:** `T263_BA_CHU_SAI_GON_4b0e8c80e067.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Mười ngày cạn tiền → lạnh sổ nợ; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 15 — Cô Hồng ngoan lắm · T264–T275

### `T264`
- **Beat:** `SC15-VB219` · Cảnh 15
- **Người nói:** KHÁCH GIẢNG LUÂN LÝ
- **Lời:** Cái nhà này thật là nỗi nhục của phong hóa! Đàn bà con gái thời nay hư hỏng hết, lễ giáo còn đâu nữa?
- **Tệp:** `T264_KHACH_GIANG_LUAN_LY_0da887c8712b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Nghiêm trang, tự mãn; punchline để Huyền đáp.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T265`
- **Beat:** `SC15-VB220` · Cảnh 15
- **Người nói:** HUYỀN
- **Lời:** Dạ, ông nói phải. Ông giảng luân lý đến mấy giờ ạ? Ông uống thêm chén trà cho ấm giọng rồi giảng tiếp ạ.
- **Tệp:** `T265_HUYEN_41623f722785.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T266`
- **Beat:** `SC15-VB221` · Cảnh 15
- **Người nói:** KHÁCH GIẢNG LUÂN LÝ
- **Lời:** Còn tùy cô tiếp tôi đến mấy giờ. Cho thêm ấm trà. Cô Hồng này ngoan, biết nghe. Khác hẳn bọn gái làng chơi ngoài kia.
- **Tệp:** `T266_KHACH_GIANG_LUAN_LY_607441fdf65c.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Nghiêm trang, tự mãn; punchline để Huyền đáp.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T267`
- **Beat:** `SC15-VB222` · Cảnh 15
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền rót trà: “Thế luân lý đêm nay chắc dài lắm.” Ông ngồi tới hai giờ sáng, về sau cùng. Ông thích gọi Huyền là Hồng vì Hồng ngoan, biết nghe, không làm ông phải nhớ mình đang ở đâu.
- **Tệp:** `T267_NGUOI_DAN_3afd10f22e57.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T268`
- **Beat:** `SC15-VB223` · Cảnh 15
- **Người nói:** KHÁCH LÀM THƠ
- **Lời:** Cô Hồng, tôi làm bài thơ ca ngợi người đàn bà trinh tiết, cô nghe xem có hay không. “Trinh tiết là ngọc quý trên đời…”
- **Tệp:** `T268_KHACH_LAM_THO_9cd59926ce2e.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Say thơ, tự mãn nhẹ.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T269`
- **Beat:** `SC15-VB224` · Cảnh 15
- **Người nói:** HUYỀN
- **Lời:** Thơ ông hay lắm. Ngọc quý thì phải giữ kỹ, đừng đem ra chỗ đông người kẻo rơi mất ạ.
- **Tệp:** `T269_HUYEN_8b7c02b92088.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T270`
- **Beat:** `SC15-VB225` · Cảnh 15
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cô Hồng nhà tôi biết nói chuyện lắm. Ông thương thì ở lại uống thêm ấm trà, tiền phòng tôi tính rẻ cho khách quen.
- **Tệp:** `T270_BA_CHU_SAI_GON_3a0a82d92392.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T271`
- **Beat:** `SC15-VB226` · Cảnh 15
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ban đêm họ gặp nhau ở đây, ban ngày ra phố giả vờ không nhận ra ai. Tiện thật. Huyền học nhanh luật lệ: khách say rót trà loãng, khách khóc kể vợ thì ngồi nghe, khách thích thơ khen thơ hay, khách hỏi tên thật cười bảo em là Hồng. Cô không còn khóc sau mỗi đêm; đếm tiền, trừ nợ, ngủ ngày để tối lại cười.
- **Tệp:** `T271_NGUOI_DAN_025714bbd5ec.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T272`
- **Beat:** `SC15-VB227` · Cảnh 15
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Sau nhiều đêm như thế, đêm qua khách tip nhiều, tôi trừ nợ cho cô ba đồng. Nhưng tiền áo, tiền phấn, tiền phòng hôm nay cộng hai đồng rưỡi. Nợ còn ba mươi bảy đồng. Cô Hồng ngoan thế này, trả dần rồi cũng hết.
- **Tệp:** `T272_BA_CHU_SAI_GON_4fbed2415fd5.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T273`
- **Beat:** `SC15-VB228` · Cảnh 15
- **Người nói:** HUYỀN
- **Lời:** Bà tính tiền phấn hai lần rồi. Hôm qua bà ghi một đồng, hôm nay lại ghi một đồng nữa, phấn trong hộp còn đầy.
- **Tệp:** `T273_HUYEN_3fc1be270b52.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T274`
- **Beat:** `SC15-VB229` · Cảnh 15
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cô sành rồi đấy. Thôi, tôi tẩy bớt nửa đồng. Nhưng vòng ngọc tôi vẫn giữ làm tin, địa chỉ nhà cha cô và nhà chồng cô tôi cũng ghi trong sổ rồi. Cô bỏ đi thì tôi cho người ra Hà Nội hỏi thăm, xem ông phán với cậu Kim có muốn nhận lại cô Hồng không.
- **Tệp:** `T274_BA_CHU_SAI_GON_ee04c27456d4.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T275`
- **Beat:** `SC15-VB230` · Cảnh 15
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ban ngày phố vẫn đông, tàu về Hà Nội vẫn chạy. Huyền không đi được vì túi rỗng, người yếu, vòng ngọc bị giữ, địa chỉ nhà cha và nhà chồng nằm trong sổ nợ. Bà chủ chẳng cần xích cô.
- **Tệp:** `T275_NGUOI_DAN_8c191b1ddeba.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Hài đen khách → cơ chế khóa người; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 16 — Cười lên, mắt cũng phải cười · T276–T286

### `T276`
- **Beat:** `SC16-VB231` · Cảnh 16
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cười lên. Mắt cũng phải cười.
- **Tệp:** `T276_BA_CHU_SAI_GON_fe6f6d008038.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T277`
- **Beat:** `SC16-VB231` · Cảnh 16
- **Người nói:** HUYỀN
- **Lời:** Cười thế này được chưa ạ?
- **Tệp:** `T277_HUYEN_d062cad55d76.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T278`
- **Beat:** `SC16-VB232` · Cảnh 16
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Được. Khách thích cô Hồng cười như thế. Buồn thì để sau bếp, ra phòng khách là phải vui.
- **Tệp:** `T278_BA_CHU_SAI_GON_2c9faf5c450b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T279`
- **Beat:** `SC16-VB233` · Cảnh 16
- **Người nói:** NGƯỜI DẪN
- **Lời:** Được đến mức chính Huyền cũng không phân biệt nổi đâu là giả. Ở nhà cha, cô bị dạy nhường nhịn. Ở nhà Kim, cô bị dạy cười tiếp khách cho chồng nở mặt. Ở nhà chứa, bà chủ dạy cười bằng cả mắt. Ba nơi đều cần nụ cười của cô. Nhà cha thu bằng thể thống, nhà chồng thu bằng danh dự, nhà chứa thu bằng đồng bạc. Ít ra ở đây còn có sổ ghi rõ.
- **Tệp:** `T279_NGUOI_DAN_9c7d722819ed.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T280`
- **Beat:** `SC16-VB234` · Cảnh 16
- **Người nói:** NGƯỜI DẪN
- **Lời:** Nửa năm ở Sài Gòn, nợ vơi rất chậm. Có đêm khách tip nhiều bà chủ trừ ba đồng, sáng sau cộng phòng, cơm, áo, phấn, nợ lại gần như cũ. Huyền học mặc cả nửa đồng tiền phấn, tránh khách say, nghe đàn ông khóc kể vợ mà không khóc theo. Chỉ nụ cười ngày càng giống thật.
- **Tệp:** `T280_NGUOI_DAN_9153cbadd764.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T281`
- **Beat:** `SC16-VB235` · Cảnh 16
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Cô Hồng này đẹp, ngoan, biết nói chuyện, nợ còn ba mươi lăm đồng, vòng ngọc tôi giữ làm tin, địa chỉ nhà cha và nhà chồng ở Hà Nội ghi đủ trong sổ. Bà mua món nợ này, đưa cô ấy về Hà Nội, khách ngoài ấy thích gái Hà Nội nói giọng Bắc, giá cao hơn Sài Gòn.
- **Tệp:** `T281_BA_CHU_SAI_GON_18c0fcdc410a.wav`
- **Pause sau T:** 0,75 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T282`
- **Beat:** `SC16-VB236` · Cảnh 16
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Ba mươi lăm đồng nợ, mặt đẹp, biết cười bằng mắt, lại có vòng ngọc làm tin. Tôi mua. Nhưng cô ấy có bỏ trốn không?
- **Tệp:** `T282_BA_CHU_HA_NOI_85e54c90b9ca.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T283`
- **Beat:** `SC16-VB237` · Cảnh 16
- **Người nói:** BÀ CHỦ SÀI GÒN
- **Lời:** Không tiền, không nơi đi, cha mẹ đóng cổng, chồng đóng cổng, sổ nợ ghi tên Hồng, vòng ngọc trong tay bà. Cô ấy chạy đi đâu? Về Hà Nội càng tốt, càng sợ người quen nhận ra, càng phải ngoan.
- **Tệp:** `T283_BA_CHU_SAI_GON_4254b1b5a4c0.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, chắc, hài đen khô; không dọa nạt lớn tiếng.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T284`
- **Beat:** `SC16-VB238` · Cảnh 16
- **Người nói:** HUYỀN
- **Lời:** Bà bán tôi về Hà Nội à?
- **Tệp:** `T284_HUYEN_9add383a657d.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T285`
- **Beat:** `SC16-VB238` · Cảnh 16
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Tôi mua nợ của cô, không mua cô. Nghe cho sang tai một chút. Về Hà Nội, cô vẫn là Hồng, vẫn cười bằng mắt, vẫn trả dần. Khác mỗi thành phố thôi.
- **Tệp:** `T285_BA_CHU_HA_NOI_e05490bc67f2.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T286`
- **Beat:** `SC16-VB239` · Cảnh 16
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền về Hà Nội bằng chuyến tàu từng mơ đi cùng Tân, nhưng không có hai vé hay lời hứa sang Pháp. Bà chủ mới cầm sổ nợ ba mươi lăm đồng và địa chỉ nhà cha, nhà chồng. Bước xuống ga, không ai gọi cô bằng tên thật nữa.
- **Tệp:** `T286_NGUOI_DAN_a015692fc63a.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Montage cười → tàu về Hà Nội; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 17 — Ba đồng và bát chè của Duyên · T287–T297

### `T287`
- **Beat:** `SC17-VB240` · Cảnh 17
- **Người nói:** KHÁCH HÀ NỘI
- **Lời:** Cô Hồng giọng Bắc nghe êm thật. Ở Sài Gòn lâu chưa mà nói chuyện khéo thế?
- **Tệp:** `T287_KHACH_HA_NOI_3abe6fa3e2f1.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Ngọt xã giao.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T288`
- **Beat:** `SC17-VB241` · Cảnh 17
- **Người nói:** HUYỀN
- **Lời:** Dạ, em ở đâu cũng phải học nói cho khách vui thôi ạ. Ông uống thêm chén trà, đêm nay trời lạnh.
- **Tệp:** `T288_HUYEN_9d28cddb27aa.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T289`
- **Beat:** `SC17-VB242` · Cảnh 17
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Cô Hồng nhà tôi ngoan lắm, khách quen ai cũng thương. Ông ở lại thêm ấm trà, tôi tính giá người nhà.
- **Tệp:** `T289_BA_CHU_HA_NOI_2470f35865e4.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T290`
- **Beat:** `SC17-VB243` · Cảnh 17
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ở Hà Nội, Huyền sợ nhất gặp người quen. Cô cúi mặt khi khách mới vào, nghe giọng trước khi ngẩng lên, cười bằng mắt nhưng không nhìn thẳng quá lâu. Bà chủ Hà Nội giữ sổ kỹ, nhắc địa chỉ nhà ông phán và nhà Kim mỗi khi cô mệt muốn nghỉ. Nợ vẫn hơn ba mươi đồng, vơi rất chậm: bà giữ phần lớn tiền khách, trừ áo, phấn, phòng xong, thỉnh thoảng khách cho riêng mới cho Huyền cầm ít tiền lẻ. Gom nhiều tuần, cô mới có ba đồng tiền riêng cuối cùng.
- **Tệp:** `T290_NGUOI_DAN_08eb9d81d620.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T291`
- **Beat:** `SC17-VB244` · Cảnh 17
- **Người nói:** DUYÊN
- **Lời:** Chị Hồng, em không uống được rượu nữa. Khách cứ ép, bà chủ bảo phải cười, em cười không nổi.
- **Tệp:** `T291_DUYEN_4af29250647b.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T292`
- **Beat:** `SC17-VB245` · Cảnh 17
- **Người nói:** HUYỀN
- **Lời:** Ăn đi em. Chè đậu xanh còn nóng. Ở đây mình bán nụ cười thôi. Đừng bán thêm nước mắt, không ai trả tiền cho nước mắt đâu.
- **Tệp:** `T292_HUYEN_affb6784173b.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T293`
- **Beat:** `SC17-VB246` · Cảnh 17
- **Người nói:** DUYÊN
- **Lời:** Chị chỉ còn ba đồng tiền riêng, sao mua chè cho em? Chị để dành trả nợ không tốt hơn à?
- **Tệp:** `T293_DUYEN_cbdc7380bd6b.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T294`
- **Beat:** `SC17-VB247` · Cảnh 17
- **Người nói:** HUYỀN
- **Lời:** Ba đồng tiền riêng ấy không mua được vé tàu về nhà, không chuộc được vòng ngọc, không làm món nợ hơn ba mươi đồng nhỏ đi bao nhiêu. Vét mấy hào trong ấy mua bát chè cho em khóc xong còn sức cười tiếp, thế là đáng nhất.
- **Tệp:** `T294_HUYEN_f261552971ad.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T295`
- **Beat:** `SC17-VB248` · Cảnh 17
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Hồng đâu? Khách quen hỏi cô Hồng kìa. Cười lên, mắt cũng phải cười, đừng để khách chờ.
- **Tệp:** `T295_BA_CHU_HA_NOI_1a1a0cec18c9.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T296`
- **Beat:** `SC17-VB249` · Cảnh 17
- **Người nói:** HUYỀN
- **Lời:** Dạ, em ra ngay. Duyên, ăn hết bát chè rồi rửa mặt. Son lem thì dặm lại ít thôi, đừng tô đỏ quá, khách say lại tưởng em dễ dãi.
- **Tệp:** `T296_HUYEN_c59ea08199e1.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T297`
- **Beat:** `SC17-VB250` · Cảnh 17
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền ra phòng khách, cười bằng mắt như bà chủ dạy. Sau bếp, Duyên ăn nốt bát chè mua bằng mấy hào vét từ ba đồng tiền riêng cuối cùng.
- **Tệp:** `T297_NGUOI_DAN_2d99d5dbae54.wav`
- **Pause sau T:** 1,4 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng khách cười → bát chè chân thành; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 18 — Thầy thuốc không nhìn thẳng mắt · T298–T308

### `T298`
- **Beat:** `SC18-VB251` · Cảnh 18
- **Người nói:** HUYỀN
- **Lời:** Còn chữa được không, thưa thầy?
- **Tệp:** `T298_HUYEN_e4a5cf221fd5.wav`
- **Pause sau T:** 0,35 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T299`
- **Beat:** `SC18-VB251` · Cảnh 18
- **Người nói:** THẦY THUỐC
- **Lời:** Uống thuốc đều, nghỉ ngơi ít hôm, đừng tiếp khách khuya quá. Bệnh này phải kiêng, không kiêng thì khó khỏi.
- **Tệp:** `T299_THAY_THUOC_63ed72b78b1c.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Chuyên môn lạnh, né tránh.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T300`
- **Beat:** `SC18-VB252` · Cảnh 18
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Nghỉ thì ai trả nợ? Tiền thuốc tôi ứng trước, tiền phòng hôm nay vẫn cộng vào sổ. Cô Hồng khách quen đang hỏi, nghỉ một đêm là mất bao nhiêu tiền, thầy có biết không?
- **Tệp:** `T300_BA_CHU_HA_NOI_bdf4d61ca577.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T301`
- **Beat:** `SC18-VB253` · Cảnh 18
- **Người nói:** NGƯỜI DẪN
- **Lời:** Thầy thuốc kê đơn xong, không nhìn thẳng vào mắt Huyền. Cô chợt nhớ Kim ngày cưới cũng bệnh phong tình, phải kiêng, vậy mà hắn tự hào mình ngoan vì chưa năm lần bảy lượt như thiên hạ. Đàn ông bệnh thì được gọi là chuyện thường, còn được cưới vợ đẹp về khoe. Đàn bà bệnh trong nhà chứa thì thầy thuốc cũng không dám nhìn mặt, bà chủ chỉ hỏi nghỉ thì ai trả nợ.
- **Tệp:** `T301_NGUOI_DAN_1ceef1d00b00.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T302`
- **Beat:** `SC18-VB254` · Cảnh 18
- **Người nói:** BẠN GÁI CŨ
- **Lời:** Huyền? Không... chắc tôi nhầm người.
- **Tệp:** `T302_BAN_GAI_CU_6d82fa317406.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Sững, rút lui lịch sự lạnh.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T303`
- **Beat:** `SC18-VB254` · Cảnh 18
- **Người nói:** HUYỀN
- **Lời:** Vâng. Chị nhầm.
- **Tệp:** `T303_HUYEN_4a6300ee8e51.wav`
- **Pause sau T:** 2,5 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T304`
- **Beat:** `SC18-VB255` · Cảnh 18
- **Người nói:** NGƯỜI DẪN
- **Lời:** Bạn cũ từng cùng Huyền vào tiệm may, chấm son cho nhau, cười khi cô tập đi đôi giày đầu tiên. Nay nhận ra cô giữa phố, bạn tự sửa thành nhầm người cho sạch mắt. Huyền giúp bạn nhầm cho trọn.
- **Tệp:** `T304_NGUOI_DAN_b85db9fd7a11.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T305`
- **Beat:** `SC18-VB256` · Cảnh 18
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Hồng, uống thuốc xong chưa? Khách quen tới rồi, cười lên, mắt cũng phải cười. Bệnh thì bệnh, nợ vẫn phải trả.
- **Tệp:** `T305_BA_CHU_HA_NOI_933f76a29952.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T306`
- **Beat:** `SC18-VB257` · Cảnh 18
- **Người nói:** HUYỀN
- **Lời:** Dạ, em ra ngay. Bà cho em một phút dặm lại son.
- **Tệp:** `T306_HUYEN_41a47b618829.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T307`
- **Beat:** `SC18-VB257` · Cảnh 18
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền dặm son lên gương mặt còn sốt, tập cười bằng mắt trong gương. Nụ cười được, mắt vẫn mệt. Cô đứng dậy mở cửa ra phòng khách.
- **Tệp:** `T307_NGUOI_DAN_741f77dee262.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T308`
- **Beat:** `SC18-VB258` · Cảnh 18
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đêm ấy khách quen khen cô Hồng ngoan, biết nghe, cười đẹp. Không ai biết cô vừa sốt, vừa bị bạn cũ nhận ra rồi sửa thành nhầm người. Tan khách, Huyền lấy giấy bút ra. Cô sẽ viết hết đời mình, kể từ đầu, không cắt đoạn giữa rồi kết tội.
- **Tệp:** `T308_NGUOI_DAN_9d0044a519df.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Phòng bệnh/phố → gương tập cười; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 19 — Áo trắng ngả vàng · T309–T318

### `T309`
- **Beat:** `SC19-VB259` · Cảnh 19
- **Người nói:** DUYÊN
- **Lời:** Chị Hồng, áo trắng này ngả vàng rồi, sao chị còn giữ? Mặc đi tiếp khách cũng không được, bán cũng chẳng ai mua.
- **Tệp:** `T309_DUYEN_1be77d5201ea.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T310`
- **Beat:** `SC19-VB260` · Cảnh 19
- **Người nói:** HUYỀN
- **Lời:** Áo này mẹ chị gói cho ngày cưới. Trước đó chị mặc đi học. Có lần chị mơ mặc nó hôm trốn đi với anh Lưu. Giờ mặc không vừa nữa. Vứt thì không nỡ.
- **Tệp:** `T310_HUYEN_4a38c9d188b5.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T311`
- **Beat:** `SC19-VB261` · Cảnh 19
- **Người nói:** DUYÊN
- **Lời:** Anh Lưu là ai? Người trong cuốn sách mốc này à?
- **Tệp:** `T311_DUYEN_041c0ccc97a7.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T312`
- **Beat:** `SC19-VB261` · Cảnh 19
- **Người nói:** HUYỀN
- **Lời:** Ừ. Anh ấy nghèo, ở trọ nhà chị để ôn thi. Chị hỏi vì sao cha có hai vợ, mẹ chỉ có một chồng, mẹ có buồn không. Mẹ bảo bao giờ lấy chồng khắc rõ. Anh Lưu là người đầu tiên hỏi lại: thế mẹ chị có buồn không?
- **Tệp:** `T312_HUYEN_c549644a8e0a.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T313`
- **Beat:** `SC19-VB262` · Cảnh 19
- **Người nói:** DUYÊN
- **Lời:** Thế bây giờ chị rõ chưa?
- **Tệp:** `T313_DUYEN_e98e70126aed.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T314`
- **Beat:** `SC19-VB262` · Cảnh 19
- **Người nói:** HUYỀN
- **Lời:** Rõ rồi. Mẹ buồn, nhưng không được phép nói ra. Chị cũng buồn, nên mới phải viết ra. Không viết, người ta chỉ nhớ cô Hồng trong sổ nợ thôi.
- **Tệp:** `T314_HUYEN_d934bf643ba0.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T315`
- **Beat:** `SC19-VB263` · Cảnh 19
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Hồng, đêm nay tiền phòng, tiền cơm, tiền dầu đèn cộng thêm một đồng rưỡi. Nợ còn ba mươi bốn đồng. Vòng ngọc tôi vẫn giữ làm tin, khi nào hết nợ tôi trả.
- **Tệp:** `T315_BA_CHU_HA_NOI_98b96737fccb.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T316`
- **Beat:** `SC19-VB264` · Cảnh 19
- **Người nói:** HUYỀN
- **Lời:** Bà cứ ghi vào sổ. Đôi giày dưới gầm giường mòn gót rồi, tôi vẫn không bỏ. Nó là thứ đầu tiên tôi tự chọn.
- **Tệp:** `T316_HUYEN_b104804679a5.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T317`
- **Beat:** `SC19-VB265` · Cảnh 19
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Nhớ tên thật thì tốt, nhưng ra phòng khách vẫn là Hồng. Khách quen mai lại hỏi cô Hồng ngoan, biết nghe, cười bằng mắt. Cô ngủ sớm đi, mai còn tiếp khách.
- **Tệp:** `T317_BA_CHU_HA_NOI_21e8fcc8c1f1.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T318`
- **Beat:** `SC19-VB266` · Cảnh 19
- **Người nói:** NGƯỜI DẪN
- **Lời:** Trong sổ nợ, cô là Hồng, nợ ba mươi bốn đồng. Trong rương, cuốn nhật ký vẫn ghi tên Huyền. Đêm ấy, sau khi khách về hết, cô mở những trang còn trống và bắt đầu viết kể từ đầu.
- **Tệp:** `T318_NGUOI_DAN_3f32703c0a9f.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Sau nửa đêm lặng → quyết viết; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 20 — Mười bảy đêm viết tên thật · T319–T331

### `T319`
- **Beat:** `SC20-VB267` · Cảnh 20
- **Người nói:** HUYỀN · ĐỌC NHẬT KÝ
- **Lời:** Tôi tên là Huyền. Tôi viết tên thật, lần này thôi. Trong sổ nợ người ta gọi tôi là Hồng. Ngoài phố, bạn cũ gặp tôi cũng tự sửa thành nhầm người. Nếu cuốn nhật ký này cũng ghi tên Hồng, đời tôi sẽ không còn chỗ nào là thật nữa.
- **Tệp:** `T319_HUYEN_DOC_NHAT_KY_91673166f3a1.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T320`
- **Beat:** `SC20-VB268` · Cảnh 20
- **Người nói:** HUYỀN · ĐỌC NHẬT KÝ
- **Lời:** Đêm mưa với anh Lưu, tôi bỏ trống một trang. Chuyện ấy thuộc về riêng tôi, tôi không viết chi tiết, cũng không xin ai tha thứ. Đêm đầu tiên ở nhà chứa, tôi viết một dòng: hôm nay tôi không soi gương. Bây giờ tôi viết lại theo thứ tự, từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng, từ đôi đũa của mẹ dừng giữa chừng, từ câu cha bảo ăn đi.
- **Tệp:** `T320_HUYEN_DOC_NHAT_KY_fc48da337539.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T321`
- **Beat:** `SC20-VB269` · Cảnh 20
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Hồng viết gì mà đêm nào cũng đốt dầu thế? Tiền dầu tôi ghi vào sổ rồi đấy. Viết ít thôi, mai khách quen hỏi cô Hồng, mắt thâm là khách chê.
- **Tệp:** `T321_BA_CHU_HA_NOI_652a068508a4.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T322`
- **Beat:** `SC20-VB270` · Cảnh 20
- **Người nói:** HUYỀN
- **Lời:** Bà cứ ghi tiền dầu vào sổ. Tôi viết mười bảy đêm, nợ thêm mười bảy lần tiền dầu. Nhưng nếu không viết, đời tôi chỉ còn ba mươi mấy đồng nợ và một cái tên giả. Tôi muốn có một nơi ghi đúng tên mình, đúng chuyện mình, kể cả những chỗ tôi sai.
- **Tệp:** `T322_HUYEN_0bc1d2f07a82.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T323`
- **Beat:** `SC20-VB271` · Cảnh 20
- **Người nói:** DUYÊN
- **Lời:** Chị viết cho ai đọc? Ở đây ai cũng chỉ gọi chị là Hồng. Ai chịu đọc hết đời chị nữa?
- **Tệp:** `T323_DUYEN_c74b7f795bbf.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T324`
- **Beat:** `SC20-VB272` · Cảnh 20
- **Người nói:** HUYỀN
- **Lời:** Chị viết cho người nào sau này gặp một đứa con gái hỏi câu thật mà bị bảo lớn lên khắc rõ. Chị viết cho mẹ chị, người buồn cả đời mà không được phép nói ra. Chị viết cho chính chị, để nhớ mình không sinh ra với cái tên Hồng.
- **Tệp:** `T324_HUYEN_573e8bee4d9e.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T325`
- **Beat:** `SC20-VB273` · Cảnh 20
- **Người nói:** HUYỀN · ĐỌC NHẬT KÝ
- **Lời:** Xin cứ hỏi. Xin nghe con mình nói hết một câu. Đừng dạy con gái phải xấu hổ vì tò mò, rồi bỏ mặc nó tự đoán điều người lớn giấu sau cánh cửa buồng. Đừng gả nó cho một người đàn ông chỉ biết khoe nó đẹp, khêu dậy ham muốn rồi quay lưng bỏ mặc. Đừng gọi nó là hư khi nó đi tìm một người chịu nhìn nó như đàn bà, rồi kết tội nó một mình khi người ấy bỏ nó giữa sân ga.
- **Tệp:** `T325_HUYEN_DOC_NHAT_KY_b375dccd1019.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T326`
- **Beat:** `SC20-VB274` · Cảnh 20
- **Người nói:** HUYỀN · ĐỌC NHẬT KÝ
- **Lời:** Tôi không xin thương hại. Kể cả những chỗ tôi sai, đừng sửa giúp tôi. Tôi đã tự chọn, tự bước qua, tự đứng trước tủ gương để Tân nhìn, tự kéo rương ra ga, tự bán hồi môn vào Sài Gòn, tự ghi tên Hồng vào sổ nợ. Tôi sai nhiều chỗ. Nhưng tôi không sinh ra để người ta cắt lấy đoạn giữa rồi kết tội. Muốn hiểu tôi, hãy đọc kể từ đầu.
- **Tệp:** `T326_HUYEN_DOC_NHAT_KY_42e5e3d680f5.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T327`
- **Beat:** `SC20-VB275` · Cảnh 20
- **Người nói:** DUYÊN
- **Lời:** Chị viết xong rồi, chị đưa cho ai? Bà chủ có cho chị gửi đi không? Ai chịu đọc hết?
- **Tệp:** `T327_DUYEN_46281c9ff92f.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Nhỏ, run vừa; cảnh chè chân thành.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T328`
- **Beat:** `SC20-VB276` · Cảnh 20
- **Người nói:** HUYỀN
- **Lời:** Chị chưa biết. Có thể một người đàn ông tử tế nào đó bước vào đây, miệng nói đi xem trình độ mãi dâm, chân thì tìm thú nguyệt hoa. Nếu anh ta còn biết xấu hổ, chị sẽ đặt cuốn nhật ký trước mặt anh ta và nói: đừng kết tội em khi chưa đọc hết.
- **Tệp:** `T328_HUYEN_ea3e7bf72ea5.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T329`
- **Beat:** `SC20-VB277` · Cảnh 20
- **Người nói:** BÀ CHỦ HÀ NỘI
- **Lời:** Hồng đâu? Khách quen tới rồi. Cười lên, mắt cũng phải cười. Đêm qua viết lách gì thì để sau, ra tiếp khách đã.
- **Tệp:** `T329_BA_CHU_HA_NOI_5f0b41f9fe59.wav`
- **Pause sau T:** 0,45 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Đều, lạnh, câu mệnh lệnh ngắn.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T330`
- **Beat:** `SC20-VB278` · Cảnh 20
- **Người nói:** HUYỀN
- **Lời:** Dạ, em ra ngay. Bà ghi tiền dầu đêm qua vào sổ chưa? Ghi đủ mười bảy đêm nhé, đừng thiếu. Cuốn nhật ký này đắt lắm, nó tốn của em mười bảy đêm tiền dầu và cả một đời tên thật.
- **Tệp:** `T330_HUYEN_f6cc8c4d8a0a.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T331`
- **Beat:** `SC20-VB279` · Cảnh 20
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền bước ra phòng khách, cười bằng mắt như bà chủ dạy, khách quen khen cô Hồng ngoan, biết nghe. Không ai biết trong rương dưới gầm giường, cuốn nhật ký đã viết xong mười bảy đêm, bắt đầu bằng tên thật và kết bằng một lời dặn: kể từ đầu, đừng cắt lấy đoạn giữa rồi kết tội tôi. Chỉ còn chờ một người đàn ông tử tế bước vào đây, đủ xấu hổ để cầm lấy cuốn nhật ký ấy và đọc hết.
- **Tệp:** `T331_NGUOI_DAN_1d39cd5b80eb.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Đèn dầu/montage → bình minh ra phòng khách; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-SCENE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 21 — Người đàn ông tử tế quá mười giờ · T332–T342

### `T332`
- **Beat:** `SC21-VB280` · Cảnh 21
- **Người nói:** NGƯỜI DẪN
- **Lời:** Đó là cuốn nhật ký đêm ấy Huyền đặt thẳng vào tay tôi. Tay cô run, nhưng mắt thì khô ráo. Quý đứng lặng bên cạnh, chiếc mũ vẫn nằm dưới đất từ lúc anh nhận ra cô. Đồng hồ trên tường đã quá mười giờ, giờ vợ tôi dặn phải về, giờ Quý đã vâng ngay từ đầu buổi tối.
- **Tệp:** `T332_NGUOI_DAN_6df13b0c4b89.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T333`
- **Beat:** `SC21-VB281` · Cảnh 21
- **Người nói:** HUYỀN
- **Lời:** Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.
- **Tệp:** `T333_HUYEN_e30b92095409.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T334`
- **Beat:** `SC21-VB282` · Cảnh 21
- **Người nói:** HUYỀN
- **Lời:** Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
- **Tệp:** `T334_HUYEN_7445f31c5d65.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T335`
- **Beat:** `SC21-VB282` · Cảnh 21
- **Người nói:** HUYỀN
- **Lời:** Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.
- **Tệp:** `T335_HUYEN_4d3a059070c9.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T336`
- **Beat:** `SC21-VB283` · Cảnh 21
- **Người nói:** QUÝ
- **Lời:** Huyền... bài thơ tám khổ ngày xưa anh viết tặng em. Anh vẫn kẹp trong sổ tay, đổi mấy cuốn sổ lại kẹp sang cuốn mới. Anh chưa dám đưa, sợ đưa rồi vỡ mộng.
- **Tệp:** `T336_QUY_964dd2bc811a.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T337`
- **Beat:** `SC21-VB284` · Cảnh 21
- **Người nói:** QUÝ
- **Lời:** Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh. Anh chưa một lần hỏi em đang nghĩ gì.
- **Tệp:** `T337_QUY_d047f9dc16db.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nghiêm trang quá mức ở hài; khung cuối nghẹn, ít chữ.
- **Priority/QC:** TEST-RESERVE; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T338`
- **Beat:** `SC21-VB285` · Cảnh 21
- **Người nói:** HUYỀN
- **Lời:** Hôm nay anh hỏi được rồi đấy. Muộn thôi.
- **Tệp:** `T338_HUYEN_9d28fd19a602.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T339`
- **Beat:** `SC21-VB285` · Cảnh 21
- **Người nói:** NGƯỜI DẪN
- **Lời:** Còn tôi, miệng nói rủ Quý đi xem trình độ mãi dâm của Hà Nội văn minh, chân thì tìm thú nguyệt hoa. Vợ tôi ở nhà dặn mười giờ về, tôi ngồi quá mười giờ trong phòng đèn đỏ, cầm nhật ký của một người đàn bà mà cả nhà, cả chồng, cả nhân tình chưa từng hỏi cô muốn gì. Hai người đàn ông tử tế chúng tôi, một người yêu Nàng Thơ trong thơ, một người yêu câu chuyện hay để viết, đều đến muộn theo cách của mình.
- **Tệp:** `T339_NGUOI_DAN_ef50fb99c5b6.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T340`
- **Beat:** `SC21-VB286` · Cảnh 21
- **Người nói:** NGƯỜI DẪN
- **Lời:** Huyền, đọc hết cuốn nhật ký này, tôi phải chọn lỗi ở em, hay ở những người chỉ dạy em sợ hãi mà không dạy em hiểu?
- **Tệp:** `T340_NGUOI_DAN_3e90e7b1d9ad.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T341`
- **Beat:** `SC21-VB287` · Cảnh 21
- **Người nói:** HUYỀN
- **Lời:** Anh đừng chọn một người cho dễ kết tội. Đọc hết rồi tự hỏi ai đã không nghe ai, ai đã dùng ai, ai đã bỏ ai giữa sân ga, ai đã ghi tên ai vào sổ nợ. Em sai phần của em. Nhưng em không sinh ra là cô Hồng. Em tên là Huyền.
- **Tệp:** `T341_HUYEN_086e80ce6a66.wav`
- **Pause sau T:** 1,2 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Câu cụt/ngập ngừng khi trẻ; nhà chứa tỉnh, khô; không khóc sướt. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T342`
- **Beat:** `SC21-VB288` · Cảnh 21
- **Người nói:** NGƯỜI DẪN
- **Lời:** Quý gấp bài thơ tám khổ lại, kẹp vào trang cuối sổ tay, vẫn không nhặt chiếc mũ dưới đất. Tôi ôm cuốn nhật ký bằng cả hai tay. Huyền đứng trong ánh đèn đỏ, đẹp, mệt, mắt khô, không xin thương hại, không xin sửa giúp những chỗ sai. Cô chỉ dặn một điều ở trang cuối, điều mà cả đời cô chưa từng được ai làm cho mình: nghe hết câu, đọc hết chuyện, rồi hãy kết tội.
- **Tệp:** `T342_NGUOI_DAN_4a5b037764c1.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Khung cuối ráo mắt; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### Cảnh 22 — Bình minh người lương thiện · T343–T348

### `T343`
- **Beat:** `SC22-VB289` · Cảnh 22
- **Người nói:** NGƯỜI DẪN
- **Lời:** Cánh cửa gỗ khép lại sau lưng chúng tôi. Ánh đèn đỏ vẫn hắt ra mặt đường ướt. Huyền ở lại bên trong.
- **Tệp:** `T343_NGUOI_DAN_4a3736725959.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T344`
- **Beat:** `SC22-VB290` · Cảnh 22
- **Người nói:** NGƯỜI DẪN
- **Lời:** Về đến nhà, vợ tôi đã ngủ. Tôi mở tới dòng chữ cuối cùng Huyền để lại ở trang sau cuốn nhật ký.
- **Tệp:** `T344_NGUOI_DAN_6095480c73a5.wav`
- **Pause sau T:** 0,65 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T345`
- **Beat:** `SC22-VB291` · Cảnh 22
- **Người nói:** HUYỀN · ĐỌC NHẬT KÝ
- **Lời:** Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.
- **Tệp:** `T345_HUYEN_DOC_NHAT_KY_b6b9018ea142.wav`
- **Pause sau T:** 1,6 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Chậm, rõ, nghỉ theo dấu câu; nhấn tên thật/kể từ đầu.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T346`
- **Beat:** `SC22-VB292` · Cảnh 22
- **Người nói:** NGƯỜI DẪN
- **Lời:** Ngoài phố trời vừa hửng sáng. Xe kéo lại chạy, hàng phở lại mở. Những người lương thiện trở về với công việc lương thiện, những người đạo đức giả trở về với lời giảng đạo đức. Hà Nội bắt đầu một ngày sạch sẽ, như thể đêm qua chẳng có chuyện gì.
- **Tệp:** `T346_NGUOI_DAN_d2815ac78f6c.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T347`
- **Beat:** `SC22-VB293` · Cảnh 22
- **Người nói:** NGƯỜI DẪN
- **Lời:** Tôi chỉ hỏi bạn một câu, và xin đừng vội trả lời là Huyền. Trong câu chuyện này, chỉ cần một người làm khác đi: mẹ trả lời con gái thay vì bảo lớn lên khắc rõ; cha hỏi con có muốn lấy chồng không thay vì bảo ăn đi; Kim nhìn vợ như một người đàn bà thay vì mặt mũi của mình; Tân giữ lời hứa ngoài sân ga sáng rõ thay vì chỉ yêu trong xe tối; Quý hỏi Huyền đang nghĩ gì thay vì yêu Nàng Thơ trong thơ; hay tôi, khi bước vào căn phòng ấy, chịu nhìn Huyền như một con người thay vì chỉ nhìn thấy một câu chuyện đáng đem về viết. Bạn chọn khoảnh khắc nào? Và quan trọng hơn: ngoài đời, bạn đã từng đứng ở khoảnh khắc ấy chưa, rồi cũng im lặng, cũng quay lưng, cũng bảo người ta lớn lên khắc rõ? Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền. Nhưng trước khi kết tội cô ấy, hãy kể từ đầu, và kể cả phần của chính mình.
- **Tệp:** `T347_NGUOI_DAN_15aaf903e7e3.wav`
- **Pause sau T:** 2,0 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm. LONG-T: Scratch/QC đặc biệt, kiểm stitching/refresh hình.
- **Priority/QC:** TEST-A; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

### `T348`
- **Beat:** `SC22-VB294` · Cảnh 22
- **Người nói:** NGƯỜI DẪN
- **Lời:** Kể lại theo tiểu thuyết *Làm Đĩ* của nhà văn Vũ Trọng Phụng, đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín. Nathan Không Ngây Thơ. Không ngây thơ về con người.
- **Tệp:** `T348_NGUOI_DAN_722b50d5e95e.wav`
- **Pause sau T:** 0,85 s (ngoài TTS text)
- **Chỉ dẫn sắc thái:** Bình minh lạnh → câu hỏi → màn đen/credits; Nhịp kể rõ, punchline deadpan, không cười hộ; đoạn đau đọc plain/chậm.
- **Priority/QC:** FULL; đúng text/speaker/hash, nghe phát âm/nhịp, không đọc chỉ dẫn.

---

## 4. Khối TTS theo cảnh/beat — Eleven v4 Audio Tags

- Mỗi T một khung `text` riêng, dòng trên khung ghi **basename** đúng `expected_voice_file` manifest (thư mục đích theo output convention §1: `voice/locked-2026-12-24/<SPEAKER_SLUG>/`). Tag nếu có nằm đầu khung và thuộc allowlist §1; bóc tag + hoàn phiên âm §2 phải khớp §3b/script khóa AA-22.
- Chỉ dẫn diễn xuất/âm nền nằm ngoài khung. Không SFX, stage cue, pause tag, SSML trong khung.
- Câu Pháp được phiên âm Việt trong payload theo §2; §3b và phụ đề giữ dạng gốc.

### Cảnh 01 — Hai người đàn ông tử tế · T001–T015 · 679 từ · VO thật 3:31.36 + pause 10.80s = 3:42.16
- **Chỉ dẫn giọng AI / Diễn xuất:** Hai người đàn ông tử tế có dám nghe hết không? Hài xin phép → hẫng gặp Huyền → trao nhật ký. Không narrator cười hộ; hook sạch.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-91 room tone nhà tối; SFX-96 jazz/hát muffled phố đèn đỏ; diegetic: Jazz/hát muffled qua vách phố đèn đỏ (SFX-96); score: Score rất mỏng, rút khi Huyền xuất hiện.

#### Beat `SC01-VB001`

**`T001`** (HUYỀN) -> `T001_HUYEN_43fb58f006a6.wav` *([sober])* 
```text
[sober] Đừng kết tội em khi chưa đọc hết.
```

**`T002`** (NGƯỜI DẪN) -> `T002_NGUOI_DAN_8722ff8a5aee.wav` *([thoughtful])* 
```text
[thoughtful] Đó là câu Huyền nói khi đặt nhật ký lên bàn trong phòng đèn đỏ. Tôi chưa đọc hết ngay đêm ấy; chuyện này kể sau khi tôi đọc trọn nhật ký. Đời cô bắt đầu từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng. Họ không trả lời, chỉ mắng, dạy cô xấu hổ vì tò mò. Lúc ấy tôi cứ tưởng đọc hết là chọn được một bên để kết tội: Huyền, hay những người chỉ dạy cô sợ hãi mà không dạy cô hiểu, kể cả hai người đàn ông trước mặt cô. Muốn biết vì sao câu hỏi ấy sai, phải kể từ đầu.
```

#### Beat `SC01-VB002`

**`T003`** (NGƯỜI DẪN) -> `T003_NGUOI_DAN_1754a6f81d80.wav` *([dryly])* 
```text
[dryly] Chừng một giờ trước, khoảng tám giờ tối, Quý còn ngồi trong nhà tôi, thở dài như một nhà mô phạm bị đời bắt nạt. Vợ tôi ở dưới bếp. Tôi rủ anh đi chơi. Đi chơi nhé? Tửu, sắc, yên, đổ. Quý trợn mắt nhìn tôi như tôi vừa đề nghị đốt trường học.
```

#### Beat `SC01-VB003`

**`T004`** (QUÝ) -> `T004_QUY_bcfd46f3e81b.wav` *([measured])* 
```text
[measured] Tối bất khả! Mày phải biết chứ, tao bây giờ ít ra cũng là một nhà mô phạm hẳn hoi rồi.
```

#### Beat `SC01-VB004`

**`T005`** (NGƯỜI DẪN) -> `T005_NGUOI_DAN_fbbcbd2dda2c.wav`
```text
Tôi đáp ngay: ông ghét nhất những quân đạo đức giả. Quý im một lúc, rồi xuống bếp xin phép vợ tôi cho hai đứa đi chơi phiếm. Anh rất có nguyên tắc: trước khi làm một việc không đứng đắn, nhất thiết phải xin phép cho đứng đắn đã.
```

#### Beat `SC01-VB005`

**`T006`** (VỢ NGƯỜI KỂ) -> `T006_VO_NGUOI_KE_737028acbcdc.wav`
```text
Đi thì đi, nhưng mười giờ phải về đấy. Đừng có la cà.
```

#### Beat `SC01-VB006`

**`T007`** (NGƯỜI DẪN) -> `T007_NGUOI_DAN_10368895f713.wav` *([dryly])* 
```text
[dryly] Quý vâng ngay: “Mười giờ thì mười giờ. Đi chơi phiếm chứ có đi làm điều gì thất đức đâu!” Đạo đức anh rất nghiêm: vợ tôi bảo mười giờ thì nhớ, vợ con ở thượng du thì tạm quên. Tôi bỏ học sớm, lăn vào nghề văn, đã có vợ. Quý hơn Huyền ba tuổi, học sư phạm, dạy ở thượng du, bị cha bắt lấy vợ, có hai con gái; đợt này về Hà Nội ít hôm. Miệng mô phạm, chân theo tôi xem Hà Nội văn minh. Nói sang là quan sát xã hội; nói thật là xem trình độ mãi dâm.
```

#### Beat `SC01-VB007`

**`T008`** (QUÝ) -> `T008_QUY_46e685a55c13.wav`
```text
Hay thôi mày ạ. Vợ tao mà biết tao vào đây thì chết.
```

#### Beat `SC01-VB008`

**`T009`** (NGƯỜI DẪN) -> `T009_NGUOI_DAN_3933fb3826fb.wav` *([dryly])* 
```text
[dryly] Tôi bảo vợ mày ở thượng du. Vợ tao mới là người hẹn mười giờ. Rồi tôi đẩy cửa bước vào, chủ động xin bà chủ cho gặp một cô. Quý đi sau, mặt nghiêm như sắp dự hội đồng kỷ luật. Đừng rửa chúng tôi thành hai nhà quan sát vô tội. Chúng tôi đến đây vì muốn đến. Chỉ khác nhau ở chỗ tôi dám nhận, còn Quý thì cần một cái nhãn đạo đức để che mặt.
```

#### Beat `SC01-VB009`

**`T010`** (QUÝ) -> `T010_QUY_7fa242ea3fbf.wav`
```text
Huyền?
```

**`T011`** (NGƯỜI DẪN) -> `T011_NGUOI_DAN_833c027bb89c.wav`
```text
Quý gọi tên cô như gọi một người đã chết. Gần sáu năm sau sân trường, Huyền hai mươi hai tuổi, Quý hai mươi lăm. Ngày ấy anh học lớp trên, hơn cô ba tuổi; giờ anh là thầy giáo có vợ con, đang đứng trong căn phòng này, nên không dám cúi xuống nhặt chiếc mũ của mình. Nhặt mũ thì phải thừa nhận mình đang ở đây.
```

#### Beat `SC01-VB010`

**`T012`** (HUYỀN) -> `T012_HUYEN_0b9b611231c7.wav`
```text
Bà chủ bảo anh viết báo. Anh vẫn tin đàn bà chỉ đáng trọng khi không ai biết cô ta đã từng muốn gì, phải không?
```

#### Beat `SC01-VB011`

**`T013`** (HUYỀN) -> `T013_HUYEN_d4e67224d4bf.wav`
```text
Anh Quý biết em ngày xưa, nên càng dễ kết tội em hôm nay.
```

#### Beat `SC01-VB012`

**`T014`** (HUYỀN) -> `T014_HUYEN_7f20bb76f7f4.wav`
```text
Anh cầm lấy, đọc từ đầu. Em không xin anh thương. Em chỉ không để anh viết về một người đàn bà như thể cô ta sinh ra chỉ để được tha thứ.
```

#### Beat `SC01-VB013`

**`T015`** (NGƯỜI DẪN) -> `T015_NGUOI_DAN_ffa6f565007f.wav` *([dryly])* 
```text
[dryly] Trong phòng đêm ấy không có tiểu thuyết nào, chỉ có nhật ký một người đàn bà tự viết lại đời mình. Nhật ký là của Huyền. Những điều cô không tận mắt thấy, tôi dựng lại từ lời những người còn sống kể sau này. Có những khoảng trống, ngay cả nhật ký cũng không lấp được. Đó là *Làm Đĩ* của Vũ Trọng Phụng, đăng báo năm 1936, in sách năm 1939. Tôi mở trang đầu.
```

### Cảnh 02 — Câu hỏi không ai trả lời · T016–T029 · 324 từ · VO thật 1:41.52 + pause 7.75s = 1:49.27
- **Chỉ dẫn giọng AI / Diễn xuất:** Điều người lớn giấu sau cửa buồng là gì? Tò mò trong trẻo → bị gạt. Huyền 16 không sexy; Quý không tỏ tình thành công.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-95 sân trường/lớp học; SFX-91 room tone nhà; diegetic: Không nhạc diegetic; chuông trường xa nếu có asset sẵn; score: Score sáng mỏng, tắt ở câu hỏi mẹ.

#### Beat `SC02-VB014`

**`T016`** (NGƯỜI DẪN) -> `T016_NGUOI_DAN_52455be69fdb.wav` *([thoughtful])* 
```text
[thoughtful] Trang nhật ký mở ra một sân trường. Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên. Ở trường, thầy dạy lễ nghĩa rất kỹ: con gái phải ngoan, phải nhường, phải xấu hổ đúng chỗ. Chỉ có một điều không sách nào dạy: sau cánh cửa buồng, khi đèn đã tắt, người lớn làm gì với nhau.
```

#### Beat `SC02-VB015`

**`T017`** (BẠN GÁI) -> `T017_BAN_GAI_7531bc468b62.wav`
```text
Nghe nói chị lớp trên sắp lấy chồng rồi đấy. Đêm tân hôn người ta làm gì, mày biết không?
```

#### Beat `SC02-VB016`

**`T018`** (HUYỀN) -> `T018_HUYEN_d018258839bb.wav`
```text
Làm gì là làm gì?
```

**`T019`** (BẠN GÁI) -> `T019_BAN_GAI_85308f5d45ad.wav`
```text
Chuyện người lớn. Hỏi nữa là hư đấy.
```

#### Beat `SC02-VB017`

**`T020`** (NGƯỜI DẪN) -> `T020_NGUOI_DAN_3cbbab34f1bc.wav` *([thoughtful])* 
```text
[thoughtful] Quý học lớp trên, hơn Huyền ba tuổi. Anh viết một bài thơ tám khổ tặng cô trong cuốn sổ tay nhỏ vẫn mang theo, sửa từng chữ, rồi gấp lại kẹp ở trang cuối, chưa dám đưa. Sau này đổi sổ, anh lại kẹp bài thơ sang cuốn mới. Tám khổ thơ mà không đủ can đảm đưa một khổ.
```

#### Beat `SC02-VB018`

**`T021`** (HUYỀN) -> `T021_HUYEN_830c81ae5058.wav`
```text
Quý ơi, cho tớ mượn thước kẻ một lát.
```

**`T022`** (QUÝ) -> `T022_QUY_1d857ffeb654.wav`
```text
Thước... thước tớ để ở nhà rồi.
```

#### Beat `SC02-VB019`

**`T023`** (HUYỀN) -> `T023_HUYEN_fd97c8268529.wav`
```text
Thế cái cậu đang cầm là gì?
```

**`T024`** (NGƯỜI DẪN) -> `T024_NGUOI_DAN_dcb6d0b91296.wav` *([thoughtful])* 
```text
[thoughtful] Trống vào lớp cứu Quý khỏi phải trả lời. Chiều hôm ấy Huyền về nhà, mẹ ngồi khâu áo bên cửa sổ, trong buồng bà hai cười khẽ, cha chưa về. Câu hỏi ở trường theo cô về tận nhà.
```

#### Beat `SC02-VB020`

**`T025`** (HUYỀN) -> `T025_HUYEN_55aee6e2bd24.wav`
```text
Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T026`** (MẸ HUYỀN) -> `T026_ME_HUYEN_ddac003db9eb.wav`
```text
Con gái con đứa! Hỏi những chuyện ấy làm gì?
```

#### Beat `SC02-VB021`

**`T027`** (HUYỀN) -> `T027_HUYEN_adc7f560cfcb.wav`
```text
Con chỉ muốn biết vì sao cha được, còn mẹ thì không. Mẹ có buồn không?
```

#### Beat `SC02-VB022`

**`T028`** (MẸ HUYỀN) -> `T028_ME_HUYEN_455eb483e0e8.wav`
```text
Bao giờ lấy chồng khắc rõ. Vào buồng học bài đi.
```

**`T029`** (NGƯỜI DẪN) -> `T029_NGUOI_DAN_5cea1dfd7aff.wav`
```text
“Khắc rõ” nghĩa là đợi đi, rồi tự hiểu, đừng hỏi nữa. Tối hôm ấy, câu trả lời ngồi ngay trước mắt Huyền ở bàn ăn: cha ở đầu bàn, mẹ một bên, bà hai một bên. Chỉ có Huyền là không được hỏi vì sao.
```

### Cảnh 03 — Đôi đũa của mẹ · T030–T042 · 423 từ · VO thật 2:15.20 + pause 7.90s = 2:23.10
- **Chỉ dẫn giọng AI / Diễn xuất:** Ai được ngồi đâu và ai phải nhường? Hài lễ giáo → cửa phòng trong khép. Không giảng motif ba lớp.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-91 room tone; đồng hồ quả lắc; nhạc khiêu vũ/giày cao gót rất xa ngoài cổng; diegetic: Khiêu vũ muffled xa ngoài phố (P1 BGM-44 hạ rất xa nếu dùng); score: Score rút ở tiếng đũa dừng/đồng hồ.

#### Beat `SC03-VB023`

**`T030`** (NGƯỜI DẪN) -> `T030_NGUOI_DAN_a64ee3a8a3d7.wav` *([dryly])* 
```text
[dryly] Bữa cơm nhà ông phán bắt đầu bằng thứ tự chén cơm. Chén đầu cho cha. Chén thứ hai cho bà hai. Chén thứ ba cho Huyền. Chén cuối cùng mới đến mẹ. Đũa của mẹ định gắp miếng thịt ngon cho cha, dừng giữa chừng, rồi tự gắp rau cho mình. Không ai nói gì. Trong nhà này, trật tự không cần tuyên bố. Nó nằm ngay trên mặt bàn.
```

#### Beat `SC03-VB024`

**`T031`** (CHA HUYỀN) -> `T031_CHA_HUYEN_ea42472babc7.wav`
```text
Hôm nay quan Tây khen giấy tờ của tôi làm rất sạch. Ông ấy bảo nhà mình có nền nếp, con cái biết lễ nghĩa.
```

#### Beat `SC03-VB025`

**`T032`** (MẸ HUYỀN) -> `T032_ME_HUYEN_fe8f03e3aa47.wav`
```text
Canh hôm nay hơi nhạt. Mai tôi bảo con sen nêm kỹ hơn.
```

#### Beat `SC03-VB026`

**`T033`** (CHA HUYỀN) -> `T033_CHA_HUYEN_b6afd870469b.wav`
```text
Ừ, bảo nó nêm kỹ vào. Nhà có khách mà canh nhạt thì mất mặt.
```

#### Beat `SC03-VB027`

**`T034`** (BÀ HAI) -> `T034_BA_HAI_08fabb77e9fc.wav`
```text
Hôm nay em đi qua phố Hàng Gai, thấy người ta mặc áo dài ôm eo, đi giày cao gót, trông cũng tân thời lắm. Con gái nhà ai cũng uốn tóc, tô son, đi phố như Tây.
```

#### Beat `SC03-VB028`

**`T035`** (CHA HUYỀN) -> `T035_CHA_HUYEN_ab535695ae4c.wav`
```text
Đàn bà phô trương như thế là mất thể thống. Nhà mình không theo cái thói ấy.
```

#### Beat `SC03-VB029`

**`T036`** (BÀ HAI) -> `T036_BA_HAI_a96378242b26.wav`
```text
Em chỉ xem thôi, có dám mặc đâu. Ông yên tâm.
```

#### Beat `SC03-VB030`

**`T037`** (NGƯỜI DẪN) -> `T037_NGUOI_DAN_546d35dd6c30.wav`
```text
Huyền nhìn ba đôi đũa trên bàn. Đũa của cha chỉ đâu, đũa của bà hai theo đó. Đũa của mẹ luôn dừng giữa chừng, như một câu hỏi không dám đi hết đường. Cô mười sáu tuổi, chưa biết gọi tên điều mình thấy. Cô chỉ biết trong bữa cơm này, ai cũng có chỗ ngồi, trừ câu hỏi của cô.
```

#### Beat `SC03-VB031`

**`T038`** (CHA HUYỀN) -> `T038_CHA_HUYEN_940283b591d0.wav`
```text
Huyền, con nhớ lấy: đàn bà quý nhất là biết nhường nhịn. Sau này lấy chồng, nhà chồng mới trọng.
```

#### Beat `SC03-VB032`

**`T039`** (HUYỀN) -> `T039_HUYEN_c0fb359554a0.wav`
```text
Thưa cha, thế đàn ông quý nhất là gì ạ?
```

**`T040`** (NGƯỜI DẪN) -> `T040_NGUOI_DAN_4591593f90d2.wav`
```text
Câu hỏi ấy không hỗn. Nó chỉ đòi một nửa còn lại của bài học lễ nghĩa. Mẹ ngẩng lên. Bà hai che miệng. Cha nhìn Huyền như nhìn một lỗi chính tả trong giấy tờ quan Tây vừa khen.
```

#### Beat `SC03-VB033`

**`T041`** (CHA HUYỀN) -> `T041_CHA_HUYEN_6f0ac4ef2de3.wav`
```text
Ăn đi.
```

**`T042`** (NGƯỜI DẪN) -> `T042_NGUOI_DAN_de1aa9a8c4b8.wav` *([dryly])* 
```text
[dryly] Cha gắp cho bà hai miếng ngon. Bà hai gắp thịt cho Huyền. Mẹ đưa đũa lên rồi rút về, gắp rau cho mình. Lễ giáo nhà ông phán rất công bằng: ai cũng phải nhường, trừ người ngồi đầu bàn. Bữa cơm tan, bà hai theo cha vào phòng trong, cửa khép trước mặt Huyền. Ngoài cổng vọng nhạc khiêu vũ và tiếng giày trên phố. Huyền đứng giữa sân tối, nhìn phòng trong đã khép, rồi nhìn cổng ngoài. Trong nhà dạy cô nhường nhịn; ngoài phố, Hà Nội đang dạy đàn bà bước ra ánh sáng.
```

### Cảnh 04 — Đôi giày đầu tiên · T043–T068 · 767 từ · VO thật 3:58.72 + pause 16.25s = 4:14.97
- **Chỉ dẫn giọng AI / Diễn xuất:** Giày mới có làm Huyền hư không, ai nghe cô? Hài giày → rung động vì được nghe. Không tuyên ngôn tự do quá sớm.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-93 phố/tàu điện; SFX-91 sân nhà tối; diegetic: Phố sống, không nhạc diegetic bắt buộc; score: Score tươi mỏng, lắng khi Lưu nghe.

#### Beat `SC04-VB034`

**`T043`** (NGƯỜI DẪN) -> `T043_NGUOI_DAN_51be1908d4b1.wav`
```text
Ba năm sau, Huyền mười chín tuổi và nói dối lần đầu tiên. Không phải vì một người đàn ông. Vì một đôi giày cao gót. Người yêu còn giấu được, chứ giày cao gót đi tới đâu, nó gõ cộp cộp báo cáo vị trí tới đó.
```

#### Beat `SC04-VB035`

**`T044`** (BẠN GÁI) -> `T044_BAN_GAI_cedaf9555540.wav`
```text
Đứng nhìn nữa là đôi giày nó tự đi mất đấy. Vào thử đi, Huyền.
```

#### Beat `SC04-VB036`

**`T045`** (HUYỀN) -> `T045_HUYEN_1e7cb09d29b8.wav`
```text
Cha em mà biết thì chết. Ông bảo đàn bà ra phố phô trương là mất thể thống.
```

#### Beat `SC04-VB037`

**`T046`** (NGƯỜI DẪN) -> `T046_NGUOI_DAN_1e84a66752d2.wav`
```text
“Thể thống” là bộ mặt nhà ông phán treo ngoài cổng. Con gái đi giày cao gót thì mất thể thống. Cha lấy hai vợ, mẹ ngồi cuối bàn, bà hai ngồi cạnh cha thì thể thống vẫn còn nguyên.
```

#### Beat `SC04-VB038`

**`T047`** (BẠN GÁI) -> `T047_BAN_GAI_cf13bebcb86f.wav`
```text
Cha mày cấm mày, chứ có cấm bà hai ngắm giày đâu. Vào thử đi. Cùng lắm về nhà mày xách tay, đi như ăn trộm ấy.
```

#### Beat `SC04-VB039`

**`T048`** (HUYỀN) -> `T048_HUYEN_8c15f24ffddb.wav`
```text
Tiền mừng tuổi em để dành ba năm đấy. Mày đừng cười nếu em đi loạng choạng nhé.
```

#### Beat `SC04-VB040`

**`T049`** (NGƯỜI DẪN) -> `T049_NGUOI_DAN_0ea35ce39414.wav`
```text
Trong tiệm may, kéo cắt vải lách cách, phấn may vạch lên lụa hồng, bạn gái uốn mái tóc đen dài của Huyền thành sóng và chấm son đỏ lên môi cô. Không ai hỏi cha cô có cho phép không. Lần đầu tiên, cơ thể Huyền không bị đem ra bàn như một món đồ của nhà ông phán; nó chỉ được đo để vừa với chính cô.
```

#### Beat `SC04-VB041`

**`T050`** (HUYỀN) -> `T050_HUYEN_8af6fa9346ca.wav`
```text
Trông em có hư không?
```

**`T051`** (BẠN GÁI) -> `T051_BAN_GAI_8eabf7a68ecb.wav` *([dryly])* 
```text
[dryly] Hư chỗ nào? Chỉ là lần đầu người ta nhìn thấy mày thôi. Đi chậm thôi, giày mới mà mày bước như cha đang đuổi sau lưng.
```

#### Beat `SC04-VB042`

**`T052`** (HUYỀN) -> `T052_HUYEN_da601afac0e8.wav`
```text
Cha chưa đuổi. Giày đuổi trước. Ở nhà hỏi gì cha cũng bảo “ăn đi”. Gương còn chịu nhìn em một lúc.
```

#### Beat `SC04-VB043`

**`T053`** (NGƯỜI DẪN) -> `T053_NGUOI_DAN_58593b16d0b7.wav`
```text
Ra phố, đàn ông ngoái lại. Quý nép sau cột điện, ôm sổ tay nhỏ, bài thơ tám khổ kẹp trang cuối chưa dám đưa. Huyền bước nhanh, vừa thích vừa sợ gặp người quen. Anh đã viết đủ tám khổ về đôi mắt cô, nhưng đến lúc cô đi ngang thì chỉ biết nhìn đôi giày.
```

#### Beat `SC04-VB044`

**`T054`** (NGƯỜI DẪN) -> `T054_NGUOI_DAN_efadcaac2ab1.wav` *([dryly])* 
```text
[dryly] Trước cổng nhà, Huyền tháo đôi giày cao gót, xách trong tay rồi mới bước vào sân. Nhưng cô không lau son, cũng không thay áo. Cô chỉ đi chậm lại, như người vừa học một cách bước đi mới mà chưa muốn ai trong nhà nghe thấy.
```

#### Beat `SC04-VB045`

**`T055`** (NGƯỜI DẪN) -> `T055_NGUOI_DAN_1ed1ba5249ea.wav`
```text
Trong phòng khách có một người đàn ông lạ, khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, ôm cuốn sách cũ. Anh ngẩng lên, thấy áo hồng thì vội nhìn xuống sách, làm mất dấu trang.
```

#### Beat `SC04-VB046`

**`T056`** (MẸ HUYỀN) -> `T056_ME_HUYEN_64f3f609f0b4.wav`
```text
Huyền về rồi à? Đây là Lưu, anh họ xa nhà mình. Anh ấy lên Hà Nội ôn thi, cha con cho ở trọ trong nhà một thời gian, phòng cạnh phòng học.
```

#### Beat `SC04-VB047`

**`T057`** (LƯU) -> `T057_LUU_b667b4d3bda3.wav`
```text
Cô mới đi phố về, giày mới chắc đau chân. Cô ngồi nghỉ một lát đã.
```

#### Beat `SC04-VB048`

**`T058`** (HUYỀN) -> `T058_HUYEN_eec8698e7a88.wav`
```text
Anh không hỏi em đi đâu à? Cha em bảo đàn bà tô son, đi giày cao gót là mất thể thống. Anh thấy em có hư không?
```

#### Beat `SC04-VB049`

**`T059`** (NGƯỜI DẪN) -> `T059_NGUOI_DAN_c94d0dc00337.wav`
```text
Huyền hỏi như ném một viên đá xuống nước, chỉ để xem mặt nước có nổi sóng không. Cô đã chuẩn bị sẵn một câu nói dối, chỉ chờ có người mắng. Lưu nhìn đôi giày trên tay cô, không nhìn vào áo cô.
```

#### Beat `SC04-VB050`

**`T060`** (LƯU) -> `T060_LUU_1dab34af2244.wav` *([measured])* 
```text
[measured] Giày mới đi đau chân thật. Còn hư hay không... tôi không biết. Chắc một đôi giày chưa nói được chuyện ấy.
```

#### Beat `SC04-VB051`

**`T061`** (HUYỀN) -> `T061_HUYEN_3bd20c477a84.wav`
```text
Mẹ em cũng không nói thế. Hồi em mười sáu tuổi, em hỏi mẹ sao cha có hai vợ, còn mẹ chỉ có một chồng. Mẹ bảo bao giờ lấy chồng khắc rõ.
```

#### Beat `SC04-VB052`

**`T062`** (NGƯỜI DẪN) -> `T062_NGUOI_DAN_d9b38d6a58a2.wav`
```text
Nói xong Huyền giật mình, muốn rút câu hỏi lại như người trẻ lỡ gửi một tin nhắn quá thật. Ai từng hỏi bố mẹ điều rất thật rồi nhận câu “lớn lên khắc rõ” sẽ hiểu. Cô không cần người hùng, chỉ cần một người đừng đổi chủ đề.
```

#### Beat `SC04-VB053`

**`T063`** (LƯU) -> `T063_LUU_bc887f658f7d.wav`
```text
Cô hỏi cha cô... hay hỏi mẹ cô? Tôi nghe câu sau rõ hơn.
```

**`T064`** (HUYỀN) -> `T064_HUYEN_4c46811806a0.wav`
```text
Em hỏi cả hai. Nhưng mẹ chỉ nghe câu đầu.
```

#### Beat `SC04-VB054`

**`T065`** (LƯU) -> `T065_LUU_13b0a1d1ece6.wav`
```text
Mẹ cô... chắc có buồn. Buồn mà không được nói thì vẫn là buồn thôi.
```

#### Beat `SC04-VB055`

**`T066`** (NGƯỜI DẪN) -> `T066_NGUOI_DAN_7aba782151ef.wav` *([dryly])* 
```text
[dryly] Huyền nhìn Lưu rất lâu, hơi sợ vì anh nghe ra điều cô giấu. Cả phố hôm ấy khen cô đẹp, nhưng chưa ai hỏi mẹ cô có buồn không.
```

#### Beat `SC04-VB056`

**`T067`** (HUYỀN) -> `T067_HUYEN_f19cc805ac7d.wav`
```text
Thế anh có nghĩ bao giờ lấy chồng, em sẽ rõ không?
```

**`T068`** (LƯU) -> `T068_LUU_f11b2b078a2c.wav`
```text
Tôi không biết hết đâu. Cô hỏi thì tôi cố trả lời. Không biết, tôi nói không biết. Đừng... đừng sợ tôi bảo cô im.
```

### Cảnh 05 — Những câu hỏi kẹp trong sách · T069–T091 · 532 từ · VO thật 2:46.96 + pause 13.60s = 3:00.56
- **Chỉ dẫn giọng AI / Diễn xuất:** Muốn được thương mà chưa muốn lấy chồng có hư không? Hài trà → âu lo. Lưu không diễn thuyết đồng thuận hiện đại.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-91 room tone nhà; guốc mẹ hành lang; diegetic: Không nhạc diegetic; score: Score ấm rất mỏng, rút ở mảnh giấy.

#### Beat `SC05-VB057`

**`T069`** (HUYỀN) -> `T069_HUYEN_9130912f9275.wav`
```text
Anh đọc xong thì xé đi.
```

**`T070`** (LƯU) -> `T070_LUU_9782c92a8974.wav`
```text
Cô viết gì mà phải xé?
```

**`T071`** (HUYỀN) -> `T071_HUYEN_e81617722b11.wav`
```text
Mẹ mà đọc được thì chết em. Anh xé hộ đi.
```

#### Beat `SC05-VB058`

**`T072`** (MẸ HUYỀN) -> `T072_ME_HUYEN_9e1cc0ea0bba.wav`
```text
Huyền, con ở trong ấy à?
```

**`T073`** (HUYỀN) -> `T073_HUYEN_fba2586c32bc.wav`
```text
Con trả sách cho anh Lưu thôi mẹ.
```

#### Beat `SC05-VB059`

**`T074`** (LƯU) -> `T074_LUU_31e006c11549.wav`
```text
“Nếu một người đàn bà muốn được thương, nhưng chưa muốn lấy chồng, thế có hư không?”
```

#### Beat `SC05-VB060`

**`T075`** (NGƯỜI DẪN) -> `T075_NGUOI_DAN_f44376a09c09.wav`
```text
Ai từng gửi một tin nhắn rất thật rồi ngồi nhìn màn hình, sợ người kia đã đọc mà không trả lời, sẽ hiểu mấy giây ấy dài thế nào. Huyền không có điện thoại. Cô chỉ có một mảnh giấy, và một người đàn ông đang đọc nó ngay trước mặt mình.
```

#### Beat `SC05-VB061`

**`T076`** (LƯU) -> `T076_LUU_a0e2193992c7.wav`
```text
Không hư. Muốn có người thương mình, ai chẳng muốn. Chỉ đừng coi nhau như của đem đổi chác... tôi nói thế có vụng không?
```

#### Beat `SC05-VB062`

**`T077`** (HUYỀN) -> `T077_HUYEN_d960223ff036.wav`
```text
Thế còn chuyện sau cánh cửa buồng? Người lớn bảo em bao giờ lấy chồng khắc rõ. Nếu chưa lấy chồng mà đã muốn biết, có phải em hư không?
```

#### Beat `SC05-VB063`

**`T078`** (LƯU) -> `T078_LUU_5aafacfc1b2b.wav` *([measured])* 
```text
[measured] Một người chị họ tôi lấy chồng năm mười bảy, về nhà mẹ khóc bảo chẳng ai nói trước điều gì, chỉ dặn phải ngoan. Tôi nghe rồi nhớ mãi. Muốn biết không phải hư. Chuyện ấy... nếu một người không muốn, người kia phải thôi. Tôi chỉ biết đến thế.
```

#### Beat `SC05-VB064`

**`T079`** (HUYỀN) -> `T079_HUYEN_f76291737acf.wav`
```text
Anh nói nhỏ thôi. Cha em nghe được lại bảo anh dạy hư em.
```

#### Beat `SC05-VB065`

**`T080`** (LƯU) -> `T080_LUU_735310af217f.wav`
```text
Tôi không... tôi cũng muốn gần cô, nói dối thì hèn. Nhưng cô không muốn thì cứ đóng cửa. Tôi ở ngoài. Tôi không giận đâu — có buồn, nhưng không giận.
```

#### Beat `SC05-VB066`

**`T081`** (NGƯỜI DẪN) -> `T081_NGUOI_DAN_3ef367102226.wav`
```text
Lưu nói xong tự thấy mình vụng, cúi xuống gấp mảnh giấy làm tư rồi lại mở ra. Huyền nhìn cửa phòng mình. Lần đầu cô nghĩ cánh cửa ấy có thể khép vì cô muốn, không phải vì cha bảo.
```

#### Beat `SC05-VB067`

**`T082`** (MẸ HUYỀN) -> `T082_ME_HUYEN_22506e50bbff.wav`
```text
Dạo này con chăm pha trà thế? Khách ở nhà mình cũng lâu rồi, con gái con đứa phải giữ ý một chút.
```

#### Beat `SC05-VB068`

**`T083`** (HUYỀN) -> `T083_HUYEN_a5ff03cde7d9.wav`
```text
Con pha thử thôi mẹ. Trà này chát lắm, anh Lưu uống được thì uống. Uống hết em pha thêm.
```

#### Beat `SC05-VB069`

**`T084`** (LƯU) -> `T084_LUU_c789b6a70e25.wav` *([dryly])* 
```text
[dryly] Thôi... khổ cũng phải có chừng mực.
```

**`T085`** (HUYỀN) -> `T085_HUYEN_0a538fd932b8.wav`
```text
Anh Lưu này, nếu cha em gả em cho một người giàu, anh có bảo em cứ lấy đi cho sướng không?
```

#### Beat `SC05-VB070`

**`T086`** (LƯU) -> `T086_LUU_3ba0264055aa.wav`
```text
Cậu Kim có ô tô, có nhà. Tôi nghe cha cô nói mà khó chịu lắm, nói thật. Tôi không có những thứ ấy, cũng không dám hứa thắng được cha cô. Nhưng cô không thương cậu ấy thì đừng nhắm mắt lấy. Tôi nghèo, nhưng không muốn người ta bảo tôi xúi cô bỏ nhà giàu để theo mình.
```

#### Beat `SC05-VB071`

**`T087`** (HUYỀN) -> `T087_HUYEN_c13e525e3e59.wav`
```text
Thế anh có gì?
```

**`T088`** (LƯU) -> `T088_LUU_5bae5dcf525f.wav`
```text
Có ít tiền dành dụm. Với... tôi thương cô. Không phải cái nhà này, không phải hồi môn. Cô nói, tôi nghe. Nghe hết.
```

#### Beat `SC05-VB072`

**`T089`** (NGƯỜI DẪN) -> `T089_NGUOI_DAN_e2c209685020.wav`
```text
Huyền chưa biết mình yêu Lưu, hay chỉ quý những buổi trà chát và mảnh giấy kẹp trong sách. Cô chỉ sợ một hôm cha đuổi anh đi, hành lang lại yên như trước.
```

#### Beat `SC05-VB073`

**`T090`** (CHA HUYỀN) -> `T090_CHA_HUYEN_65970dfe1259.wav`
```text
Cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng. Huyền chuẩn bị áo xống cho tử tế, đừng làm mất thể thống nhà này.
```

#### Beat `SC05-VB074`

**`T091`** (MẸ HUYỀN) -> `T091_ME_HUYEN_f38fadfee977.wav`
```text
Giấy gì đây, Huyền?
```

### Cảnh 06 — Cánh cửa Huyền tự mở · T092–T112 · 794 từ · [NO-HUMOR ZONE] · VO thật 4:11.36 + pause 13.50s = 4:24.86
- **Chỉ dẫn giọng AI / Diễn xuất:** Huyền tự bước qua cửa vì sợ gả hay vì muốn ở lại? Mưa/ngập ngừng → gần gũi tinh tế → sáng phẩm giá. NO-HUMOR; không rên/thở gợi dục.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-86 mưa mái ngói + SFX-87 mưa cửa sổ/giọt hiên; SFX-89 sấm xa tiết chế; diegetic: Không nhạc diegetic; mưa là nhạc của cảnh; score: Score rút sâu, chỉ motif ấm sau đồng thuận/sáng hôm sau.

#### Beat `SC06-VB075`

**`T092`** (LƯU) -> `T092_LUU_5ad0ef9deff9.wav`
```text
Ai đấy?
```

**`T093`** (HUYỀN) -> `T093_HUYEN_ef3e2b089629.wav`
```text
Em. Mẹ nhặt được mảnh giấy rồi.
```

**`T094`** (NGƯỜI DẪN) -> `T094_NGUOI_DAN_68274fc0d501.wav`
```text
Mưa gõ mái ngói không ngừng. Hành lang tối chỉ còn ánh đèn dầu từ phòng Lưu, đủ thấy Huyền ngoài ngưỡng cửa: giày cao gót cầm tay, chân trần trên gạch lạnh, gấu áo hồng thấm mưa, tóc đen dài vài sợi dính vào má, son phai một nửa. Cô vẫn đẹp đến mức Lưu phải nhìn đi chỗ khác, sợ nhìn lâu sẽ không giữ được lời hứa không bước qua nếu cô không muốn.
```

#### Beat `SC06-VB076`

**`T095`** (LƯU) -> `T095_LUU_66e3790c1036.wav`
```text
Mẹ cô đọc mảnh giấy chưa?
```

**`T096`** (HUYỀN) -> `T096_HUYEN_c9e6ba1696be.wav` *([measured])* 
```text
[measured] Em không biết. Cha bảo cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng.
```

#### Beat `SC06-VB077`

**`T097`** (LƯU) -> `T097_LUU_e59cc751456d.wav`
```text
Cô về phòng đi. Mẹ cô mà thấy cô ở đây, tôi bị đuổi là một chuyện, cô bị gả ngay là chuyện khác.
```

#### Beat `SC06-VB078`

**`T098`** (HUYỀN) -> `T098_HUYEN_e0e4947d4a53.wav`
```text
Anh bảo nếu em không muốn thì cứ đóng cửa lại. Bây giờ em đang đứng ngoài cửa phòng anh. Anh có đóng lại không?
```

#### Beat `SC06-VB079`

**`T099`** (NGƯỜI DẪN) -> `T099_NGUOI_DAN_35f347ba0697.wav` *([sober])* 
```text
[sober] Hai người đứng qua ngưỡng cửa, chỉ một bước chân mà như cả lễ giáo đứng giữa. Huyền kể chuyện cậu Kim, ô tô, cha đã nhận lời người ta, mắt không rời bàn tay Lưu giữ mép cửa. Lưu hỏi mẹ có đọc mảnh giấy không, tai chỉ nghe mưa nhỏ giọt từ gấu áo cô xuống gạch, đều như tiếng tim đang cố tỏ ra bình tĩnh.
```

#### Beat `SC06-VB080`

**`T100`** (LƯU) -> `T100_LUU_a611c69e10a8.wav`
```text
Tôi hỏi cô một câu thôi. Cô tới đây vì sợ bị gả cho Kim, hay vì cô thật sự muốn ở lại?
```

#### Beat `SC06-VB081`

**`T101`** (HUYỀN) -> `T101_HUYEN_342fd92d3b66.wav` *([measured])* 
```text
[measured] Cả hai. Em sợ bị gả. Nhưng em cũng muốn ở lại. Anh đừng bắt em phải nói cho thật đẹp mới được chọn.
```

#### Beat `SC06-VB082`

**`T102`** (NGƯỜI DẪN) -> `T102_NGUOI_DAN_0087d2864f5b.wav` *([sober])* 
```text
[sober] Người trẻ thường bị hỏi một câu rất oan: “Mày yêu thật hay chỉ đang nổi loạn?” Huyền không phân biệt được. Cô chỉ biết lần đầu tiên trong đời, cánh cửa trước mặt không phải do cha mở, mẹ mở hay lễ giáo mở. Cô tự bước qua.
```

#### Beat `SC06-VB083`

**`T103`** (LƯU) -> `T103_LUU_920571c43f78.wav`
```text
Tay cô lạnh quá.
```

**`T104`** (HUYỀN) -> `T104_HUYEN_1c2c3c246982.wav` *([measured])* 
```text
[measured] Anh làm ấm đi.
```

**`T105`** (NGƯỜI DẪN) -> `T105_NGUOI_DAN_b87fb4e9b8ce.wav` *([sober])* 
```text
[sober] Lưu giữ cổ tay Huyền như giữ một trang sách mỏng sợ gió thổi rách, ngón tay chạm chỗ mạch đập nhanh. Hơi ấm tay anh đối lập cái lạnh mưa trên da cô. Ánh đèn dầu hắt qua áo hồng mỏng thấm hơi mưa, chạy trên cổ, bờ vai vừa lộ khi tóc đen dài trượt xuống một bên, ôm đường cong từ eo thon xuống hông và tà áo ướt dính nhẹ vào đùi khi cô bước thêm nửa bước. Son phai một nửa, hơi thở nóng và gần. Lưu nhìn Huyền như quyển sách không dám mở, cũng chẳng muốn đóng: mở sợ rách những trang đầu đời cô, đóng thì cả đời không biết trong ấy viết gì.
```

#### Beat `SC06-VB084`

**`T106`** (NGƯỜI DẪN) -> `T106_NGUOI_DAN_8c4f1567835f.wav`
```text
Huyền biết anh đang nhìn. Lần đầu cô không cúi đầu, không kéo tà áo che lại, không xin lỗi vì mình đẹp. Cô đứng trong vệt sáng đèn dầu, đỏ mặt xấu hổ nhưng vẫn bước gần hơn, để mùi tóc ướt mưa, son phai và trà nguội quyện vào nhau. Trán cô chạm cằm Lưu; tay cô đặt lên ngực áo the đen nghe tim anh đập mạnh. Tay Lưu trượt từ cổ tay xuống eo, dừng trên lớp áo mỏng, cảm hơi ấm thân thể cô qua vải ướt. Ngón tay anh run, định rút về. Huyền giữ tay anh lại.
```

#### Beat `SC06-VB085`

**`T107`** (HUYỀN) -> `T107_HUYEN_c3ff852d86db.wav`
```text
Anh đừng nhìn em như nhìn một quyển sách nữa. Em không phải sách. Em đang ở đây.
```

#### Beat `SC06-VB086`

**`T108`** (LƯU) -> `T108_LUU_9d3376be1690.wav`
```text
Được không?
```

**`T109`** (HUYỀN) -> `T109_HUYEN_83e4923a8543.wav`
```text
Em biết anh sẽ hỏi câu ấy nên em mới dám ở lại.
```

#### Beat `SC06-VB087`

**`T110`** (NGƯỜI DẪN) -> `T110_NGUOI_DAN_0253a6af2c2f.wav`
```text
Đèn dầu nghiêng theo hơi thở, bóng Huyền lớn hơn người thật trên vách: tóc dài xõa lưng, đường cong eo thon trong vòng tay Lưu, tà áo hồng mỏng bay nhẹ rồi yên. Mưa lớn hơn, che tiếng thở không còn đều, để cả nhà ông phán không nghe thấy một cô gái lần đầu được nhìn như đàn bà và tự chọn người đàn ông nhìn mình như thế. Đèn cháy thấp, bóng hai người nhập làm một. Trong nhật ký, chỗ ấy Huyền bỏ trống, không phải vì xấu hổ, mà vì có điều thuộc về riêng cô, chưa muốn ai đọc, kể cả người đang kể chuyện này.
```

#### Beat `SC06-VB088`

**`T111`** (NGƯỜI DẪN) -> `T111_NGUOI_DAN_e3d9bc0069d3.wav` *([sober])* 
```text
[sober] Sáng hôm sau mưa tạnh. Nắng lên vai Huyền, mái tóc rối, vệt son đỏ còn trên cổ áo the đen của Lưu. Huyền soi gương: son phai, tóc chưa chải, nhưng cô không thấy người đàn bà hư như cha dọa. Cô không muốn quay lại làm cô gái cúi đầu nghe “ăn đi”.
```

#### Beat `SC06-VB089`

**`T112`** (HUYỀN) -> `T112_HUYEN_5932b9fc6290.wav` *([measured])* 
```text
[measured] Anh Lưu này, đêm qua... em không quay lại như trước được nữa. Anh đừng để em một mình nghĩ cách. Mình tính với nhau, trước khi nhà em biết.
```

### Cảnh 07 — Giấu giếm và bàn trốn · T113–T132 · 618 từ · VO thật 3:18.48 + pause 11.85s = 3:30.33
- **Chỉ dẫn giọng AI / Diễn xuất:** Trốn bằng tiền ai và ai quyết thay ai? Hài giấu giếm → cửa nhà đóng. Không biến Lưu hoàn hảo.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-91 room tone; guốc mẹ, sách/trà; phố xa; diegetic: Không nhạc diegetic; score: Score nhẹ khi giấu giếm, tắt ở tuyên bố gả.

#### Beat `SC07-VB090`

**`T113`** (MẸ HUYỀN) -> `T113_ME_HUYEN_26c84167f2d8.wav`
```text
Giấy của con đây.
```

**`T114`** (HUYỀN) -> `T114_HUYEN_cf41482f4adb.wav`
```text
Mẹ không đọc à?
```

**`T115`** (MẸ HUYỀN) -> `T115_ME_HUYEN_1007c39541f3.wav`
```text
Mẹ không đọc. Nhưng cuối tuần nhà cậu Kim sang, cha con đã nhận lời người ta rồi. Con đừng làm mẹ khó xử.
```

#### Beat `SC07-VB091`

**`T116`** (HUYỀN) -> `T116_HUYEN_d906ffd3fa2b.wav`
```text
Mẹ ơi, nếu con không thương cậu Kim thì sao?
```

**`T117`** (MẸ HUYỀN) -> `T117_ME_HUYEN_5bdedc71288e.wav`
```text
Bao giờ lấy chồng khắc rõ, con ạ.
```

#### Beat `SC07-VB092`

**`T118`** (NGƯỜI DẪN) -> `T118_NGUOI_DAN_8c6a0f226a6d.wav`
```text
Mẹ Huyền không ác. Bà trả lại mảnh giấy chưa đọc, nhưng không trả quyền chọn chồng. “Bao giờ lấy chồng khắc rõ” là cách bà tránh nhìn thẳng vào câu hỏi của con gái, như năm mười sáu tuổi bà cũng từng tránh câu hỏi của chính mình.
```

#### Beat `SC07-VB093`

**`T119`** (MẸ HUYỀN) -> `T119_ME_HUYEN_2380c000ce71.wav`
```text
Sách gì mà con đọc mãi một trang, mặt đỏ cả lên thế? Đưa mẹ xem nào.
```

#### Beat `SC07-VB094`

**`T120`** (HUYỀN) -> `T120_HUYEN_820837a2eec1.wav`
```text
Dạ, trang này khó ạ. Con đọc mãi chưa hiểu. Mẹ đừng lo, con tự đọc được.
```

#### Beat `SC07-VB095`

**`T121`** (NGƯỜI DẪN) -> `T121_NGUOI_DAN_0b3c20b38397.wav`
```text
Mẹ nhìn sách, rồi cổ áo the đen của Lưu, nơi vệt son đỏ đêm mưa vẫn còn như dấu tay không phai. Huyền đưa tách trà, ngón tay chạm tay anh lâu hơn cần thiết; Lưu kéo cổ áo, mặt đỏ tận tai. Yêu lén thời nay là giấu story, tắt định vị, đổi tên người yêu thành “anh họ”. Huyền có anh họ thật, chỉ tiếc anh họ ấy để son của cô trên cổ áo. Lễ giáo canh con gái rất kỹ, nhưng quên dạy đàn ông giặt áo.
```

#### Beat `SC07-VB096`

**`T122`** (HUYỀN) -> `T122_HUYEN_eacf0dae13de.wav`
```text
Em đếm rồi. Khăn tay tiền mừng tuổi của em là phần lớn; cộng khoản anh dành dụm riêng thì đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, và ăn được một tháng. Anh giữ tiền của anh, em giữ khăn tay này, thứ Bảy mình góp lại ở ga. Anh dạy học, em may vá. Mình sống được.
```

#### Beat `SC07-VB097`

**`T123`** (LƯU) -> `T123_LUU_8632de2ba8a1.wav`
```text
Tiền của anh ít thế này, người ta lại bảo anh dụ con gái nhà ông phán, ăn theo tiền mừng tuổi của em.
```

#### Beat `SC07-VB098`

**`T124`** (HUYỀN) -> `T124_HUYEN_9300b7788f3a.wav`
```text
Anh ăn ít một chút là đủ cả hai. Người ta bảo gì mặc người ta.
```

#### Beat `SC07-VB099`

**`T125`** (LƯU) -> `T125_LUU_34ad40f726a1.wav`
```text
Anh đã tính rồi: thứ Bảy chuyến sớm nhất, vào Nam, anh xin dạy học, em may vá. Anh nghèo thật, không ô tô, không nhà lầu. Có khi cha mẹ từ mặt em. Anh nói hết rồi đấy — em còn muốn đi không?
```

#### Beat `SC07-VB100`

**`T126`** (HUYỀN) -> `T126_HUYEN_3eb4ebd18066.wav`
```text
Em sợ nghèo. Sợ đói nữa. Sợ sau này anh nhìn em rồi hối hận. Nhưng ở nhà... mẹ ngồi cuối bàn, gắp rau, rồi lại bảo em lấy chồng khắc rõ. Em không muốn thế. Anh ăn ít một chút, em may vá, mình thử sống xem.
```

#### Beat `SC07-VB101`

**`T127`** (NGƯỜI DẪN) -> `T127_NGUOI_DAN_6182784c05bd.wav`
```text
Huyền đã đếm tiền, tính phòng, tính cả bữa ăn. Cha cô tính chuyện gả vào nhà giàu, mẹ tính sao cho yên nhà. Chẳng ai hỏi cô muốn sống với ai.
```

#### Beat `SC07-VB102`

**`T128`** (LƯU) -> `T128_LUU_eb72b16fccde.wav`
```text
Thứ Bảy nhé. Chuyến sớm nhất, anh đã hỏi giờ tàu rồi. Anh ra ga trước, tiền của anh giữ chỗ; em mang khăn tay tới góp phần còn lại. Ít áo thôi. Đôi giày kia... để lại đi, chạy không kịp.
```

#### Beat `SC07-VB103`

**`T129`** (HUYỀN) -> `T129_HUYEN_cb9650ae57a6.wav`
```text
Em mang theo chứ. Đôi giày ấy là thứ đầu tiên em tự chọn. Anh không được bỏ nó lại.
```

#### Beat `SC07-VB104`

**`T130`** (NGƯỜI DẪN) -> `T130_NGUOI_DAN_4f0862c04e84.wav`
```text
Hai vé tàu, một gian phòng nhỏ, một tháng ăn ít, một đôi giày không nỡ bỏ lại. Họ chỉ còn chờ qua thứ Năm, thứ Sáu. Nhưng cha Huyền đã chọn ngày trước họ.
```

#### Beat `SC07-VB105`

**`T131`** (CHA HUYỀN) -> `T131_CHA_HUYEN_b5aedba64438.wav`
```text
Cuối tháng này, con về làm dâu nhà cậu Kim. Việc đã định rồi, không bàn nữa.
```

#### Beat `SC07-VB106`

**`T132`** (NGƯỜI DẪN) -> `T132_NGUOI_DAN_ebf6ff09da58.wav`
```text
Đũa Huyền rơi xuống bàn. Mẹ cúi xuống, bà hai che miệng. Ngoài hành lang, Lưu nhặt mảnh giấy “Thứ Bảy”, gấp lại rồi đứng yên. Anh muốn bước vào nói một câu, lại sợ người ta bảo kẻ ở trọ nghèo dụ dỗ con gái chủ nhà. Câu ấy nghẹn lại.
```

### Cảnh 08 — Thứ Bảy không đến · T133–T155 · 992 từ · [NO-HUMOR ZONE] · VO thật 5:12.40 + pause 15.90s = 5:28.30
- **Chỉ dẫn giọng AI / Diễn xuất:** Vì sao thứ Bảy không đến? Phản kháng nghẹn → im lặng tang tóc. NO-HUMOR; tự hại sober, không phương thức/lãng mạn hóa.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-92 phòng đêm; SFX-100 ga xa; SFX-91 nhà ban ngày; diegetic: Không nhạc diegetic; im lặng có room tone; score: Score tối thiểu/rút hẳn ở phòng trọ Lưu và sách trao.

#### Beat `SC08-VB107`

**`T133`** (HUYỀN) -> `T133_HUYEN_bfb2ccc1f80a.wav`
```text
Con không lấy cậu Kim.
```

**`T134`** (CHA HUYỀN) -> `T134_CHA_HUYEN_bf9bbfa956fa.wav`
```text
Mày nói lại xem?
```

**`T135`** (HUYỀN) -> `T135_HUYEN_c60cf4c8d3c1.wav`
```text
Con không thương cậu ấy. Cha chưa hỏi con một câu nào, sao cha đã nhận lời người ta?
```

#### Beat `SC08-VB108`

**`T136`** (CHA HUYỀN) -> `T136_CHA_HUYEN_d7e70987384d.wav`
```text
Con gái nhà này không cần thương trước. Lấy chồng rồi khắc thương. Nhà cậu Kim là tham tá, có ô tô, có của ăn của để. Mày định làm mất thể thống nhà này đến bao giờ?
```

#### Beat `SC08-VB109`

**`T137`** (BÀ HAI) -> `T137_BA_HAI_df7f1c1b6192.wav`
```text
Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.
```

#### Beat `SC08-VB110`

**`T138`** (HUYỀN) -> `T138_HUYEN_2d81071e1269.wav`
```text
Dì... dì thích nhà giàu thì dì... Con không nói nữa. Con chỉ xin cha mẹ hỏi con một câu thôi. Con có muốn không? Sao không ai hỏi con?
```

#### Beat `SC08-VB111`

**`T139`** (CHA HUYỀN) -> `T139_CHA_HUYEN_8bb42832b18e.wav`
```text
Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.
```

#### Beat `SC08-VB112`

**`T140`** (CHA HUYỀN) -> `T140_CHA_HUYEN_ec3538c2398c.wav`
```text
Còn cậu Lưu, nhà tôi không tiện giữ khách nữa. Sáng mai cậu thu xếp đi nơi khác ôn thi.
```

#### Beat `SC08-VB113`

**`T141`** (HUYỀN) -> `T141_HUYEN_ba152f42f3eb.wav`
```text
Cha đuổi anh ấy vì anh ấy nghèo phải không? Anh ấy chỉ... anh ấy chịu nghe con nói thôi mà.
```

#### Beat `SC08-VB114`

**`T142`** (NGƯỜI DẪN) -> `T142_NGUOI_DAN_da991f635ea0.wav`
```text
Huyền chỉ nói được một câu: “Con không lấy.” Mẹ cô cúi xuống chén cơm. Bà chưa từng được nói câu ấy với ai.
```

#### Beat `SC08-VB115`

**`T143`** (HUYỀN) -> `T143_HUYEN_e700b498c07a.wav`
```text
Mẹ ơi, con xin mẹ một lần thôi. Mẹ đưa mảnh giấy này cho anh Lưu. Mẹ không đọc cũng được. Mẹ chỉ đưa thôi.
```

#### Beat `SC08-VB116`

**`T144`** (MẸ HUYỀN) -> `T144_ME_HUYEN_a94c481da48c.wav`
```text
Sáng mai mẹ đưa. Đêm nay cha con còn thức. Con ngủ đi, đừng làm mẹ khó xử nữa.
```

#### Beat `SC08-VB117`

**`T145`** (NGƯỜI DẪN) -> `T145_NGUOI_DAN_e4c372fd6387.wav`
```text
Huyền ngồi bên cánh cửa gỗ lạnh, ôm khăn tay tiền. Mưa gõ mái ngói, nhưng phòng đối diện không còn tiếng lật sách. Lá thư đến muộn không vì người viết chậm, mà vì người cầm thư sợ: mẹ sợ cha, sợ mất thể thống, sợ con khổ, sợ điều mình không dám làm năm mười sáu tuổi. Bà giữ giấy trong tay áo suốt đêm, tự nhủ sáng mai đưa cũng chưa muộn.
```

#### Beat `SC08-VB118`

**`T146`** (NGƯỜI DẪN) -> `T146_NGUOI_DAN_b73647cd8403.wav`
```text
Cùng đêm ấy, trong phòng trọ gần ga, đèn dầu cháy cạn bên sách sờn gáy. Chiều tối Lưu đã quay lại cổng nhà ông phán; cổng đóng, người gác bảo nhà có việc cưới xin, khách trọ cũ không được vào. Bạn trọ báo nhà Kim đã đưa sính lễ, Huyền bị nhốt, áo cưới đã đặt may. Lưu nhớ tiếng cô cười, khăn tay tiền cô vẫn giữ, câu “cả hai, nếu anh ăn ít”, vệt son trên cổ áo mình. Anh không có tiền chuộc, không quen ai mở được cổng ấy, quê xa, chỗ trọ học vừa bị đuổi.
```

#### Beat `SC08-VB119`

**`T147`** (LƯU) -> `T147_LUU_db76004db8d5.wav`
```text
Cô ấy có nhắn gì không?
```

**`T148`** (BẠN TRỌ) -> `T148_BAN_TRO_a7e87ea70ed8.wav`
```text
Không. Cổng nhà ông phán đóng từ tối, có người canh. Sính lễ đưa rồi, người ta bảo cuối tháng cưới. Anh đừng quay lại cổng nữa, họ đuổi đấy.
```

#### Beat `SC08-VB120`

**`T149`** (NGƯỜI DẪN) -> `T149_NGUOI_DAN_90f01a7b575c.wav` *([sober])* 
```text
[sober] Lưu nhìn mảnh giấy “Thứ Bảy” trong sách, đếm tiền dành dụm của mình, rồi nhìn chỗ Huyền sẽ đặt khăn tay tiền. Bạn trọ bảo sang nhờ thầy cũ nói một câu. Lưu lắc đầu: người ta sẽ bảo kẻ ở trọ nghèo dụ con gái ông phán bỏ nhà, anh không muốn Huyền mang tiếng vì mình. Anh biết cô bị nhốt, bị ép cưới, không phải đổi ý. Thứ Bảy chưa tới, nhưng sính lễ đã đưa, cổng có người canh, thư không tới. Lưu mở cuốn sổ, nhìn địa chỉ nhà thầy cũ đã ghi từ ngày mới lên Hà Nội. Anh gấp sổ lại. Chuyện học hành, anh từng dám xin thầy giúp. Chuyện này, anh không dám. Anh ngồi nghe còi tàu xa, không nghĩ ra nếu không trốn được thì học tiếp để làm gì.
```

#### Beat `SC08-VB121`

**`T150`** (NGƯỜI DẪN) -> `T150_NGUOI_DAN_50687ca89855.wav` *([sober])* 
```text
[sober] Đừng lãng mạn hóa sự ra đi của một người trẻ. Không phải một lá thư muộn giết Lưu, cũng không phải Huyền im lặng đồng ý. Anh bị đuổi, cổng có người canh, sính lễ chạy trước thứ Bảy, tiền và quan hệ đều không có, quê xa, chỗ trọ học và kỳ thi sụp xuống, thư bị giữ trong tay áo mẹ Huyền. Tự trọng lại khiến anh không chịu gõ cửa nhà thầy cũ xin giúp. Nếu thư đến kịp, nếu anh chịu xin một người giữ mình lại một đêm, có lẽ đã khác.
```

#### Beat `SC08-VB122`

**`T151`** (MẸ HUYỀN) -> `T151_ME_HUYEN_49265076a9c2.wav`
```text
Tôi đến muộn mất rồi.
```

**`T152`** (NGƯỜI DẪN) -> `T152_NGUOI_DAN_32c73371e9fc.wav`
```text
Phòng trọ vẫn mùi dầu đèn, sách mở trang cũ như anh chỉ vừa bước ra ngoài. Mẹ đặt mảnh giấy Huyền lên bàn cạnh sách, vẫn gấp nguyên chưa ai bóc: “Đêm nay. Ga tàu. Em sẽ tới. Anh đừng đi một mình.” Rồi bà cầm cuốn sách sờn gáy của Lưu lên, mảnh giấy hẹn “Thứ Bảy” vẫn kẹp giữa những trang sách, mang về nhà ông phán. Chỉ chậm một đêm. Đời người đôi khi chỉ chậm một đêm là không còn đường quay lại.
```

#### Beat `SC08-VB123`

**`T153`** (NGƯỜI DẪN) -> `T153_NGUOI_DAN_4999c54df404.wav` *([sober])* 
```text
[sober] Về nhà, mẹ đặt cuốn sách sờn gáy của Lưu vào tay Huyền, mảnh giấy “Thứ Bảy” vẫn nằm giữa trang. Trong phòng khách, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi. Hoa cưới ngọt đến ngạt. Huyền ôm sách, mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận. Người ta đo áo cho cô, không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.
```

#### Beat `SC08-VB124`

**`T154`** (CHA HUYỀN) -> `T154_CHA_HUYEN_d1340f960df9.wav`
```text
Khóc xong rồi thì chuẩn bị cưới. Nhà người ta không chờ được đâu. Đừng làm mất thể thống nữa.
```

#### Beat `SC08-VB125`

**`T155`** (NGƯỜI DẪN) -> `T155_NGUOI_DAN_7aead1016a2a.wav`
```text
Thứ Bảy không đến. Hai vé tàu không ai mua. Giày cao gót Huyền không nỡ bỏ nằm góc phòng cạnh khăn tay tiền buộc chặt. Đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống, chỉ thiếu một điều: cô dâu có muốn lấy chồng không. Huyền không khóc nữa. Im lặng của cô đáng sợ hơn tiếng khóc.
```

### Cảnh 09 — Đám cưới không chú rể · T156–T181 · 755 từ · VO thật 4:01.12 + pause 15.95s = 4:17.07
- **Chỉ dẫn giọng AI / Diễn xuất:** Hôn nhân tử tế trên giấy thiếu điều gì? Hài cưới trưởng giả → phòng ngủ lạnh. Không cười bệnh/Huyền; Kim đa chiều.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-90 khách cưới/ly tách; SFX-92 phòng ngủ đêm; diegetic: BGM-43 nhạc cưới diegetic buồn trống + khách cưới; score: Score rút dưới nhạc cưới; phòng ngủ gần như chỉ room tone/nhẫn.

#### Beat `SC09-VB126`

**`T156`** (KIM) -> `T156_KIM_75c87a9bd90d.wav` *([confident])* 
```text
[confident] Em cười lên. Người ta đang nhìn vợ anh đấy.
```

**`T157`** (HUYỀN) -> `T157_HUYEN_a72b4715c8c6.wav`
```text
Họ nhìn em... hay nhìn cái áo, cái nhẫn anh vừa khoe? Em cười không nổi.
```

#### Beat `SC09-VB127`

**`T158`** (NGƯỜI DẪN) -> `T158_NGUOI_DAN_55c5c80fd618.wav`
```text
Khách cười, tưởng cô dâu đùa. Huyền cũng cười gượng, tay nắm chặt chiếc nhẫn rộng. Kim vẫn giữ cổ tay cô, quay sang nâng ly với khách. Áo gấm đỏ, tóc xõa, cả phòng nhìn cô; cô chỉ muốn ngồi xuống đâu đó khuất mắt.
```

#### Beat `SC09-VB128`

**`T159`** (KHÁCH) -> `T159_KHACH_df3763737f01.wav`
```text
Đẹp đôi quá! Cô dâu xinh, chú rể tham tá, có ô tô riêng, nhà riêng, răng vàng sáng cả bàn tiệc. Ông phán gả con vào chỗ tử tế rồi.
```

#### Beat `SC09-VB129`

**`T160`** (CHA HUYỀN) -> `T160_CHA_HUYEN_8e5cba11e145.wav`
```text
Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.
```

#### Beat `SC09-VB130`

**`T161`** (NGƯỜI DẪN) -> `T161_NGUOI_DAN_2c364bb1af14.wav`
```text
Cha Huyền đã xem kỹ chức, xe và nhà của Kim. Ông chỉ không hỏi con gái mình một câu: con có muốn không?
```

#### Beat `SC09-VB131`

**`T162`** (MẸ HUYỀN) -> `T162_ME_HUYEN_083df6cf3960.wav`
```text
Nắm tay lại kẻo nhẫn rơi con ạ. Về nhà chồng, cái gì không vừa cũng phải nhẫn nhịn cho vừa.
```

#### Beat `SC09-VB132`

**`T163`** (HUYỀN) -> `T163_HUYEN_522693ba499a.wav`
```text
Mẹ ơi, ngày cưới cha, mẹ có cười không?
```

**`T164`** (MẸ HUYỀN) -> `T164_ME_HUYEN_c1a3db891431.wav`
```text
Mẹ không nhớ nữa. Lâu quá rồi.
```

#### Beat `SC09-VB133`

**`T165`** (NGƯỜI DẪN) -> `T165_NGUOI_DAN_310469bb693e.wav` *([dryly])* 
```text
[dryly] Người ta đã đo áo gấm, sính lễ và thể thống. Chỉ chiếc nhẫn trên tay Huyền là không ai đo cho vừa. Một sơ suất nhỏ trong cuộc hôn nhân được tính toán rất kỹ.
```

#### Beat `SC09-VB134`

**`T166`** (KIM) -> `T166_KIM_a0c58c4f2e32.wav`
```text
Vợ tôi là người đẹp nhất Hà Nội đấy. Tân thời, biết giao thiệp, đi đâu cũng nở mặt chồng. Sau này các ông cứ nhìn vợ tôi mà biết nhà tôi ra sao.
```

#### Beat `SC09-VB135`

**`T167`** (KHÁCH) -> `T167_KHACH_cab8e97a130e.wav`
```text
Mang đi đâu cũng thắng! Cậu Kim chọn vợ khéo thật.
```

**`T168`** (HUYỀN) -> `T168_HUYEN_0b1a1b5a3b67.wav`
```text
Anh Kim này, anh biết em thích gì không?
```

#### Beat `SC09-VB136`

**`T169`** (KIM) -> `T169_KIM_6fc153ffb062.wav`
```text
Em thích làm đẹp chứ gì. Sáng uốn tóc, chiều thử áo, tối tiếp khách. Vợ tham tá phải ra dáng phu nhân, thế là sướng nhất rồi còn gì.
```

#### Beat `SC09-VB137`

**`T170`** (NGƯỜI DẪN) -> `T170_NGUOI_DAN_50a04bc52e1e.wav`
```text
Kim biết áo nào làm vợ đẹp, cười sao khách vui. Cô thích gì, anh chưa hỏi.
```

#### Beat `SC09-VB138`

**`T171`** (NGƯỜI DẪN) -> `T171_NGUOI_DAN_2709dda4f60e.wav` *([dryly])* 
```text
[dryly] Đêm tân hôn, Huyền tháo trang sức trước gương. Đáy rương mẹ gấp áo trắng thơm mùi long não, đặt cạnh đôi vòng và cái kiềng hồi môn cha mẹ trao ngày cưới. Huyền giấu sách của Lưu và cuốn nhật ký xuống dưới. Kim chưa từng nhìn thấy mấy thứ ấy.
```

#### Beat `SC09-VB139`

**`T172`** (KIM) -> `T172_KIM_9b95a7da7c89.wav`
```text
Sao em tháo nhẫn ra rồi? Mai họ hàng sang chơi, em đeo vào cho người ta thấy. Vợ anh mà tay không, người ta lại tưởng nhà anh keo kiệt.
```

#### Beat `SC09-VB140`

**`T173`** (HUYỀN) -> `T173_HUYEN_70ceba9016d9.wav`
```text
Nhẫn rộng lắm. Em đeo vào cứ sợ rơi.
```

**`T174`** (KIM) -> `T174_KIM_3a61e6e95f13.wav` *([confident])* 
```text
[confident] Rộng thì mai anh bảo thợ sửa. Còn đêm nay... anh không động vào em đâu. Em đừng sợ.
```

#### Beat `SC09-VB141`

**`T175`** (HUYỀN) -> `T175_HUYEN_3836ff546952.wav`
```text
Anh... tôn trọng em à?
```

**`T176`** (KIM) -> `T176_KIM_f9623454e0e0.wav`
```text
Bác sĩ dặn anh phải kiêng một thời gian. Anh đang chữa bệnh phong tình. Đàn ông bây giờ mắc bệnh ấy là chuyện thường, người ta còn năm lần bảy lượt. Anh thế này là ngoan lắm rồi, mợ biết chưa?
```

#### Beat `SC09-VB142`

**`T177`** (NGƯỜI DẪN) -> `T177_NGUOI_DAN_47aa92ed01d9.wav` *([dryly])* 
```text
[dryly] Cha Huyền duyệt kỹ chức, xe và nhà của Kim, chỉ quên sức khỏe chú rể. Kim tự hào vì bác sĩ dặn kiêng thì kiêng. Trong đầu anh, đàn ông mắc bệnh mà chịu nghe lời bác sĩ đã là người chồng có đạo đức. Huyền lấy chồng mới biết đạo đức cũng có loại cần đơn thuốc.
```

#### Beat `SC09-VB143`

**`T178`** (KIM) -> `T178_KIM_7344f5c1d322.wav`
```text
Nhưng anh nhớ vợ anh lắm. Kiêng thì kiêng, ôm một lát chắc không sao.
```

#### Beat `SC09-VB144`

**`T179`** (NGƯỜI DẪN) -> `T179_NGUOI_DAN_86f36ea649d9.wav`
```text
Rồi đêm nào cũng thế. Kim ôm Huyền, khêu dậy ham muốn của vợ, nhớ bác sĩ dặn kiêng bệnh phong tình, rồi quay lưng ngáy. Huyền vừa ghê mùi rượu, bệnh tật, vừa xấu hổ vì cơ thể vẫn muốn được ôm tiếp. Cô không xấu hổ vì ham muốn, mà vì nó bị người mình không yêu đánh thức rồi bỏ mặc giữa chừng, như món đồ hứng lên nghịch một lát rồi chán. Lễ giáo dạy cô khao khát là hư. Nằm nghe chồng ngáy, cô tự hỏi: vậy kẻ khêu dậy nó rồi bỏ mặc sao lại là chồng tử tế?
```

#### Beat `SC09-VB145`

**`T180`** (HUYỀN) -> `T180_HUYEN_f5c0c099f1f5.wav`
```text
Anh Kim, nếu em không đẹp nữa, anh còn cưới em không?
```

**`T181`** (NGƯỜI DẪN) -> `T181_NGUOI_DAN_c34185aea7a4.wav`
```text
Không ai trả lời Huyền. Mấy hôm sau cô đau đầu, bỏ cơm. Kim sai nấu cháo hành, tự bưng lên, đắp chăn vụng đến che cả mặt; Huyền bật cười, lòng mềm đi một lúc. Sáng sau anh lại giao việc: tối tiếp khách quan trọng, mặc áo ôm eo, cười nhiều, người này gật đầu thì mối làm ăn thành. Cô không biết nên nhớ bát cháo hay câu dặn ấy. Vị khách sắp tới là Tân.
```

### Cảnh 10 — Tiếp đãi mặn mà hơn nữa · T182–T211 · 1024 từ · VO thật 5:00.64 + pause 19.35s = 5:19.99
- **Chỉ dẫn giọng AI / Diễn xuất:** Kim cấp phép tự do đến đâu? Hài Âu hóa → nguy hiểm ngọt. Tân không tài tử; không sheer focal trong voice/hình.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-93 phố/trường đua xa; SFX-97 parlor khách/ly rượu; diegetic: BGM-44 khiêu vũ/parlor muffled khi tiệc; ô tô 1930s; score: Score châm biếm mỏng, rút ở tủ gương/trả sách.

#### Beat `SC10-VB146`

**`T182`** (KIM) -> `T182_KIM_66992fe58cca.wav`
```text
Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, nhà ở Hà Nội hai mươi nóc cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. Người sung sướng nhất đời đấy.
```

#### Beat `SC10-VB147`

**`T183`** (TÂN) -> `T183_TAN_f216560b7c78.wav` *([confident])* 
```text
[confident] Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên phải tự tìm việc vui thôi. Chị nhà hôm nay đẹp hơn cả trường đua này.
```

#### Beat `SC10-VB148`

**`T184`** (HUYỀN) -> `T184_HUYEN_0282e8f31c37.wav`
```text
Anh Tân nói thế, chồng em lại tưởng anh đang khen ngựa của anh ấy.
```

#### Beat `SC10-VB149`

**`T185`** (NGƯỜI DẪN) -> `T185_NGUOI_DAN_a5396f208224.wav`
```text
Huyền nghe kỹ một mục trong lời giới thiệu: Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sống một mình hưởng lạc thú. Kim gọi thế là sung sướng. Huyền, người bị chồng khêu dậy rồi bỏ mặc mỗi đêm, nghe khác hẳn.
```

#### Beat `SC10-VB150`

**`T186`** (HUYỀN) -> `T186_HUYEN_86c69ce8af52.wav`
```text
Ngồi nhờ xe anh Tân mà về đến nhà mới biết mình còn sống đây.
```

#### Beat `SC10-VB151`

**`T187`** (TÂN) -> `T187_TAN_b4b14d2ca531.wav`
```text
Nếu không để đi nhanh thì dùng xe hơi làm gì, thưa chị? Tuy vậy tôi luôn rất cẩn thận. Nhất là khi trên xe có người đẹp.
```

#### Beat `SC10-VB152`

**`T188`** (KIM) -> `T188_KIM_e135938199e9.wav`
```text
Anh vào chơi một lát đã. Bạn cũ với nhau, sao lại thế? Huyền, pha chè, lấy thuốc mời anh Tân đi. Tiếp khách cho ra dáng phu nhân vào.
```

#### Beat `SC10-VB153`

**`T189`** (NGƯỜI DẪN) -> `T189_NGUOI_DAN_ec71812d14ac.wav` *([dryly])* 
```text
[dryly] Đêm hôm ấy, Kim lại khêu dậy rồi bỏ mặc vợ. Huyền nằm cạnh chồng mà tưởng tượng đó là Tân, xấu hổ vì ý nghĩ ấy, nhưng không xua nó đi được.
```

#### Beat `SC10-VB154`

**`T190`** (HUYỀN) -> `T190_HUYEN_2e09f292c0e6.wav`
```text
Mình hỏng thật rồi sao?
```

**`T191`** (NGƯỜI DẪN) -> `T191_NGUOI_DAN_f2b69a9ad67c.wav`
```text
Chủ nhật sau, Kim về quê. Tân đem xe đến đón hai vợ chồng, không biết Kim vắng nhà, bắt gặp Huyền trước tủ gương trong áo cánh mỏng, tóc xõa xuống lưng. Cô biết hắn nhìn, cố tình dềnh dàng vài giây. Ở nhà, Kim chỉ nhìn xem vợ có làm anh nở mặt không. Tân nhìn lâu đến mức cô phải quay đi trước.
```

#### Beat `SC10-VB155`

**`T192`** (TÂN) -> `T192_TAN_50f11d93199c.wav` *([confident])* 
```text
[confident] Bẩm... thế ra anh Kim không có nhà?
```

**`T193`** (HUYỀN) -> `T193_HUYEN_4f0d111f496d.wav`
```text
Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.
```

#### Beat `SC10-VB156`

**`T194`** (TÂN) -> `T194_TAN_b2e484233655.wav`
```text
Thôi, chị cho phép... Tôi đi một mình vậy.
```

**`T195`** (NGƯỜI DẪN) -> `T195_NGUOI_DAN_29a2d16cbb99.wav` *([dryly])* 
```text
[dryly] Tân đi rồi, Huyền vừa vui vừa xấu hổ. Chiều ấy cô soi gương hai lần, tự mắng mình, rồi lại nhớ ánh mắt hắn ở ngưỡng cửa.
```

#### Beat `SC10-VB157`

**`T196`** (KIM) -> `T196_KIM_58a607c6a404.wav`
```text
Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.
```

#### Beat `SC10-VB158`

**`T197`** (HUYỀN) -> `T197_HUYEN_585a1f354f3f.wav`
```text
Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.
```

#### Beat `SC10-VB159`

**`T198`** (KIM) -> `T198_KIM_4b53392d1b79.wav` *([confident])* 
```text
[confident] Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.
```

#### Beat `SC10-VB160`

**`T199`** (HUYỀN) -> `T199_HUYEN_68febe8e8d4f.wav` *([measured])* 
```text
[measured] Em tiếp mặn mà hơn, nhỡ người ta hiểu lầm thì sao?
```

**`T200`** (KIM) -> `T200_KIM_bdbfee37bb1c.wav` *([confident])* 
```text
[confident] Ai hiểu lầm? Tôi là chồng mợ, tôi còn không hiểu lầm, thiên hạ lấy quyền gì mà hiểu lầm? Đến đâu là việc của mợ. Đừng làm anh mất mặt. Tân là thần tài của nhà này, mối làm ăn của anh nằm trong tay anh ấy. Mợ tiếp cho chu đáo, nhà mình mới phất lên được.
```

#### Beat `SC10-VB161`

**`T201`** (NGƯỜI DẪN) -> `T201_NGUOI_DAN_281328234e31.wav` *([dryly])* 
```text
[dryly] Huyền cúi mặt, trong bụng nhẹ hẳn. Từ lần sau Tân đến, cô tiếp hắn thân mật hơn, chồng còn khen văn minh. Một buổi, Kim sai người hầu dọn đáy rương lấy chỗ để áo mới; sách sờn gáy của Lưu và cuốn nhật ký bị mang xuống phòng khách, Kim bảo đồ cũ thì bỏ đi. Tân cúi nhặt, không mở một trang, đặt lại vào tay Huyền: “Đồ của chị nhà, giữ lâu thế chắc quý.” Kim cười, tưởng bạn lịch sự. Huyền ôm sách, nhớ mãi hắn không lật trang nào. Tân ra về, không đòi cô cảm ơn, không hẹn gặp riêng.
```

#### Beat `SC10-VB162`

**`T202`** (KIM) -> `T202_KIM_5abd5e7c3efd.wav`
```text
Tốt lắm, thế mới phải. Tuy e đơ-vơ-nuy tre pham đuy mông-đờ. Vợ anh giờ ra dáng phu nhân tân thời rồi.
```

#### Beat `SC10-VB163`

**`T203`** (TÂN) -> `T203_TAN_39fca5a52c5e.wav`
```text
Chị xét đoán tôi nhầm cả. Tôi chưa lấy vợ nữa vì quan niệm ái tình khác thiên hạ. Mục đích của ái tình không phải hôn sự. Bao nhiêu người say mê nhau, cưới nhau rồi chán nhau. Hôn nhân làm hại ái tình. Thà không lấy nhau, cứ mãi khổ vì nhau, nghĩa là yêu nhau.
```

#### Beat `SC10-VB164`

**`T204`** (HUYỀN) -> `T204_HUYEN_d1e5efc59ae9.wav`
```text
Anh nghĩ thế thì còn ai dám yêu anh nữa? Mà hôm ấy... sao anh không mở sách của em?
```

#### Beat `SC10-VB165`

**`T205`** (TÂN) -> `T205_TAN_28aed1f0c510.wav`
```text
Vì nó không phải của tôi. Còn lấy vợ... tôi có tiền, gia thế, học thức mà chẳng vui. Cái thiếu là lòng yêu. Người mình muốn yêu lại không được yêu mình. Hiểu nhau đâu dễ như thiên hạ tưởng.
```

#### Beat `SC10-VB166`

**`T206`** (NGƯỜI DẪN) -> `T206_NGUOI_DAN_dfb99b5df993.wav`
```text
Sau buổi ấy Tân đến luôn, mời tiệc luôn. Kim chỉ thấy vợ tiếp bạn thân mật và mối làm ăn đang đẹp dần.
```

#### Beat `SC10-VB167`

**`T207`** (TÂN) -> `T207_TAN_f9a1dcbe30d4.wav` *([confident])* 
```text
[confident] Anh Kim này, bà Hội là vợ một người bạn quá cố của tôi, góa chồng mấy năm nay, muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng, hai người đàn bà có bạn đường cho vui, tôi cũng khỏi mang tiếng thị phi.
```

#### Beat `SC10-VB168`

**`T208`** (HUYỀN) -> `T208_HUYEN_1d31a986ee3d.wav`
```text
Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.
```

#### Beat `SC10-VB169`

**`T209`** (KIM) -> `T209_KIM_deb2798ee9de.wav`
```text
Bất tiện cái gì? Ba người đi với nhau, có bà Hội làm chứng, ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới, Âu hóa, mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân, anh nhớ lái cẩn thận, đường Lạng Sơn rừng núi, đừng phóng bạt mạng.
```

#### Beat `SC10-VB170`

**`T210`** (TÂN) -> `T210_TAN_46fc36ebb62d.wav` *([confident])* 
```text
[confident] Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến, chị nhà sửa soạn sẵn, mời bà Hội uống chén nước rồi đi ngay. Chiều tối mai đã về Hà Nội rồi.
```

#### Beat `SC10-VB171`

**`T211`** (NGƯỜI DẪN) -> `T211_NGUOI_DAN_6945add9257b.wav`
```text
Huyền cãi một câu cho phải phép, trong bụng sướng mê tơi. Sáng mai ô tô ấy đưa vợ lên Tam Thanh, bà Hội ngủ gật dưới gốc cây, Tân cầm tay cô nói: tôi yêu Huyền mất rồi.
```

### Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng · T212–T222 · 484 từ · VO thật 2:30.16 + pause 8.20s = 2:38.36
- **Chỉ dẫn giọng AI / Diễn xuất:** Lời hứa trong xe tối có thật ngoài ga sáng? Picnic nhẹ → xe cánh đồng → hook thư. NO-HUMOR gợi tình; reach-safe.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** Gió đồi/chim/suối xa; đêm cánh đồng côn trùng, động cơ nguội; diegetic: Không nhạc diegetic; radio/nhạc xe chỉ nếu packet chốt, ưu tiên gió/động cơ; score: Score lãng mạn mỏng nhưng lạnh dần ở lời hứa.

#### Beat `SC11-VB172`

**`T212`** (NGƯỜI DẪN) -> `T212_NGUOI_DAN_9468e0572df0.wav`
```text
Sáng hôm sau, Tân lái xe đưa Huyền và bà Hội đi Tam Thanh. Bà Hội ngủ gật trên xe, tới đồi cỏ lại nằm ngủ dưới gốc cây sau bữa picnic. Có mặt để Kim yên tâm, rồi ngủ để hai người kia được riêng.
```

#### Beat `SC11-VB173`

**`T213`** (NGƯỜI DẪN) -> `T213_NGUOI_DAN_9406f49af664.wav`
```text
Huyền và Tân đi riêng tới một hòn đá nhìn xuống thung lũng. Hắn cầm tay cô, hôn cô rất lâu. Huyền biết thế là sai với Kim, nhưng vẫn không rút tay lại.
```

#### Beat `SC11-VB174`

**`T214`** (HUYỀN) -> `T214_HUYEN_bf2b1bcbdafd.wav`
```text
Anh Tân, mình đang làm gì thế này?
```

**`T215`** (TÂN) -> `T215_TAN_cbd22cb0134d.wav`
```text
Làm điều Kim không biết làm với em. Nhìn em như một người đàn bà, và muốn em như một người đàn bà.
```

#### Beat `SC11-VB175`

**`T216`** (NGƯỜI DẪN) -> `T216_NGUOI_DAN_822a68a75a2e.wav`
```text
Sau chuyến Lạng Sơn, ô tô của Tân thành căn phòng kín đáo nhất Hà Nội. Nhiều đêm hắn đỗ bên vệ đường thuộc địa, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, đèn nhỏ xanh mờ, kính phủ hơi nước. Ánh đèn lướt trên cổ Huyền, tóc đen trượt xuống một bên, áo dài mỏng đã nới cổ; son cô lem lên cổ áo vét trắng, vòng tay qua cổ hắn, hơi thở quyện mùi da ghế và cỏ đêm. Chuyện trong xe không còn dừng ở nụ hôn. Huyền biết mình phản bội chồng, cũng biết lần đầu sau Lưu có người muốn cô đến cùng, không khêu dậy rồi quay lưng như Kim.
```

#### Beat `SC11-VB176`

**`T217`** (TÂN) -> `T217_TAN_e92c271d42dd.wav`
```text
Ngày mười lăm này, năm giờ sáng, em ra ga Hàng Cỏ. Anh lấy hai vé vào Sài Gòn, từ đó mình sang Pháp. Đeo vòng ngọc anh tặng, anh sẽ nhận ra em giữa sân ga.
```

#### Beat `SC11-VB177`

**`T218`** (HUYỀN) -> `T218_HUYEN_cb5d34a1fc8a.wav`
```text
Anh hứa thật không? Hôm anh trả sách, anh không mở một trang, em tin anh vì thế. Nhưng hứa trong xe tối thì khác.
```

#### Beat `SC11-VB178`

**`T219`** (TÂN) -> `T219_TAN_aba45bfeccd1.wav` *([confident])* 
```text
[confident] Anh sẽ viết thư, ghi rõ ngày, ga, giờ. Anh đã dặn người quen ở Hải Phòng giữ một phòng đêm mười lăm, xuống tàu có chỗ nghỉ rồi mới tính vé Sài Gòn. Vòng ngọc để anh nhận ra em. Thế đủ thật chưa?
```

#### Beat `SC11-VB179`

**`T220`** (NGƯỜI DẪN) -> `T220_NGUOI_DAN_5df6642efd1c.wav`
```text
Xe về Hà Nội, Huyền tóc rối, son phai một nửa, tay nắm vòng ngọc lạnh. Cô biết Tân trăng hoa, đã bỏ vợ, nói hôn nhân hại ái tình. Nhưng hắn từng trả sách không mở một trang, nay hứa có ngày, ga, giờ, cả phòng nghỉ ở Hải Phòng. Cô tự nhủ với người khác hắn thế, với mình chắc khác. Tân chưa hỏi cô buồn như Lưu; được giữ bí mật và được muốn đến cùng, cô dễ nhầm với được yêu.
```

#### Beat `SC11-VB180`

**`T221`** (KIM) -> `T221_KIM_d9da0e26fab6.wav`
```text
Ngần ấy việc mà đi chóng nhỉ. Nói chứ có xe cũng tiện thật.
```

#### Beat `SC11-VB181`

**`T222`** (NGƯỜI DẪN) -> `T222_NGUOI_DAN_6ea30fedae7b.wav`
```text
Kim không biết chiếc xe ấy vừa đưa vợ mình đi đâu. Anh ta chỉ biết từ hôm ấy, người ta ở quán cà phê bắt đầu nhắc tên Huyền rồi cười. Và anh ta dặn người hầu một câu: thư lạ gửi cho bà, phải trình ông trước.
```

### Cảnh 12 — Lá thư trình lên buổi sáng · T223–T241 · 715 từ · [NO-HUMOR ZONE] · VO thật 3:51.68 + pause 12.70s = 4:04.38
- **Chỉ dẫn giọng AI / Diễn xuất:** Ai mở cửa, ai bước qua, ai bỏ mặc? Đối chất khô, không punchline. NO-HUMOR; trách nhiệm không chia đều nhưng đọc plain.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-91 room tone nhà giàu; bếp xa; diegetic: Không nhạc diegetic; score: Score rút ở đối chất, chỉ motif nhẫn/thư.

#### Beat `SC12-VB182`

**`T223`** (NGƯỜI HẦU) -> `T223_NGUOI_HAU_5c01e4c777be.wav`
```text
Thưa ông, người của ông Tân đưa thư cho bà. Ông dặn thư lạ gửi bà phải trình ông trước, nên con đem lên ngay.
```

#### Beat `SC12-VB183`

**`T224`** (NGƯỜI DẪN) -> `T224_NGUOI_DAN_3dd03ebe20ad.wav`
```text
Kim đọc thư lần đầu ngay buổi sáng ấy. Thư Tân ghi ngày mười lăm, năm giờ sáng, ga Hàng Cỏ, hai vé vào Sài Gòn nối chuyến sang Pháp, người quen ở Hải Phòng đã giữ phòng một đêm, dặn Huyền mang áo trắng, nhật ký, đeo vòng ngọc để hắn nhận ra, đừng để Kim biết. Chỉ một lá thư, một người hầu làm đúng lệnh, và người chồng đọc lời hẹn trước khi vợ chạm vào phong bì.
```

#### Beat `SC12-VB184`

**`T225`** (HUYỀN) -> `T225_HUYEN_cbda8782f7a6.wav`
```text
Anh đọc thư của em à?
```

**`T226`** (KIM) -> `T226_KIM_f0130aa3d55c.wav`
```text
Thư của Tân hẹn vợ tôi ngày mười lăm ra ga Hàng Cỏ, đeo vòng ngọc để hắn nhận ra. Vòng đâu?
```

#### Beat `SC12-VB185`

**`T227`** (HUYỀN) -> `T227_HUYEN_55026ed34cd7.wav`
```text
Đây. Em không chối.
```

**`T228`** (KIM) -> `T228_KIM_0c1d29e117b4.wav`
```text
Tôi bảo mợ tiếp bạn tôi cho chu đáo. Tôi không bảo mợ nhận vòng, nhận thư, hẹn ngày bỏ trốn với hắn.
```

#### Beat `SC12-VB186`

**`T229`** (HUYỀN) -> `T229_HUYEN_a7a50d92dbc0.wav`
```text
Anh bảo em tiếp anh ấy cho chu đáo... em nghe lời anh, rồi em... không, phần sau là em. Em biết anh Tân không phải người chỉ có mình em. Câu anh ấy nói em là người đầu tiên, em cũng nửa tin nửa không. Vậy mà em vẫn giữ hẹn. Em không đổ hết cho anh được.
```

#### Beat `SC12-VB187`

**`T230`** (HUYỀN) -> `T230_HUYEN_baeb6b2721bc.wav`
```text
Ở nhà, anh chỉ nhìn xem em có làm anh nở mặt không. Anh Tân nhìn em... khác. Em muốn có người muốn em thật. Em cũng giận anh, muốn anh mất mặt một lần xem sao. Rồi em tự bảo ra ga là còn đường đi. Em nói thế thôi, chứ lúc ấy em có hiểu hết mình đâu.
```

#### Beat `SC12-VB188`

**`T231`** (KIM) -> `T231_KIM_1431614e2e1e.wav`
```text
Mợ tưởng tôi chỉ giận mất mặt à? Khoe vợ, nịnh Tân vì mối làm ăn, tôi có làm. Nhưng tôi cũng tưởng cưới rồi vợ sẽ ở lại. Đêm mợ đau đầu bỏ cơm, tôi bưng cháo hành lên, đắp chăn vụng che cả mặt, mợ còn cười. Tôi nghĩ nhà này, xe này, tôi kiêng bệnh ngoan thế là đủ tốt rồi. Giờ hắn hẹn mợ ra ga, cả phố cười, mối làm ăn tan. Vợ không thương tôi, tôi còn chịu được. Bị vợ với bạn cùng lừa thì không.
```

#### Beat `SC12-VB189`

**`T232`** (HUYỀN) -> `T232_HUYEN_592486ca295e.wav` *([measured])* 
```text
[measured] Anh giận vì mất em... hay vì người ta sắp cười anh? Đêm em đau đầu, anh bưng cháo lên, em nhớ chứ. Nhưng anh cũng bảo em tiếp anh ấy mặn mà hơn nữa. Anh nói thật đi.
```

#### Beat `SC12-VB190`

**`T233`** (NGƯỜI DẪN) -> `T233_NGUOI_DAN_1b49d5997ad4.wav`
```text
Kim không nói được. Anh đã mở cửa, bảo vợ tiếp bạn cho chu đáo; Huyền biết Tân trăng hoa vẫn giữ hẹn; Tân trả sách không đọc, hứa có ngày giờ, phòng nghỉ, rồi để cô đeo vòng ngọc tự chịu trận. Không ai vô tội, nhưng tội không chia đều.
```

#### Beat `SC12-VB191`

**`T234`** (KIM) -> `T234_KIM_d008bcf99187.wav`
```text
Từ hôm nay mợ xuống bếp ở. Áo gấm, trang sức, phòng lầu, tôi thu lại hết. Tôi chưa đuổi mợ đi vì không muốn thiên hạ cười thêm. Nhưng nhà này không còn bà tham tá nữa.
```

#### Beat `SC12-VB192`

**`T235`** (HUYỀN) -> `T235_HUYEN_f75ffe25805c.wav`
```text
Nhẫn này từ ngày cưới đã không vừa. Anh giữ mà sửa cho người sau. Nhớ đo kỹ hơn.
```

#### Beat `SC12-VB193`

**`T236`** (NGƯỜI DẪN) -> `T236_NGUOI_DAN_aee3a23e8518.wav`
```text
Trên phòng lầu, Huyền để áo gấm và trang sức cưới riêng một bên, mở đáy rương. Kim bảo rương phải ở lại, xuống bếp thì tay không.
```

#### Beat `SC12-VB194`

**`T237`** (HUYỀN) -> `T237_HUYEN_e6eb9534b116.wav`
```text
Áo trắng mẹ gói, đôi vòng cái kiềng hồi môn của cha mẹ cho em, giày đầu tiên em tự mua, khăn tay tiền mừng tuổi, sách của em trước khi vào nhà anh, nhật ký của em. Anh mua đám cưới, áo gấm, tiếng cười trước khách. Mấy thứ đáy rương này anh chưa từng mua.
```

#### Beat `SC12-VB195`

**`T238`** (NGƯỜI DẪN) -> `T238_NGUOI_DAN_09d7644f5db5.wav`
```text
Huyền tháo vòng ngọc, gói cùng số tiền còn lại, đặt vào rương rồi khóa lại. Cô tự kéo rương qua mặt Kim xuống bếp, không nhờ người hầu, không khóc. Trên lầu, Kim cầm lá thư và chiếc nhẫn cưới rộng.
```

#### Beat `SC12-VB196`

**`T239`** (KIM) -> `T239_KIM_97e34fdde19e.wav`
```text
Ngày mười lăm mà mợ ra ga thì đừng mong quay lại nhà này nữa.
```

#### Beat `SC12-VB197`

**`T240`** (HUYỀN) -> `T240_HUYEN_028f8841b4f2.wav` *([measured])* 
```text
[measured] Em biết. Vì thế em phải tự quyết mình ra ga để làm gì.
```

#### Beat `SC12-VB198`

**`T241`** (NGƯỜI DẪN) -> `T241_NGUOI_DAN_8e7597b0d487.wav`
```text
Ngày mười lăm còn ba ngày. Thư đã bị đọc, Huyền đã bị giáng xuống bếp. Cô chưa biết mình sẽ ra ga để đi cùng Tân, hay để hỏi hắn lời hứa ấy đáng giá bao nhiêu.
```

### Cảnh 13 — Ngày mười lăm và chuyến tàu vào Nam · T242–T247 · 523 từ · [NO-HUMOR ZONE] · VO thật 2:47.20 + pause 5.35s = 2:52.55
- **Chỉ dẫn giọng AI / Diễn xuất:** Lời hứa ga đáng giá bao nhiêu? Ga lạnh → cổng đóng → tàu Nam. NO-HUMOR; montage rõ timeline.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-100 ga; SFX-88 mưa phố ướt; SFX-91 phòng trọ/tiệm; diegetic: Còi tàu/ga là diegetic chính; score: Score rút ở ga/cổng, motif tàu rời ga.

#### Beat `SC13-VB199`

**`T242`** (NGƯỜI DẪN) -> `T242_NGUOI_DAN_7b9e19f50358.wav`
```text
Ngày mười lăm, năm giờ sáng, Huyền kéo rương ra ga Hàng Cỏ, vòng ngọc lạnh trên cổ tay. Tân tới muộn, hành lý chất sẵn, chỉ một vé đi Hải Phòng kẹp trong tay. Huyền hỏi: “Vé của em đâu? Phòng ở Hải Phòng anh nói giữ cho hai đứa mà?” Hắn tránh mắt cô: “Anh đi trước thu xếp. Em về tạm nhà Kim ít hôm.” Cô nhắc thư hắn viết hai vé, ngày, ga, giờ rõ ràng. Tân cười gượng, nói say tình nên hứa bừa, hôn nhân làm hại ái tình, hắn lúc nào cũng có dăm bảy nhân tình. Rồi hắn đặt hai nhẫn kim cương lên bàn, nhẹ như trả tiền một bữa ăn.
```

#### Beat `SC13-VB200`

**`T243`** (HUYỀN) -> `T243_HUYEN_515799cc5d06.wav`
```text
Anh cất đi. Em không lấy tiền để anh đi cho yên. Hôm ấy anh trả sách em, không mở một trang, em tưởng mình khác. Phòng Hải Phòng anh giữ cho một mình anh. Ra sân ga, anh cũng chỉ còn một vé.
```

#### Beat `SC13-VB201`

**`T244`** (NGƯỜI DẪN) -> `T244_NGUOI_DAN_d44baa36c09f.wav`
```text
Cả ngày Huyền ngồi phòng đợi ga, rương dưới chân, nhìn hết chuyến tàu này đến chuyến khác rời bến. Về nhà Kim ban ngày, cả phố sẽ thấy vợ tham tá kéo rương theo bạn chồng rồi bị bỏ lại; về nhà cha, cổng chưa chắc mở. Cô đợi đêm mưa, túi còn mấy hào, mới vòng cửa bếp vào nhà Kim, bị ép ký thú tội đem tiền chồng tiêu hoang với nhân tình, để hắn giữ mặt và mối làm ăn. Sáng sau cô kéo rương tới cổng nhà cha. Gọi một tiếng “mẹ ơi” rồi thôi. Sau khe cửa, mẹ khóc: “Huyền đấy à? Cha con còn giận...” Then cổng không mở. Tiếng khóc nhỏ dần. Cô tự kéo rương đi. Ở phòng trọ gần ga, tiền khăn tay vơi dần. Cô mang vòng ngọc đi cầm lấy tiền phòng; chủ tiệm bảo không giấy tờ, không chắc ngọc thật, chỉ trả mấy đồng. Cô đeo lại: bán rẻ đi, Tân càng dễ chối lời hứa ở ga.
```

#### Beat `SC13-VB202`

**`T245`** (NGƯỜI DẪN) -> `T245_NGUOI_DAN_9b85cc12496f.wav`
```text
Ít lâu sau, báo đăng ảnh Tân chấm thi hoa hậu ở Sài Gòn, được tung hô là nhà đạo đức trọng phụ nữ. Hóa ra hắn chưa sang Pháp. Huyền gấp tờ báo làm tư, nhét vào rương, không khóc.
```

#### Beat `SC13-VB203`

**`T246`** (HUYỀN) -> `T246_HUYEN_de74d7a21d1f.wav`
```text
Anh chưa đi. Anh còn ngồi chấm hoa hậu, để người ta khen anh trọng phụ nữ. Được. Em vào Sài Gòn hỏi anh trước mặt người ta: lời hứa ở ga, anh trả bằng hai chiếc nhẫn này thật à? Em không níu anh đâu.
```

#### Beat `SC13-VB204`

**`T247`** (NGƯỜI DẪN) -> `T247_NGUOI_DAN_425580c236b8.wav`
```text
Ở tiệm cầm đồ, chủ tiệm đặt đôi vòng và cái kiềng hồi môn lên cân, trả giá thấp hơn Huyền tưởng. Cô giữ tay trên chiếc kiềng mẹ gói ngày cưới một nhịp, rồi buông ra: “Bán.” Tiền đủ vé vào Sài Gòn, mười ngày phòng trọ rẻ và cơm dè sẻn nếu không ốm, không bị lừa. Khăn tay từng đựng phần lớn tiền trốn với Lưu, nay rỗng, cô gấp lại cất vào rương. Tàu chuyển bánh lúc trời chưa sáng. Mười ngày ngắn hơn lời hứa ở ga, tiền trong túi cạn nhanh hơn cô tưởng.
```

### Cảnh 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng · T248–T263 · 810 từ · [NO-HUMOR ZONE] · VO thật 4:13.04 + pause 12.50s = 4:25.54
- **Chỉ dẫn giọng AI / Diễn xuất:** Sổ nợ tên Hồng khóa người thế nào? Mười ngày cạn tiền → lạnh sổ nợ. NO-HUMOR mắc nợ; bà chủ không cứu rỗi.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-93 phố Sài Gòn; SFX-96 jazz muffled xa; SFX-92 phòng sốt/đêm; diegetic: Jazz muffled nhà chứa xa dần khi vào phòng nhỏ; score: Score lạnh mỏng, tắt ở dòng nhật ký.

#### Beat `SC14-VB205`

**`T248`** (NGƯỜI DẪN) -> `T248_NGUOI_DAN_1805eb55d63c.wav`
```text
Vào Sài Gòn, Huyền hỏi khách sạn ban giám khảo hoa hậu, người ta bảo ông Tân rời đi hôm qua; đến tòa báo, ảnh đã chụp mấy hôm, không ai biết hắn đi đâu. Một buổi chiều cô lần ra nhà Tân ở tạm, nhắn có người từ Hà Nội vào đợi. Người hầu nói ông chủ đi vắng; trên cửa sổ gác hai, một bàn tay vội kéo sập rèm. Mười ngày tiền phòng và cơm dè sẻn cạn nhanh: ngày thứ ba còn một nửa, ngày thứ sáu chỉ đủ cháo, ngày thứ tám chủ trọ đòi tiền trước, ngày thứ mười Huyền sốt trong phòng trọ thường, túi không còn đồng trả tiền buồng. Chủ trọ dọa sáng mai dọn rương ra sân. Dãy phòng sau sân cùng khu là chỗ một bà chủ thuê cho gái tiếp khách; nghe chủ trọ chửi, bà sang xem.
```

#### Beat `SC14-VB206`

**`T249`** (BÀ CHỦ SÀI GÒN) -> `T249_BA_CHU_SAI_GON_eba8830924e3.wav`
```text
Cháu đói thì ăn đi đã. Tôi vừa ứng tiền buồng cũ cho chủ trọ, bát cơm với thuốc này tôi cũng ứng, tiền tính sau. Tôi thuê dãy phòng sau sân cho các cô tiếp khách; cháu chưa phải vào đó ngay, nhưng nợ thì phải có cách trả.
```

#### Beat `SC14-VB207`

**`T250`** (NGƯỜI DẪN) -> `T250_NGUOI_DAN_9ed33dd5795a.wav`
```text
Huyền ăn rất nhanh rồi xấu hổ chậm lại. Cơm nóng ngon vì cô đói và sốt ba hôm; bà chủ để cháo nóng bên giường, nhớ cô hay đau đầu khi mưa. Tình người có thật, nhưng luôn nằm trong sổ tính toán. Khi sốt hạ, bà tính thật: tiền buồng cũ ứng trả chủ trọ, ba hôm phòng dãy sau, cơm cháo, thuốc men, áo dài mới, phấn son, giày cao gót. Tổng ba mươi tám đồng ghi bút chì vào sổ nợ. Bà là chủ dãy sau: cơm nóng thật, sổ nợ cũng thật. Mỗi ngày cộng phòng và cơm; khách trả bao nhiêu bà giữ phần lớn, trừ nợ một phần nhỏ.
```

#### Beat `SC14-VB208`

**`T251`** (BÀ CHỦ SÀI GÒN) -> `T251_BA_CHU_SAI_GON_da48a1055d0c.wav`
```text
Giờ cô lấy gì trả tôi? Chồng đóng cổng, cha mẹ đóng cổng, túi không còn đồng nào. Thôi, chuyển sang dãy sau ở với các cô. Cơm, áo, giường nằm có cả. Cô tiếp một khách, tôi trừ nợ một phần. Cô không tiếp, mỗi ngày tiền phòng, tiền cơm, tiền thuốc lại cộng vào sổ. Nợ ứng trước không tự nhỏ đi đâu, cô ạ.
```

#### Beat `SC14-VB209`

**`T252`** (BÀ CHỦ SÀI GÒN) -> `T252_BA_CHU_SAI_GON_22623e6c262c.wav` *([dryly])* 
```text
[dryly] Đời này ai chẳng bán một thứ gì. Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu. Mà biển hiệu của tôi ít ra còn ghi đúng nghề.
```

#### Beat `SC14-VB210`

**`T253`** (HUYỀN) -> `T253_HUYEN_68f03d0e7f20.wav`
```text
Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.
```

#### Beat `SC14-VB211`

**`T254`** (BÀ CHỦ SÀI GÒN) -> `T254_BA_CHU_SAI_GON_2f14ca1f45ee.wav`
```text
Ở đây ít ra cô biết rõ giá của mình.
```

**`T255`** (NGƯỜI DẪN) -> `T255_NGUOI_DAN_e1ab2d5bccea.wav` *([sober])* 
```text
[sober] Câu nói của bà chủ đau nhất ở chỗ nó đúng một nửa. Ngoài kia, người ta dùng Huyền mà còn chẳng cần sòng phẳng. Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ ứng trước không trả nổi là đủ giữ cô ở lại.
```

#### Beat `SC14-VB212`

**`T256`** (BÀ CHỦ SÀI GÒN) -> `T256_BA_CHU_SAI_GON_b66ad4a13831.wav`
```text
Tên cô là gì để tôi ghi sổ? Tên thật thì khách hỏi, người quen ở Hà Nội nghe được lại phiền cho cô.
```

#### Beat `SC14-VB213`

**`T257`** (HUYỀN) -> `T257_HUYEN_87a22be5118d.wav`
```text
Bà ghi sổ đi. Đừng ghi tên thật. Ghi là Hồng.
```

#### Beat `SC14-VB214`

**`T258`** (BÀ CHỦ SÀI GÒN) -> `T258_BA_CHU_SAI_GON_12b0d7f24855.wav`
```text
Vòng ngọc này tôi giữ làm tin. Bán ra ngoài chẳng được bao nhiêu, giữ trong hộp của tôi thì cô còn nhớ mình nợ ai. Khi nào cô trả hết ba mươi tám đồng, tôi trả lại. Còn rương của cô tôi không lấy, trong ấy chẳng có gì đáng tiền.
```

#### Beat `SC14-VB215`

**`T259`** (NGƯỜI DẪN) -> `T259_NGUOI_DAN_02c76773cf2c.wav`
```text
Từ đêm ấy, trong sổ chỉ còn cô Hồng, ba mươi tám đồng, mỗi ngày cộng phòng và cơm. Nợ ghi bút chì, tẩy đi viết lại rất dễ; đời Huyền thì không tẩy được. Bà chủ không biết câu hỏi thời thơ ấu của cô với mẹ, cũng không cần biết. Huyền nhớ mẹ từng bảo bao giờ lấy chồng khắc rõ. Nay điều rõ nhất là sổ nợ ghi tên người khác, còn nhật ký giấu trong rương vẫn ghi tên cô.
```

#### Beat `SC14-VB216`

**`T260`** (NGƯỜI DẪN) -> `T260_NGUOI_DAN_b32ae42744cc.wav`
```text
Đêm đầu tiên ở dãy phòng sau sân, Huyền mở cuốn nhật ký, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.
```

#### Beat `SC14-VB217`

**`T261`** (BÀ CHỦ SÀI GÒN) -> `T261_BA_CHU_SAI_GON_1c51f07969f8.wav`
```text
Đêm qua khách khen cô Hồng đẹp, biết nói chuyện. Tôi trừ cho cô hai đồng. Nhưng hôm nay tiền phòng và tiền cơm cộng thêm một đồng rưỡi. Nợ còn ba mươi bảy đồng rưỡi. Cô nghỉ một lát, tối nay có khách khác hỏi cô rồi.
```

#### Beat `SC14-VB218`

**`T262`** (HUYỀN) -> `T262_HUYEN_d783f7af466e.wav`
```text
Tiếp khách cả đêm chỉ trừ được nửa đồng sao?
```

**`T263`** (BÀ CHỦ SÀI GÒN) -> `T263_BA_CHU_SAI_GON_4b0e8c80e067.wav`
```text
Cô tưởng khách trả tiền là tiền của cô hết à? Phòng này của tôi, áo phấn của tôi, khách do tôi kiếm. Cô chỉ có cái mặt đẹp và món nợ hơn ba mươi bảy đồng. Muốn hết nợ thì phải ở lại mà trả dần. Muốn bỏ đi thì tay không mà đi, rương của cô cũng không đáng mười đồng đâu.
```

### Cảnh 15 — Cô Hồng ngoan lắm · T264–T275 · 423 từ · VO thật 2:09.12 + pause 7.45s = 2:16.57
- **Chỉ dẫn giọng AI / Diễn xuất:** Ai đạo đức giả trong phòng khách đèn đỏ? Hài đen khách → cơ chế khóa người. Hài chỉ khách có quyền.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-96 jazz muffled; SFX-97 bàn trà khách; diegetic: Jazz muffled + hát xa qua vách; score: Score châm biếm rất mỏng, không cười hộ.

#### Beat `SC15-VB219`

**`T264`** (KHÁCH GIẢNG LUÂN LÝ) -> `T264_KHACH_GIANG_LUAN_LY_0da887c8712b.wav` *([confident])* 
```text
[confident] Cái nhà này thật là nỗi nhục của phong hóa! Đàn bà con gái thời nay hư hỏng hết, lễ giáo còn đâu nữa?
```

#### Beat `SC15-VB220`

**`T265`** (HUYỀN) -> `T265_HUYEN_41623f722785.wav` *([dryly])* 
```text
[dryly] Dạ, ông nói phải. Ông giảng luân lý đến mấy giờ ạ? Ông uống thêm chén trà cho ấm giọng rồi giảng tiếp ạ.
```

#### Beat `SC15-VB221`

**`T266`** (KHÁCH GIẢNG LUÂN LÝ) -> `T266_KHACH_GIANG_LUAN_LY_607441fdf65c.wav` *([confident])* 
```text
[confident] Còn tùy cô tiếp tôi đến mấy giờ. Cho thêm ấm trà. Cô Hồng này ngoan, biết nghe. Khác hẳn bọn gái làng chơi ngoài kia.
```

#### Beat `SC15-VB222`

**`T267`** (NGƯỜI DẪN) -> `T267_NGUOI_DAN_3afd10f22e57.wav` *([dryly])* 
```text
[dryly] Huyền rót trà: “Thế luân lý đêm nay chắc dài lắm.” Ông ngồi tới hai giờ sáng, về sau cùng. Ông thích gọi Huyền là Hồng vì Hồng ngoan, biết nghe, không làm ông phải nhớ mình đang ở đâu.
```

#### Beat `SC15-VB223`

**`T268`** (KHÁCH LÀM THƠ) -> `T268_KHACH_LAM_THO_9cd59926ce2e.wav` *([confident])* 
```text
[confident] Cô Hồng, tôi làm bài thơ ca ngợi người đàn bà trinh tiết, cô nghe xem có hay không. “Trinh tiết là ngọc quý trên đời…”
```

#### Beat `SC15-VB224`

**`T269`** (HUYỀN) -> `T269_HUYEN_8b7c02b92088.wav`
```text
Thơ ông hay lắm. Ngọc quý thì phải giữ kỹ, đừng đem ra chỗ đông người kẻo rơi mất ạ.
```

#### Beat `SC15-VB225`

**`T270`** (BÀ CHỦ SÀI GÒN) -> `T270_BA_CHU_SAI_GON_3a0a82d92392.wav` *([dryly])* 
```text
[dryly] Cô Hồng nhà tôi biết nói chuyện lắm. Ông thương thì ở lại uống thêm ấm trà, tiền phòng tôi tính rẻ cho khách quen.
```

#### Beat `SC15-VB226`

**`T271`** (NGƯỜI DẪN) -> `T271_NGUOI_DAN_025714bbd5ec.wav`
```text
Ban đêm họ gặp nhau ở đây, ban ngày ra phố giả vờ không nhận ra ai. Tiện thật. Huyền học nhanh luật lệ: khách say rót trà loãng, khách khóc kể vợ thì ngồi nghe, khách thích thơ khen thơ hay, khách hỏi tên thật cười bảo em là Hồng. Cô không còn khóc sau mỗi đêm; đếm tiền, trừ nợ, ngủ ngày để tối lại cười.
```

#### Beat `SC15-VB227`

**`T272`** (BÀ CHỦ SÀI GÒN) -> `T272_BA_CHU_SAI_GON_4fbed2415fd5.wav` *([dryly])* 
```text
[dryly] Sau nhiều đêm như thế, đêm qua khách tip nhiều, tôi trừ nợ cho cô ba đồng. Nhưng tiền áo, tiền phấn, tiền phòng hôm nay cộng hai đồng rưỡi. Nợ còn ba mươi bảy đồng. Cô Hồng ngoan thế này, trả dần rồi cũng hết.
```

#### Beat `SC15-VB228`

**`T273`** (HUYỀN) -> `T273_HUYEN_3fc1be270b52.wav`
```text
Bà tính tiền phấn hai lần rồi. Hôm qua bà ghi một đồng, hôm nay lại ghi một đồng nữa, phấn trong hộp còn đầy.
```

#### Beat `SC15-VB229`

**`T274`** (BÀ CHỦ SÀI GÒN) -> `T274_BA_CHU_SAI_GON_ee04c27456d4.wav` *([dryly])* 
```text
[dryly] Cô sành rồi đấy. Thôi, tôi tẩy bớt nửa đồng. Nhưng vòng ngọc tôi vẫn giữ làm tin, địa chỉ nhà cha cô và nhà chồng cô tôi cũng ghi trong sổ rồi. Cô bỏ đi thì tôi cho người ra Hà Nội hỏi thăm, xem ông phán với cậu Kim có muốn nhận lại cô Hồng không.
```

#### Beat `SC15-VB230`

**`T275`** (NGƯỜI DẪN) -> `T275_NGUOI_DAN_8c191b1ddeba.wav`
```text
Ban ngày phố vẫn đông, tàu về Hà Nội vẫn chạy. Huyền không đi được vì túi rỗng, người yếu, vòng ngọc bị giữ, địa chỉ nhà cha và nhà chồng nằm trong sổ nợ. Bà chủ chẳng cần xích cô.
```

### Cảnh 16 — Cười lên, mắt cũng phải cười · T276–T286 · 386 từ · VO thật 2:04.08 + pause 7.30s = 2:11.38
- **Chỉ dẫn giọng AI / Diễn xuất:** Nụ cười nào là thật sau nửa năm? Montage cười → tàu về Hà Nội. Không điểm danh vật chứng.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-96 jazz muffled; SFX-100 ga/tàu; SFX-92 phòng nhỏ; diegetic: Jazz muffled xuyên montage, tàu diegetic cuối cảnh; score: Motif nụ cười/sổ nợ, duck dưới thoại.

#### Beat `SC16-VB231`

**`T276`** (BÀ CHỦ SÀI GÒN) -> `T276_BA_CHU_SAI_GON_fe6f6d008038.wav` *([dryly])* 
```text
[dryly] Cười lên. Mắt cũng phải cười.
```

**`T277`** (HUYỀN) -> `T277_HUYEN_d062cad55d76.wav`
```text
Cười thế này được chưa ạ?
```

#### Beat `SC16-VB232`

**`T278`** (BÀ CHỦ SÀI GÒN) -> `T278_BA_CHU_SAI_GON_2c9faf5c450b.wav` *([dryly])* 
```text
[dryly] Được. Khách thích cô Hồng cười như thế. Buồn thì để sau bếp, ra phòng khách là phải vui.
```

#### Beat `SC16-VB233`

**`T279`** (NGƯỜI DẪN) -> `T279_NGUOI_DAN_9c7d722819ed.wav` *([dryly])* 
```text
[dryly] Được đến mức chính Huyền cũng không phân biệt nổi đâu là giả. Ở nhà cha, cô bị dạy nhường nhịn. Ở nhà Kim, cô bị dạy cười tiếp khách cho chồng nở mặt. Ở nhà chứa, bà chủ dạy cười bằng cả mắt. Ba nơi đều cần nụ cười của cô. Nhà cha thu bằng thể thống, nhà chồng thu bằng danh dự, nhà chứa thu bằng đồng bạc. Ít ra ở đây còn có sổ ghi rõ.
```

#### Beat `SC16-VB234`

**`T280`** (NGƯỜI DẪN) -> `T280_NGUOI_DAN_9153cbadd764.wav`
```text
Nửa năm ở Sài Gòn, nợ vơi rất chậm. Có đêm khách tip nhiều bà chủ trừ ba đồng, sáng sau cộng phòng, cơm, áo, phấn, nợ lại gần như cũ. Huyền học mặc cả nửa đồng tiền phấn, tránh khách say, nghe đàn ông khóc kể vợ mà không khóc theo. Chỉ nụ cười ngày càng giống thật.
```

#### Beat `SC16-VB235`

**`T281`** (BÀ CHỦ SÀI GÒN) -> `T281_BA_CHU_SAI_GON_18c0fcdc410a.wav`
```text
Cô Hồng này đẹp, ngoan, biết nói chuyện, nợ còn ba mươi lăm đồng, vòng ngọc tôi giữ làm tin, địa chỉ nhà cha và nhà chồng ở Hà Nội ghi đủ trong sổ. Bà mua món nợ này, đưa cô ấy về Hà Nội, khách ngoài ấy thích gái Hà Nội nói giọng Bắc, giá cao hơn Sài Gòn.
```

#### Beat `SC16-VB236`

**`T282`** (BÀ CHỦ HÀ NỘI) -> `T282_BA_CHU_HA_NOI_85e54c90b9ca.wav` *([dryly])* 
```text
[dryly] Ba mươi lăm đồng nợ, mặt đẹp, biết cười bằng mắt, lại có vòng ngọc làm tin. Tôi mua. Nhưng cô ấy có bỏ trốn không?
```

#### Beat `SC16-VB237`

**`T283`** (BÀ CHỦ SÀI GÒN) -> `T283_BA_CHU_SAI_GON_4254b1b5a4c0.wav`
```text
Không tiền, không nơi đi, cha mẹ đóng cổng, chồng đóng cổng, sổ nợ ghi tên Hồng, vòng ngọc trong tay bà. Cô ấy chạy đi đâu? Về Hà Nội càng tốt, càng sợ người quen nhận ra, càng phải ngoan.
```

#### Beat `SC16-VB238`

**`T284`** (HUYỀN) -> `T284_HUYEN_9add383a657d.wav`
```text
Bà bán tôi về Hà Nội à?
```

**`T285`** (BÀ CHỦ HÀ NỘI) -> `T285_BA_CHU_HA_NOI_e05490bc67f2.wav`
```text
Tôi mua nợ của cô, không mua cô. Nghe cho sang tai một chút. Về Hà Nội, cô vẫn là Hồng, vẫn cười bằng mắt, vẫn trả dần. Khác mỗi thành phố thôi.
```

#### Beat `SC16-VB239`

**`T286`** (NGƯỜI DẪN) -> `T286_NGUOI_DAN_a015692fc63a.wav`
```text
Huyền về Hà Nội bằng chuyến tàu từng mơ đi cùng Tân, nhưng không có hai vé hay lời hứa sang Pháp. Bà chủ mới cầm sổ nợ ba mươi lăm đồng và địa chỉ nhà cha, nhà chồng. Bước xuống ga, không ai gọi cô bằng tên thật nữa.
```

### Cảnh 17 — Ba đồng và bát chè của Duyên · T287–T297 · 354 từ · [NO-HUMOR ZONE] · VO thật 1:51.60 + pause 7.10s = 1:58.70
- **Chỉ dẫn giọng AI / Diễn xuất:** Còn điều gì không ghi vào sổ? Phòng khách cười → bát chè chân thành. NO-HUMOR bát chè.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-96 jazz muffled; bếp/room tone sau nhà; diegetic: Jazz muffled phòng khách, sau bếp gần như tắt; score: Score ấm rất mỏng ở bát chè, không hài.

#### Beat `SC17-VB240`

**`T287`** (KHÁCH HÀ NỘI) -> `T287_KHACH_HA_NOI_3abe6fa3e2f1.wav`
```text
Cô Hồng giọng Bắc nghe êm thật. Ở Sài Gòn lâu chưa mà nói chuyện khéo thế?
```

#### Beat `SC17-VB241`

**`T288`** (HUYỀN) -> `T288_HUYEN_9d28cddb27aa.wav` *([measured])* 
```text
[measured] Dạ, em ở đâu cũng phải học nói cho khách vui thôi ạ. Ông uống thêm chén trà, đêm nay trời lạnh.
```

#### Beat `SC17-VB242`

**`T289`** (BÀ CHỦ HÀ NỘI) -> `T289_BA_CHU_HA_NOI_2470f35865e4.wav`
```text
Cô Hồng nhà tôi ngoan lắm, khách quen ai cũng thương. Ông ở lại thêm ấm trà, tôi tính giá người nhà.
```

#### Beat `SC17-VB243`

**`T290`** (NGƯỜI DẪN) -> `T290_NGUOI_DAN_08eb9d81d620.wav`
```text
Ở Hà Nội, Huyền sợ nhất gặp người quen. Cô cúi mặt khi khách mới vào, nghe giọng trước khi ngẩng lên, cười bằng mắt nhưng không nhìn thẳng quá lâu. Bà chủ Hà Nội giữ sổ kỹ, nhắc địa chỉ nhà ông phán và nhà Kim mỗi khi cô mệt muốn nghỉ. Nợ vẫn hơn ba mươi đồng, vơi rất chậm: bà giữ phần lớn tiền khách, trừ áo, phấn, phòng xong, thỉnh thoảng khách cho riêng mới cho Huyền cầm ít tiền lẻ. Gom nhiều tuần, cô mới có ba đồng tiền riêng cuối cùng.
```

#### Beat `SC17-VB244`

**`T291`** (DUYÊN) -> `T291_DUYEN_4af29250647b.wav`
```text
Chị Hồng, em không uống được rượu nữa. Khách cứ ép, bà chủ bảo phải cười, em cười không nổi.
```

#### Beat `SC17-VB245`

**`T292`** (HUYỀN) -> `T292_HUYEN_affb6784173b.wav` *([measured])* 
```text
[measured] Ăn đi em. Chè đậu xanh còn nóng. Ở đây mình bán nụ cười thôi. Đừng bán thêm nước mắt, không ai trả tiền cho nước mắt đâu.
```

#### Beat `SC17-VB246`

**`T293`** (DUYÊN) -> `T293_DUYEN_cbdc7380bd6b.wav`
```text
Chị chỉ còn ba đồng tiền riêng, sao mua chè cho em? Chị để dành trả nợ không tốt hơn à?
```

#### Beat `SC17-VB247`

**`T294`** (HUYỀN) -> `T294_HUYEN_f261552971ad.wav`
```text
Ba đồng tiền riêng ấy không mua được vé tàu về nhà, không chuộc được vòng ngọc, không làm món nợ hơn ba mươi đồng nhỏ đi bao nhiêu. Vét mấy hào trong ấy mua bát chè cho em khóc xong còn sức cười tiếp, thế là đáng nhất.
```

#### Beat `SC17-VB248`

**`T295`** (BÀ CHỦ HÀ NỘI) -> `T295_BA_CHU_HA_NOI_1a1a0cec18c9.wav`
```text
Hồng đâu? Khách quen hỏi cô Hồng kìa. Cười lên, mắt cũng phải cười, đừng để khách chờ.
```

#### Beat `SC17-VB249`

**`T296`** (HUYỀN) -> `T296_HUYEN_c59ea08199e1.wav` *([measured])* 
```text
[measured] Dạ, em ra ngay. Duyên, ăn hết bát chè rồi rửa mặt. Son lem thì dặm lại ít thôi, đừng tô đỏ quá, khách say lại tưởng em dễ dãi.
```

#### Beat `SC17-VB250`

**`T297`** (NGƯỜI DẪN) -> `T297_NGUOI_DAN_2d99d5dbae54.wav` *([sober])* 
```text
[sober] Huyền ra phòng khách, cười bằng mắt như bà chủ dạy. Sau bếp, Duyên ăn nốt bát chè mua bằng mấy hào vét từ ba đồng tiền riêng cuối cùng.
```

### Cảnh 18 — Thầy thuốc không nhìn thẳng mắt · T298–T308 · 306 từ · [NO-HUMOR ZONE] · VO thật 1:44.72 + pause 10.05s = 1:54.77
- **Chỉ dẫn giọng AI / Diễn xuất:** Bệnh và kỳ thị làm Huyền quyết định gì? Phòng bệnh/phố → gương tập cười. NO-HUMOR; không kết luận lây truyền.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-92 phòng bệnh; SFX-93 phố đông; diegetic: Phố/tàu điện diegetic khi ra phố; score: Score rút, room tone bệnh/phố đối lập.

#### Beat `SC18-VB251`

**`T298`** (HUYỀN) -> `T298_HUYEN_e4a5cf221fd5.wav`
```text
Còn chữa được không, thưa thầy?
```

**`T299`** (THẦY THUỐC) -> `T299_THAY_THUOC_63ed72b78b1c.wav`
```text
Uống thuốc đều, nghỉ ngơi ít hôm, đừng tiếp khách khuya quá. Bệnh này phải kiêng, không kiêng thì khó khỏi.
```

#### Beat `SC18-VB252`

**`T300`** (BÀ CHỦ HÀ NỘI) -> `T300_BA_CHU_HA_NOI_bdf4d61ca577.wav`
```text
Nghỉ thì ai trả nợ? Tiền thuốc tôi ứng trước, tiền phòng hôm nay vẫn cộng vào sổ. Cô Hồng khách quen đang hỏi, nghỉ một đêm là mất bao nhiêu tiền, thầy có biết không?
```

#### Beat `SC18-VB253`

**`T301`** (NGƯỜI DẪN) -> `T301_NGUOI_DAN_1ceef1d00b00.wav`
```text
Thầy thuốc kê đơn xong, không nhìn thẳng vào mắt Huyền. Cô chợt nhớ Kim ngày cưới cũng bệnh phong tình, phải kiêng, vậy mà hắn tự hào mình ngoan vì chưa năm lần bảy lượt như thiên hạ. Đàn ông bệnh thì được gọi là chuyện thường, còn được cưới vợ đẹp về khoe. Đàn bà bệnh trong nhà chứa thì thầy thuốc cũng không dám nhìn mặt, bà chủ chỉ hỏi nghỉ thì ai trả nợ.
```

#### Beat `SC18-VB254`

**`T302`** (BẠN GÁI CŨ) -> `T302_BAN_GAI_CU_6d82fa317406.wav`
```text
Huyền? Không... chắc tôi nhầm người.
```

**`T303`** (HUYỀN) -> `T303_HUYEN_4a6300ee8e51.wav`
```text
Vâng. Chị nhầm.
```

#### Beat `SC18-VB255`

**`T304`** (NGƯỜI DẪN) -> `T304_NGUOI_DAN_b85db9fd7a11.wav`
```text
Bạn cũ từng cùng Huyền vào tiệm may, chấm son cho nhau, cười khi cô tập đi đôi giày đầu tiên. Nay nhận ra cô giữa phố, bạn tự sửa thành nhầm người cho sạch mắt. Huyền giúp bạn nhầm cho trọn.
```

#### Beat `SC18-VB256`

**`T305`** (BÀ CHỦ HÀ NỘI) -> `T305_BA_CHU_HA_NOI_933f76a29952.wav`
```text
Hồng, uống thuốc xong chưa? Khách quen tới rồi, cười lên, mắt cũng phải cười. Bệnh thì bệnh, nợ vẫn phải trả.
```

#### Beat `SC18-VB257`

**`T306`** (HUYỀN) -> `T306_HUYEN_41a47b618829.wav`
```text
Dạ, em ra ngay. Bà cho em một phút dặm lại son.
```

**`T307`** (NGƯỜI DẪN) -> `T307_NGUOI_DAN_741f77dee262.wav`
```text
Huyền dặm son lên gương mặt còn sốt, tập cười bằng mắt trong gương. Nụ cười được, mắt vẫn mệt. Cô đứng dậy mở cửa ra phòng khách.
```

#### Beat `SC18-VB258`

**`T308`** (NGƯỜI DẪN) -> `T308_NGUOI_DAN_9d0044a519df.wav`
```text
Đêm ấy khách quen khen cô Hồng ngoan, biết nghe, cười đẹp. Không ai biết cô vừa sốt, vừa bị bạn cũ nhận ra rồi sửa thành nhầm người. Tan khách, Huyền lấy giấy bút ra. Cô sẽ viết hết đời mình, kể từ đầu, không cắt đoạn giữa rồi kết tội.
```

### Cảnh 19 — Áo trắng ngả vàng · T309–T318 · 288 từ · VO thật 1:38.88 + pause 7.40s = 1:46.28
- **Chỉ dẫn giọng AI / Diễn xuất:** Vật chứng nào còn giữ tên thật? Sau nửa đêm lặng → quyết viết. Không inventory motif.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-92 phòng đêm; jazz cực xa tắt dần; diegetic: Jazz muffled cực xa đầu cảnh rồi rút; score: Motif nhật ký rất mỏng.

#### Beat `SC19-VB259`

**`T309`** (DUYÊN) -> `T309_DUYEN_1be77d5201ea.wav`
```text
Chị Hồng, áo trắng này ngả vàng rồi, sao chị còn giữ? Mặc đi tiếp khách cũng không được, bán cũng chẳng ai mua.
```

#### Beat `SC19-VB260`

**`T310`** (HUYỀN) -> `T310_HUYEN_4a38c9d188b5.wav`
```text
Áo này mẹ chị gói cho ngày cưới. Trước đó chị mặc đi học. Có lần chị mơ mặc nó hôm trốn đi với anh Lưu. Giờ mặc không vừa nữa. Vứt thì không nỡ.
```

#### Beat `SC19-VB261`

**`T311`** (DUYÊN) -> `T311_DUYEN_041c0ccc97a7.wav`
```text
Anh Lưu là ai? Người trong cuốn sách mốc này à?
```

**`T312`** (HUYỀN) -> `T312_HUYEN_c549644a8e0a.wav`
```text
Ừ. Anh ấy nghèo, ở trọ nhà chị để ôn thi. Chị hỏi vì sao cha có hai vợ, mẹ chỉ có một chồng, mẹ có buồn không. Mẹ bảo bao giờ lấy chồng khắc rõ. Anh Lưu là người đầu tiên hỏi lại: thế mẹ chị có buồn không?
```

#### Beat `SC19-VB262`

**`T313`** (DUYÊN) -> `T313_DUYEN_e98e70126aed.wav`
```text
Thế bây giờ chị rõ chưa?
```

**`T314`** (HUYỀN) -> `T314_HUYEN_d934bf643ba0.wav`
```text
Rõ rồi. Mẹ buồn, nhưng không được phép nói ra. Chị cũng buồn, nên mới phải viết ra. Không viết, người ta chỉ nhớ cô Hồng trong sổ nợ thôi.
```

#### Beat `SC19-VB263`

**`T315`** (BÀ CHỦ HÀ NỘI) -> `T315_BA_CHU_HA_NOI_98b96737fccb.wav`
```text
Hồng, đêm nay tiền phòng, tiền cơm, tiền dầu đèn cộng thêm một đồng rưỡi. Nợ còn ba mươi bốn đồng. Vòng ngọc tôi vẫn giữ làm tin, khi nào hết nợ tôi trả.
```

#### Beat `SC19-VB264`

**`T316`** (HUYỀN) -> `T316_HUYEN_b104804679a5.wav`
```text
Bà cứ ghi vào sổ. Đôi giày dưới gầm giường mòn gót rồi, tôi vẫn không bỏ. Nó là thứ đầu tiên tôi tự chọn.
```

#### Beat `SC19-VB265`

**`T317`** (BÀ CHỦ HÀ NỘI) -> `T317_BA_CHU_HA_NOI_21e8fcc8c1f1.wav`
```text
Nhớ tên thật thì tốt, nhưng ra phòng khách vẫn là Hồng. Khách quen mai lại hỏi cô Hồng ngoan, biết nghe, cười bằng mắt. Cô ngủ sớm đi, mai còn tiếp khách.
```

#### Beat `SC19-VB266`

**`T318`** (NGƯỜI DẪN) -> `T318_NGUOI_DAN_3f32703c0a9f.wav`
```text
Trong sổ nợ, cô là Hồng, nợ ba mươi bốn đồng. Trong rương, cuốn nhật ký vẫn ghi tên Huyền. Đêm ấy, sau khi khách về hết, cô mở những trang còn trống và bắt đầu viết kể từ đầu.
```

### Cảnh 20 — Mười bảy đêm viết tên thật · T319–T331 · 682 từ · [NO-HUMOR ZONE] · VO thật 3:35.52 + pause 9.95s = 3:45.47
- **Chỉ dẫn giọng AI / Diễn xuất:** Ai sẽ đọc hết đời Huyền? Đèn dầu/montage → bình minh ra phòng khách. NO-HUMOR; không diễn giả.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-92 phòng đêm; khách gọi xa/Jazz muffled rất xa; diegetic: Jazz/hát muffled xa, tắt khi đọc nhật ký; score: Motif piano/cello mỏng nếu score hiện tại mỏng (P2 BGM-45 candidate).

#### Beat `SC20-VB267`

**`T319`** (HUYỀN · ĐỌC NHẬT KÝ) -> `T319_HUYEN_DOC_NHAT_KY_91673166f3a1.wav`
```text
Tôi tên là Huyền. Tôi viết tên thật, lần này thôi. Trong sổ nợ người ta gọi tôi là Hồng. Ngoài phố, bạn cũ gặp tôi cũng tự sửa thành nhầm người. Nếu cuốn nhật ký này cũng ghi tên Hồng, đời tôi sẽ không còn chỗ nào là thật nữa.
```

#### Beat `SC20-VB268`

**`T320`** (HUYỀN · ĐỌC NHẬT KÝ) -> `T320_HUYEN_DOC_NHAT_KY_fc48da337539.wav` *([measured])* 
```text
[measured] Đêm mưa với anh Lưu, tôi bỏ trống một trang. Chuyện ấy thuộc về riêng tôi, tôi không viết chi tiết, cũng không xin ai tha thứ. Đêm đầu tiên ở nhà chứa, tôi viết một dòng: hôm nay tôi không soi gương. Bây giờ tôi viết lại theo thứ tự, từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng, từ đôi đũa của mẹ dừng giữa chừng, từ câu cha bảo ăn đi.
```

#### Beat `SC20-VB269`

**`T321`** (BÀ CHỦ HÀ NỘI) -> `T321_BA_CHU_HA_NOI_652a068508a4.wav`
```text
Hồng viết gì mà đêm nào cũng đốt dầu thế? Tiền dầu tôi ghi vào sổ rồi đấy. Viết ít thôi, mai khách quen hỏi cô Hồng, mắt thâm là khách chê.
```

#### Beat `SC20-VB270`

**`T322`** (HUYỀN) -> `T322_HUYEN_0bc1d2f07a82.wav`
```text
Bà cứ ghi tiền dầu vào sổ. Tôi viết mười bảy đêm, nợ thêm mười bảy lần tiền dầu. Nhưng nếu không viết, đời tôi chỉ còn ba mươi mấy đồng nợ và một cái tên giả. Tôi muốn có một nơi ghi đúng tên mình, đúng chuyện mình, kể cả những chỗ tôi sai.
```

#### Beat `SC20-VB271`

**`T323`** (DUYÊN) -> `T323_DUYEN_c74b7f795bbf.wav`
```text
Chị viết cho ai đọc? Ở đây ai cũng chỉ gọi chị là Hồng. Ai chịu đọc hết đời chị nữa?
```

#### Beat `SC20-VB272`

**`T324`** (HUYỀN) -> `T324_HUYEN_573e8bee4d9e.wav` *([measured])* 
```text
[measured] Chị viết cho người nào sau này gặp một đứa con gái hỏi câu thật mà bị bảo lớn lên khắc rõ. Chị viết cho mẹ chị, người buồn cả đời mà không được phép nói ra. Chị viết cho chính chị, để nhớ mình không sinh ra với cái tên Hồng.
```

#### Beat `SC20-VB273`

**`T325`** (HUYỀN · ĐỌC NHẬT KÝ) -> `T325_HUYEN_DOC_NHAT_KY_b375dccd1019.wav`
```text
Xin cứ hỏi. Xin nghe con mình nói hết một câu. Đừng dạy con gái phải xấu hổ vì tò mò, rồi bỏ mặc nó tự đoán điều người lớn giấu sau cánh cửa buồng. Đừng gả nó cho một người đàn ông chỉ biết khoe nó đẹp, khêu dậy ham muốn rồi quay lưng bỏ mặc. Đừng gọi nó là hư khi nó đi tìm một người chịu nhìn nó như đàn bà, rồi kết tội nó một mình khi người ấy bỏ nó giữa sân ga.
```

#### Beat `SC20-VB274`

**`T326`** (HUYỀN · ĐỌC NHẬT KÝ) -> `T326_HUYEN_DOC_NHAT_KY_42e5e3d680f5.wav` *([thoughtful])* 
```text
[thoughtful] Tôi không xin thương hại. Kể cả những chỗ tôi sai, đừng sửa giúp tôi. Tôi đã tự chọn, tự bước qua, tự đứng trước tủ gương để Tân nhìn, tự kéo rương ra ga, tự bán hồi môn vào Sài Gòn, tự ghi tên Hồng vào sổ nợ. Tôi sai nhiều chỗ. Nhưng tôi không sinh ra để người ta cắt lấy đoạn giữa rồi kết tội. Muốn hiểu tôi, hãy đọc kể từ đầu.
```

#### Beat `SC20-VB275`

**`T327`** (DUYÊN) -> `T327_DUYEN_46281c9ff92f.wav`
```text
Chị viết xong rồi, chị đưa cho ai? Bà chủ có cho chị gửi đi không? Ai chịu đọc hết?
```

#### Beat `SC20-VB276`

**`T328`** (HUYỀN) -> `T328_HUYEN_ea3e7bf72ea5.wav` *([measured])* 
```text
[measured] Chị chưa biết. Có thể một người đàn ông tử tế nào đó bước vào đây, miệng nói đi xem trình độ mãi dâm, chân thì tìm thú nguyệt hoa. Nếu anh ta còn biết xấu hổ, chị sẽ đặt cuốn nhật ký trước mặt anh ta và nói: đừng kết tội em khi chưa đọc hết.
```

#### Beat `SC20-VB277`

**`T329`** (BÀ CHỦ HÀ NỘI) -> `T329_BA_CHU_HA_NOI_5f0b41f9fe59.wav`
```text
Hồng đâu? Khách quen tới rồi. Cười lên, mắt cũng phải cười. Đêm qua viết lách gì thì để sau, ra tiếp khách đã.
```

#### Beat `SC20-VB278`

**`T330`** (HUYỀN) -> `T330_HUYEN_f6cc8c4d8a0a.wav`
```text
Dạ, em ra ngay. Bà ghi tiền dầu đêm qua vào sổ chưa? Ghi đủ mười bảy đêm nhé, đừng thiếu. Cuốn nhật ký này đắt lắm, nó tốn của em mười bảy đêm tiền dầu và cả một đời tên thật.
```

#### Beat `SC20-VB279`

**`T331`** (NGƯỜI DẪN) -> `T331_NGUOI_DAN_1d39cd5b80eb.wav`
```text
Huyền bước ra phòng khách, cười bằng mắt như bà chủ dạy, khách quen khen cô Hồng ngoan, biết nghe. Không ai biết trong rương dưới gầm giường, cuốn nhật ký đã viết xong mười bảy đêm, bắt đầu bằng tên thật và kết bằng một lời dặn: kể từ đầu, đừng cắt lấy đoạn giữa rồi kết tội tôi. Chỉ còn chờ một người đàn ông tử tế bước vào đây, đủ xấu hổ để cầm lấy cuốn nhật ký ấy và đọc hết.
```

### Cảnh 21 — Người đàn ông tử tế quá mười giờ · T332–T342 · 417 từ · [NO-HUMOR ZONE] · VO thật 2:13.04 + pause 10.20s = 2:23.24
- **Chỉ dẫn giọng AI / Diễn xuất:** Hai người đàn ông đến muộn nhận ra gì? Khung cuối ráo mắt. Không hài phá dư âm.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-96 jazz muffled xa; room tone phòng; diegetic: Jazz muffled xa, rút ở lời Huyền; score: Score rút, motif khung mở trở lại mỏng.

#### Beat `SC21-VB280`

**`T332`** (NGƯỜI DẪN) -> `T332_NGUOI_DAN_6df13b0c4b89.wav`
```text
Đó là cuốn nhật ký đêm ấy Huyền đặt thẳng vào tay tôi. Tay cô run, nhưng mắt thì khô ráo. Quý đứng lặng bên cạnh, chiếc mũ vẫn nằm dưới đất từ lúc anh nhận ra cô. Đồng hồ trên tường đã quá mười giờ, giờ vợ tôi dặn phải về, giờ Quý đã vâng ngay từ đầu buổi tối.
```

#### Beat `SC21-VB281`

**`T333`** (HUYỀN) -> `T333_HUYEN_e30b92095409.wav`
```text
Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.
```

#### Beat `SC21-VB282`

**`T334`** (HUYỀN) -> `T334_HUYEN_7445f31c5d65.wav`
```text
Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
```

**`T335`** (HUYỀN) -> `T335_HUYEN_4d3a059070c9.wav`
```text
Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.
```

#### Beat `SC21-VB283`

**`T336`** (QUÝ) -> `T336_QUY_964dd2bc811a.wav`
```text
Huyền... bài thơ tám khổ ngày xưa anh viết tặng em. Anh vẫn kẹp trong sổ tay, đổi mấy cuốn sổ lại kẹp sang cuốn mới. Anh chưa dám đưa, sợ đưa rồi vỡ mộng.
```

#### Beat `SC21-VB284`

**`T337`** (QUÝ) -> `T337_QUY_d047f9dc16db.wav`
```text
Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh. Anh chưa một lần hỏi em đang nghĩ gì.
```

#### Beat `SC21-VB285`

**`T338`** (HUYỀN) -> `T338_HUYEN_9d28fd19a602.wav`
```text
Hôm nay anh hỏi được rồi đấy. Muộn thôi.
```

**`T339`** (NGƯỜI DẪN) -> `T339_NGUOI_DAN_ef50fb99c5b6.wav` *([sober])* 
```text
[sober] Còn tôi, miệng nói rủ Quý đi xem trình độ mãi dâm của Hà Nội văn minh, chân thì tìm thú nguyệt hoa. Vợ tôi ở nhà dặn mười giờ về, tôi ngồi quá mười giờ trong phòng đèn đỏ, cầm nhật ký của một người đàn bà mà cả nhà, cả chồng, cả nhân tình chưa từng hỏi cô muốn gì. Hai người đàn ông tử tế chúng tôi, một người yêu Nàng Thơ trong thơ, một người yêu câu chuyện hay để viết, đều đến muộn theo cách của mình.
```

#### Beat `SC21-VB286`

**`T340`** (NGƯỜI DẪN) -> `T340_NGUOI_DAN_3e90e7b1d9ad.wav`
```text
Huyền, đọc hết cuốn nhật ký này, tôi phải chọn lỗi ở em, hay ở những người chỉ dạy em sợ hãi mà không dạy em hiểu?
```

#### Beat `SC21-VB287`

**`T341`** (HUYỀN) -> `T341_HUYEN_086e80ce6a66.wav`
```text
Anh đừng chọn một người cho dễ kết tội. Đọc hết rồi tự hỏi ai đã không nghe ai, ai đã dùng ai, ai đã bỏ ai giữa sân ga, ai đã ghi tên ai vào sổ nợ. Em sai phần của em. Nhưng em không sinh ra là cô Hồng. Em tên là Huyền.
```

#### Beat `SC21-VB288`

**`T342`** (NGƯỜI DẪN) -> `T342_NGUOI_DAN_4a5b037764c1.wav` *([sober])* 
```text
[sober] Quý gấp bài thơ tám khổ lại, kẹp vào trang cuối sổ tay, vẫn không nhặt chiếc mũ dưới đất. Tôi ôm cuốn nhật ký bằng cả hai tay. Huyền đứng trong ánh đèn đỏ, đẹp, mệt, mắt khô, không xin thương hại, không xin sửa giúp những chỗ sai. Cô chỉ dặn một điều ở trang cuối, điều mà cả đời cô chưa từng được ai làm cho mình: nghe hết câu, đọc hết chuyện, rồi hãy kết tội.
```

### Cảnh 22 — Bình minh người lương thiện · T343–T348 · 340 từ · [NO-HUMOR ZONE] · VO thật 1:44.96 + pause 6.80s = 1:51.76
- **Chỉ dẫn giọng AI / Diễn xuất:** Khán giả từng im lặng/quay lưng ở khoảnh khắc nào? Bình minh lạnh → câu hỏi → màn đen/credits. T347 sắc lạnh, không bài giảng.
- **Âm thanh nền đi kèm (ngoài TTS, 06b/production map):** SFX-88 phố ướt xa; SFX-92 phòng gần sáng; SFX-99 bình minh/chim/tàu điện xa; diegetic: Phố bình minh diegetic; ending score nổi; score: BGM ending/motif nhật ký, màn đen im ngắn.

#### Beat `SC22-VB289`

**`T343`** (NGƯỜI DẪN) -> `T343_NGUOI_DAN_4a3736725959.wav`
```text
Cánh cửa gỗ khép lại sau lưng chúng tôi. Ánh đèn đỏ vẫn hắt ra mặt đường ướt. Huyền ở lại bên trong.
```

#### Beat `SC22-VB290`

**`T344`** (NGƯỜI DẪN) -> `T344_NGUOI_DAN_6095480c73a5.wav`
```text
Về đến nhà, vợ tôi đã ngủ. Tôi mở tới dòng chữ cuối cùng Huyền để lại ở trang sau cuốn nhật ký.
```

#### Beat `SC22-VB291`

**`T345`** (HUYỀN · ĐỌC NHẬT KÝ) -> `T345_HUYEN_DOC_NHAT_KY_b6b9018ea142.wav`
```text
Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.
```

#### Beat `SC22-VB292`

**`T346`** (NGƯỜI DẪN) -> `T346_NGUOI_DAN_d2815ac78f6c.wav` *([sober])* 
```text
[sober] Ngoài phố trời vừa hửng sáng. Xe kéo lại chạy, hàng phở lại mở. Những người lương thiện trở về với công việc lương thiện, những người đạo đức giả trở về với lời giảng đạo đức. Hà Nội bắt đầu một ngày sạch sẽ, như thể đêm qua chẳng có chuyện gì.
```

#### Beat `SC22-VB293`

**`T347`** (NGƯỜI DẪN) -> `T347_NGUOI_DAN_15aaf903e7e3.wav` *([measured])* 
```text
[measured] Tôi chỉ hỏi bạn một câu, và xin đừng vội trả lời là Huyền. Trong câu chuyện này, chỉ cần một người làm khác đi: mẹ trả lời con gái thay vì bảo lớn lên khắc rõ; cha hỏi con có muốn lấy chồng không thay vì bảo ăn đi; Kim nhìn vợ như một người đàn bà thay vì mặt mũi của mình; Tân giữ lời hứa ngoài sân ga sáng rõ thay vì chỉ yêu trong xe tối; Quý hỏi Huyền đang nghĩ gì thay vì yêu Nàng Thơ trong thơ; hay tôi, khi bước vào căn phòng ấy, chịu nhìn Huyền như một con người thay vì chỉ nhìn thấy một câu chuyện đáng đem về viết. Bạn chọn khoảnh khắc nào? Và quan trọng hơn: ngoài đời, bạn đã từng đứng ở khoảnh khắc ấy chưa, rồi cũng im lặng, cũng quay lưng, cũng bảo người ta lớn lên khắc rõ? Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền. Nhưng trước khi kết tội cô ấy, hãy kể từ đầu, và kể cả phần của chính mình.
```

#### Beat `SC22-VB294`

**`T348`** (NGƯỜI DẪN) -> `T348_NGUOI_DAN_722b50d5e95e.wav` *([dryly])* 
```text
[dryly] Kể lại theo tiểu thuyết *Làm Đĩ* của nhà văn Vũ Trọng Phụng, đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín. Nathan Không Ngây Thơ. Không ngây thơ về con người.
```

---

## 5. Thời lượng thật, trạng thái gen và real-ear QC

### Thời lượng thật (manifest-run + durations.json, main `0a3ad60`)

- **Đã gen 348/348 T**, `eleven_v4`, hash/expected filename khớp baseline 348/348, 348 request_id riêng, payload khai 56.107 ký tự, WAV khai 351.218.376 bytes (≈351MB; 348 WAV đã vào repo ở `14ed9f9`).
- **Tổng VO 3.981,76s = 66:22**; pause khóa ngoài file 237,85s; **runtime voice+pause = 4.219,61s = 70:20**. Chưa gồm nhạc mở/kết, khoảng hình không thoại ngoài pause khóa, màn đen giữ hình.
- **Tốc độ thật ≈190 từ/phút VO, ≈180 từ/phút gồm pause** — nhanh hơn mốc kế hoạch 150 từ/phút/88:12. Mọi timeline/storyboard/nhạc dựng theo duration thật từng T trong `durations.json`, không theo ước tính cũ.
- **Clip dài:** median 8,68s; 49 clip >20s, 34 clip >25s, 20 clip >30s, 4 clip >40s. Dài nhất: T347 57,44s, T244 55,52s, T248 45,52s, T149 44,24s, T250 39,76s, T105 38,48s, T216 37,84s, T242 37,20s, T201 36,40s, T110 36,16s. Đây là hệ quả deviation D-212 (1 T khóa = 1 file, không sub-split); hình phải refresh 3–5s/master 8–12s, voice nghe QC trọn clip dài kiểm tụt năng lượng/nuốt chữ cuối câu.
- **LONG-T cũ:** 101 T >45 từ hoặc >20s ước tính ở bản trước nay thay bằng duration thật ở trên; danh sách T dài theo giây lấy từ `durations.json`, không giữ danh sách ước tính làm chuẩn timeline.

### Duration theo cảnh (VO thật + pause khóa; mốc cộng dồn chưa gồm nhạc/khoảng hình ngoài pause)

| Cảnh | T | Từ | VO | Pause | Tổng | Mốc |
|---|---:|---:|---:|---:|---:|---|
| 01 Hai người đàn ông tử tế | 15 | 679 | 3:31.36 | 10.80s | 3:42.16 | 0:00–3:42 |
| 02 Câu hỏi không ai trả lời | 14 | 324 | 1:41.52 | 7.75s | 1:49.27 | 3:42–5:31 |
| 03 Đôi đũa của mẹ | 13 | 423 | 2:15.20 | 7.90s | 2:23.10 | 5:31–7:55 |
| 04 Đôi giày đầu tiên | 26 | 767 | 3:58.72 | 16.25s | 4:14.97 | 7:55–12:10 |
| 05 Những câu hỏi kẹp trong sách | 23 | 532 | 2:46.96 | 13.60s | 3:00.56 | 12:10–15:10 |
| 06 Cánh cửa Huyền tự mở | 21 | 794 | 4:11.36 | 13.50s | 4:24.86 | 15:10–19:35 |
| 07 Giấu giếm và bàn trốn | 20 | 618 | 3:18.48 | 11.85s | 3:30.33 | 19:35–23:05 |
| 08 Thứ Bảy không đến | 23 | 992 | 5:12.40 | 15.90s | 5:28.30 | 23:05–28:34 |
| 09 Đám cưới không chú rể | 26 | 755 | 4:01.12 | 15.95s | 4:17.07 | 28:34–32:51 |
| 10 Tiếp đãi mặn mà hơn nữa | 30 | 1024 | 5:00.64 | 19.35s | 5:19.99 | 32:51–38:11 |
| 11 Picnic đồi cỏ và chiếc xe bên cánh đồng | 11 | 484 | 2:30.16 | 8.20s | 2:38.36 | 38:11–40:49 |
| 12 Lá thư trình lên buổi sáng | 19 | 715 | 3:51.68 | 12.70s | 4:04.38 | 40:49–44:53 |
| 13 Ngày mười lăm và chuyến tàu vào Nam | 6 | 523 | 2:47.20 | 5.35s | 2:52.55 | 44:53–47:46 |
| 14 Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng | 16 | 810 | 4:13.04 | 12.50s | 4:25.54 | 47:46–52:11 |
| 15 Cô Hồng ngoan lắm | 12 | 423 | 2:09.12 | 7.45s | 2:16.57 | 52:11–54:28 |
| 16 Cười lên, mắt cũng phải cười | 11 | 386 | 2:04.08 | 7.30s | 2:11.38 | 54:28–56:39 |
| 17 Ba đồng và bát chè của Duyên | 11 | 354 | 1:51.60 | 7.10s | 1:58.70 | 56:39–58:38 |
| 18 Thầy thuốc không nhìn thẳng mắt | 11 | 306 | 1:44.72 | 10.05s | 1:54.77 | 58:38–60:33 |
| 19 Áo trắng ngả vàng | 10 | 288 | 1:38.88 | 7.40s | 1:46.28 | 60:33–62:19 |
| 20 Mười bảy đêm viết tên thật | 13 | 682 | 3:35.52 | 9.95s | 3:45.47 | 62:19–66:05 |
| 21 Người đàn ông tử tế quá mười giờ | 11 | 417 | 2:13.04 | 10.20s | 2:23.24 | 66:05–68:28 |
| 22 Bình minh người lương thiện | 6 | 340 | 1:44.96 | 6.80s | 1:51.76 | 68:28–70:20 |

### Duration theo vai (VO thật + pause khóa)

| Vai | T | Từ | VO | Pause | Tổng | Voice ID |
|---|---:|---:|---:|---:|---:|---|
| NGƯỜI DẪN | 104 | 6691 | 35:48.24 | 98.35s | 37:26.59 | `qLk6yIwQI3GT5JfYLzBU` |
| HUYỀN | 100 | 2098 | 11:10.88 | 56.55s | 12:07.43 | `oSjzh2xOXJATIHKQka9H` |
| KIM | 20 | 691 | 3:24.40 | 11.90s | 3:36.30 | `VkftF4RyfVI5yIYa6wFa` |
| BÀ CHỦ SÀI GÒN | 15 | 605 | 3:02.00 | 9.30s | 3:11.30 | `ZHNefcmi8LCMsmvG0wLA` |
| LƯU | 23 | 492 | 2:37.36 | 12.60s | 2:49.96 | `Lsc171NcFs5XTSQSs65p` |
| HUYỀN · ĐỌC NHẬT KÝ | 5 | 306 | 1:38.56 | 5.15s | 1:43.71 | `oSjzh2xOXJATIHKQka9H` |
| BÀ CHỦ HÀ NỘI | 10 | 280 | 1:36.56 | 5.50s | 1:42.06 | `uvbatWHVYbcsrr3H6hIy` |
| TÂN | 11 | 364 | 1:32.96 | 6.95s | 1:39.91 | `K7ewtjKRNtwwt3lKQ6M0` |
| CHA HUYỀN | 13 | 271 | 1:16.40 | 6.65s | 1:23.05 | `Vp4b9bJAJtQ0y5rS5UUQ` |
| MẸ HUYỀN | 15 | 205 | 1:02.40 | 7.50s | 1:09.90 | `W1EobEchs73BviCXuqmA` |
| DUYÊN | 7 | 123 | 0:38.00 | 3.35s | 0:41.35 | `wNIlvivdKWrH2EYecesx` |
| QUÝ | 6 | 99 | 0:30.88 | 4.00s | 0:34.88 | `iR5k1BKfxyFKNJ628A79` |
| BẠN GÁI | 5 | 97 | 0:27.68 | 2.15s | 0:29.83 | `pz0gj8dO9QMrQeD0KDR2` |
| BÀ HAI | 3 | 84 | 0:24.08 | 1.75s | 0:25.83 | `SlIbvAdjmZF2ISXRI3SJ` |
| KHÁCH GIẢNG LUÂN LÝ | 2 | 50 | 0:14.08 | 0.90s | 0:14.98 | `suTVCcP9E3x5q1uX2iMu` |
| KHÁCH | 2 | 42 | 0:12.64 | 1.10s | 0:13.74 | `cKxI7IOUsPeiDfNgV1cE` |
| BẠN TRỌ | 1 | 30 | 0:08.88 | 0.65s | 0:09.53 | `dav7nvaxqXX8sgyuguxt` |
| THẦY THUỐC | 1 | 21 | 0:08.32 | 0.65s | 0:08.97 | `TSQmL8GUTyX83rgaewuP` |
| KHÁCH LÀM THƠ | 1 | 26 | 0:07.92 | 0.65s | 0:08.57 | `TSQmL8GUTyX83rgaewuP` |
| NGƯỜI HẦU | 1 | 25 | 0:07.20 | 0.45s | 0:07.65 | `ecOmaY6YYMyfn8pJK8S2` |
| KHÁCH HÀ NỘI | 1 | 17 | 0:04.96 | 0.45s | 0:05.41 | `cKxI7IOUsPeiDfNgV1cE` |
| VỢ NGƯỜI KỂ | 1 | 13 | 0:04.08 | 0.45s | 0:04.53 | `IYYlalNyqpU6NoT06HMv` |
| BẠN GÁI CŨ | 1 | 6 | 0:03.28 | 0.85s | 0:04.13 | `pz0gj8dO9QMrQeD0KDR2` |

### Real-ear QC list hậu-gen (thay Scratch A/B list cũ — audio đã gen, chưa owner nghe PASS)

Nghe cụm 3–6 T liên tục quanh mỗi điểm dưới đây, không nghe câu lẻ rồi kết luận. Phủ đủ tag family thực dùng (`dryly` humor/wit, `thoughtful` warm/reflective, `sober`+`measured` somber/measured, `confident` curiosity/energy theo checker VA-C07), vai chính, phát âm, chuyển tông hài→bi, NO-HUMOR ZONE.

- **`T002`** · NGƯỜI DẪN · cảnh 01 · VO thật 32.72s · file `T002_NGUOI_DAN_8722ff8a5aee.wav` — narrator thoughtful, câu dài 32,72s: khóa khung kể, không giảng đạo, cuối câu không tụt hơi.
- **`T007`** · NGƯỜI DẪN · cảnh 01 · VO thật 33.84s · file `T007_NGUOI_DAN_10368895f713.wav` — narrator dryly, 33,84s: hài xin phép/mười giờ deadpan, không cười hộ.
- **`T084`** · LƯU · cảnh 05 · VO thật 2.64s · file `T084_LUU_c789b6a70e25.wav` — Lưu dryly “khổ cũng phải có chừng mực”: punchline trà đáp bằng nhân vật, narrator không giảng hộ.
- **`T101`** · HUYỀN · cảnh 06 · VO thật 7.60s · file `T101_HUYEN_342fd92d3b66.wav` — Huyền measured cảnh 06 NO-HUMOR: gần gũi tinh tế, không rên/thở gợi dục, không sexy hóa.
- **`T149`** · NGƯỜI DẪN · cảnh 08 · VO thật 44.24s · file `T149_NGUOI_DAN_90f01a7b575c.wav` — narrator sober cảnh 08, 44,24s: bi kịch Lưu plain/chậm, không lãng mạn hóa tự hại, nghe trọn kiểm nuốt chữ.
- **`T183`** · TÂN · cảnh 10 · VO thật 7.44s · file `T183_TAN_f216560b7c78.wav` — Tân confident: ngọt trơn tạo niềm tin, không tài tử/villain lộ.
- **`T200`** · KIM · cảnh 10 · VO thật 15.44s · file `T200_KIM_bdbfee37bb1c.wav` — Kim confident: “tôi còn không hiểu lầm” nghiêm túc vô lý, hài tự đáp.
- **`T252`** · BÀ CHỦ SÀI GÒN · cảnh 14 · VO thật 11.60s · file `T252_BA_CHU_SAI_GON_22623e6c262c.wav` — Bà chủ Sài Gòn dryly: biển hiệu ghi đúng nghề, lạnh tính toán, không triết gia cứu rỗi.
- **`T326`** · HUYỀN · ĐỌC NHẬT KÝ · cảnh 20 · VO thật 24.88s · file `T326_HUYEN_DOC_NHAT_KY_42e5e3d680f5.wav` — Huyền đọc nhật ký thoughtful, 24,88s: cùng voice Huyền, giành quyền kể, không khóc/giảng đạo.
- **`T347`** · NGƯỜI DẪN · cảnh 22 · VO thật 57.44s · file `T347_NGUOI_DAN_15aaf903e7e3.wav` — narrator measured, 57,44s dài nhất phim: câu hỏi khán giả sắc lạnh, nghe trọn kiểm nhịp thở/năng lượng cuối và pause màn đen sau câu.

### Reserve real-ear QC (vai phụ / phát âm / dùng chung ID)

- **`T004`** · QUÝ · cảnh 01 · VO thật 6.00s · file `T004_QUY_bcfd46f3e81b.wav` — Quý measured: mô phạm “tối bất khả”, không già/hề.
- **`T051`** · BẠN GÁI · cảnh 04 · VO thật 7.28s · file `T051_BAN_GAI_8eabf7a68ecb.wav` — Bạn gái dryly: hài giày cao gót đời thường, không tuyên ngôn hiện đại.
- **`T202`** · KIM · cảnh 10 · VO thật 8.24s · file `T202_KIM_5abd5e7c3efd.wav` — Kim câu Pháp phiên âm Việt: nghe có ra Âu hóa khoe mẽ không, có méo chữ không; phụ đề giữ câu Pháp gốc.
- **`T265`** · HUYỀN · cảnh 15 · VO thật 7.04s · file `T265_HUYEN_41623f722785.wav` — Huyền dryly khách giảng luân lý: “luân lý đêm nay chắc dài lắm” khô, không cười hộ.
- **`T291`** · DUYÊN · cảnh 17 · VO thật 6.72s · file `T291_DUYEN_4af29250647b.wav` — Duyên cảnh 17 NO-HUMOR: chè chân thành, nhỏ/run vừa, không hài/sexy.
- **`T299`** · THẦY THUỐC · cảnh 18 · VO thật 8.32s · file `T299_THAY_THUOC_63ed72b78b1c.wav` — Thầy thuốc: lạnh né tránh; đồng thời so giọng với T268 khách làm thơ vì cùng Voice ID.
- **`T337`** · QUÝ · cảnh 21 · VO thật 6.56s · file `T337_QUY_d047f9dc16db.wav` — Quý khung cuối: nghẹn ít chữ, thơ tám khổ payoff, không anh hùng thức tỉnh hoàn hảo.
- **Kiểm dùng chung ID:** BÀ HAI T034/T036/T137 so với Huyền T001/T101 (ID Ngọc Huyền cũ); BẠN TRỌ T148 so với người dẫn T146/T149 (ID Minh Khoi cũ); KHÁCH LÀM THƠ T268 so với THẦY THUỐC T299; KHÁCH T159/T167 so với KHÁCH HÀ NỘI T287; BẠN GÁI T051 so với BẠN GÁI CŨ T302 (tuổi giọng); BÀ CHỦ SÀI GÒN T252 so với BÀ CHỦ HÀ NỘI T315 (phải phân biệt được hai bà chủ). Lẫn nhận diện gây hại mạch truyện thì ghi §5a tách giọng/regen, owner chốt.
- **Kiểm clip dài >30s (20 clip):** nghe trọn, đặc biệt T347/T244/T248/T149/T250/T105/T216/T242/T201/T110 — tụt năng lượng, nuốt âm cuối, tag carry-forward kéo sắc thái quá đà, pause nội câu có đủ thở không.

### Reuse audit voice cũ (đã thực hiện: gen mới đủ 348, không reuse)

- Đối chiếu trước gen: chỉ 6/348 T trùng nguyên văn voice cũ 236 câu (T010/T025/T026/T041/T119/T120, ~0,47% số từ); near-match T028/T039 khác chữ. Owner chốt không thử reuse.
- **Thực tế manifest-run: 348/348 file gen mới theo hash baseline, không copy/rename file cũ.** Voice cũ chỉ còn giá trị tham chiếu tông; hai ID cũ tái xuất hiện ở vai phụ (Bà hai/Bạn trọ) là cast thực tế đã gen, không phải reuse file.

### Trạng thái cổng duyệt — ghi đúng bằng chứng

- **Full batch:** ĐÃ GEN 348/348 theo manifest-run/durations trên main `0a3ad60`; WAV 348/348 đã vào repo ở `14ed9f9`, BGM-43..45 + SFX-86..112 ở `0b39aae`. PC xác nhận sample rate/bit depth/settings thực tế khi QC timeline.
- **Scratch A/B:** không có bằng chứng trong repo cho đợt bản khóa này (không file/report audition). Không ghi PASS. Real-ear QC list trên thay thế vai trò nghe kiểm hậu-gen.
- **Tier C / credit:** không có dry-run/estimate/approval evidence trong repo. Không ghi đã duyệt credit; PC bổ sung log/estimate thực tế nếu cần truy vết chi phí. Mọi regen phát sinh sau này vẫn là chi credit mới, cần owner duyệt trước khi gọi API.
- **STT screen:** PENDING — chưa có report Scribe/Whisper trong repo. Cần sàng tag bị đọc thành tiếng, nuốt chữ clip dài, tên riêng/địa danh, câu Pháp T202, số tiền/mốc giờ. STT chỉ là sàng kỹ thuật, không thay tai owner.
- **Loudness:** PENDING — chưa có report LUFS/true peak từng clip/vai. Handoff mix ở §1.
- **Owner 1× Voice Quality Gate:** **PENDING**. Chưa kết luận “nghe hay/đúng diễn xuất” trước khi owner nghe audio thật, tối thiểu real-ear QC list + reserve + cụm chuyển tông + clip dài >30s, lý tưởng nghe preview full 70:20.

### Checklist bàn giao PC còn thiếu

- WAV 348 file đúng đường dẫn/filename manifest-run, không thừa/thiếu; xác nhận header sample rate/bit depth/kênh.
- Settings thực tế đã dùng: stability/similarity_boost từng vai/batch, kênh gen + Request Stitching previous/next có dùng hay không, output format API.
- Tên voice của Voice ID người dẫn/Huyền và các vai mới nếu PC có; không để 05b tự gán tên.
- STT screen report + danh sách T nghi đọc nhầm tag/tên riêng/số.
- Loudness report từng vai/clip trước–sau normalize, true peak.
- Credit thực tế đã chi + dry-run/estimate nếu còn log, để đóng evidence Tier C truy vết.

---

## 5a. Invalidations / Re-render sau khóa

- **Baseline đã gen:** script khóa SHA `e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15`, manifest diff `unchanged=348, needs_regen=0`, full batch gen mới 348/348 không reuse (main `0a3ad60`). Fix 05b ngày 2026-12-25 **không đổi** text §3b, Audio Tag payload §4, speaker, pause hay expected filename — chỉ sửa metadata/trạng thái/cast/duration/handoff cho khớp audio đã gen. Vì vậy fix này tự nó **không tạo invalidation, không bắt regen**.
- **Guardrail tại fix:** `check_voice_acting.py --profile amn16 --audition-ids T002,T007,T084,T101,T149,T183,T200,T252,T326,T347` = WARN (0 fail, 1 warn VA-N16-02 tag ratio 21,3% dưới reference advisory 25–50%; VA-C07 audition/QC list phủ đủ 4 tag family; VA-C01/VA-C06 INFO do parser không nhận voice-map section/NO-HUMOR unit của layout này). Không tăng tag máy móc sau gen để đuổi advisory — guide/template đều nói không quota tag cứng. `check_voice_sync.py` còn 2 finding parser đã giải thích: T202 drift phiên âm Pháp có chủ đích theo §2, và script khóa `SCRIPT-REVISION-2026-12-24.md` không có block `Lời dẫn` theo format parser `05_SCRIPT.md` cũ (0 block) nên checker không đối chiếu được script↔05b; đối chiếu thật làm bằng manifest hash/text 348/348. Thêm `--require-expressive` sẽ báo thiếu §4b TSV vì file này là SINGLE_STREAM §4, không phải DUAL — không áp cờ đó cho layout này.
- **Đề xuất sửa payload — CHƯA thực hiện, chờ real-ear QC + owner duyệt regen (chi credit mới):**
  1. **T202 phiên âm Pháp** — chỉ sửa nếu owner nghe thấy méo/không đạt vẻ Âu hóa. T sửa: T202; neighbors Kim cùng cảnh 10: T200 (trước), T209 (sau) nghe lại/regen theo mức lệch năng lượng. §3b giữ câu Pháp gốc, chỉ đổi dạng đọc §4 + §2.
  2. **Tách giọng dùng chung ID nếu lẫn nhận diện:** BÀ HAI T034/T036/T137 (neighbors cùng vai/cảnh: T034↔T036 cảnh 03, T137 cảnh 08 không neighbor cùng vai); BẠN TRỌ T148 (không neighbor cùng vai/cảnh); KHÁCH LÀM THƠ T268 hoặc THẦY THUỐC T299 (mỗi vai 1 T, không neighbor cùng vai); KHÁCH T159/T167 hoặc KHÁCH HÀ NỘI T287; BẠN GÁI CŨ T302 nếu giọng trẻ như bạn gái 16–19. Ưu tiên nghe trước, chỉ regen vai gây lẫn thật; đổi cast một vai thì regen đủ T của vai đó + neighbors stitching từng T.
  3. **Clip dài >30s (20 clip)** — chỉ sub-split/regen nếu owner nghe thấy tụt hơi/nuốt chữ làm hỏng mạch. Sub-split là đổi production unit: tạo manifest/05b revision, T con + filename/hash mới, production map/timeline cập nhật; không cắt WAV cũ bằng tay rồi gọi là baseline khóa.
  4. **Tag diễn xuất sai** — tag nào owner nghe thấy lố/sai tông thì sửa đúng T đó + neighbors cùng vai/cảnh; không sửa hàng loạt theo tỷ lệ tag.
- Khi sửa bất kỳ T nào sau khóa: ghi T đổi text/speaker/tag/cast/settings, lý do nghe thật/STT, owner duyệt, manifest diff, credit estimate, và **Request Stitching neighbors** là T kề trước/sau cùng vai + cùng cảnh (không có thì ghi rõ). PASS cũ của T đổi và neighbors không kế thừa; STT + owner nghe lại cụm 3–6 T.
- Đổi pause/block hình-âm không tự bắt gen lại voice, nhưng cập nhật timeline/production map và nghe lại cụm nếu nhịp cảm xúc đổi. Runtime chuẩn hiện tại 70:20 theo duration thật; đổi pause là đổi runtime, ghi rõ.
- Mọi regen dùng đúng model `eleven_v4`/vi, Voice ID và settings thực tế PC xác nhận; settings chưa rõ thì dừng hỏi PC/owner trước khi chi credit, không đoán stability/similarity.
