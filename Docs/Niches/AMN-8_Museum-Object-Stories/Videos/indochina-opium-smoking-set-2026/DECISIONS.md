# Sổ Quyết định Nội bộ Video (Video Decision Log)

- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25

Tập hợp các quyết định sáng tạo, lựa chọn kỹ thuật và thỏa hiệp biên tập phát sinh trong quá trình sản xuất tập phim này.

---

## Danh mục Quyết định

| Mã Quyết định | Ngày | Khâu công việc | Vấn đề / Lựa chọn | Quyết định cuối cùng | Lý do & Đánh đổi (Trade-off) | Người quyết định |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `VD-01` | 2026-11-25 | Tầng 0–1: Chọn đề tài & định dạng | Chọn ứng viên `VN-18` (Bộ Bàn đèn thuốc phiện, Bảo tàng Lịch sử Quốc gia `LSb.38536`) và định dạng ưu tiên | Làm **Short tiếng Việt (`short/vi`) cho TikTok trước** theo [D-048](../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md); xếp loại `SHORT-ONLY` | Khai thác kho ảnh `CC0` rất mạnh (`SRC-476` + bộ ảnh màu Léon Busy `1914–1917`); đánh đổi: chấp nhận và chủ động giảm rủi ro bộ lọc nội dung chất kích thích bằng góc tiếp cận lịch sử tài chính | The owner (chốt đề tài & nền tảng) |
| `VD-02` | 2026-11-25 | Tầng 1: Biên tập (`QG-1`) | Chọn lăng kính kể chuyện và cách đóng gói tiêu đề/hook để vừa đạt sức hút vừa tránh bộ lọc tự động | Chọn **Phương án B (Giải phẫu hiện vật → Cơ chế ngân sách thuộc địa *Régie de l'opium*)**; không giật từ khóa `"Thuốc phiện"` ở đầu tiêu đề và cắt mọi mô tả thao tác hút | Đúng chuẩn *Object-First Anchor* (`CH-6`), giữ giọng sử học khách quan (`CH-16`), tránh sa vào tệ nạn cảm tính (`[RED-03]`, `[RED-06]`); đánh đổi: Tầng 2 phải kiểm tra nguồn sử học kinh tế Đông Dương chuẩn xác từng con số | Biên tập viên (quyền chọn góc trong `AMN-8`) |
| `VD-03` | 2026-11-25 | Tầng 3: Đạo diễn (`HG-1`) | Điều chỉnh giọng kể riêng cho tập TikTok VN này so với giọng ấm áp mặc định (`CH-8`) | Áp dụng giọng **sắc lạnh, có chút ngạo nghễ tác giả, biết mỉa mai – khiêu khích vào những điểm hay né tránh và tạo dư âm ám ảnh, nhưng không cố biến mọi câu thành danh ngôn** (ngoại lệ cho riêng `short/vi` TikTok) | Hợp thị hiếu TikTok VN và sức nặng nghịch lý ngân sách của `LSb.38536`; **ràng buộc cứng:** mọi câu mỉa mai chỉ được dựng từ sự đối lập của dữ kiện `F/I` đã kiểm chứng (`CH-16`), không thêm dữ kiện ngoài nguồn, không bịa tâm lý (`[RED-03]`) và không kích động thù hằn gây bóp reach | The owner (chỉ đạo ngày 2026-11-25) |
| `VD-04` | 2026-11-25 | Tầng 5: Kịch bản & Giọng đọc (`QG-5`) | Chọn giữa 2 mở đầu (`1A` vs `1B`) và phương thức tạo giọng (`AI` vs `Owner tự thu`) | Chốt **Mở đầu `1B`** (*"Người ta hay né món này khi nhắc về lịch sử..."*) và **Giọng đọc AI** (`ElevenLabs eleven_v3 / eleven_v4` theo [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md), [D-048](../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md)) | Đúng chủ ý văn phong đối diện trực diện (`VD-03`) và giữ quy trình tạo giọng AI nhanh gọn; **đánh đổi cần theo dõi:** câu thứ hai ở `B01` nhắc sớm cụm *"ống thuốc phiện"* tại giây `~4–6 s` nên phải siết chặt rào chắn hình ảnh sạch (`0` ảnh thao tác hút) và gắn nhãn khai báo AI đầy đủ trên `end-card` + TikTok (`CH-5`, `CH-9`) | The owner (`"mớ đầu tui chọn B1. -> Giọng AI gen"`, 2026-11-25) |
