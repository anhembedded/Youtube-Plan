# Bản copy-paste đăng video — Aladdin và Hanna Diyab (AMN-16, bản tiếng Việt)

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-16`, video thử đầu, bản tiếng Việt — kịch bản [S1_aladdin-hanna-diyab.md](S1_aladdin-hanna-diyab.md) (owner duyệt 2026-12-15), brief [Pilot-Brief.md](Pilot-Brief.md) |
| Nền tảng | **YouTube Shorts và Facebook Reels** ([D-046](../../../../Decisions/D-046_drop-tiktok-from-validation.md)); chưa có kênh đăng, tài khoản do owner quyết |
| Trạng thái đăng | Chưa đăng. Owner chọn bản B `VP-036_vi` (chat 2026-12-15, so với bản A ở [Versions](Versions.md)); giọng theo [D-225](../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md) |
| Bước tiếp theo | Owner chọn kênh, tải lên chế độ Private, xem trên điện thoại, chuyển Public rồi báo link và số phút làm để ghi vào bản kết quả |

## At a glance — tệp cần lấy và truy vết góc nhìn người xem
| Hạng mục | Giá trị / đường dẫn | Căn cứ |
| :--- | :--- | :--- |
| **Video cuối (`.mkv`)** | `produce/VP-036_vi/build/aladdin-hanna-diyab-2026.mkv` (không nằm trong Git, D-056); mã băm ở `produce/VP-036_vi/build-manifest.json`; bản `.mp4` cùng thư mục, cùng tên, không có track phụ đề ([Versions](Versions.md)) | 1080×1920, 88,1 s, 32,9 MiB. Dưới ngưỡng 120 đến 150 s của PB-11, ghi nhận ở bước đo |
| **Phụ đề (`.srt`)** | `produce/VP-036_vi/build/aladdin-hanna-diyab-2026_CC_youtube.srt` | Người xem tắt tiếng vẫn hiểu hết, tên riêng ít quen (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16** | Khung mở đầu SC-1: bản thảo Ả Rập dưới đèn dầu với dòng "ALADDIN KHÔNG CÓ TRONG BẢN GỐC" | Câu mở là phát hiện trong 3 giây đầu (`AX-1`, `SRC-204`) |
| **Quy tắc trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Tiêu đề** (`AX-1`, `AX-7`, `SRC-204`): ý cốt lõi nằm trước mốc bị cắt (~50 đến 60 ký tự).<br>2. **Caption Reels** (`AX-1`, `AX-8`, `D-029`): dòng 1 ≤ 90 ký tự, phần nguồn tách xuống sau một dòng trống.<br>3. **Bình luận ghim** (`AX-9`, `AX-8`): đoạn 1 là câu hỏi cho người xem, đoạn 2 bắt đầu bằng `Sources:` |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (không copy mã `F-n` / `SRC-n` để đăng)
| Dòng trong bình luận | F-n của kịch bản | Nguồn đầy đủ và mã nội bộ |
| :--- | :--- | :--- |
| Aladdin không nằm trong các bản thảo Ả Rập gốc; chưa tìm được bản thảo nào có trước bản Galland | F-1 | Wikipedia "Aladdin" (`SRC-562`); Time "Aladdin's True History" (`SRC-570`) |
| Galland gặp Hanna Diyab ở Paris ngày 25/3/1709 | F-4 | `SRC-562`, `SRC-570` |
| Diyab kể nhiều truyện; nguồn ghi hai cách (nghe kể, hay đưa bản thảo) | F-5 | `SRC-570`; `SRC-562` |
| Galland in Aladdin đầu những năm 1710 và không nhắc tên Diyab | F-6 | `SRC-562` (1710), `SRC-570` (1712) |
| Chưa biết Diyab lấy truyện ở đâu | F-7 | `SRC-570` (Paulo Lemos Horta) |
| Giả thuyết Aladdin mang trải nghiệm của Diyab, do Horta đề xuất | F-8 | `SRC-570` |
| Diyab bị cho thôi nghề buôn vải, trở về Aleppo, có một ngôi nhà lớn | F-9, F-10 | `SRC-570` |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có. F-2 và F-3 (bản thảo dở dang, hết truyện) nằm trong lời đọc, không đưa vào bình luận để ngắn; nguồn là `SRC-570`.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Tiêu đề (căn cứ `SRC-204`, phục vụ `AX-1` và `AX-7`)
```text
Aladdin không có trong Nghìn lẻ một đêm
```

### 1.2. Mô tả (khối minh bạch và nguồn cho người muốn kiểm chứng, `AX-8`)
```text
Truyện Aladdin không có trong bản thảo Ả Rập gốc. Một thanh niên khoảng hai mươi tuổi ở Aleppo đã kể nó cho một học giả Pháp, và tên anh không được ghi vào sách.

Hình: các cảnh đời sống là minh họa do AI vẽ, không phải tư liệu; tư liệu thật gồm bản thảo Ả Rập thế kỷ 14 (Cleveland Museum of Art 1945.383, CC0), ảnh Aleppo năm 1844 của Girault de Prangey (The Metropolitan Museum of Art 726483, Open Access) và trang tựa ấn bản Galland của David Coster, 1714 (Wikimedia Commons, miền công cộng).
Kịch bản: tự nghiên cứu và viết lại nguyên bản, không sao chép văn bản nguồn.
Giọng đọc: giọng AI.
Dự án giáo dục độc lập, không liên kết hay được bảo trợ bởi các bảo tàng trên.

Nguồn:
1. Wikipedia, "Aladdin", https://en.wikipedia.org/wiki/Aladdin (đọc 2026-12-15).
2. Time, "Aladdin's True History", https://time.com/5592303/aladdin-true-history/ (đọc 2026-12-15).
Giả thuyết trong video là của học giả Paulo Lemos Horta, chưa được chứng minh.

#Aladdin #NghinLeMotDem #LichSuVanHoc
```

### 1.3. Thẻ từ khóa (`Show more > Tags`, chỉ tên riêng và từ dễ gõ sai)
```text
Aladdin, Nghìn lẻ một đêm, One Thousand and One Nights, Hanna Diyab, Antoine Galland, Aleppo, Arabian Nights, lịch sử văn học
```

### 1.4. Các ô chọn trong YouTube Studio
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Khung mở đầu SC-1 (`AX-1`) |
| **Audience** | **No, it's not made for kids** — lý do ghi ở [Pilot-Brief §4](Pilot-Brief.md); không bảo đảm nền tảng đồng ý, theo dõi trạng thái sau khi đăng (`R-48`) |
| **Paid promotion** | Không tích |
| **Altered content** | **Yes**: phần lớn hình là minh họa AI trông như thật và giọng là bản nhân bản (`SRC-192`, `D-225`, `D-226`) |
| **Language** | Vietnamese |
| **Category** | Education |
| **Comments** | On |
| **Subtitles** | **Add > Upload file > With timing** > tệp `.srt` ở bảng đầu (`AX-10`, `SRC-206`) |
| **Visibility** | **Private** trước, xem trên điện thoại hình, tiếng và phụ đề, rồi đổi sang **Public** |

### 1.5. Bình luận ghim (đoạn 1 hỏi người xem `AX-9`, đoạn 2 ghi nguồn `AX-8`)
```text
Có câu chuyện nào bạn thuộc nằm lòng mà không biết ai kể đầu tiên?

Sources: Wikipedia, "Aladdin" và Time, "Aladdin's True History", đọc ngày 2026-12-15.
Nguồn ghi gì: Aladdin không nằm trong các bản thảo Ả Rập gốc của Nghìn lẻ một đêm, và chưa tìm được bản thảo nào của truyện có trước bản của Antoine Galland. Theo nhật ký của Galland, ông gặp Hanna Diyab ở Paris ngày 25/3/1709. Hai nguồn ghi khác nhau về vai trò của Diyab: nghe kể, hay đưa cho Galland một bản thảo.
Chưa ai biết: Diyab lấy câu chuyện từ đâu. Giả thuyết Aladdin mang trải nghiệm của Diyab là của học giả Paulo Lemos Horta, chưa được chứng minh. Năm in cũng khác nhau giữa các nguồn (1710 hoặc 1712).
Thấy chỗ sai? Hãy trả lời ở đây, chúng tôi sẽ sửa và ghi lại thay đổi.
```

---

## 2. Facebook Reels (Page > Create Reel)

### 2.1. Caption (dòng 1 ≤ 90 ký tự trước `...xem thêm`, `AX-1`, `D-029`; nguồn xuống dưới, `AX-8`)
```text
Aladdin không có trong Nghìn lẻ một đêm. Vậy ai kể nó?

Hình: minh họa do AI vẽ và tư liệu bảo tàng CC0 (Cleveland, The Met). Kịch bản nguyên bản. Giọng đọc: giọng AI. Nguồn: Wikipedia "Aladdin"; Time "Aladdin's True History". #Aladdin #NghinLeMotDem
```

### 2.2. Các ô chọn trên Facebook Reels
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover** | Khung mở đầu SC-1 (`AX-1`) |
| **Nhãn AI info** | **Bật** theo [D-031](../../../../Decisions/D-031_ai-label-and-reels-pilot.md) và quy định của Meta (`SRC-123`) |
| **Hiển thị** | Public, sau khi kiểm trên điện thoại |

### 2.3. Bình luận ghim trên Reels (`AX-9`, `AX-8`)
```text
Có câu chuyện nào bạn thuộc nằm lòng mà không biết ai kể đầu tiên?

Sources: Wikipedia, "Aladdin" và Time, "Aladdin's True History", đọc ngày 2026-12-15.
Nguồn ghi gì: Aladdin không nằm trong các bản thảo Ả Rập gốc của Nghìn lẻ một đêm, và chưa tìm được bản thảo nào của truyện có trước bản của Antoine Galland. Theo nhật ký của Galland, ông gặp Hanna Diyab ở Paris ngày 25/3/1709. Hai nguồn ghi khác nhau về vai trò của Diyab: nghe kể, hay đưa cho Galland một bản thảo.
Chưa ai biết: Diyab lấy câu chuyện từ đâu. Giả thuyết Aladdin mang trải nghiệm của Diyab là của học giả Paulo Lemos Horta, chưa được chứng minh. Năm in cũng khác nhau giữa các nguồn (1710 hoặc 1712).
Thấy chỗ sai? Hãy trả lời ở đây, chúng tôi sẽ sửa và ghi lại thay đổi.
```

---

## 2b. Nhãn trẻ em (`R-48`): làm trước và ngay sau khi tải lên
Đây là các bước cho owner; tôi không có quyền vào kênh. Lý do khai ở [Pilot-Brief §4](Pilot-Brief.md).
1. **Trước khi tải:** vào YouTube Studio > Settings > Channel > Advanced settings > Audience. Đặt mặc định của kênh là **No, set this channel as not made for kids**, hoặc chọn khai từng video; không để mặc định là "made for kids". (Tên menu có thể đổi; nếu khác, ghi lại tên đúng vào bản kết quả.)
2. **Khi tải:** ô **Audience** của video chọn **No, it's not made for kids**. Trên giao diện tiếng Việt (owner chụp màn hình, 2026-12-15) đó là **"Không, nội dung này không dành cho trẻ em"**. Mục **"Giới hạn độ tuổi"** ngay bên dưới để nguyên, không bấm "Hiện thêm" để chọn hạn chế: đó là cài đặt khác, không chứng minh được video cho người lớn và làm mất người xem.
3. **Ngay sau khi tải, trước khi đổi sang Public:** mở lại trang chi tiết video và nhìn ô Audience. Phải là "Not made for kids". Chụp màn hình ghi lại.
4. **Nếu YouTube đổi sang "made for kids" hoặc báo bạn đã khai sai:** dừng, không đổi qua lại nhiều lần, không đăng Public; chụp màn hình thông báo, gửi cho tôi. Tôi ghi lại và đưa phương án cho bạn quyết (khai lại có giải thích, đổi tên và hình, hoặc bỏ video).
5. **Sau 7 ngày:** kiểm lại ô Audience và ghi vào bản kết quả cùng chỉ số (bước 3 dưới).

## 3. Sau khi đăng
1. Báo link bài đăng và **số phút thực tế owner đã dùng để đăng** để trợ lý ghi lại (`KPI-7`).
2. Đọc số liệu sau **7 ngày** (`KPI-1` đến `KPI-7`), cùng RPM và trạng thái nhãn trẻ em (`R-48`, `R-50`), rồi cập nhật các giả định `A45` đến `A50`.
