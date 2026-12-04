# vidkit — Mục lục thiết kế mô-đun

Mỗi mô-đun một tệp, theo mẫu `.agents/templates/module-design.md`: hợp đồng, sơ đồ Mermaid, phụ thuộc, hành vi, lỗi, kế hoạch test, phủ yêu cầu, bảng chuyển từ mã cũ, điều còn mở, nhật ký rà soát. Quy ước chung ở [CONTRACTS](../CONTRACTS.md); thuật ngữ ở [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). Thiết kế được cập nhật cùng mã (D-075).

## At a glance
- **Việc:** chỉ mục thiết kế mười mô-đun, phiên bản và trạng thái.
- **Không làm:** chép nội dung thiết kế.
- **Giới hạn:** thiết kế viết cùng lúc với mã nên có thể đi trước hoặc sau mã một chút.
- **Xong khi:** đủ mười hàng, mỗi hàng có thiết kế đã qua rà soát cùng mã của nhóm task của nó.
- **Chờ:** owner xem bộ thiết kế ở EPIC-009L.
- **Tiếp theo:** thêm hàng khi mô-đun được thiết kế.

| Mô-đun | Thiết kế | Phiên bản, trạng thái | Task |
| :--- | :--- | :--- | :--- |
| `core` | [core.md](core.md) | v0.4, hai lượt rà soát; đã cài đặt (EPIC-009N) | EPIC-009B, EPIC-009N |
| `scene` | [scene.md](scene.md) | v0.4, một lượt rà soát; đã cài đặt | EPIC-009C, EPIC-009O |
| `fx` | [fx.md](fx.md); danh mục hiệu ứng: [fx/README.md](../fx/README.md) | v0.2, một lượt rà soát; 15 hiệu ứng trong danh mục (14 trong `fx`, `Crossfade` ở `scene`), clip mẫu, ảnh vàng | EPIC-009P |
| `comic` | [comic.md](comic.md) | v0.1 nháp thiết kế (`D-207`, Master-Frame-First & Layer Decomposition, `VK-156..161`), chờ rà soát `EPIC-040B` | EPIC-040A |
| `assets` | [assets.md](assets.md) | v0.1, chưa rà soát độc lập; font, ảnh, sổ tài sản | EPIC-009Q |
| `audio` | [audio.md](audio.md) | v0.2, một lượt rà soát; đọc và ghi SRT, gióng, phụ đề từ giọng, cắt nối giọng, nhạc nền | EPIC-009S |
| `media` | [media.md](media.md) | v0.1, chưa rà soát độc lập; hồ sơ chất lượng và bộ dựng lệnh đã cài | EPIC-009O |
| `render` | [render.md](render.md) | v0.1, chưa rà soát độc lập; dựng khung, đoạn, song song, tiến độ | EPIC-009O |
| `qa` | [qa.md](qa.md) | v0.2, một lượt rà soát; lint (năm quy tắc), kiểm tệp, kiểm video `AU/VI/MO/TX` và tờ ghép (mục 12) | EPIC-009Q, EPIC-009T |
| `niche` | [niche.md](niche.md) | v0.1, chưa rà soát độc lập; năm tình huống mẫu, gói ngách (`pack.json`), chính sách bản đồ, hai ngôn ngữ | EPIC-009V |
| `intent` | [intent.md](intent.md) | v0.1, đã cài đặt (`D-196`, `VK-113`); dịch ý định 3 tầng (`pack`, `registry`, `shots`) thành lớp cấp thấp + `ExpansionReport` | EPIC-035D |
| `timeline` | [timeline.md](timeline.md) | v0.4: đọc, giải giây, khung tỷ lệ, biên dịch đã cài (EPIC-041B, `VK-162..164`, `VK-166`); luật `TL-nn` và bảng ở EPIC-041D, nối `project` ở EPIC-041C (`D-211`, `D-213`) | EPIC-041A, EPIC-041B |
| `project` | [project.md](project.md) | v0.2, một lượt rà soát; gốc ghép nối, các lệnh `video-*`, manifest | EPIC-009U |
