# Tín hiệu tăng trưởng và thuật toán

**Phiên bản:** 1.0 (2026-11-03) · **Chuyển từ:** [Discover.md](../Discover.md) §7 (số mục giữ như bản cũ để các trích dẫn cũ vẫn tìm được) · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md)

## At a glance
| | |
| :--- | :--- |
| Nội dung | Ba tín hiệu: giữ chân 30 giây đầu (chỉ số Intro), thời lượng xem, quảng cáo giữa video |
| Độ tin | Chỉ số Intro (SRC-56) và mốc 8 phút cho quảng cáo giữa video (SRC-57) là Fact; các ngưỡng phần trăm là Assumption |
| Tiếp theo | Kết luận dùng chung nằm ở sổ phát hiện [Discover §3](../Discover.md) |

---

## 7. Verification — growth mechanics & algorithm signals (G7)

Rà soát 2026-11-03: bản trước ghi ba "cơ chế" là Fact, SRC-7, nhưng trang SRC-7 không nêu các ngưỡng đó. Hiện tại:
1. **Giữ chân 30 giây đầu.** Fact (SRC-56): báo cáo Audience retention có chỉ số "Intro", tỷ lệ khán giả còn xem sau 30 giây đầu; Intro cao có thể nghĩa là nội dung khớp kỳ vọng từ tiêu đề và hình thu nhỏ. Assumption, không có nguồn: ngưỡng 65% và việc "YouTube ngừng phân phối thử nghiệm" nếu dưới ngưỡng đó.
2. **Thời lượng xem trung bình.** Assumption, không có nguồn: mốc 45%–50% "liên tục kích hoạt đề xuất tự nhiên". SRC-7 chỉ nói hệ thống gợi ý nhằm đáp ứng nhu cầu và làm người xem hài lòng, dùng hành vi xem, đánh giá, khảo sát hài lòng và uy tín kênh.
3. **Quảng cáo giữa video.** Fact (SRC-57): video kiếm tiền dài từ 8 phút trở lên có thể bật quảng cáo giữa video. Assumption, không có nguồn: mức tăng RPM "gấp 2 đến 3 lần".

---

