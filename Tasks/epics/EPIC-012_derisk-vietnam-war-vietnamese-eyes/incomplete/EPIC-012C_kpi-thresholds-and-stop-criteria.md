# EPIC-012C — Ngưỡng KPI và tiêu chí dừng cho AMN-13 (đề xuất để owner duyệt)

**Status:** 🟡 In progress — bản nháp đề xuất, chờ owner chọn
**Source:** Owner, 2026-11-14: *"Nháp KPI 012C"* (chat); yêu cầu của [EPIC-012](../README.md) mục 2: ngưỡng KPI và tiêu chí dừng owner duyệt trước video đầu
**Risk:** 🟡 — Đặt ngưỡng không có số đo nền dễ thành con số tự đặt (A26, KPI-1)
**Size:** S
**Epic:** [EPIC-012](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-012A (xong phần nguồn hình); không cần EPIC-012B xong

---

## 1. Context and problem
Với AMN-13 video dài là nội dung chính, Shorts để thử chủ đề và kéo người xem ([D-088](../../../../Docs/Decisions/D-088_amn13-start-shorts-long-form-main.md)). Từ 2027-02-01 kênh mới cần 1.000 người theo dõi cộng 8.000 giờ xem hợp lệ trong 365 ngày (chỉ video dài tính), hoặc 20 triệu lượt xem Shorts hợp lệ trong 90 ngày (SRC-340, Q-024). Khung KPI chung ([Validation-Strategy §4](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)) được viết cho loạt Shorts và ghi rõ: ngưỡng chính thức đặt từ số đo nền của video thử, không từ con số ví dụ. Chưa có video nào của AMN-13, nên mọi ngưỡng dưới đây là ví dụ (e.g.) hoặc **Unknown**, không phải mục tiêu.

## 2. Evaluation criteria
[Validation-Strategy](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md) §4 và §5; D-088; A26, A28; C3 (14 giờ mỗi tuần).

## 3. Acceptance criteria
- [ ] 1. Owner chọn một phương án ở mục 4.3 (cách đọc kết quả video thử đầu) và một phương án ở mục 4.4 (tiêu chí dừng), ghi lời của owner (A26, AC6, C7).
- [ ] 2. Ngưỡng bằng số được đặt sau khi có số đo nền của video dài đầu tiên (EPIC-012D), không trước (A26, A28, KPI-1).
- [ ] 3. Tiêu chí dừng có thời hạn và điều kiện; owner duyệt trước khi đăng video đầu (R-35, C3, AC6).

## 4. Approach (đề xuất)

### 4.1 Phép tính cho đường 8.000 giờ (số học, không phải dự báo)
Giờ xem = lượt xem × thời lượng xem trung bình. 8.000 giờ là 480.000 phút xem (D-088).

| Ví dụ (e.g.) | Thời lượng xem trung bình | Lượt xem video dài cần trong 365 ngày |
| :--- | :-: | :-: |
| Video 10 phút, giữ 40% | 4 phút | 120.000 |
| Video 10 phút, giữ 50% | 5 phút | 96.000 |
| Video 10 phút, giữ 30% | 3 phút | 160.000 |

Với 1.000 người theo dõi: nếu 120.000 lượt xem video dài đến từ khoảng 10 video, mỗi video cần khoảng 12.000 lượt và kênh cần khoảng 8 người theo dõi mới trên 1.000 lượt xem. KPI-3 ví dụ của khung chung (≥ 5 trên 1.000 lượt) sẽ chỉ tới khoảng 600 người ở mức đó, chưa đủ 1.000 (số học, không đo được từ nguồn nào).

### 4.2 Chỉ số đề xuất, đọc theo trung vị của các video dài và theo từng Shorts
| ID | Chỉ số | Lấy ở đâu | Ngưỡng |
| :--- | :--- | :--- | :--- |
| LF-1 | Tỷ lệ nhấp vào lượt hiển thị (CTR) của video dài | Phân tích YouTube Studio | Unknown: đặt sau video đầu |
| LF-2 | Thời lượng xem trung bình và phần trăm được xem | Phân tích YouTube Studio | Unknown: đặt sau video đầu; liên hệ phép tính 4.1 |
| LF-3 | Giữ chân ở 30 giây đầu của video dài | Biểu đồ giữ chân khán giả | Unknown |
| LF-4 | Người theo dõi mới trên 1.000 lượt xem (video dài) | Phân tích YouTube Studio | Đủ để tới 1.000 người theo dõi (phép tính 4.1) |
| LF-5 | Giờ xem hợp lệ tích lũy so với 8.000 giờ | Phân tích YouTube Studio | Chỉ dự báo (KPI-8) |
| SH-1 | KPI-1 đến KPI-4 của Shorts cắt từ video dài | Khung KPI chung | Ví dụ của khung chung; đặt lại sau Shorts đầu tiên |
| W-1 | Giờ làm cho một video dài cộng ba Shorts (nghiên cứu, kịch bản, hình, dựng, kiểm) | Nhật ký giờ (PB-14, A28) | e.g. ≤ 28 giờ, tức khoảng hai tuần làm việc ở C3 |
| A-1 | Nhãn quảng cáo của YouTube Studio trên video thử | YouTube Studio | Giữ quảng cáo đầy đủ (A27) |

### 4.3 Cách đọc video thử đầu (chọn một)
| Phương án | Nội dung | Được | Mất |
| :--- | :--- | :--- | :--- |
| **A (khuyến nghị)** | Đăng video dài kèm ba Shorts; chờ 28 ngày; ghi số đo nền cho LF-1 đến LF-4, SH-1, W-1; đặt ngưỡng bằng số từ đó, owner duyệt rồi mới làm video thứ hai | Ngưỡng có gốc từ số đo thật; không đặt số tự nghĩ | Chậm hơn một vòng trước khi có ngưỡng |
| B | Đặt ngưỡng bằng số ví dụ ngay bây giờ, đọc video đầu theo đó | Có tiêu chí rõ từ đầu | Con số tự đặt, trái với khung chung; dễ đổi kết luận sau khi thấy số |
| C | Làm ba video dài liên tiếp rồi đọc trung vị | Trung vị bớt may rủi hơn một video | Tốn ba lần giờ làm khi A28 chưa đo; trái D-092 (không sản xuất nhiều khi chưa đo) |

### 4.4 Tiêu chí dừng (chọn một)
| Phương án | Điều kiện dừng hoặc đổi | Ghi chú |
| :--- | :--- | :--- |
| **A (khuyến nghị)** | Dừng và quay về owner nếu: (1) giờ làm một video dài cộng Shorts vượt ngưỡng W-1 gấp rưỡi ở hai video liên tiếp, hoặc (2) video đầu bị gỡ quảng cáo hay vi phạm chính sách (A27, R-33), hoặc (3) sau ba video dài, trung vị LF-4 dưới mức cần cho 1.000 người theo dõi theo phép tính 4.1; ngưỡng bằng số của (3) đặt ở bước 4.3 | Khớp quyết định sau một loạt của khung chung; dừng là đề xuất của khung, quyết do owner |
| B | Chỉ dùng thời hạn: dừng nếu sau 90 ngày kể từ video đầu chưa tới ngưỡng cho trước | Đơn giản; chưa có số đo nền để chọn ngưỡng cho trước |
| C | Không đặt tiêu chí dừng ngoài các cổng hiện có | Ít ràng buộc; trái yêu cầu của EPIC-012 mục 2 |

### 4.5 Điều không làm
Không dùng đồng tiền đầu tiên làm bằng chứng sớm (khung chung); không dùng "ngưỡng tốt" của kênh khác; không đặt ngưỡng bằng số trước số đo nền; không tạo kênh hay đăng khi chưa được owner duyệt (EPIC-012 mục 5).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/` | Sau khi owner chọn: mục KPI của ngách (hoặc `Niche.md`) ghi phương án đã chọn và ngưỡng |
| `Docs/Decisions/` | Một decision record nếu owner chọn phương án khác khuyến nghị hoặc đổi tiêu chí dừng |

## 6. Verification
`python3 .github/scripts/check_docs.py`.

## Resume
Cập nhật 2026-11-14 (khuya): đã viết bản nháp đề xuất (phép tính 8.000 giờ, chỉ số LF-1 đến W-1, hai bảng phương án 4.3 và 4.4, mỗi bảng có khuyến nghị A). **Chờ owner chọn phương án**; chưa có số đo nền nên chưa đặt ngưỡng bằng số. Owner, 2026-11-14: *"là được cái video đầu đi rùi tính kế hoạch youtube sau"*: làm video đầu trước, việc chọn phương án 4.3 và 4.4 hoãn tới sau khi có video đầu. **Việc kế:** owner chọn phương án 4.3 và 4.4 (trích lời) khi bắt đầu tính kế hoạch kênh; sau video dài đầu tiên (EPIC-012D) và 28 ngày số liệu, đặt ngưỡng bằng số và duyệt trước video thứ hai.
