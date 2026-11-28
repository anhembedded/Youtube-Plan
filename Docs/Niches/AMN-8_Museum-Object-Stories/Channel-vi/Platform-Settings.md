# Cài đặt Kỹ thuật, Mặc định Tải lên & Giọng đọc Kênh Tiếng Việt (`CH-4`, `CH-5`, `CH-8`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-28: khởi tạo theo [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md)) |
| Trạng thái | **Chính thức phần quy chuẩn** — chờ Owner áp dụng khi lập kênh YouTube/TikTok/Facebook `Đọc Cổ Vật` và kiểm chứng giọng `Trung` |
| Chỉ mục kênh VI | [`Channel-vi/README.md`](README.md) (`CH-4`, `CH-5`, `CH-8`) |
| Tham chiếu gốc | [Research/YouTube-Channel-Settings.md](../Research/YouTube-Channel-Settings.md), [Research/YouTube-Upload-Fields.md](../Research/YouTube-Upload-Fields.md), [Research/Trust-Signals.md](../Research/Trust-Signals.md), [D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md), [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md), [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md) |

---

## 1. `CH-4` — Cài đặt Kênh YouTube Studio (`Settings > Channel`)

| Thẻ (Tab) | Mục cài đặt | Giá trị chính thức phải đặt | Ràng buộc / Lý do cốt lõi |
| :--- | :--- | :--- | :--- |
| **Basic info** | **Country of residence** | **Vietnam** | Bắt buộc đúng nơi cư trú của Owner ([Clarify C8](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)) để đủ điều kiện xét YPP |
| **Basic info** | **Keywords** | `Đọc Cổ Vật, cổ vật châu Á, hiện vật bảo tàng, lịch sử nghệ thuật, gốm cổ, điêu khắc cổ, di sản Việt Nam, khảo cổ học, bảo tàng` | Định hướng đúng chủ đề hiện vật châu Á bằng tiếng Việt |
| **Advanced settings** | **Audience** | **No, set this channel as not made for kids** | Nội dung lịch sử/nghệ thuật cho khán giả phổ thông; tránh khóa bình luận và giảm doanh thu |
| **Advanced settings** | **Automatic dubbing** | **Tắt (Không bật)** | Không tự động lồng tiếng làm nhiễu chỉ số kênh tiếng Việt |
| **Advanced settings** | **Automatic captions** | Bật *"Don't show potentially inappropriate words"* | Lớp bảo vệ phụ đề tự động tiêu chuẩn |
| **Advanced settings** | **Advertisements** | **Để trống** ô *"Disable interest-based ads"* (Không tắt) | Giữ doanh thu quảng cáo cá nhân hóa khi vào YPP |
| **Advanced settings** | **Clips** | Giữ mặc định (**Cho phép**) | Cho phép người xem cắt đoạn chia sẻ |
| **Feature eligibility** | **Intermediate features** | **Enabled** (xác minh bằng số điện thoại Owner) | Mở video > 15 phút, thumbnail tùy chỉnh và ghim liên kết; không lưu số điện thoại vào repo |

---

## 2. `CH-5` — Mặc định Tải lên và Trường Đăng từng Video

### 2.1. Cài đặt mặc định trong `YouTube Studio > Settings > Upload defaults`

| Thẻ (Tab) | Mục cài đặt | Giá trị mặc định chính thức |
| :--- | :--- | :--- |
| **Basic info** | **Title** | Để trống (điền riêng từ `Publish-Pack.md` của từng tập) |
| **Basic info** | **Description** | Dán khung mô tả minh bạch tiếng Việt ở mục 2.2 |
| **Basic info** | **Visibility** | **Private** (chờ Owner nghiệm thu điện thoại `🔴 HG-3` trước khi chuyển Public) |
| **Basic info** | **Tags** | `cổ vật châu Á, hiện vật bảo tàng, lịch sử nghệ thuật, Đọc Cổ Vật` |
| **Advanced settings** | **License** | **Standard YouTube License** |
| **Advanced settings** | **Category** | **Education** |
| **Advanced settings** | **Video language / Title & description language** | **Vietnamese** |
| **Advanced settings** | **Comments** | Giữ mặc định (bật bình luận, giữ bình luận có khả năng không phù hợp để duyệt) |

### 2.2. Khung Mô tả Video Chính thức (`D-033`, `D-127`, `PM-17`)

Toàn bộ chữ số kích thước và năm tháng trong mô tả dùng chữ số tự nhiên (`19,1 cm`, `1916`, theo `PM-17`); không để mã nội bộ `[SRC-nn]`, `[F-nn]` trong bản công khai (`RULE-08-PACKAGING-CONTINUITY`):

```text
[1–2 câu mở đầu nêu góc nhìn/nghịch lý của tập phim từ Publish-Pack.md.]

Hình ảnh: Ảnh chụp thật thuộc phạm vi công cộng (CC0 / Public Domain) của [Tên hiện vật], [Nước/Thời kỳ, Niên đại], [Tên bảo tàng], mã số [Accession Number], [Link bản ghi bảo tàng].
Kịch bản: Nhóm Đọc Cổ Vật nghiên cứu và biên tập độc lập từ các nguồn trích dẫn bên dưới (bản đồ và đồ họa tự dựng).
Giọng đọc: [Giọng đọc AI tiếng Việt — hoặc bỏ/sửa dòng này nếu Owner tự thu âm theo D-127].
Dự án giáo dục độc lập; không liên kết hay được bảo trợ bởi bảo tàng.

Nguồn tham khảo:
1. [Hồ sơ hiện vật bảo tàng]
2. [Nguồn học thuật / chuyên khảo 2]
3. [Nguồn học thuật / đối chứng 3]
Dữ liệu bản đồ: Natural Earth.

#DocCoVat #CoVatChauA #BaoTang
```

### 2.3. Quy tắc Nhãn AI & Bình luận ghim trên 3 Nền tảng (`D-018`, `D-031`, `D-053`, `D-127`)

| Nền tảng | Khai báo trong mô tả | Công tắc / Nhãn AI nền tảng | Bình luận ghim (Pinned Comment) |
| :--- | :--- | :--- | :--- |
| **YouTube (Long & Shorts)** | Ghi `Giọng đọc: AI tiếng Việt.` nếu dùng giọng tổng hợp; không ghi nếu Owner tự thu | Chọn **"No"** ở *Altered content* khi 100% ảnh hiện vật là ảnh chụp bảo tàng thật và bản đồ tự vẽ, không có hình/cảnh AI giả làm thật (`D-018`, kiểm lại chính sách trước ngày đăng) | **Đoạn 1:** Câu hỏi mở gắn trực tiếp chi tiết trên hiện vật (`CH-12`, kết bằng dấu `?`, `AX-9`).<br><br>**Đoạn 2:** `Sources:` (hoặc `Nguồn:` kèm đối chiếu từng dữ kiện) + câu mời báo lỗi minh bạch (`D-053`). |
| **TikTok** | Ghi `Giọng đọc: AI` nếu dùng giọng tổng hợp | **Không bật** *AI-generated content* trừ khi video chứa cảnh AI trông như thật (`D-031`) | Bình luận đầu tiên giữ cấu trúc 2 đoạn như YouTube |
| **Facebook Reels** | Ghi `Giọng đọc: AI` nếu dùng giọng tổng hợp | **BẬT nhãn AI của Meta** nếu dùng giọng AI nghe như người thật (`D-031`, `SRC-202`); tắt nếu Owner tự đọc | Bình luận đầu tiên giữ cấu trúc 2 đoạn như YouTube |

*(Lưu ý [`Q-036`](../../../README.md#5-open-question-register): Trước khi đăng công khai hàng loạt hoặc xét duyệt YPP trên YouTube cho `Đọc Cổ Vật`, đối chiếu lại chính sách Inauthentic / Reused Content đối với việc dùng chung ảnh hiện vật CC0 giữa hai kênh song ngữ.)*

---

## 3. `CH-8` — Cấu hình Giọng đọc và Âm thanh Kênh Việt

- **Giọng đọc AI baseline (chờ kiểm mẫu thực tế, [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md)):** **`Trung - Soft, Smooth and Narrative`** (ElevenLabs v4; đã dùng tạo mẫu thử `OUTRO-01` tại [`Channel/Outro/README.md`](../Channel/Outro/README.md)). Trước khi khóa vĩnh viễn cho cả kênh, cần đánh giá bằng tai trên video hiện vật châu Á đầu tiên (`🔴 HG-3`).
- **Thử mẫu tên riêng (`vi-rules` §7):** Mọi tên riêng hoặc thuật ngữ khó trong `05b_VOICE_PRODUCTION.md` §3a phải thử trước một đoạn `~20 giây` với giọng `Trung`; chỉ viết lại phiên âm cho từ giọng đọc sai.
- **Định mức âm thanh đồng bộ Ngách (`03_STYLE_GUIDE.md` & [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)):**
  - Giọng đọc chuẩn hóa **−14 LUFS** (`±1.0 LU`, `True Peak ≤ −1.0 dBTP`), xuất file `c2pa = 0`.
  - Nhạc nền từ `BGM/` dùng mức chuẩn `bed_default_db: 6.0` (khoảng `-10..26 dB` dưới giọng).
  - **Thẻ kết hồ sơ bảo tàng `FX-21` (3–4 giây cuối):** Giữ **im lặng hoàn toàn về lời đọc và SFX** (chỉ giữ nhạc nền hạ êm và room tone `SFX-25`); **không** dùng `SFX-07` hay file `OUTRO-01` cũ có nhắc tên `"Objects of Asia"`.
- **Thông số nhịp đọc tham chiếu (`03_STYLE_GUIDE.md` §2.3 — chờ hiệu chỉnh bằng số đo giọng thật):**
  - **Short `9:16`:** Trần câu `≤ 22–25 âm tiết/câu`, tốc độ tham chiếu `150–165 âm tiết/phút`, tối đa 1 khoảng nghỉ có chủ đích `0.8–1.5 s` ở đỉnh Twist.
  - **Long `16:9`:** Trần câu `≤ 30–35 âm tiết/câu`, tốc độ tham chiếu `140–155 âm tiết/phút`, khoảng thở `1.5–3.0 s` tại ranh giới phân đoạn.
