# `CH-11` — Nhận diện Thương hiệu Kênh: **VĂN VỞ NỔI LOẠN** (`AMN-16`)

> **Nguồn bộ nhận diện:** [`brand-kit/`](brand-kit/README.md) (chủ kênh cung cấp `2027-01-01`, `24` tệp, `~11.6 MiB`)  
> **Chỉ mục kênh:** [`README.md`](README.md) · **Đóng gói series & End Screen `BP-07`:** [`Series-Packaging-and-End-Screen.md`](Series-Packaging-and-End-Screen.md)

## 1. Thông số cốt lõi (chính thức)

| Trường | Giá trị khóa |
| :--- | :--- |
| **Tên kênh YouTube** | **`VĂN VỞ NỔI LOẠN`** |
| **Slogan** | ***Chữ nghĩa đàng hoàng, tư tưởng bất trị.*** |
| **Biểu tượng (Avatar / Watermark)** | **Ấn triện đỏ** — sách mở bùng lửa trên dấu triện vuông đỏ `#B22222` kèm vệt bút mực đen *(avatar không chữ để đọc rõ ở cỡ tròn nhỏ)* |
| **Bảng màu thương hiệu kênh** | Giấy cũ **`#EDE3C8`** · Đỏ ấn triện **`#B22222`** · Đen mực **`#1A1612`** *(nền phim dài `AMN-16` vẫn dùng chủ đề tối điện ảnh `pack.json`: `#0D0F12` / `#C5A059` / `#F0ECE2`)* |
| **Bộ chữ (OFL, hỗ trợ đủ tiếng Việt)** | Tiêu đề: **`Source Serif 4 Semibold`** · Slogan: **`Source Serif 4 Italic`** · Chữ phụ/nhãn: **`Be Vietnam Pro`** |
| **Hashtag kênh** | `#VanVoNoiLoan` |
| **Đối tượng** | Người lớn (`Not Made for Kids` theo [D-222](../../../Decisions/D-222_amn16-adult-audience.md)) |

> **Lưu ý kiểm tra thực tế (`2027-01-01`):** trên YouTube đã có kênh ***Văn Vở*** từng đăng video tóm tắt *Làm Đĩ*. Chủ kênh vẫn giữ tên chính thức **`VĂN VỞ NỔI LOẠN`** và tách biệt nhận diện rõ bằng biểu tượng **ấn triện đỏ** + phong cách kể chuyện điện ảnh minh họa.

## 2. Danh mục tệp chính thức trong [`brand-kit/`](brand-kit/)

| Thư mục | Tệp chính | Mục đích sử dụng |
| :--- | :--- | :--- |
| `01-avatar/` | `avatar-800x800.png` *(+`512/256/128/64`)* | Ảnh hồ sơ YouTube Studio |
| `02-banner/` | `banner-2560x1440.jpg` | Ảnh biểu ngữ kênh (tên + slogan gọn trong vùng an toàn `1235×338` giữa ảnh) |
| `03-watermark/` | `watermark-150x150-transparent.png` *(+`500`)* | Dấu chìm video góc dưới phải (bấm đăng ký) |
| `04-logo/` | Ngang sáng/tối, dọc, biểu tượng `1000×1000` (nền trong suốt) | Chèn tài liệu, video, mạng xã hội |
| `05-thumbnail/` | Mẫu `1280×720` (ví dụ + trống) | Tham chiếu bố cục cơ bản (chữ nửa trái, góc dưới phải tránh mốc giờ YouTube). **Chuẩn thắng thực chiến (`BP-08`, `CH-10 §5c`):** xuất `1920×1080` JPEG `< 0.85 MiB`, cụm **`[VĂN VỞ NỔI LOẠN]`** đỏ + **`[TẬP N]`** viền vàng đồng `#C5A059`, `2` dòng hook `#F46652` bám thẳng xung đột của tập, **cấm đặt logo tròn góc dưới phải**. |
| `06-shorts/` | `shorts-cover-template-1080x1920.jpg` | Bìa Shorts / khung dọc |
| `07-end-screen/` | `end-screen-clean` & `guide-1920x1080.jpg` | Mẫu nền giấy cũ dự phòng *(riêng video phim tối `AMN-16` ưu tiên bộ `BP-07` chiaroscuro tại [`Series-Packaging-and-End-Screen.md`](Series-Packaging-and-End-Screen.md))* |
| `08-intro-outro/` | `intro-title-card` & `outro-card-1920x1080.jpg` | Thẻ mở/kết phong cách giấy cũ (trailer kênh / bài phân tích) |
| `09-community/` | `community-post-1200x630.jpg` | Bài đăng cộng đồng, chia sẻ Facebook/Zalo |
| `10-playlist/` | `playlist-cover-template-1280x720.jpg` | Ảnh thu nhỏ danh sách phát |
| `11-lower-third/` | `lower-third-transparent-1920x1080.png` | Giới thiệu kênh trong video |
| `12-brand-guide/` | `channel-texts.txt` | Văn bản kênh & checklist đăng copy-paste |

## 3. Văn bản kênh chính thức (copy-paste YouTube Studio)

### Mô tả kênh (`About`)
```text
Ở đây, những câu chuyện quen thuộc được nhìn bằng một góc nhìn khác, nơi cái thiện không phải lúc nào cũng đơn giản, cái ác không phải lúc nào cũng dễ hiểu, và mỗi câu chuyện đều có điều đáng để suy ngẫm.

Không chỉ để nghe, mà còn để nghĩ.

Nội dung không dành cho trẻ em.
```

### Từ khóa kênh (`Studio → Cài đặt → Kênh`)
```text
văn vở nổi loạn, kể chuyện, truyện văn học, phân tích truyện, góc nhìn khác, truyện Việt Nam, văn học Việt Nam, kể chuyện đêm khuya, audio truyện, suy ngẫm
```

### Bình luận ghim mẫu
```text
Theo bạn, trong câu chuyện này ai mới thật sự là người đáng thương, và ai đáng trách?
Kênh đọc mọi bình luận. Không chỉ để nghe, mà còn để nghĩ.
```

### Quy ước chèn vào mô tả từng video
- Giữ dòng slogan **`Chữ nghĩa đàng hoàng, tư tưởng bất trị.`**
- Kêu gọi đăng ký **`VĂN VỞ NỔI LOẠN`** + mục lục `00:00` + hashtag **`#VanVoNoiLoan`** + `#<tac-pham>` + `#<chu-de>`.
- Dòng bắt buộc cuối mô tả: **`Nội dung không dành cho trẻ em.`**
