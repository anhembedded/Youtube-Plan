# Thư viện Đoạn Thoại Kết Kênh Dùng chung (`OUTRO-01` trở đi)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-11): Lưu và lập chỉ mục đoạn thoại kết thương hiệu chuẩn tiếng Việt `OUTRO-01` |
| Trạng thái | **Ngừng dùng cho kênh VI mới ([D-156](../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md), [D-172](../../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md))** — `OUTRO-01` mang tên thương hiệu cũ `"Objects of Asia"` và từng gắn `SFX-07`; kênh VI mới `Đọc Cổ Vật` để thẻ kết `end-card` **im lặng không lời, không SFX** theo D-156; giọng `Trung` tiếp tục dùng làm baseline thử nghiệm (`D-172`) |
| Thư mục lưu file | `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/Outro/` (nguồn gốc tại `Docs/Resources/Audio/Outro/`) |
| Giọng đọc | `Trung - Soft, Smooth and Narrative` (ElevenLabs v4, `pvc_s50_sim75`) |
| Quyết định chuẩn hóa | [D-061](../../../../Decisions/D-061_amn8-creative-object-specific-closings.md), [D-062](../../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md) |

## 1. Bảng Đăng ký Đoạn Thoại Kết Kênh

| ID | Tên file quy ước | Ngôn ngữ | Thời lượng | Văn bản chính xác | Mục đích sử dụng |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`OUTRO-01`** | `OUTRO-01_vi-brand-signoff.mp3` (bản 48kHz: `OUTRO-01_vi-brand-signoff_48k.mp3`) | Tiếng Việt (`vi`) | 7.71 s | `"[thoughtful] Objects of Asia. [short pause] Mỗi cổ vật, một điều ít ai để ý. Follow để khám phá câu chuyện tiếp theo!"` | Đoạn kết cố định cuối mọi video tiếng Việt của kênh (lời hứa kênh + lời mời theo dõi) |

## 2. Tiêu chuẩn Kỹ thuật Mix (`CH-8`, `CH-11`)

1. **Chuẩn âm lượng:** Được cân chỉnh cùng mức chuẩn **`-14 LUFS`** (True Peak `<= -1.5 dBTP`) đồng bộ với phần giọng đọc chính của video.
2. **Khớp hình thẻ bảo tàng (`SC-8`):** Câu *"Objects of Asia..."* khớp với thời điểm màn hình chuyển sang Thẻ bảo tàng 2 lớp (`CH-9`), lồng trên nền âm kết `SFX-07` (`'linger'`) và nhạc nền hạ dần âm lượng (fade-out).

