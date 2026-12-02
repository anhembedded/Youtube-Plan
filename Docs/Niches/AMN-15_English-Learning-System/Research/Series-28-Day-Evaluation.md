# Đánh giá thiết kế ứng viên `SL-04` — Series tiếng Anh giao tiếp tự nhiên (28 ngày / MVP 20 cụm)

**Phiên bản:** 0.2 (2026-12-02: sửa lỗi YPP `8` phút vs mid-roll, sửa toán học *Spaced Repetition* bằng MVP `20` cụm + *Learning Coverage Matrix*, khôi phục *Memory Challenge/Quiz*, tách `4` format thay vì 1 khuôn 5 nhịp, bỏ hook *"Đừng nói X"*, tách `4` loại lịch, chuyển thông số thành giả thuyết De-risk) · 0.1 (2026-12-02)
**Trạng thái:** Ứng viên series của `AMN-15` trong `Research/` — **chưa phải toàn bộ định vị ngách**, chưa duyệt sản xuất, chưa mở De-risk ([D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)).

## At a glance
| | |
| :--- | :--- |
| Vai trò trong `AMN-15` | `SL-04` là **một ứng viên series** hướng *Natural English + Learning by Entertainment*, không đồng nhất với toàn bộ `AMN-15`. Nhánh thu hút theo sách giáo khoa THPT (`SL-01`) vẫn giữ để khảo sát độc lập trong `EPIC-036A`. |
| Sửa lỗi YPP & thời lượng | Video dài dưới `8` phút **vẫn tính vào `8.000` giờ xem YPP** ([SRC-340](../../../README.md#7-source-register)); `≥ 8` phút chỉ là điều kiện bật quảng cáo giữa video sau khi đã vào YPP ([SRC-57](../../../README.md#7-source-register)). Thời lượng phục vụ mục tiêu học tập trước: khảo sát cả `3` dải `4–6`, `8–10` và `12–15` phút. |
| Sửa lỗi toán *Spaced Repetition* | Lịch `115` cụm × `3` lần (`345` lượt) chỉ đạt `129/345` (`37%`) ở bản v0.1. Chuyển sang **thiết kế ở cấp độ từng cụm** bằng *Learning Coverage Matrix* (tách `4` mức *Re-exposure / Recognition / Active Recall / Transfer*) và **đề xuất MVP `20` cụm (`12–16` video)** nếu vào De-risk. |
| Đa dạng format & sắc thái | Không khóa 1 khuôn `5` nhịp và không mặc định hook *"Đừng nói X — Người bản xứ nói Y"*. Dùng chung triết lý *Discovery-first* trên `4` format (`Situation`, `Nuance`, `Stories`, `Memory Challenge / Quiz`) — không loại bỏ Quiz vì [SRC-228](../../../README.md#7-source-register) cho phép nếu giá trị giáo dục khác biệt. |
| Tách lịch & kiểm chứng | Tách rõ `Learning Schedule` (`28` ngày cho người học), `Publishing Schedule`, `Review Schedule` và `Discovery Order`. Các thông số nhịp (`2–15s` recall, tốc độ đọc chậm) là **giả thuyết De-risk**, không phải quy chuẩn cứng. |

---

## 1. Sửa diễn giải YPP & định dạng thời lượng
1. **Tách bạch hai điều kiện YouTube:** Ngưỡng YPP mới từ `2027-02-01` là `1.000` người đăng ký + `8.000` giờ xem hợp lệ trong 365 ngày (hoặc `20 triệu` Shorts trong 90 ngày, [SRC-340](../../../README.md#7-source-register)). Mọi video dài công khai (kể cả `4–6` phút) đều cộng giờ xem hợp lệ; ngưỡng `≥ 8` phút chỉ áp dụng để đặt quảng cáo giữa video khi đã bật kiếm tiền ([SRC-57](../../../README.md#7-source-register)).
2. **Nguyên tắc thiết kế:** Thời lượng đi theo mục tiêu học tập và khả năng giữ chân thực tế — video `5` phút giữ người xem `4` phút (`667` giờ/10k view) tạo nhiều giờ xem hơn video `10` phút rớt ở phút `3` (`500` giờ/10k view).
3. **Phạm vi khảo sát ở `EPIC-036A`:** Khảo sát cả `3` dải thời lượng dài (`4–6` phút, `8–10` phút, `12–15` phút) cộng `Shorts` bổ trợ, không khóa cứng một thời lượng từ Discover.

---

## 2. Sửa toán học *Spaced Repetition* & *Learning Coverage Matrix*
Bản `v0.1` yêu cầu `115 × 3 = 345` lượt ôn nhưng sức chứa tối đa của `23` bài + `3` bài ôn chỉ đạt `69 + 60 = 129` lượt (`37%`), lại đánh đồng mọi lần lặp thành một loại và trộn nhịp `N+2 / N+5 / N+11` với `1 → 3 → 8 → 14`. Ngoài ra, [SRC-543](../../../README.md#7-source-register) (*Kim & Webb 2022*) xác nhận nguyên lý học ngắt quãng nói chung, **không** chứng minh một công thức cố định như `N+2, N+5, N+11` là tối ưu.

### 2a. Phân biệt `4` tầng hoạt động học tập
| Hoạt động | Giá trị học tập | Ghi nhận trong ma trận |
| :--- | :--- | :--- |
| **Re-exposure** | Nghe/thấy lại cụm câu trong hội thoại mới | Tiếp xúc thụ động, không tính là *Active Recall* |
| **Recognition** | Nhận ra nghĩa và sắc thái cụm câu trong ngữ cảnh | Hiểu khi nghe/đọc |
| **Active Recall** | Tự nhớ cụm câu từ tình huống trước khi nghe đáp án | Kiểm tra gợi nhớ có chủ đích |
| **Transfer** | Vận dụng cụm câu vào tình huống mới hoặc tự đặt câu | Mức đầu ra cao nhất |

### 2b. Sắp xếp quy mô `MVP 20 cụm` (đề xuất cho De-risk, chưa sản xuất)
Thay vì cam kết `~71–75` video cho `115` cụm ngay, nếu qua Gate 2 chỉ kiểm chứng trên **`MVP 20 cụm`** (`12–16` video):

| Loại video | Bản nháp v0.1 (`115` cụm) | MVP đề xuất cho De-risk (`20` cụm) | Vai trò trong ma trận |
| :--- | :---: | :---: | :--- |
| Video học mới (*Learn*) | `23–24` | `4` (`5` cụm mới/tập) | `Learn` + nhúng `Re-exposure` có chọn lọc |
| Hội thoại / Truyện (*Immerse*) | Chưa rõ cách tính | `2` (`10–15` cụm/tập) | `Re-exposure` & `Recognition` trong ngữ cảnh giải trí |
| Thử thách trí nhớ (*Memory Challenge*) | Bị loại | `2` (`15–20` cụm/tập) | `Active Recall` & `Transfer` độc lập |
| `Shorts` bổ trợ | `48` | `4–8` | Phễu sắc thái & khám phá tự nhiên (`1` cụm/clip) |
| **Tổng cộng** | **`71–75`** | **`12–16`** | Đủ `56–76` lượt phủ sau lần học đầu cho `20` cụm (`~2.8–3.8×/cụm`) |

*Ghi chú công cụ:* Chỉ cần lập một bảng **Learning Coverage Matrix** đơn giản (`Cụm câu | Tập Learn | Tập Immerse | Tập Recall | Tình huống Transfer`) trên Markdown/CSV — chưa xây phần mềm hay `Vocabulary Database`.

---

## 3. Đa dạng `4` format & triết lý *Discovery-first* (thay khuôn 5 nhịp)
Không áp đặt một công thức 5 nhịp cho mọi tập và **không** loại bỏ video kiểm tra (`Quiz / Memory Challenge` vẫn hợp lệ theo [SRC-228](../../../README.md#7-source-register) nếu nội dung tình huống khác biệt thực chất):

| Format | Trọng tâm trải nghiệm | Ví dụ ứng dụng |
| :--- | :--- | :--- |
| **Format A — Learn through a situation** | Khám phá cụm câu qua một tình huống thật (*hiểu lầm, phỏng vấn, đổi hẹn*) | Nghe mộc `I ended up...` → đoán ý → bóc sắc thái → tình huống mới → người học tự nói |
| **Format B — What's the difference?** | So sánh sắc thái & mức độ trang trọng giữa các câu cùng đúng ngữ pháp | *I'm very tired* (trung tính) vs *I'm exhausted* (mạnh) vs *I'm worn out* (thân mật) vs *I'm running on fumes* (giàu hình ảnh) |
| **Format C — English through stories** | Giải trí & *Immerse*: câu chuyện có tình tiết hài/bất ngờ chứa cụm đã học | Người xem hiểu trọn câu chuyện và nhận ra *"À, hóa ra mình hiểu được!"* |
| **Format D — Memory Challenge** | Kiểm tra phản xạ & gợi nhớ độc lập (hấp dẫn cả người chưa xem tập trước) | *"20 tình huống tiếng Anh: Bạn sẽ trả lời thế nào?"* hoặc *"Bạn hiểu bao nhiêu % đoạn hội thoại này?"* |

**Nguyên tắc biên tập cốt lõi:**
1. **Bỏ công thức hook *"Đừng nói X — Người bản xứ nói Y"* làm mặc định:** Không chê các câu đúng ngữ pháp (như *I'm very tired*). Dạy người học **tại sao** chọn cách nói theo sắc thái, mức trang trọng, cảm xúc và mối quan hệ người nói–nghe.
2. **Khoảnh khắc tự khám phá:** Cho người xem tự đoán nghĩa trong tình huống trước khi giải thích (`Scene 1 Nghe đoán → Scene 2 Khám phá → Scene 3 Tình huống mới → Scene 4 Người học tự nói`).

---

## 4. Tách `4` loại lịch & tham số *Active Recall* cần thử nghiệm
Tách biệt hoàn toàn `4` khái niệm để không nhầm kế hoạch học của người dùng với lịch sản xuất của kênh:
- **Learning Schedule:** Lộ trình người học tự dùng thư viện (ví dụ `28` ngày sau khi kho bài đã đủ; người xem đến sau `6` tháng vẫn dùng được).
- **Publishing Schedule:** Nhịp sản xuất và đăng bài của kênh (tùy thuộc công suất `C3`, có thể mất nhiều tuần hơn `28` ngày).
- **Review Schedule:** Nhịp tái xuất hiện theo cụm trong *Learning Coverage Matrix* (`Learn → Immerse → Recall → Transfer`).
- **Discovery Order:** Thứ tự ngẫu nhiên mà thuật toán YouTube đưa người xem vào video — buộc **mọi video** (`Learn`, `Story`, `Quiz`) phải đứng độc lập.

**Tham số *Active Recall* giữ ở mức giả thuyết thử nghiệm (kiểm ở De-risk, không khóa thành luật):**
- Thời gian chờ theo độ khó nhiệm vụ: chọn A/B (`2–3s`), nhớ cụm ngắn (`4–6s`), hoàn thành câu (`5–8s`), đóng vai tự trả lời (`8–15s`); không ép hiện chữ cái đầu ở `1.8s` khiến người học chưa kịp nghĩ, và không mặc định mọi khoảng dừng là lỗi.
- Giọng đọc chậm tự nhiên so với chỉnh tốc độ `85%` phải nghe kiểm âm thanh thực tế để không méo ngữ điệu và nối âm.
- Tỷ lệ phân bổ cụm mới/cũ (`70/30` cũ) là tham số giả định, tinh chỉnh theo *Learning Coverage Matrix*.

---

## 5. Bước tiếp theo (Pre-Gate 2)
1. Trình owner chốt [Q-047](../../../README.md#5-open-question-register): ưu tiên khảo sát **người lớn / sinh viên học lại (`SL-04`)** làm trục chính, vẫn giữ **THPT bám SGK (`SL-01`)** ở phạm vi khảo sát phụ; long-form là chính (không khóa thời lượng theo YPP) + `Shorts` bổ trợ; giọng AI kèm kiểm duyệt ngôn ngữ bắt buộc (*linguistic QA*).
2. Chạy `EPIC-036A` (`4–6` giờ đề xuất) thu thập bằng chứng thị trường cho cả hai nhánh trước khi xét **Gate 2**. Không mở sản xuất hay lập `Vocabulary Database` trước Gate 2.
