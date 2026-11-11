# Cài đặt Kỹ thuật Kênh & Trường Đăng bài Chính thức (`CH-4`, `CH-5`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-07) |
| Trạng thái | **Chính thức (Official)** — áp dụng cho kênh YouTube, TikTok và Facebook Reels của AMN-8 |
| Chỉ mục kênh | [`Channel/README.md`](README.md) (`CH-4`, `CH-5`) |
| Nguồn khảo sát (`Research/`) | [Research/YouTube-Channel-Settings.md](../Research/YouTube-Channel-Settings.md), [Research/YouTube-Upload-Fields.md](../Research/YouTube-Upload-Fields.md), [Research/Trust-Signals.md](../Research/Trust-Signals.md) |
| Quyết định phê duyệt | [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md), [D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md), [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md) |

## At a glance
| | |
| :--- | :--- |
| Mục đích | Quy định chính thức các thông số cài đặt một lần trong `YouTube Studio > Settings` (`CH-4`) và các trường điền khi đăng từng video trên cả 3 nền tảng (`CH-5`) |
| Khác với `Research/` | Chỉ giữ giá trị đã chốt để thực thi; phần giải thích chi tiết từng trang trợ giúp YouTube và các phương án C2PA bị loại nằm ở [`../Research/YouTube-Channel-Settings.md`](../Research/YouTube-Channel-Settings.md) và [`../Research/YouTube-Upload-Fields.md`](../Research/YouTube-Upload-Fields.md) |
| Tiếp theo | Owner kiểm lại `Settings > Channel` và `Upload defaults` theo §1, §2 và gửi ảnh chụp xác nhận ([EPIC-006C](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006C_owner-limits-accounts.md)) |

---

## 1. `CH-4` — Cài đặt Kênh YouTube Studio (`Settings > Channel`)
- **Nguồn nghiên cứu:** [Research/YouTube-Channel-Settings.md §2](../Research/YouTube-Channel-Settings.md#2-settings--channel) (`SRC-161` đến `SRC-167`).

| Thẻ (Tab) | Mục cài đặt | Giá trị chính thức phải đặt | Ràng buộc / Lý do cốt lõi |
| :--- | :--- | :--- | :--- |
| **Basic info** | **Country of residence** | **Vietnam** | Bắt buộc đúng nước cư trú thật của owner (`C8`, `SRC-161`) để xét YouTube Partner Program |
| **Basic info** | **Keywords** | `Asian art, museum objects, art history, Champa, Vietnam history, Khmer art, Korean ceramics, Japanese art, Chinese bronze` | Mô tả đúng các vùng và loại hiện vật trong danh sách `S-1` |
| **Advanced settings** | **Audience** | **No, set this channel as not made for kids** | Nội dung lịch sử/nghệ thuật cho khán giả phổ thông (`SRC-162`); đặt sai làm mất tính năng bình luận và giảm doanh thu (`SRC-161`) |
| **Advanced settings** | **Automatic dubbing** | **Tắt (Không bật)** trong loạt thử Gate 3 | Không thêm biến ngôn ngữ tự động vào số đo `KPI-1` đến `KPI-4` (`SRC-165`) |
| **Advanced settings** | **Automatic captions** | Bật *"Don't show potentially inappropriate words"* | Lớp bảo vệ phụ đề tự động (`SRC-161`) |
| **Advanced settings** | **Advertisements** | **Để trống** ô *"Disable interest-based ads"* (Không tắt) | Tắt quảng cáo cá nhân hóa sẽ làm giảm doanh thu khi vào Partner Program (`SRC-161`, `SRC-167`) |
| **Advanced settings** | **Clips** | Giữ mặc định (**Cho phép**) | Cho phép người xem cắt đoạn chia sẻ (`SRC-161`) |
| **Feature eligibility** | **Intermediate features** | **Enabled** (Xác minh bằng số điện thoại của owner) | Mở các tính năng trung gian (`SRC-163`); không ghi số điện thoại vào repo |

---

## 2. `CH-5` — Mặc định Tải lên và Trường Đăng từng Video (YouTube, TikTok, Facebook Reels)
- **Nguồn nghiên cứu & Quyết định:** [Research/YouTube-Channel-Settings.md §3](../Research/YouTube-Channel-Settings.md#3-settings--upload-defaults), [Research/YouTube-Upload-Fields.md](../Research/YouTube-Upload-Fields.md), [Research/Trust-Signals.md](../Research/Trust-Signals.md); được chốt tại [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md), [D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md), [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md).

### 2.1. Cài đặt mặc định trong `YouTube Studio > Settings > Upload defaults`
| Thẻ (Tab) | Mục cài đặt | Giá trị mặc định chính thức |
| :--- | :--- | :--- |
| **Basic info** | **Title** | Để trống (điền riêng theo mục `§8` của từng kịch bản `S-2`) |
| **Basic info** | **Description** | Dán khung mô tả minh bạch mẫu ở mục 2.2 bên dưới |
| **Basic info** | **Visibility** | **Private** (để owner kiểm tra trên điện thoại trước khi chuyển sang Public, `C7`) |
| **Basic info** | **Tags** | `Asian art, museum, art history` |
| **Advanced settings** | **License** | **Standard YouTube License** (`SRC-166`) |
| **Advanced settings** | **Category** | **Education** |
| **Advanced settings** | **Video language / Title & description language** | **English** (`SRC-168`) |
| **Advanced settings** | **Comments** | Giữ mặc định (bật bình luận, giữ bình luận có khả năng không phù hợp để duyệt) |

### 2.2. Khung Mô tả Video Chính thức (Khối minh bạch `D-033` ở đầu mô tả)
Mỗi video khi đăng lên YouTube (và bản rút gọn trên TikTok / Facebook Reels) bắt buộc mở đầu bằng câu tóm tắt và khối minh bạch nguồn:

```text
[One-to-two sentence hook/summary of the video from S-2 §8.]

Image: a real photograph (CC0) of [Object Title], [Country/Period, Date], [Museum Name], [Accession Number], [Direct Object URL]
Script: researched and edited independently by Objects of Asia (maps and on-screen text made in-house from the sources below).
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by the museum.

Sources:
1. [Museum object record]
2. [Academic / historical source 2]
3. [Academic / historical source 3]
Map data: Natural Earth.

#[Tag1] #[Tag2] #[Tag3]
```

### 2.3. Quy tắc Nhãn AI & Bình luận ghim khi Đăng trên 3 Nền tảng (`D-018`, `D-031`, `D-033`)
| Nền tảng | Khai báo trong chữ mô tả | Công tắc / Nhãn AI của nền tảng | Bình luận ghim (Pinned Comment) |
| :--- | :--- | :--- | :--- |
| **YouTube Shorts** | Có dòng `Narration: AI voice (synthetic).` trong mô tả | Chọn **"No"** ở mục *Altered content* khi video dùng ảnh thật của bảo tàng và bản đồ tự vẽ, không có hình/cảnh AI giả làm thật (`SRC-192`, `SRC-224`, `D-018`) | Owner đăng và ghim bình luận có câu hỏi mời quan sát + tóm tắt nguồn + câu *"Spotted an error? Reply here; we correct it and note the change."* (`D-033`) |
| **TikTok** | Có dòng `Narration: AI voice` trong mô tả | **Không bật** công tắc *AI-generated content* (TikTok chỉ yêu cầu bật cho hình/cảnh AI giống thật hoặc nhái giọng người thật, không yêu cầu cho giọng TTS chung, `SRC-120`, `SRC-194`, `D-031`) | Owner đăng bình luận câu hỏi + nguồn như YouTube |
| **Facebook Reels** | Có dòng `Narration: AI voice` trong mô tả | **BẬT nhãn AI của Meta** (vì chính sách Meta yêu cầu khai báo cho cả âm thanh giọng đọc tạo bằng AI nghe như thật, `SRC-202`, `D-031`) | Owner đăng bình luận câu hỏi + nguồn như YouTube |

---

## Bước tiếp theo
Khi đăng từng video trong thư mục [`../Videos/`](../Videos/namban-screen-2026/S2_facts-and-script.md), lấy đúng văn bản đã điền sẵn ở mục `§8. Xuất file và đăng` của kịch bản video đó (đã tuân thủ chuẩn `CH-5` này).
