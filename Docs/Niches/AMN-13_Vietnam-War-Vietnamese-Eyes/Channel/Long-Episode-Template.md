# Mẫu Cấu trúc Tập Dài Chuẩn (`AMN-13` · `Long 16:9`)

- **Phạm vi:** Checklist thành phần bắt buộc cho mọi tập video dài tiếng Anh ngách **`AMN-13` (*Where They Stood: Vietnam War*)**.
- **Nguyên tắc:** **Chỉ khóa thành phần bắt buộc — KHÔNG khóa cứng số chương hay số giây.** Số lượng chương, nhịp cắt và độ dài từng tập đi theo câu chuyện thật.
- **Tham chiếu trực quan:** [`Best-Practice-Visuals/README.md`](Best-Practice-Visuals/README.md) (`BP-01..BP-12`) · **Kho nhạc:** [`Docs/Resources/Audio/BGM/README.md`](../../../Resources/Audio/BGM/README.md) (`BGM-01..32`).

---

## 1. Thành phần bắt buộc của 1 tập

| # | Thành phần | Quy ước tối thiểu | Tham chiếu |
| :---: | :--- | :--- | :--- |
| 1 | **Hook mở đầu** | Vào thẳng cảnh động (`VF-*`) và nghịch lý/câu hỏi lớn của tập. Không dùng ảnh catalog nền sáng; hạn chế cảnh talking-head quá dài ở đoạn đầu. | `BP-06`, `BP-08` |
| 2 | **`1` Opening Title** | Đặt ngay sau Hook để chốt tựa đề & lời hứa của tập. Chữ đứng yên (`dz=0.0`), có `enter` animation + SFX nhẹ. Đủ thời gian đọc là đạt. | `BP-09` |
| 3 | **`1` câu nhận diện góc nhìn người Việt** | **Chữ ký kênh:** một câu quan sát bình tĩnh, trung lập, đặt góc nhìn nơi người Việt trong cuộc đứng (*đặt ở Hook hoặc đoạn chuyển sang phía Việt Nam*). Viết tự nhiên theo từng tập — không lặp nguyên văn máy móc. | [D-095](../../../Decisions/D-095_amn13-story-begins-where-vietnamese-stood.md), `CH-6` |
| 4 | **`2` CTA** | **CTA 1 (sớm, sau Title):** 1 câu mời ở lại/theo dõi tự nhiên, không pop-up ồn.<br>**CTA 2 (cuối, trên End Screen):** 1 hành động chính gợi ý xem tập tiếp theo *(kèm câu hỏi mở ở Pinned Comment ngoài video)*. | `BP-12` |
| 5 | **Chia chương *(số chương tùy chuyện)*** | Chỉ cần **2 nguyên tắc**: (a) tên chương trên hình **khớp đúng** `Chapters` ở mô tả YouTube; (b) mỗi đầu chương có **1 màn mở chương** (`CHAPTER n` + tựa chương + SFX chuyển, nền tối hoặc `VF-*` làm tối, `dz=0.0`). | `BP-08` |
| 6 | **Nguồn & End Screen tách riêng** | **Selected Sources:** 1 khung sạch, dễ đọc, đứng riêng.<br>**`1` Native End Screen:** để trống vùng phải (`x > 640`) cho thẻ video và avatar YouTube Studio. | `BP-12` |

## 2. Nhịp hình & âm thanh xuyên suốt mỗi chương
- **Hình ảnh:** ưu tiên phim lưu trữ `VF-*` thật (đã kiểm contact sheet trước khi xếp timeline); bản đồ dùng `Natural Earth ne_50m` (`BP-10`, `D-147`); ảnh tĩnh chân dung/hồ sơ dùng khung sạch chuẩn dấu tiếng Việt (`BP-11`); plate/overlay có chữ giữ `dz=0.0`, có `enter` animation và UI SFX đi kèm.
- **Âm thanh:** ánh xạ `BGM` theo cảm xúc từng chương và vùng `[NO-HUMOR ZONE]` (không phủ 1–2 bản tối suốt tập); hướng tới **0 lặp track `BGM`** trong 1 tập; giữ âm nền `VF-*` không thoại nếu sạch; sau mọi lần đổi cut phải đồng bộ lại `SFX` và `overlay`.
- **Phụ đề:** kiểm số cues `.srt` đủ theo kịch bản trước khi xuất bản cuối.
