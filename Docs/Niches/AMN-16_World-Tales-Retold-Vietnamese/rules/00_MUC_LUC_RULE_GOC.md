# Mục lục rule gốc AMN-16 — checklist bám rule

> Lập 2026-12-22. Nguồn kiểm chứng trực tiếp trên GitHub: fork `VoTaTuan/Youtube-Plan` (bản đầy đủ nhất, 9 file trong `rules/`) đối chiếu upstream `anhembedded/Youtube-Plan` (5 file trong `rules/`).
> Đường dẫn gốc: `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/`
> Cách dùng: mỗi tập copy checklist ở cuối file này vào hồ sơ tập, tick kèm bằng chứng (file/dòng/timestamp). Chưa tick đủ cổng nào thì không qua cổng đó: chưa quét từ nhạy cảm = không thu giọng; QC chưa đạt = không giao/đăng.

## ⚠️ ĐIỀU KHOẢN BẮT BUỘC — BÁM SÁT TOÀN BỘ RULE GỐC (owner chốt 2026-12-22)

**Có. Rule này nói rõ: bắt buộc bám sát TOÀN BỘ rule gốc, không chọn lọc, không làm tắt.**

1. **Đọc trước khi làm:** trước mỗi tập/video/bài đăng, phải đọc mục lục này + toàn bộ file rule liên quan (mục A + B) trên bản fork mới nhất, ghi ngày/giờ đọc vào hồ sơ tập. Không đọc = chưa được bắt đầu.
2. **Không bỏ sót vì nhanh:** không được bỏ qua bất kỳ rule nào vì tiến độ, hạn mức hay tiện tay. Thấy rule khó/không áp được thì dừng, báo owner, chờ chốt — không tự ý bỏ.
3. **Thứ tự ưu tiên khi xung đột:** lệnh mới nhất của owner > Hiến chương `00` (RED-01→06) > rule chuyên đề `01`–`12` > `Workflow/Bang-Rule-AMN16-van-tat.md` > rule ngoài `rules/` ở mục B. Xung đột không tự phân xử được thì hỏi owner, ghi quyết định vào hồ sơ tập.
4. **Ngoại lệ duy nhất:** chỉ khi owner duyệt rõ ràng cho đúng tập/đúng mục đó, ghi nguyên văn quyết định + ngày vào hồ sơ tập. Ngoại lệ một tập không thành rule cho tập sau.
5. **Rule mới phát sinh:** viết thành file rule, cập nhật ngay vào mục lục này, push branch fork → PR → tự merge (trừ PR owner dặn không merge); đồng bộ upstream, ghi rõ nếu upstream chưa nhận.

### CỔNG CHẶN CỨNG (hard gate) — chưa đạt là DỪNG, không qua cổng

- **7 cổng bắt buộc theo thứ tự:** 0 Brief → 1 Script → 2 Neo/inset → 3 Giọng → 4 Test → 5 QC độc lập → 6 Final/đăng/đóng gói. Cấm nhảy cổng, cấm làm song song cổng sau khi cổng trước chưa tick đủ.
- **Tick phải kèm bằng chứng:** mỗi mục checklist tick kèm file/dòng/timestamp/link kiểm chứng được. Tick miệng, tick "đã nhớ rule" = chưa tick.
- **Chặn cụ thể:** chưa đọc rule + chưa khóa kênh/ngôn ngữ/trục nhân vật = không viết script; chưa quét từ nhạy cảm theo `08` (0 từ gốc còn sót) = **không thu giọng**; chưa duyệt neo/inset = không dựng cảnh; chưa duyệt mẫu giọng = không nhân toàn tập; chưa duyệt test ~30s = không render final; QC độc lập chưa đạt (≥2 vòng, sửa lỗi 3–6 vòng) = **không giao, không đăng**; owner chưa duyệt = không đăng.
- **QC đối chiếu rule:** QC độc lập phải đối chiếu từng dòng checklist mục C, ghi pass/fail từng cổng kèm bằng chứng; fail cổng nào quay lại sửa đúng cổng đó, QC lại từ cổng đó.
- **Giao hàng kèm checklist:** mỗi lần giao video/gói đăng phải đính kèm checklist đã tick của tập đó. Thiếu checklist = chưa giao xong.
- **Vi phạm cổng chặn** (làm trước khi tick đủ, tự viết tự duyệt, bỏ rule không báo) phải báo owner ngay khi phát hiện, nêu rule bị sót + cách sửa + bổ sung checklist để không lặp.

## Cảnh báo lệch fork ↔ upstream (kiểm chứng 2026-12-22)

- Upstream `anhembedded/Youtube-Plan` chỉ có: `00, 01, 02, 03, 07`.
- Fork `VoTaTuan/Youtube-Plan` có thêm: `04, 05, 06, 08` và bản `01` đã gộp bảng từ thay thế nhạy cảm (262.592 byte so với 26.621 byte upstream).
- `02` và `03` hai bên khác nội dung (kích thước khác nhau). Khi viết kịch bản phải đọc bản fork mới nhất, đồng thời biết upstream chưa đồng bộ 04/05/06/08.
- Ngoài `rules/` còn rule nằm ở `Workflow/` và `Channel/` (mục B) — dễ sót nhất.

## A. Rule trong thư mục `rules/` (9 file, fork)

### 00_PROJECT_CONSTITUTION.md — Hiến chương & ranh giới đỏ
- Kể chuyện có chiều sâu cho người lớn (Not Made for Kids), không phải kênh kiến thức dùng truyện làm ví dụ; meme phục vụ tình tiết.
- RED-01 Remake never copy: kịch bản/hình/âm thanh tự tạo, cấm re-upload/bản dịch có bản quyền/clip chưa rõ quyền.
- RED-02 Không bịa dữ kiện, không bịa trend/meme; dữ kiện truy về hồ sơ nguồn.
- RED-03 Slang/meme hiện đại chỉ ở lời người kể, không gán vào miệng nhân vật cổ đại.
- RED-04 NO-HUMOR ZONE: chết/thi thể/tang lễ/nô lệ/nỗi đau → ngắt hài, tôn trọng, không đặc tả máu me, không tag cười.
- RED-05 Định vị người lớn, ghi lý do khai nhãn từng video, Private kiểm nhãn trước Public.
- RED-06 Quyền chốt owner: voice/model/chi credit/kênh đăng/xuất bản phải được duyệt.

### 01_EDITORIAL_RULES.md — Biên tập, meme văn hóa, 8 tầng (+ bảng từ thay thế gộp cuối file)
- 8 nguyên tắc biên tập/đạo diễn ED-PRIN-01→08; trách nhiệm từng tầng trong hệ 8 tầng.
- Phân biệt kiểm định tự động vs nghiệm thu nghệ thuật của owner.
- Meme & Cultural Relevance: meme phục vụ tình tiết, hài duyên/meme GenZ chủ yếu ở người dẫn, mỗi tập một chất riêng.
- Cuối file: toàn bộ bảng từ thay thế nhạy cảm (trùng nội dung file 08) — tra tại đây cho tiện.

### 02_EVIDENCE_RULES.md — Chứng cứ truyện cổ & nghiên cứu meme
- Phân loại chứng cứ F/I/H/U cho truyện cổ, học thuật, hình ảnh; không bịa tình tiết/thoại người thật.
- Meme & Cultural Relevance Pass (MF-nn): nghiên cứu meme thật, có nguồn + ngày tra cứu trước khi dùng.

### 03_STYLE_GUIDE.md — Giọng đọc, audio tags, phong cách nghe–nhìn
- Voice acting = storytelling: diễn cảm xúc, luyến láy, nhấn/ngân từ khóa, không phẳng/gây ngủ.
- Single source + audio tags: thẻ biểu cảm/cường độ phải vào TTS; đồng bộ D-212.
- Voice Quality Gate trước khi gen hàng loạt: duyệt mẫu ngắn một vai → tất cả vai.
- Đạo diễn cảnh chuyển động CH-8, Visual QA, QC bản dựng theo Production-Standard.

### 04_RULE_CHONG_NOI_DUNG_SU_DUNG_LAI_3_NGON_NGU.md — Chống nội dung dùng lại VI/JA/EN
- Bản địa hóa thật: kịch bản, dàn giọng, hook, thumbnail, tiêu đề, mô tả, credits khác nhau từng ngôn ngữ.
- Đổi ≥~20–30% hình/inset/góc/thứ tự; cấm clone file/timeline; đăng so le ngày.
- Ưu tiên VI > JA > EN; bản Nhật kèm bản Việt song song cho owner duyệt.

### 05_RULE_HINH_ANH_TINH_COMIC_PANEL.md — Hình ảnh tĩnh comic-panel
- Video mới ảnh tĩnh, không 3D (trừ bản donghua đã có/được lệnh riêng).
- Mỗi cảnh ảnh riêng ≥2560×1440 full-frame, nhân vật nhất quán đúng ngữ cảnh, người nói trong khung, zoom chậm một chiều + crossfade.
- Cấm panel contact-sheet, cột mờ, hình tạm sai nhân vật, lặp/kéo dài hình.

### 06_RULE_KHOA_PIPELINE_SAN_XUAT.md — Khóa pipeline 7 cổng
- Cổng 0 khóa brief/trục nhân vật → 1 script → 2 neo nhân vật+bối cảnh+inset duyệt hình → 3 mẫu giọng → 4 test ~30s ngang+dọc → 5 QC độc lập → 6 nhân toàn tập + final.
- Đóng gói/lưu trữ: Drive kho chính, source gốc đầy đủ `09-Source-goc`, mục lục SHA-256.
- Cấm nhảy cổng, cấm tự viết tự duyệt, sửa đúng đoạn lỗi.

### 07_RULE_PHU_DE_PHIA_TREN_TRANH_CHE_UI.md — Phụ đề phía trên
- Phụ đề vùng trên dưới header, không ở đáy (UI Facebook/TikTok che).
- Màu theo người nói + karaoke khớp giọng + nền tối, đủ dấu tiếng Việt, không chồng/đôi phụ đề.

### `08` *(đã bỏ `2026-12-22`)* → gộp gọn vào `01_EDITORIAL_RULES.md §6`
- Bảng từ điển "algospeak" `3.344` dòng cũ đã xóa vì trùng `100%` với `01`, không có URL nguồn chính sách và có gợi ý meme cho tự tử.
- Thay bằng `4` nguyên tắc chính sách YouTube thật (`EDSA`, [`SRC-21`/`SRC-73`](../../../README.md)) tại `01_EDITORIAL_RULES.md §6`.

### 11_RULE_6_AGENT_TUAN_TU_CHECK_CHEO.md — 6 agent tuần tự check chéo (owner chốt 2026-12-23)
- Đúng 6 agent, mỗi agent một nhiệm vụ: 1 script tầng 5 → 2 neo/inset/bối cảnh → 3 giọng → 4 storyboard/timeline → 5 dựng test → 6 QC độc lập/đóng gói.
- Tuần tự tuyệt đối, không song song; agent sau chỉ chạy khi agent trước PASS, phải đọc tài liệu/rule + báo cáo agent trước và check chéo bằng bằng chứng.
- FAIL là dừng, sửa đúng agent/cổng gây lỗi rồi check lại từ đó; tick kèm bằng chứng; báo tiến độ từng agent; owner duyệt mới đăng.

### 12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md — Prompt hình theo ý đồ điện ảnh (owner chốt 2026-12-23)
- Mỗi cảnh là một shot điện ảnh có ý đồ/subtext riêng; hình kể thêm cảm xúc/thông tin ngoài lời kể, cấm minh họa nguyên văn câu thoại hoặc nhân vật đứng diễn lại câu.
- Shot brief bắt buộc: ý đồ, cỡ cảnh/góc máy/ống kính cảm nhận, tiền–trung–hậu cảnh, blocking/eyeline, ánh sáng/màu, khoảng trống, đạo cụ kể chuyện, continuity neo, chuyển động/cắt nối, vùng an toàn phụ đề/UI ngang+dọc.
- Prompt ngang và dọc thiết kế riêng, có negative prompt; khóa neo danh tính/bối cảnh nhưng bắt buộc đổi shot, cấm lặp góc/bố cục máy móc.
- Inset/badge chỉ là điểm nhấn thị giác, không thay shot chính; QC từng cảnh và bộ hình theo checklist rule 12.


### 16_RULE_PHEU_SHORTS_60_GIAY.md — RULE PHỄU SHORTS 60 GIÂY (SHORT-FUNNEL-01, owner chốt 2026-12-28)
- Rule CHUNG cho mọi video/tác phẩm/kênh về sau, ghép đồng bộ thay rule phễu cũ 16/12; Lão Hạc chỉ là ví dụ.
- Video dài duyệt trước mới làm Short; 30–60s mục tiêu 45–60s; tối thiểu 2–3 Short, mở rộng 5–7 khi truyện giàu tình huống/owner chốt kế hoạch; gói thiếu Shorts là chưa hoàn chỉnh.
- Hook mặt/chủ thể lớn + câu hỏi 2 giây đầu; inset LỚN tách nhau không double/che; nhân vật nhắc tới hiện rõ đúng đoạn; karaoke vùng trên; thumbnail/biến thể nền riêng.
- CTA giọng đọc mẫu chung [tên tác phẩm]/[tên kênh], không in link chữ lên hình; meme/comic/slowmotion mượt ghi mã trong shot plan; sản xuất trước, owner duyệt rồi hẹn giờ ~20:00; bình luận ghim link + câu hỏi tranh luận; đo 24h/48h.

## B. Rule nằm ngoài `rules/` — dễ sót

### Workflow/Bang-Rule-AMN16-van-tat.md — Bảng rule vắn tắt (sườn ràng buộc sản xuất)
- Một bảng duy nhất QC đối chiếu từng dòng: kênh/ngôn ngữ hỏi trước, 56–72 cảnh, kiến thức đóng khung 2+1, cấm đạo lý, cảnh khóa ≥3 lượt thoại, hook có tiếng giây đầu, hình/giọng/phụ đề/nhạc −14 LUFS, khai AI ở mô tả+credits (cấm overlay "Minh họa do AI vẽ"), watermark, thumbnail ngang/dọc riêng, Shorts sau bản dài, test trước final, QC 2 vòng độc lập, đóng gói zip + Drive/Telegram, source gốc, diagram liên kết, timeline trực tiếp, git branch+PR không push main, bản quyền.
- Lưu ý: dòng Git trong file này ghi "chờ chủ kênh tự merge" — đã bị rule mới của owner 2026-12-21 thay thế: Muse tự merge sau khi push (trừ PR được dặn không merge). Dòng Drive/Telegram "giao khoảng 08:00" cũng đã dừng từ 2026-12-18; bản tin sáng ~07:30 giữ riêng.

### Workflow/Production-Standard.md — Chuẩn sản xuất
- Chuẩn dựng/QC bản dựng, loudness, credits, kiểm tra trước giao.

### Workflow/Quy-tac-chong-loi-video.md — Quy tắc chống lỗi video
- Danh mục lỗi đã gặp và cách phòng: lệch sub/giọng, nhầm nhân vật, hình méo, codec Windows H.264 High/yuv420p, v.v.

### Workflow/Bo-kit-nhat-quan-donghua.md + Rule-nhat-quan-donghua-3D.md + Quy-trinh-Rule-donghua-hoan-chinh-AMN16.md
- Nhất quán donghua 3D: thẻ nhân vật + bảng tham chiếu nhiều góc, CHARACTER/SCENE/STATE LOCK, ba sổ vật phẩm–trang phục–thương tích, khung cuối = khung đầu cảnh sau, QC khuôn mặt từng cảnh, checklist source gốc.

### Workflow/Diagram-lien-ket-nhan-vat-donghua.md
- Diagram liên kết nhân vật ↔ vật phẩm/trang phục/thương tích/địa điểm/giọng/màu phụ đề/cảnh/prompt/QC/source; mã ID NV-/VP-/TP-/TT-/DD-/SK-/C-/G-.

### Workflow/End-Credits-Options.md, Style-Menu.md, Muse-Handoff.md
- Lựa chọn credits cuối (thẻ tĩnh hai cột, ghi đúng giọng tổng hợp), menu phong cách, bàn giao.

### Channel/Editorial-and-Trust.md, Visual-Storytelling-Direction.md, Voice-Acting-and-Sound-Direction.md, README.md
- Biên tập & niềm tin kênh, hướng kể chuyện bằng hình, hướng diễn giọng/âm thanh, hồ sơ kênh.
- Upstream còn có `Channel/Voice-Emotion-Standard.md` (fork chưa có file này) — chuẩn cảm xúc giọng, cần đối chiếu khi làm giọng.

### Niche.md, Sources.md, HANDOVER.md, pack.json
- Định vị ngách DA-1→DA-10, nguồn, bàn giao trạng thái, cấu hình pack. Không phải rule sản xuất trực tiếp nhưng là căn cứ khi tranh chấp định vị/nguồn.

## C. Checklist tick mỗi tập (copy vào hồ sơ tập) — CỔNG CHẶN CỨNG

> Chưa tick đủ + kèm bằng chứng một cổng thì DỪNG tại cổng đó, không qua cổng sau (xem Điều khoản bắt buộc ở đầu file). QC độc lập đối chiếu từng dòng; giao hàng đính kèm checklist đã tick.

### Cổng 0 — Brief
- [ ] Kênh + ngôn ngữ + tên/URL đã hỏi/chốt, không bịa tên kênh/nhà sản xuất (00, Bang-Rule)
- [ ] Trục nhân vật trung tâm + khung người dẫn khóa trước (06)
- [ ] Đọc lại mục lục này + file rule liên quan tập này, ghi ngày đọc

### Cổng 1 — Script
- [ ] 56–72 cảnh, truyện là chủ đề, kiến thức đóng khung tối đa 2+1 cảnh, không đạo lý (00, 01, Bang-Rule)
- [ ] Hook có tiếng từ giây đầu, không thẻ tiêu đề câm; không lộ kết/thân phận sớm
- [ ] Cảnh khóa ≥3 lượt thoại, thoại mượt/đủ ý, hài duyên/meme ở người dẫn (01)
- [ ] Kiểm an toàn nội dung theo chính sách YouTube thật (`01 §6`, `EDSA`): 0 cổ xúy/hướng dẫn tự hại, 0 meme cho tự tử/xâm hại, 0 máu me/phương thức trực diện, sạch tiêu đề/thumbnail/`30` giây đầu (RED-04)
- [ ] Dữ kiện có nguồn, không bịa tình tiết/thoại/trend (00 RED-02, 02)
- [ ] Meme đã qua Cultural Relevance Pass có nguồn + ngày tra (02)

### Cổng 2 — Neo/inset
- [ ] Mọi nhân vật kể cả vai phụ có bảng nhận diện + hình neo theo Rule 10: giới tính, tuổi, xưng hô, giọng, quan hệ, mặt/dáng/chiều cao/màu da/dấu đặc trưng, trang phục trạng thái, biểu cảm kịch bản dùng, cử chỉ/vật phẩm, nhãn pill dưới chân không đường kẻ/mũi tên; test nhiều bối cảnh, QC so neo; neo bối cảnh mọi cảnh, không bịa (06, 10)
- [ ] Inset vẽ riêng theo dòng thoại, đọc được trên điện thoại, phả hệ đúng đường (06)
- [ ] Hình tĩnh comic-panel đúng 05; dọc thiết kế lại từ ảnh gốc, không cắt từ ngang
- [ ] Shot brief ý đồ điện ảnh đúng 12 cho từng cảnh: hình kể thêm subtext, không minh họa lại thoại, không lặp góc/bố cục, né phụ đề/UI

### Cổng 3 — Giọng
- [ ] Mỗi nhân vật một giọng ghim, thẻ biểu cảm/cường độ vào TTS, luyến láy không phẳng (03)
- [ ] Mẫu ngắn một vai → tất cả vai được duyệt trước khi nhân toàn tập (03, 06)
- [ ] Đo thời lượng thật từng dòng, khóa hình/sub/karaoke theo giọng

### Cổng 4 — Test
- [ ] Test ~30s ngang + dọc cấu hình thấp, nói rõ độ phân giải/giới hạn khi giao (06)
- [ ] Phụ đề vùng trên, màu theo người nói + karaoke + nền tối (07)

### Cổng 5 — QC độc lập
- [ ] ≥2 vòng QC độc lập (sửa lỗi 3–6 vòng), không tự viết tự duyệt (06, Bang-Rule)
- [ ] QC riêng mục an toàn nội dung `01 §6` (`EDSA`) + `NO-HUMOR ZONE` + hình đâm/máu/dao không trực diện (00)
- [ ] Quét toàn video: neo khớp cảnh, inset đúng dòng, điểm nối, timing, chồng chữ, loudness ~−14 LUFS

### Cổng 6 — Final/đăng/đóng gói
- [ ] Final 1920×1080 / dọc 1080×1920, H.264 High yuv420p, không nén video khi đăng/xuất bản
- [ ] Chống dùng lại 3 ngôn ngữ ≥20–30% khác biệt, đăng so le (04)
- [ ] Setup đăng đủ: tiêu đề hook, mô tả, tags, hạng mục/ngôn ngữ, không dành trẻ em, khai AI Yes, thumbnail riêng ngang/dọc, playlist, link bản dài cho Shorts
- [ ] Owner duyệt trước khi đăng (00 RED-06)
- [ ] Đóng gói Drive + source gốc `09-Source-goc` + mục lục SHA-256, thiếu gì ghi rõ (06)
- [ ] Rule mới phát sinh: viết file, push branch fork → PR → tự merge; đồng bộ upstream, ghi rõ nếu upstream chưa nhận
