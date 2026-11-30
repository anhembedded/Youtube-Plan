# Bể Đề tài & Ý tưởng Video (Topic Pool — `QG-0`)

- **Mã ngách:** `AMN-14` (`ConMeoBietBoi` / *Everything Explained*)
- **Ngày cập nhật:** 2026-11-27 *(cập nhật 2 chế độ biên tập & Cụm 3 cấp linh hoạt theo [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md))*

Bể chứa các đề tài thuộc 2 trụ cột mũi nhọn khởi động (**`PIL-01` Công nghệ & Hệ thống số** và **`PIL-02` Kỹ thuật & Thế giới vật lý**) trước khi qua cổng `QG-0` (*Topic Qualification*, xem [01_EDITORIAL_RULES.md §3.2 & §4](../rules/01_EDITORIAL_RULES.md#32-hai-chế-độ-biên-tập--chiến-lược-cụm-nội-dung-d-170--know--understand--apply)).

---

> Triết lý hiện hành: Discovery-first theo [rules/01 §1b](../rules/01_EDITORIAL_RULES.md#1b-discovery-first-storytelling-philosophy-d-192). Các tên cơ chế bên dưới là đề tài nghiên cứu, chưa là thứ tự kể hay hook đã kiểm chứng.

## 1. Danh sách Đề tài theo Hai Chế độ Biên tập (`D-170`)

*(Chú thích: **Chế độ A** = Cụm Thực hành `KNOW → UNDERSTAND → APPLY` khi chủ đề gắn quyết định sử dụng đời thực; **Chế độ B** = Giải mã Cơ chế / Hiện tượng thuần `Curiosity / Mechanism-First`, không ép tách 3 cấp hay `Action-First`.)*

| Mã đề tài | Trụ cột / Chế độ & Định dạng | Câu hỏi trung tâm (mức lớp 9 hiểu được) | Nguồn cấp 1–3 dự kiến | Hình ảnh chính (`Mức B`) | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :---: |
| `TOPIC-01` | `PIL-02` · **Chế độ B** (`FMT-A/B`) | **Tại sao bình gas rò rỉ trong bếp kín có thể thổi bay cả căn nhà dù ngọn lửa ban đầu rất nhỏ?** (Cơ chế tích tụ nồng độ LEL–UEL & sóng áp suất) | Tài liệu an toàn LPG, NFPA / datasheet propane-butane, kết luận kỹ thuật công khai | Sơ đồ động `PRO-007` (tỷ lệ khí-không khí, giãn nở nhiệt) + mô hình an toàn | 🟡 Ứng viên thử (`QG-0` chờ chấm) |
| `TOPIC-02` | `PIL-01` · **Chế độ B** (`FMT-B/C`) | **Một đoạn tin nhắn "mã hóa đầu cuối" thực chất khóa và mở bằng cách nào mà máy chủ ở giữa không đọc lén được?** | Tài liệu kỹ thuật Signal / X3DH / TLS RFC | Sơ đồ động trao đổi khóa công khai–bí mật + ẩn dụ ổ khóa lớp 9 | 🟡 Ứng viên thử (`QG-0` chờ chấm) |
| `TOPIC-03` | `PIL-02` · **Chế độ B** (`FMT-C`) | **Khi bạn gảy dây đàn guitar, âm thanh biến thành tín hiệu số trên điện thoại và loa phát lại như thế nào?** *(Chạm trực tiếp góc Cơ điện tử + Guitar)* | Tài liệu vật lý sóng đứng, ADC/DAC, Nyquist, cảm biến điện từ / piezo | Quay tay + đàn guitar thật + mạch thu/oscilloscope + sơ đồ sóng `PRO-007` | 🟡 Ứng viên thử (`QG-0` chờ chấm) |
| `TOPIC-04` | `PIL-01` · **Chế độ A/B** (`FMT-B`, có thể tách cụm Pin) | **Bên trong cục pin Lithium-ion thực sự chuyển electron thế nào, và điều gì xảy ra bên trong ngay trước khi pin phồng hoặc cháy?** *(Có thể mở rộng thành Cụm A: dùng pin đúng cách → hóa học Li-ion → từng dòng máy)* | Tài liệu kỹ thuật cell Li-ion, cơ chế thermal runaway (NREL/UL) | Sơ đồ động lớp cực + quay thực tế mạch BMS/pin an toàn | ⚪ Ý tưởng |
| `TOPIC-05` | `PIL-01` · **Chế độ B** (`FMT-A/B`) | **Con chip nhỏ xíu trong thẻ từ hay điện thoại giao tiếp không dây không cần pin bên trong thẻ bằng cách nào?** (RFID/NFC) | Chuẩn ISO/IEC 14443, tài liệu cảm ứng điện từ | Quay tay thẻ/mạch đọc + sơ đồ cuộn dây cộng hưởng `PRO-007` | ⚪ Ý tưởng |
| `TOPIC-06` | `PIL-02` · **Chế độ B** (`FMT-A/B`, *trend: GTA 6*) | **Game thế giới mở làm cách nào để chiếc xe ảo có cảm giác "nặng", bám đường và nhún giảm chấn giống xe thật?** *(Khám phá cơ chế trọng tâm, ma sát lốp, hệ thống treo)* | Tài liệu vật lý xe / mô hình lốp & hệ thống treo trong mô phỏng (`SRC-481`) | Sơ đồ động `PRO-007` (lực, trọng tâm, giảm chấn) + ví dụ mô phỏng; không dùng clip/ảnh game `Mức C` | 🟡 Ứng viên thử (`QG-0` chờ chấm) |
| `TOPIC-07` | `PIL-02` · **Chế độ B** (`FMT-B/C`, *trend: GTA 6*) | **Máy bay trong phần mềm mô phỏng lực nâng, điều khiển bay và hư hỏng khí động học ra sao?** | Tài liệu khí động học & mô hình bay 6-DOF (`SRC-481`) | Sơ đồ vector lực nâng/kéo/lực đẩy `PRO-007` + mô hình cánh đơn giản | ⚪ Ý tưởng |
| `TOPIC-08` | `PIL-01` · **Chế độ B** (`FMT-B/C`, *trend: GTA 6*) | **NPC trong thế giới mở ra quyết định thế nào để trông như có trí thông minh?** (State Machine, Behavior Tree, Perception) | Tài liệu AI game & hệ thống điều khiển hành vi công khai (`SRC-481`) | Sơ đồ State Machine / Behavior Tree động `PRO-007` | ⚪ Ý tưởng |
| `TOPIC-09` | `PIL-02` · **Chế độ A — Cụm 3 Cấp (`KNOW → UNDERSTAND → APPLY`)** | **Cụm Xe máy mới mua (Chạy rô-đai & Chăm sóc ban đầu):**<br>• **Cấp 1 (`KNOW` · Pilot 01):** *Xe máy mới mua cần làm gì?* (nguyên lý tầng cao, lợi ích, rủi ro, nhận thức đúng, tách động cơ/lốp/phanh)<br>• **Cấp 2 (`UNDERSTAND`):** *Điều gì xảy ra bên trong động cơ khi chạy rô-đai?* (`piston`, `xéc-măng`, `crosshatch`, `plateau`, ma sát–nhiệt)<br>• **Cấp 3 (`APPLY`):** Video dài `16:9` độc lập `~4–5 phút` theo dung lượng tài liệu cho **từng mẫu xe cụ thể** tại VN (*Honda Vision, Honda Wave Alpha, Yamaha Sirius, Honda Future*... chọn theo cầu & Search VN; so sánh hãng là tùy chọn)<br>• **Shorts (`9:16`):** Định dạng phân phối cắt/chuyển thể từ bất kỳ cấp nào (`1/2/3`), giá trị độc lập | HDSD chính hãng từng mẫu/đời VN (`Honda`, `Yamaha VN`, `VinFast`), `FAA`, `MAHLE`, `Michelin` (khóa biên giới nguồn chặt trong `02_SOURCE_DOSSIER.md`) | Sơ đồ `PRO-007` dùng chung + ảnh FAA Public Domain (`VA-01..02`) + quay Hybrid xe/HDSD của owner | 🟡 Đang làm lại **Pilot 01 Cấp 1 (`VID-01`)** tại [chay-ro-dai-xe-moi-2026](../Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md); Cấp 2 & 3 là roadmap sau Pilot 01 (`D-170`) |

---

## 2. Cổng Sàng lọc Đề tài (`QG-0` Topic Qualification)
Mỗi đề tài muốn mở thư mục video phải có `Topic Brief` đạt đủ:
- [ ] Thuộc `PIL-01` hoặc `PIL-02` trong giai đoạn khởi động (`D-157`, `Q-035`) và tuân thủ 9 Lằn ranh đỏ (`00_PROJECT_CONSTITUTION.md`).
- [ ] Xác định rõ **Chế độ biên tập (`Chế độ A Cụm 3 cấp` hoặc `Chế độ B Cơ chế thuần`)** theo bản chất đề tài (`D-170`), không gò ép công thức cứng.
- [ ] Đạt 5 tiêu chí (`Relevance`, `Mechanism`, **`Evidence` cổng cứng**, `Visual Potential`, `Learning Value`), trong đó `Evidence` có nguồn cấp 1–3 xác minh được (`02_EVIDENCE_RULES.md`).
- [ ] Minh họa được 100% bằng sơ đồ tự dựng (`PRO-007`) + quay Hybrid của owner (`Mức B`), không lệ thuộc clip tin tức có bản quyền (`C1`).
- [ ] Vẽ được mô hình cơ chế mức người trẻ lớp 9 hiểu được trước khi viết kịch bản (`01_EDITORIAL_RULES.md` §5).

D-192: trong Topic Brief hiện có, nêu quan sát/câu hỏi khiến đáng khám phá và đích hiểu biết; không lấy danh sách thành phần làm dàn bài mặc định. Giữ năm tiêu chí và Evidence cổng cứng, không thêm quota twist/joke.
