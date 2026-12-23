# REVIEW-05B — Review độc lập 05B giọng Làm Đĩ AMN-16 (QG-7, Rev 5)

- **Verdict:** 🟡 **REVISE** — không Critical, 2 Major cần sửa trước scratch/gen; còn lại PASS.
- **Stage:** Idea stage, chờ giọng. Chưa có take mới, real-ear pending, không tuyên bố sounds good.
- **Independence:** Reviewer độc lập trong context riêng, không phải người viết 05B; độc lập về context, không độc lập về model, theo skill review-preproduction.
- **File review:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` cùng thư mục. Không sửa 05B, không gen giọng, không push.

## Kiểm chứng cơ học
- Script 236 câu, 05B §4 236 text block, **236/236 T-ID khớp**, không thiếu/thừa/trùng; text diff sau chuẩn hóa vest→vét: **0**.
- §4 64 cảnh SC-01..64, §6 phân tích 64/64, mỗi cảnh đủ câu hỏi kịch tính, muốn/giấu, dịch chuyển nhận thức, điểm chuyển cảm xúc, cấm lặp, supplement/counterpoint/withhold.
- Tag trong TTS: dryly 16, sober 18, measured 19, warmly 4; sad/excited/curious **0**.
- Vùng không đùa 20, 21, 42, 45, 56: cấm hài rõ, không dryly, câu đau đọc phẳng/sober, lặng có mục đích. Cảnh 7 học trò: cấm gợi dục/thì thầm tình dục rõ.
- Glossary: Pa-ri, xi-vi, vét, cấm IPA, flex/simp/manifest/red flag/dịch cabin/nhiệm vụ hệ thống có hướng dẫn đọc Gen Z Việt.
- Mục 5a: 4 T-ID mới T135.1, T135.2, T142.1, T180.1; 184 câu đổi + 4 mới = 188 gen/kiểm lại; 23 neighbor stitching liệt kê cụ thể; không kế thừa PASS cũ.
- Hài tỉnh bơ nằm ở người dẫn dryly, nhân vật giữ giọng thời đại; tiết chế mặc định, counterpoint câu đau phẳng ở T096, T142, T184, T200.

## Defect log (6 trường)

### D1 — Major — Scratch T184 sai vai
- **Position:** 05B §5b, dòng HUYỀN T184.
- **Mechanism:** Script và §4 đều ghi T184 là NGƯỜI DẪN, scratch ghi HUYỀN.
- **Consequence:** Gen scratch sai giọng, lãng phí credit, không kiểm được đêm đầu đúng vai.
- **Proposed fix:** Đổi §5b T184 thành NGƯỜI DẪN; nếu muốn kiểm Huyền ở chặng này, T142/T200 đã phủ.
- **Trade-off:** Sửa một chữ, không đổi nội dung.
- **Status:** 🟢 Đã sửa (2026-12-23: đổi `§5b T184` về đúng vai `NGƯỜI DẪN`).

### D2 — Major — Scratch chưa phủ vai chính K2 chưa chốt giọng
- **Position:** 05B §1 bảng vai và §5b scratch 10 take.
- **Mechanism:** KIM 11 câu, TÂN 7, LƯU 6, CHA HUYỀN 5 chưa chốt Voice ID; scratch chỉ phủ NGƯỜI DẪN, HUYỀN, BÀ CHỦ, QUÝ.
- **Consequence:** Batch 188 câu sẽ gen vai chính phụ chưa nghe thử, rủi ro sai màu giọng Kim/Tân/Lưu ở cao trào 27-32, 35-38.
- **Proposed fix:** Chốt Voice ID các vai này rồi scratch bổ sung/thay take trùng vai người dẫn bằng KIM, TÂN, LƯU; giữ tổng ≤10 hoặc xin owner duyệt vượt.
- **Trade-off:** Thêm thời gian chọn giọng trước batch, đổi lại tránh gen lại hàng chục câu.
- **Status:** 🟢 Đã sửa (2026-12-23: đã cơ cấu `§5b`, gen `11` take Scratch `voice/scratch_rev5/`; owner đã nghe duyệt `9` vai chính trong `voices.json`, đổi `BÀ CHỦ` sang `Linh - Calm Northern Vietnamese`).

### D3 — Minor — Header script chưa cập nhật số câu
- **Position:** 05_SCRIPT.md header còn ghi 232 câu.
- **Mechanism:** Đã thêm 4 câu .1/.2, thực tế 236.
- **Consequence:** Người đọc sau dễ đếm lệch, 05B đã ghi đúng 236.
- **Proposed fix:** Cập nhật header script khi push đợt sửa nhỏ, không thuộc 05B.
- **Trade-off:** Không rủi ro nghệ thuật.
- **Status:** 🟢 Đã sửa (header `05_SCRIPT.md` hiện đã ghi `236` câu).

## Kết luận
05B Rev 5 đạo diễn giọng đúng tư duy ngược, đồng bộ script, tiết chế và hài tỉnh bơ đúng chỗ. Sửa D1, D2 rồi re-verify, sau đó owner duyệt HG-2 và Tier C credit trước scratch/gen. Chưa PASS vì còn Major mở.
