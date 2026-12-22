# RULE 11 — 6 AGENT TUẦN TỰ, MỖI AGENT MỘT NHIỆM VỤ, CHECK CHÉO NHAU

> Owner chốt 2026-12-23 (Asia/Saigon): “trước khi làm thì cho 6 Agent đi đọc tài liệu, mỗi con đảm nhận một nhiệm vụ, check chéo nhau và không làm song song. phải check chéo nhau”.
> Áp dụng cho mọi video/tập AMN-16 từ nay, trừ khi owner ra lệnh khác rõ ràng cho đúng tập/đúng mục đó. Rule này bổ sung, không thay thế, toàn bộ rule gốc 00–10, checklist mẫu và cổng chặn cứng 0–6.

## 1. Nguyên tắc bất biến

1. **Đúng 6 agent, đúng 6 nhiệm vụ.** Không gộp hai nhiệm vụ vào một agent, không thêm agent sản xuất thứ bảy để đi tắt. Agent điều phối chỉ giao việc, chờ, tổng hợp và báo tiến độ; không tự làm thay nhiệm vụ của 6 agent.
2. **Tuần tự tuyệt đối, không song song.** Chỉ một agent chạy tại một thời điểm. Agent sau chỉ được khởi động khi agent trước đã kết thúc, đã nộp báo cáo, và kết luận của agent trước là PASS hoặc đã sửa xong lỗi chặn.
3. **Mỗi agent phải đọc tài liệu trước khi làm.** Tối thiểu: mục lục rule gốc, rule chuyên đề của nhiệm vụ mình, checklist mẫu, hồ sơ/script/source của tập, và **toàn bộ báo cáo của agent ngay trước**. Ghi log đọc: tên file, đường dẫn, ngày/giờ Asia/Saigon.
4. **Check chéo bắt buộc.** Mỗi agent (từ agent 2) phải kiểm tra độc lập đầu ra của agent trước bằng bằng chứng đo/đọc/xem thật, không tin tick miệng. Agent 6 check chéo toàn bộ chuỗi 1–5.
5. **Không tự viết tự duyệt.** Agent tạo ra một hạng mục không được là người duy nhất kết luận hạng mục đó đạt. Kết luận đạt cuối cùng thuộc agent 6 (QC độc lập) và owner.
6. **Tick kèm bằng chứng.** Mọi tick phải kèm file/dòng/timestamp/số đo/link kiểm chứng được. Tick không bằng chứng = chưa tick = chưa qua cổng.
7. **FAIL là dừng.** Phát hiện lỗi chặn: dừng chuỗi, ghi rõ lỗi, quay lại đúng agent/cổng gây lỗi sửa, rồi chạy lại check chéo từ agent đó trở đi. Cấm đi tiếp “sửa sau”, cấm vá chồng lên bản lỗi, cấm ghi đè source gốc.
8. **Báo tiến độ từng agent.** Điều phối báo owner khi mỗi agent bắt đầu/kết thúc: số thứ tự, nhiệm vụ, PASS/FAIL, file báo cáo. Im lặng lâu không báo là vi phạm.
9. **Owner là cổng cuối.** Chưa owner duyệt test/final thì không đăng, không nhân toàn tập ngoài phạm vi đã duyệt. Ngoại lệ chỉ khi owner duyệt rõ cho đúng mục đó, ghi nguyên văn + ngày vào hồ sơ tập.

## 2. Sáu nhiệm vụ cố định theo thứ tự

### Agent 1 — Script / tầng 5
- Đọc: mục lục rule, 00 Hiến chương, 01 Biên tập/meme, 02 Chứng cứ, 08 Từ thay thế, brief + source + script của tập.
- Việc: khóa kênh/ngôn ngữ/trục nhân vật/khung người dẫn; kiểm script đủ cảnh, hook giây đầu, cảnh khóa ≥3 lượt thoại, hài/bi đúng sắc thái, NO-HUMOR ZONE, dữ kiện có nguồn, quét từ nhạy cảm thoại = 0 từ gốc trước giọng.
- Check chéo: đối chiếu script với brief/source gốc, không bịa tình tiết/tên/ ngày tháng.
- Đầu ra: script đã khóa + báo cáo `agent-log/01-script-check.md` (log đọc, số đếm máy, PASS/FAIL).

### Agent 2 — Neo nhân vật / bối cảnh / inset
- Đọc: rule 05 Hình tĩnh, 06 Pipeline, 10 Nhãn neo, script đã khóa của agent 1 + báo cáo agent 1.
- Việc: neo mọi nhân vật kể cả vai phụ, neo bối cảnh mọi địa điểm/trạng thái, inset vẽ riêng đúng dòng thoại; **chỉ tạo góc/biểu cảm/vật phẩm/inset kịch bản thực sự dùng**, không tạo bừa/dư; nhãn pill dưới chân từng hình, không line/mũi tên, không đè mặt/nhân vật/vật phẩm; hình dọc thiết kế riêng full-frame, không cắt ngang, không bảng neo/card.
- Check chéo agent 1: mọi nhân vật/bối cảnh/inset trong script đều có neo; không neo thừa ngoài script; tên/CTA/kênh trong script khớp hồ sơ.
- Đầu ra: bộ neo/inset/bối cảnh + checklist + `agent-log/02-neo-inset-check.md`.

### Agent 3 — Giọng
- Đọc: rule 03 Giọng/audio tags, 08 Từ thay thế, script khóa + báo cáo agent 1–2.
- Việc: mỗi nhân vật một giọng ghim; thẻ biểu cảm/cường độ phải vào TTS; luyến láy, nhấn/ngân từ khóa, không phẳng/gây ngủ, không kéo chậm cả câu/rung giọng giả cảm xúc; mẫu một vai → tất cả vai duyệt trước khi nhân toàn tập; sinh đủ mọi dòng VO, đo duration thật từng dòng, chuẩn hóa loudness từng dòng, nối adeclick/fade sạch.
- Check chéo agent 2: giọng/thoại khớp nhân vật trong neo; quét lại từ nhạy cảm trên text đưa vào TTS = 0; số file giọng = số VO trong script.
- Đầu ra: file giọng + bảng duration + `agent-log/03-giong-check.md`. Chưa QC nghe tai người phải ghi rõ.

### Agent 4 — Storyboard / timeline
- Đọc: rule 05, 06, 07 Phụ đề, script + neo/inset + bảng duration của agent 3 và báo cáo 1–3.
- Việc: storyboard từng cảnh, timeline khóa hình/inset/phụ đề karaoke theo duration/onset giọng thật; phụ đề vùng trên dưới header, màu theo người nói + karaoke + nền tối, không đáy, không chồng dòng; nhịp đều, zoom chậm một chiều + crossfade; nhạc tự tạo 10–15% mix, nâng cao trào; credits thẻ tĩnh hai cột ghi đúng giọng tổng hợp, không overlay “Minh họa do AI vẽ”.
- Check chéo agent 3: tổng duration timeline = tổng giọng + khoảng lặng có chủ đích; không dòng nào bị cắt/chồng; inset hiện đúng dòng thoại.
- Đầu ra: storyboard + timeline + `agent-log/04-storyboard-timeline-check.md`.

### Agent 5 — Dựng test
- Đọc: rule 06, 07, Production-Standard, timeline agent 4 + báo cáo 1–4.
- Việc: dựng test cấu hình thấp trước (nói rõ độ phân giải/giới hạn), ngang + dọc nếu tập có dọc; export Windows H.264 High/yuv420p, kiểm pix_fmt; loudness khoảng −14 LUFS; decode-scan, trích khung đầu/giữa/cao trào/credits; thumbnail ngang/dọc riêng, đúng nhân vật/chủ đề, JPG/PNG; gói đăng nháp.
- Check chéo agent 4: hình/sub/karaoke/inset khớp timeline từng cảnh; không lặp/kéo dài hình, không hình trôi neo.
- Đầu ra: video test + thumbnail + gói đăng + checklist đã tick + `agent-log/05-test-check.md`. **Dừng chờ owner duyệt test** trước final, trừ khi owner đã duyệt rõ phạm vi nhân toàn tập.

### Agent 6 — QC độc lập + đóng gói
- Đọc: toàn bộ rule gốc liên quan, checklist mẫu, báo cáo agent 1–5 và mọi đầu ra.
- Việc: QC độc lập tối thiểu 2 vòng (sửa lỗi 3–6 vòng), đối chiếu từng dòng checklist; quét toàn video: neo khớp cảnh, inset đúng dòng, timing giọng/hình/sub, điểm nối, chồng chữ/tiếng, loudness, từ nhạy cảm, NO-HUMOR ZONE, thumbnail đúng người, setup đăng đủ (tiêu đề hook, mô tả, tags, playlist, ngôn ngữ, hạng mục, không dành trẻ em, khai AI, link bản dài cho Short, video liên quan nếu tính năng cho phép).
- Check chéo toàn chuỗi 1–5: tick nào thiếu bằng chứng thì FAIL, trả về đúng agent phụ trách.
- Đầu ra: báo cáo QC PASS/FAIL + `agent-log/06-qc-check.md`; nếu PASS và owner duyệt final: dựng/đóng gói final Full HD không nén, chia phần MP4 đánh số + ghép một chạm Windows nếu file lớn, push source GitHub hai repo (nhánh trực tiếp từng repo, PR, tự merge, không push main, không Discard/force) + Drive kèm SHA-256, giao video + thumbnail + gói đăng + checklist đã tick cùng một gói.

## 3. Hồ sơ bắt buộc mỗi tập

- `agent-log/01` đến `06`: log đọc rule, việc đã làm, check chéo agent trước, bằng chứng, PASS/FAIL, lỗi còn mở.
- Checklist bám rule đã tick kèm bằng chứng, đính kèm mọi lần giao video/gói đăng.
- Source gốc đầy đủ trên Drive, chữ/script/rule trên GitHub; thiếu gì ghi rõ, không nói “đủ” khi chưa đủ.
- Bản ngôn ngữ khác: bản địa hóa thật, chống dùng lại ≥20–30% khác biệt; bản Nhật kèm tiếng Việt song song cho owner duyệt; ngôn ngữ owner hoãn (ví dụ tiếng Anh khi chưa có VPS Mỹ) thì không làm, ghi rõ lý do hoãn.

## 4. Vi phạm và xử lý

- Chạy song song, gộp nhiệm vụ, bỏ check chéo, tick miệng, tự duyệt, nhảy cổng: dừng ngay, báo owner rule bị vi phạm + phạm vi ảnh hưởng, làm lại từ agent/cổng bị vi phạm.
- Agent bị hủy/lỗi giữa chừng: coi như chưa hoàn thành, không tính PASS; chạy lại đúng agent đó, không nhảy sang agent sau.
- Rule này được cập nhật vào mục lục rule gốc và push GitHub hai repo + Drive trước khi áp dụng sản xuất.
