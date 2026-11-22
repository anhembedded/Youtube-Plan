# Gói Xuất bản Đăng bài TikTok (Publish Pack — `short/vi`)

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, `queen-trinh-thi-ngoc-truc-2026` — [Kịch bản nguồn `05_SCRIPT.md`](../05_SCRIPT.md) (`Bản 0.2`) |
| Bản dựng đã khóa (`--quality final`) | [`produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4`](../../../produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4) (`v6`, `sha256: 05916b09cb70`, `59,40 MiB` ngoài Git theo `D-056`, `151,83 s`, `1080×1920`, `30 fps`, `-14,4 LUFS`, `-1,6 dBTP`, `0` `c2pa`) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../../../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), [D-048](../../../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md) (bản Tiếng Việt chỉ đăng TikTok), [D-133](../../../../../../../Decisions/D-133_amn8-every-video-has-a-photo-set.md) (bộ ảnh đi kèm) |
| Trạng thái đăng | Chưa đăng — chờ Owner kiểm bản `v6` (`--quality final`) & đăng lên TikTok (`D-048`) |
| Bước tiếp theo | Owner mở §1 (bộ video TikTok) và §2 (bộ ảnh TikTok 9 tấm `D-133`) bên dưới để copy-paste đăng Private → kiểm trên điện thoại → đổi Public, rồi báo số phút đăng vào [Results.md](../../../Results.md) (`KPI-7`) |

## At a glance — File lấy để tải lên & Truy vết `AX` / `SRC`

| Hạng mục | Đường dẫn tệp / Giá trị | Căn cứ (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **Video cuối (`.mp4`, `--quality final`)** | [`produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4`](../../../produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4) | `1080×1920`, `31` nhịp cắt (`median 4,3s`), `-14,4 LUFS`, `0` C2PA (`D-033`), `sha256: 05916b09cb70` |
| **Phụ đề (`.srt`)** | [`short/vi/clips/VA-01_subtitles_vi.srt`](../clips/VA-01_subtitles_vi.srt) | Hỗ trợ người xem tắt tiếng và tên riêng lịch sử (`AX-10`) |
| **Ảnh bìa TikTok 9:16 (1 bản duy nhất)** | [`cover_9x16.jpg`](cover_9x16.jpg) (sao lưu tại [`photo-set/cover_9x16.jpg`](../photo-set/cover_9x16.jpg)) | Giữ nguyên khoảng mở 0–2s tò mò (*"MŨ PHẬT. ÁO HOÀNG HẬU."*), sạch mặt tượng & sạch vùng UI 25% đáy (`AX-1`, `SRC-204`, `D-029`) |
| **Bộ ảnh TikTok 9 tấm (`D-133`)** | [`short/vi/tiktok-photo/VA-15_photo-01.jpg`](../tiktok-photo/VA-15_photo-01.jpg) $\rightarrow$ `09.jpg` | Xem mục §2 bên dưới (`D-133`) |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (`D-053`, `AX-8`, `CH-9` — KHÔNG copy mã `F-n` / `SRC-n` khi đăng)

*Lưu ý: Đoạn 2 của bình luận ghim (§1.4) là phần copy-paste công khai — ghi tên đầy đủ hồ sơ, bảo tàng, sách sử, không ghi mã nội bộ `F-n` hay `SRC-n`.*

| Dòng trong bình luận công khai | Mã `F-n` của kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :--- | :--- |
| Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (TK XVII, gỗ mít sơn son thếp vàng, chùa Mật Sơn – Thanh Hóa về Bảo tàng Mỹ thuật Việt Nam năm 1992). | `F-01`, `F-02` | Hồ sơ Bảo vật Quốc gia (Quyết định 2599/QĐ-TTg, Cục Di sản Văn hóa, `SRC-458`) & Bảo tàng Mỹ thuật Việt Nam (`SRC-457`) |
| Đỉnh mũ có tượng Phật A Di Đà, tay kết ấn Vô Úy & Cam Lồ; áo vân kiên chạm rồng chầu phượng; mặt đầy đặn, cổ cao ba ngấn. | `F-03`, `F-04` | Hồ sơ Bảo vật Quốc gia & hiện vật gốc `DSC04915.JPG` (`SRC-457`, `SRC-458`) |
| Con gái chúa Trịnh Tráng; từng kết hôn với Cường Quận công Lê Trụ (4 con); năm 1630 thành Hoàng hậu vua Lê Thần Tông (kém bà 12 tuổi). | `F-05`, `F-06` | *Đại Việt sử ký toàn thư*, Bản kỷ tục biên, Q. XVIII (năm Canh Ngọ 1630) & Hồ sơ Bảo vật Quốc gia (`SRC-458`) |
| Cuối đời xuất gia pháp hiệu Pháp Tính; năm 1647 cùng con gái là Công chúa Lê Thị Ngọc Duyên trùng tu chùa Bút Tháp; truyền thống tạc tượng hậu Phật. | `F-07`, `F-08` | Hồ sơ Bảo vật Quốc gia (`SRC-458`), Tổng hợp tượng hậu Phật (`SRC-459`), Bộ ảnh Daderot (`SRC-457`), Chùa Bút Tháp (`SRC-460`), Bia & Triều Lê (`SRC-461`–`SRC-463`) |

Dữ kiện `F-n` có nói trong lời đọc mà không vào bình luận: không có (toàn bộ `F-01` đến `F-08` đều được truy vết đầy đủ trong bảng trên).

### Đối chiếu thực tế YouTube & kênh cùng chủ đề (`2026-11-23`, phục vụ kiểm chuẩn `AX-1`, `AX-7`)
| Kênh / Nguồn kiểm trực tiếp | Tiêu đề thực tế | Lượt xem / Độ dài | Ghi nhận về đóng gói & khoảng trống |
| :--- | :--- | :--- | :--- |
| `Thấy Phật` (`youtube.com/watch?v=IOeFpK9kMSQ`) | *Kiệt tác tượng Hoàng hậu Trịnh Thị Ngọc Trúc – Bảo Vật Quốc Gia Thế Kỷ 17* | `133` views · `2:09` | Chữ hộp vàng lớn góc trái che ảnh, tem thời lượng góc phải dưới đè mép bệ tượng |
| `Cổ Ngoạn Cần Thơ` (`youtube.com/watch?v=qzkz--ZQxTY`) | *Bảo Vật Quốc Gia Tượng Hoàng hậu Trịnh Thị Ngọc Trúc* | `244` views · `3:18` | Tiêu đề mô tả thuần túy, ghép 2 ảnh rối mắt, chữ dính tem góc phải |
| `@ChốnThiêng` (`youtube.com/shorts/5fFDrma6FsA`) | *Tượng Hoàng Thái Hậu Trịnh Thị Ngọc Trúc (Chùa Bút Tháp – Bắc Ninh)* | `1,3K` views · Short `9:16` | Chân dung cận sạch UI đáy nhưng chữ bìa chỉ có 1 từ chung chung, chưa nêu nghịch lý thị giác |
| `Bảo tàng Mỹ thuật Việt Nam` (`youtube.com/watch?v=czTSnuqrNfc`) | *Bảo vật Quốc gia Tượng Phật bà Quan âm* | `3,6K` views · `7:11` | Nền tối bảo tàng tương phản cao, chữ nhỏ gọn góc trái, không vướng tượng |
| `Parable` (`youtube.com/watch?v=Nrgh8aww3uY`) & `Our World` (`youtube.com/watch?v=qkNNljDOyeg`) | *The Habsburgs: Forbidden Secrets Inside Vienna’s Greatest Museum* / *Mysteries of the Natural History Museum* | `101K` / `1,3M` | 0–2 chữ ngắn trên nền tác phẩm thật, giữ sạch góc thời lượng, đặt câu hỏi bí mật/nghịch lý thay cho tóm tắt sách giáo khoa |

*Chiến lược rút ra cho tập này:* Mở bìa bằng đúng **nghịch lý thị giác trên hiện vật thật** (*"MŨ PHẬT. ÁO HOÀNG HẬU."*), dòng 1 caption $\le 90$ ký tự đặt câu hỏi gợi tò mò (`AX-1`, `D-029`), tuyệt đối không nhồi từ khóa cứng hay hộp chữ che mặt tượng.

---

## 1. TikTok Video (`TikTok Studio / App > Upload`) — Kênh Tiếng Việt (`D-048`)

*Ghi chú nền tảng (`D-048`): Bản Tiếng Việt chỉ phát hành trên **TikTok**. YouTube Shorts và Facebook Reels dành riêng cho bản Tiếng Anh (`D-046`).*

### 1.1. Caption Video TikTok (Dòng 1 $\le 90$ ký tự hiện trước `...more` [`AX-1`, `D-029`]; Đoạn 2 sau dòng trống ghi đủ minh bạch `Ảnh / Kịch bản / Giọng đọc` [`D-033`, `AX-8`] — copy-paste)

```text
Mũ Phật A Di Đà, áo rồng phượng: vì sao Hoàng hậu được tạc tượng hậu Phật?

Ảnh tư liệu: Bảo tàng Mỹ thuật Việt Nam & Bảo tàng Lịch sử Quốc gia (Public Domain / CC0); Triều đình nhà Lê & Thăng Long TK XVII (Samuel Baron, Public Domain); Chùa Bút Tháp (Ảnh: Jean-Pierre Dalbéra, CC BY 2.0). Kịch bản & kiểm chứng: Objects of Asia (dự án độc lập). Giọng đọc: AI voice. #ObjectsOfAsia #CoVatVietNam #TrinhThiNgocTruc #BaoTangMyThuatVietNam #TuongHauPhat #ChuaButThap
```

*(Độ dài dòng 1: `74` ký tự $\le 90$.)*

### 1.2. Các ô chọn trên TikTok (`CH-5`, `D-031`)

| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover (Ảnh bìa)** | Tải tệp [`cover_9x16.jpg`](cover_9x16.jpg) (1 bản duy nhất, đã cân đối vùng an toàn 9:16) |
| **AI-generated content (Nhãn nội dung AI)** | **Tắt (Off)** — toàn bộ hình ảnh là ảnh chụp bảo tàng thật và tranh khắc thế kỷ XVII (`PD/CC0/CC BY 2.0`), không có hình/cảnh AI tạo giả (`D-031`); giọng đọc AI đã khai báo rõ trong mô tả và ở thẻ kết cuối video |
| **Phụ đề (Captions)** | Đã đốt sẵn trong video; nếu tải SRT bổ sung thì dùng [`VA-01_subtitles_vi.srt`](../clips/VA-01_subtitles_vi.srt) (`AX-10`) |
| **Who can watch this video** | Đặt **Private / Only me** trước để kiểm trên điện thoại thật $\rightarrow$ kiểm xong đổi sang **Everyone** (`C7`) |
| **Allow comments / Duet / Stitch** | **Bật (On)** |

### 1.3. Khung giờ đăng đề xuất (`D-038`, giờ Việt Nam)
- Khung giờ tối (19:30 – 20:30 giờ Việt Nam) cùng ngày nghiệm thu hoặc ngày liền kề trong nhịp đăng đều của loạt thử.

### 1.4. Pinned Comment trên TikTok (Tách 2 đoạn: Đoạn 1 câu hỏi `AX-9` + Đoạn 2 nguồn kiểm chứng `D-053` / `AX-8` — copy-paste)

```text
Ở quê bạn có ngôi chùa hoặc pho tượng cổ nào mang câu chuyện ít người biết?

Nguồn kiểm chứng: Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (TK XVII, gỗ mít sơn son thếp vàng, chùa Mật Sơn – Thanh Hóa đưa về Bảo tàng Mỹ thuật Việt Nam năm 1992) và tượng hậu Phật thời Lê được đối chiếu từ Hồ sơ Bảo vật Quốc gia (Cục Di sản Văn hóa), Bảo tàng Mỹ thuật Việt Nam và Đại Việt sử ký toàn thư (Bản kỷ tục biên, quyển XVIII, năm Canh Ngọ 1630). Ảnh chùa Bút Tháp: Jean-Pierre Dalbéra (CC BY 2.0); các ảnh còn lại thuộc Public Domain / CC0. Điều nguồn chưa xác nhận rõ: sử liệu không ghi chép đầy đủ chi tiết đời tư ngoài chính sử. Phát hiện sai sót? Hãy phản hồi ngay tại đây để kênh kiểm chứng và đính chính.
```

---

## 2. Bài đăng ảnh TikTok đi kèm (9 ảnh, `D-133`)

Ảnh nằm tại [`short/vi/tiktok-photo/VA-15_photo-01.jpg`](../tiktok-photo/VA-15_photo-01.jpg) đến `VA-15_photo-09.jpg` (`9` ảnh dọc `1080×1920`, tổng ~4,9 MiB). Đăng theo đúng thứ tự `01` $\rightarrow$ `09` (xem bảng chi tiết ở [tiktok-photo/README.md](../tiktok-photo/README.md)).

### 2.1. Caption bài đăng ảnh TikTok (Dòng 1 $\le 90$ ký tự [`AX-1`, `D-029`]; Đoạn 2 ghi nguồn [`AX-8`] — copy-paste)

```text
Ngắm cận từng lớp tượng Hoàng hậu Trịnh Thị Ngọc Trúc (TK XVII)

Ảnh bảo tàng thật (Public Domain / CC0): Tượng Hoàng hậu Trịnh Thị Ngọc Trúc, tượng Công chúa Lê Thị Ngọc Duyên (Bảo tàng Mỹ thuật Việt Nam), tranh Triều đình nhà Lê thế kỷ XVII (Samuel Baron, Public Domain), ảnh Chùa Bút Tháp (Jean-Pierre Dalbéra, CC BY 2.0). Kịch bản & biên tập: Objects of Asia (dự án độc lập). Giọng đọc: Không có (bộ ảnh tĩnh; không dùng AI tạo ảnh). #ObjectsOfAsia #CoVatVietNam #TrinhThiNgocTruc #ChuaButThap
```

*(Độ dài dòng 1: `64` ký tự $\le 90$. Cài đặt AI-generated content: **Tắt**, dùng chung bình luận ghim ở §1.4.)*

---

## 3. Sau khi đăng xong (`KPI-7`)
1. Chụp màn hình bài đăng, kiểm tra không có cảnh báo hạn chế, và dán **link công khai + số phút thực tế bạn dùng để đăng** cho trợ lý cập nhật vào [Results.md](../../../Results.md).
2. Mốc đọc số liệu đầu tiên (**7 ngày** sau giờ đăng) thực hiện bằng quy trình đọc chỉ số kênh (`read-channel-results`).
