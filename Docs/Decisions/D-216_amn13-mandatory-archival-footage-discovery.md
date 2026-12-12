# D-216 — AMN-13: Bắt buộc Tìm kiếm Footage Lịch sử tại Tầng 2 (Riêng cho Ngách AMN-13)

**Scope:** Chỉ áp dụng riêng cho ngách [`AMN-13`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Niche.md) ([`rules/02_EVIDENCE_RULES.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md), [`Channel/Editorial-and-Trust.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md), [`EP-01`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/TRACKING.md)); **không** áp đặt lên quy trình chung của các ngách khác (`Docs/Documentary-System/common/`).
**Date:** `2026-12-12`
**Status:** Accepted (`OWNER DECISION — AMN-13 Archival Footage Discovery`)
**Decided by:** The owner trong chat ngày `2026-12-12` ([`SRC-591`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Sources.md))
**Amends / Extends:** [D-141](D-141_three-process-8-layer-documentary-system.md) *(niche override Layer 2 cho `AMN-13`)*, [D-166](D-166_amn13-cinematic-creative-direction.md), [D-215](D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | Dữ kiện kiểm tra trực tiếp trên hồ sơ và kho `AMN-13` |
| 🟢 Owner decision | Chỉ thị chính thức của Owner trong chat (`SRC-591`) |

---

## 1. Context (Lỗ hổng Phát hiện từ Review 54 Khung EP-01)

1. ✅ Kiểm tra trực tiếp [`02_SOURCE_DOSSIER.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/02_SOURCE_DOSSIER.md) (`v2.0`) và [`assets/MANIFEST.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md) ngày `2026-12-12` cho thấy: kho `EP-01` có `46` tệp ảnh tĩnh (`images/`) và **`0` tệp phim lưu trữ (`assets/clips/`)**.
2. ✅ Quy trình chung `WORKFLOW_02_RESEARCH_AND_EVIDENCE.md` và `QG2-CRIT-5` hiện cho phép `assets/clips/` nhưng không bắt buộc AI tìm kiếm hình ảnh động riêng ở Tầng 2, nên nghiên cứu có thể chỉ gom ảnh tĩnh mà vẫn đạt tiêu chí độ phủ.
3. 🟢 Owner xác định **`AMN-13`** là kênh lịch sử có ngôn ngữ điện ảnh (*không phải kênh infographic tĩnh*): với các chủ đề khí tài, con người, chiến trường và không gian lịch sử, hình ảnh động lưu trữ là nguồn kể chuyện chủ lực; phần định hướng sáng tạo tại Tầng 3–5 cần biết trước đang có đoạn phim quý nào trước khi viết xong lời dẫn rồi mới tìm ảnh minh họa.

---

## 2. Decision (Các Quy định Bắt buộc cho `AMN-13`)

### 2.1. Bắt buộc Tìm kiếm Hình ảnh Động Độc lập ở Tầng 2 (`[RULE-02-FOOTAGE-DISCOVERY]`)
🟢 Mọi tập phim mới (và các đợt mở lại Tầng 2 của `AMN-13`) phải thực hiện **một lượt Archival Footage Discovery độc lập** song song với tìm ảnh tĩnh và tài liệu văn bản:
- Ưu tiên kho lưu trữ gốc và đa chiều lịch sử: **NARA Motion Pictures** (`catalog.archives.gov` / `gov.archives.*` / `gov.dod.dimoc.*` / `William Foulke`), **Library of Congress** (*Vietnam War Films* / *Embassy of South Vietnam*), **Texas Tech Virtual Vietnam Archive** (`vietnam.ttu.edu`), **Wikimedia Commons / DoD / USAF / USMC PD**, và **nhánh tìm kiếm riêng cho tư liệu phía Việt Nam** (Viện Phim Việt Nam, Hãng phim Tài liệu và Khoa học Trung ương, bảo tàng).
- **Cấm suy diễn bản quyền:** Video đăng trên YouTube hoặc tải xuống được không tự động có quyền thương mại; mọi clip phải qua cổng 5 trạng thái (`🟢 CLEARED` / `🟢 CLEARED WITH CONDITIONS` vs. `🔴 PERMISSION REQUIRED` / `🔴 UNVERIFIED` — cần quyết định phê duyệt riêng của Owner).
- **Bảy trường bắt buộc cho mỗi clip ứng viên:** (1) Cơ quan lưu trữ & URL catalogue gốc; (2) Ngày quay gốc, địa điểm & bối cảnh lịch sử; (3) Nội dung hình ảnh đã xem kiểm & giá trị kể chuyện; (4) `In/Out` timecode phù hợp; (5) Vai trò bằng chứng & giới hạn (`T1` gốc / `T2` bối cảnh / `T6` hiện trường ngày nay / `T5/T8` tái hiện); (6) Trạng thái bản quyền & quyền sử dụng thương mại; (7) Chất lượng nguồn & mức sẵn sàng sản xuất.

### 2.2. Bốn Lớp Ngôn ngữ Thị giác & Nguyên tắc Kể chuyện (`No Arbitrary Quota`)
🟢 Xác lập `4` vai trò thị giác bổ trợ nhau cho `AMN-13`:
1. **`01 — Historical Footage` (`T1/T2/T6`):** Cho thấy lịch sử đang diễn ra (con người, phương tiện, chiến trường, không gian).
2. **`02 — Archival Photography` (`T1/T2/T6`):** Dừng lại để quan sát chi tiết người, hiện vật và bằng chứng.
3. **`03 — Historical Editorial UI` (`T4` + UI ImageGen):** Phân loại, đối chiếu, bản đồ và giải thích phát hiện lịch sử.
4. **`04 — CED-01 / Technical Reconstruction` (`T8` trong phạm vi duyệt `D-189` / `Q-044`):** Minh họa bối cảnh khuyết tư liệu trong phạm vi được phép.

- Không thay thế footage lịch sử hợp pháp sẵn có bằng cách làm chuyển động ảnh tĩnh/UI chỉ vì tái sử dụng tiện hơn.
- **Không đặt quota thời lượng footage cứng:** chọn phương tiện hình ảnh theo giá trị kể chuyện, chất lượng và tính toàn vẹn chứng cứ.

### 2.3. Tác động Tức thì lên `EP-01` (`The Weapons of the Vietnam War Explained`)
🟢 Tạm ngừng đánh bóng thêm FX trên pilot `VP-037`; mở lại phần nghiên cứu hình ảnh tại Tầng 2 (`02_SOURCE_DOSSIER.md` + `assets/MANIFEST.md`), ưu tiên tìm footage cho `Opening`, `Armor`, `Heavy Arsenal`, `War in the Sky` (cùng `Infantry`, `Beyond`, `Weapons of Necessity`, `Finale`), trình danh sách clip đã kiểm và đánh giá lại storyboard/kịch bản theo những phát hiện thực sự nâng chất lượng kể chuyện.
