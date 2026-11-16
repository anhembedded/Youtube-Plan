# Đề xuất tối ưu hóa: Gom các điểm chờ owner từ 8 xuống 3 lần trong một chu kỳ video

**Tác giả:** Trợ lý (vai trò Senior PM & Producer)
**Căn cứ:** [Clarify C3](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) (ngân sách 14h/tuần solo), [KPI-7](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) (thời gian chờ và số lượt sửa), [EPIC-015H](completed/EPIC-015H_batch-owner-touchpoints.md)
**Ngày lập:** 2026-11-16
**Trạng thái:** Trình owner xem xét và quyết định

---

## 1. Hiện trạng: 8 lần ngắt quãng trong một chu kỳ video

Theo quy trình hiện hành, một video từ lúc bắt đầu đến khi đăng tải trải qua khoảng 8 lần dừng chờ owner:
1. **Lần 1:** Chọn hiện vật / duyệt đề tài từ kho ứng viên.
2. **Lần 2:** Duyệt kịch bản song ngữ (bản đọc).
3. **Lần 3:** Đọc to kịch bản để phát hiện câu vấp, nghe gượng.
4. **Lần 4:** Duyệt Cổng Storyboard tĩnh 1080×1920 ([D-119](../../../Docs/Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md)).
5. **Lần 5:** Tạo hoặc thu âm file giọng đọc.
6. **Lần 6:** Xác nhận/chọn bản nhạc nền (`BGM`) và hiệu ứng (`SFX`).
7. **Lần 7:** Xem bản dựng cuối trên điện thoại và nghiệm thu.
8. **Lần 8:** Đăng video lên nền tảng và cung cấp số phút làm việc để ghi `Results.md`.

**Hậu quả:** Owner làm việc solo với quỹ thời gian 14h/tuần liên tục bị ngắt quãng (context switching), kéo dài thời gian chờ giữa các khâu từ vài ngày lên hàng tuần và làm chậm nhịp độ kiểm chứng kênh.

---

## 2. Giải pháp đề xuất: Gom lại thành 3 cụm làm việc tập trung

Nguyên tắc: **Không hạ thấp bất kỳ tiêu chuẩn chất lượng nào; trợ lý đóng gói sẵn sàng tối đa ở hậu trường để owner chỉ cần tương tác 3 lần tập trung.**

```mermaid
flowchart TD
    subgraph C1 ["Cụm 1: Kịch bản & Khung hình sơ bộ"]
        A1["Trợ lý: Brief + Dữ kiện + Kịch bản song ngữ (đã qua máy kiểm & rà soát độc lập) + Storyboard tĩnh sơ bộ"]
        A2["🔴 Owner (1 lần): Đọc to kịch bản + Duyệt kịch bản (Gate 1) + Duyệt lướt góc máy Storyboard (Gate 2 sơ bộ)"]
    end
    subgraph C2 ["Cụm 2: Giọng đọc & Âm thanh"]
        B1["Trợ lý: Lập sẵn kịch bản phân đoạn giọng + preset nhạc nền BGM và SFX theo chuẩn ngách"]
        B2["🔴 Owner (1 lần): Thu âm/tạo giọng đọc + Xác nhận gói âm thanh đề xuất"]
    end
    subgraph C3 ["Cụm 3: Nghiệm thu điện thoại & Xuất bản"]
        C1["Trợ lý: Chạy video-make + Đo kiểm tự động + Soạn sẵn Publish-Pack.md hoàn chỉnh"]
        C2["🔴 Owner (1 lần): Xem video trên điện thoại (Gate 3) + Copy-paste đăng video + Nhắn số phút làm việc"]
    end
    C1 --> C2 --> C3
```

### Cụm 1: Kịch bản & Khung hình sơ bộ (Thời gian owner: ~20–30 phút)
- **Trợ lý làm trước:** Khảo sát kho hiện vật, lập Brief, xác minh nguồn dữ kiện, viết kịch bản song ngữ, chạy máy kiểm `check_narration.py`, chạy phiên rà soát độc lập 2 lăng kính, soạn `scenes.json` và xuất bộ ảnh Storyboard tĩnh sơ bộ (dùng giọng giả lập đo nhịp).
- **Owner tương tác 1 lần duy nhất:**
  - Đọc to kịch bản (bắt câu vấp nếu có để trợ lý sửa ngay).
  - Duyệt kịch bản song ngữ (**Gate 1**).
  - Xem lướt các khung hình Storyboard tĩnh để xác nhận góc máy, bố cục, vùng an toàn chữ (**Gate 2 sơ bộ**).

### Cụm 2: Giọng đọc & Thiết kế âm thanh (Thời gian owner: ~15–25 phút)
- **Trợ lý làm trước:** Chuẩn bị khối văn bản thu âm chuẩn IPA/tags; đề xuất sẵn bản nhạc nền `BGM` phù hợp từ kho và cấu hình âm thanh theo chuẩn `CH-11`.
- **Owner tương tác 1 lần duy nhất:**
  - Thu âm giọng đọc (hoặc nhấn nút sinh giọng AI Nichalia Schwartz).
  - Xác nhận gói âm thanh được trợ lý đề xuất.

### Cụm 3: Nghiệm thu điện thoại & Xuất bản (Thời gian owner: ~15–20 phút)
- **Trợ lý làm trước:** Tự động sinh phụ đề bằng `video-subtitles`, dựng bản hoàn chỉnh bằng `video-make`, đo kiểm âm lượng −14 LUFS, kiểm C2PA, chạy rubric tự kiểm tra, và soạn sẵn `Publish-Pack.md` (đủ tiêu đề, mô tả, thẻ, bình luận ghim nguồn).
- **Owner tương tác 1 lần duy nhất:**
  - Mở điện thoại xem video bản cuối do trợ lý gửi trong chat (**Gate 3**).
  - Copy-paste tiêu đề, mô tả, bình luận ghim từ `Publish-Pack.md` để đăng lên YouTube Shorts và Facebook Reels / TikTok.
  - Nhắn số phút thực tế đã bỏ ra để trợ lý cập nhật `Results.md`.

---

## 3. Đánh giá tác động theo KPI-7 và Clarify C3

| Tiêu chí | Quy trình cũ (8 lần) | Quy trình đề xuất (3 cụm) | Lợi ích |
| :--- | :--- | :--- | :--- |
| **Số lần ngắt quãng** | ~8 lần | **3 lần** | Giảm 62.5% số lần gián đoạn công việc |
| **Tổng thời gian owner** | ~90–120 phút/video | **~60–75 phút/video** | Tiết kiệm 30–45 phút thời gian quý báu của owner |
| **Thời gian chờ (Waiting time)** | 5–10 ngày/video | **2–3 ngày/video** | Rút ngắn 60% chu kỳ ra lò 1 video |
| **Quyền kiểm soát chất lượng** | Giữ nguyên 3 Human Gates | **Giữ nguyên 3 Human Gates** | Tuyệt đối không làm giảm tiêu chuẩn chất lượng |

---

## 4. Kiến nghị quyết định

Kính trình owner xem xét:
- **Phương án A (Khuyến nghị):** Phê duyệt áp dụng phương thức gom 3 cụm tương tác từ Video 02 của AMN-8 trở đi; cập nhật vào `Video-Workflow.md` bản 3.0.
- **Phương án B:** Giữ nguyên 8 lần tương tác tuần tự như cũ.
