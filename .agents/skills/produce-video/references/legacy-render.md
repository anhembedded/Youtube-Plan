# Hướng dẫn quy trình dựng video cũ (Legacy Render Pipeline)

Tài liệu tham khảo lịch sử của [produce-video](../SKILL.md) dành riêng cho các video cũ chưa chuyển đổi sang `vidkit` (Video 01 đến 05, [D-083](../../../../Docs/Decisions/D-083_vidkit-retire-render-lib.md)). Mọi video mới từ Video 07 trở đi đều dựng trực tiếp bằng `vidkit` theo `.agents/skills/use-vidkit/SKILL.md`.

---

## 1. Mẫu dựng từng cảnh (`Sample edit` với `segments.py`)
1. **Sao chép mẫu dựng gần nhất trong `examples/`:**
   - `examples/amn8-01`: tượng đơn hoặc hiện vật 3D đơn chiếc.
   - `examples/amn8-02`: tranh khổ rộng, bình phong nhiều tấm (`orient_from_wide`).
   - `examples/amn8-03`: gốm sứ nhiều góc chụp, đệm dọc studio `pad_studio()`, chia đôi màn hình 50/50, bản đồ Natural Earth `2×2`.
2. **Khai báo toạ độ máy quay:** Khai báo hộp toạ độ `(focal_x, focal_y, crop_height)` từ bản xem thử lưới toạ độ. Điểm tập trung nằm ở `FOCUS_Y = 860` (trên dải phụ đề `y = 1335..1460`, theo [D-029](../../../../Docs/Decisions/D-029_subtitles-lower-focal-point-higher.md)).
3. **Quy tắc máy quay và chuyển cảnh (`render.md`):** Tuân thủ ngân sách chuyển động `AX-12`, quy tắc chống đóng băng khung hình `CH-15` (`FX-01`..`FX-10`), mô hình chuyển cảnh cho tranh đại cảnh, vùng bảo vệ gương mặt linh thiêng `img.protect`, và kiểm tra va chạm bằng lệnh `check`.
4. **Xuất mẫu:** Mỗi cảnh `SC` dựng mẫu dưới 50 MiB ([D-028](../../../../Docs/Decisions/D-028_store-videos-and-assistant-final-edit.md)), ghép nối bằng lệnh `full`.

---

## 2. Gói giao việc dựng (`Editor-Brief.md`)
1. Sao chép mẫu từ `.agents/templates/editor-brief.md`.
2. Mục 2 liệt kê chính xác mã `VA-nn` của sổ tài nguyên.
3. Mục 4a là phong cách thị giác của `scripts/render_lib.py`.
4. Mục 4b ghi các thông số máy quay của từng cảnh `SC-n` rút từ `segments.py`.
5. Chạy lệnh điền bảng tự động:
   ```bash
   python3 .github/scripts/editor_brief.py <thư mục video>
   ```

---

## 3. Tạo phụ đề SRT thủ công từ file giọng
Khi dùng file giọng thu riêng, tạo file phụ đề từ khoảng lặng âm thanh bằng script:
```bash
python3 .agents/skills/produce-video/scripts/make_srt.py <thư mục video> <file voice> <file out.srt>
```
Từ ngữ trong phụ đề phải khớp từng chữ với kịch bản lời đọc.

---

## 4. Dựng bản cuối cục bộ bằng `build.py` ([D-056](../../../../Docs/Decisions/D-056_amn8-local-build-no-video-in-git.md))
Đối với Video 06 (hoặc quy trình bán tự động cũ):
```bash
python3 .agents/skills/produce-video/scripts/build.py <thư mục video> --lang en|vi --segments <segments.py>
```
Lệnh thực hiện tuần tự: tiền kiểm tra (preflight), sinh file phụ đề, chạy kiểm tra `check`, dựng video, đo đạc âm lượng (BT.709, chuẩn hoá hai lượt tới −14 LUFS và −1.5 dBTP), chạy `probe.py` và ghi nhận `build-manifest[_vi].json`.

Đối với Video 01 đến 05 dựng tay bằng `segments.py`:
```bash
python3 segments.py srt=<file.srt> voice=<file.mp3> final=<spec.mp4> tail=4
```
Kiểm tra `grep -c -a c2pa <final.mp4>` phải ra `0` ([D-033](../../../../Docs/Decisions/D-033_trust-signals-and-c2pa.md)). Chạy `review-video` và đối chiếu trên điện thoại trước khi đưa file vào `final/`.
