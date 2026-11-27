# D-163 — Bãi bỏ giới hạn thời lượng cố định (7–20 / 8–12 / 8–15 phút) cho Video Dài `16:9` — Thời lượng tự nhiên theo nội dung & bằng chứng

- **Ngày quyết định:** 2026-11-27
- **Trạng thái:** Accepted
- **Người quyết định:** The owner (`Nathan Tran`, chat 2026-11-27): *"bo video dai 7 ->20 phut nhe, tui ko muon ban han che noi dung vi de dap ung thoi luong"*
- **Phạm vi:** Toàn dự án — `Docs/Documentary-System/common/`, `.agents/skills/`, Layer 0 của `AMN-13`, `AMN-8`, `AMN-14` và các tập đang soạn từ Tầng 1–5 (`who-controlled-the-village`). Cập nhật/thay thế riêng phần **khung thời lượng Video Dài `16:9`** trong [D-088](D-088_amn13-start-shorts-long-form-main.md) (`8–20 phút`), [D-114](D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md) (`8–15 phút`) và [D-157](D-157_open-amn14-everything-explained-discover.md) (`8–12 phút`); **giữ nguyên** chuẩn thời lượng `Shorts 9:16` (`60–130 s` / trần kỹ thuật `≤ 3 phút`).

---

## 1. Bối cảnh & Chẩn đoán

Trong các bộ quy chuẩn trước đây (`D-088`, `D-114`, `D-157`, `WORKFLOW_03/05/06/07`, `GUIDE_VOICEOVER_WRITING.md`, Layer 0 của `AMN-8`/`AMN-13`/`AMN-14`), Video Dài `16:9` thường bị gắn khung thời lượng cố định (`8–10 phút`, `10–12 min`, `8–15 phút`, `8–20 phút`). Điều này gây rủi ro biên tập ngược: người viết có xu hướng cắt xén bối cảnh, bằng chứng phản chứng hoặc chi tiết con người có giá trị chỉ để ép bài nằm trong khung phút định sẵn, hoặc phải độn chữ nếu bài ngắn hơn khung dưới.

---

## 2. Quyết định

1. **Bỏ mọi trần và sàn thời lượng cứng (`7–20 phút`, `8–10`, `8–12`, `8–15`, `8–20`, `10–12 phút`) đối với Video Dài `16:9` (`Profile B: Long 16:9 · natural runtime`):**
   - **Thời lượng do nội dung & bằng chứng quyết định (`ESTIMATED_NATURAL_RUNTIME`):** Một tập dài `16:9` có thể dài `9 phút`, `15 phút`, `24 phút` hay lâu hơn tùy hoàn toàn vào chiều sâu câu chuyện, mật độ dữ kiện (`F/I/H/U`) và kho tư liệu sạch (`T1–T6`). Nghiêm cấm cắt bỏ nội dung/chứng cứ cần thiết để vừa một mốc phút, và nghiêm cấm độn chữ/lặp ý khi mạch chuyện đã trọn vẹn (*zero Padding Risk*).
   - **Mốc `≥ 8 phút` cho *mid-roll ads*:** Chỉ giữ vai trò ghi chú vận hành YouTube tham khảo (không phải sàn bắt buộc phải kéo dài bài nếu câu chuyện tự nhiên ngắn hơn, cũng không phải trần cản chiều sâu).
2. **Giữ nguyên kỷ luật giữ chân & nhịp kể trên toàn bộ thời lượng tự nhiên:**
   - **Mở bài (`SEQ-01`):** Vẫn nén gọn trong `0:00–0:40` với ngân sách `≤ 80` từ đọc (`[RULE-05-HOOK-WORD-CAP]`) để xác nhận ngay lời hứa Title/Thumbnail trước khi mở rộng bối cảnh.
   - **Open Loops & Làm mới thính giác (`~2–3 phút`):** Chia số phân đoạn (*Sequences*) linh hoạt (5+ phân đoạn tùy độ dài tự nhiên), bảo đảm mỗi **`~2–3 phút`** có một vòng lặp mở (*Mini-Payoff + Open Loop / Re-Hook*) và đổi sắc thái nhạc nền (`BGM Cue Reset`).
   - **Đỉnh muộn & Đuôi thoát nhanh (`SEQ-04` → `SEQ-05`):** Đặt đáp án trọng tâm (*Cognitive Epiphany*) ở khoảng `85–92%` thời lượng thực tế và khép đuôi `SEQ-05` trong `≤ 35–50 s` (không kéo dài `> 60 s` sau khi đã trả lời câu hỏi).
   - **Mật độ cảnh (`4–10 s/shot`):** Co giãn tự nhiên theo thời lượng thật (bỏ trần cứng `~70–130 shot`), chia kiểm từng phân đoạn khi storyboard vượt `80` shots.
3. **Giữ nguyên Shorts `9:16` (`Profile A`):** Các quy chuẩn cho video dọc ngắn (`60–130 s` / trần nền tảng `≤ 3 phút`, trần `15–18` từ/câu) không thay đổi.

---

## 3. Hệ quả

- Cập nhật `Docs/Documentary-System/common/` (`GUIDE_VOICEOVER_WRITING.md`, `01` & `04` & `06` templates, `WORKFLOW_02/03/05/06/07`), `.agents/skills/` (`design-director-blueprint`, `write-storyboard`), và Layer 0 của `AMN-13`, `AMN-8`, `AMN-14`.
- Gỡ bỏ các nhãn ép mục tiêu `8–10 phút` trong hồ sơ Tập 3 `who-controlled-the-village` (`01`, `03`, `04`, `05`, `05b`, `Publish-Pack`, `TRACKING.md`), giữ nguyên nội dung chờ Owner quyết định giữ nguyên độ dài hiện tại hay mở rộng thêm.
- Theo chính sách chuyển đổi `D-161`, các video đã xuất bản hoặc đã khóa `HG-2`/`HG-3` không bị tự động đánh dấu `STALE`.
