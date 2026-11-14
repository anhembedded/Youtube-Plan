# EPIC-012B — Bản yêu cầu PB và bảng dữ kiện F-nn cho video dài đầu tiên (Vịnh Bắc Bộ 1964)

**Status:** 🟡 In progress
**Source:** Owner, 2026-11-13: *"đọc tiếp nguồn Mỹ rồi lập PB và F-nn đi"* ([D-093](../../../../Docs/Decisions/D-093_amn13-first-topic-gulf-of-tonkin.md))
**Risk:** 🔴 — Kịch bản viết trên dữ kiện chưa chốt làm mất niềm tin (R-33)
**Size:** M
**Epic:** [EPIC-012](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-012A (một phần)

---

## 1. Context and problem
Trước kịch bản phải có bản yêu cầu và bảng dữ kiện: mỗi câu khẳng định có nguồn đã đọc, mức, và chỗ nguồn lệch được nêu cả hai.

## 2. Evaluation criteria
[Discover AMN-13](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Discover.md); D-091 (trung lập, nguồn rõ); document rules 7b.

## 3. Acceptance criteria
- [x] 1. [Pilot-Brief](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Pilot-Brief.md): mỗi PB trả lời ID (R-28 đến R-36, A25 đến A28, C1, C5, C7); bảng phủ R, DS, C5; truy vết O và AC.
- [x] 2. [Facts.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Facts.md): F-01 đến F-22 với nguồn đã đọc, mức và trạng thái (R-33, A25).
- [ ] 3. Các dòng "Chờ" của Facts.md chốt hoặc ghi rõ lý do bỏ: phần kết bài Hanyok, phản bác của Giles, hồ sơ Hải quân, phiếu bỏ phiếu Thượng viện (SRC-377); múi giờ; vị trí Maddox (R-33, A25).
- [x] 4. Owner duyệt bản yêu cầu: *"duyệt bản yêu cầu, chốt các dòng Chờ sau"* (chat, 2026-11-13); các dòng "Chờ" chốt trước khi viết kịch bản (tiêu chí 3).

## 4. Approach
Đọc nguồn gốc trước; hai nguồn độc lập cho dữ kiện lớn; chỗ lệch nêu cả hai.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/` | `Pilot-Brief.md`, `Facts.md` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Sources.md` | SRC-373 đến SRC-378 |

## 6. Verification
`python3 .github/scripts/check_docs.py`.

## Resume
Cập nhật 2026-11-14 (khuya): danh sách ảnh và tài liệu cần owner duyệt: [Image-Rights-List](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Image-Rights-List.md) (ba mục VA-01 đến VA-03 chờ owner kiểm quyền; bốn mục còn lại dùng phương án không cần quyền). đã đọc báo cáo Maddox và Turner Joy ngày 4/8 (SRC-389, 390); sửa F-10 (hơn hai chục ngư lôi là báo cáo sonar Maddox, Turner Joy thấy một vệt), F-24 (khoảng cách tới bờ lệch giữa nguồn), thêm F-31, SC-3 đã sửa; chưa đọc hết nhật ký chiến thuật chi tiết của Turner Joy. kịch bản S1 bản 0.2 dài 1.499 chữ ≈ 9:59 (owner: dài hơn 10 phút cũng được, sợ quá ngắn), thêm cảnh từ SRC-383 đến 388; ba Shorts vẫn là đoạn cắt từ video dài (D-088). Trước đó (chiều): owner đã tải ba file vào `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Evidence/`; đã đọc và ghi SRC-379 (mục lục NSA), SRC-380 (hồ sơ Hải quân sau 4/8), SRC-381 (bản trả lời của Hanyok, **không phải bài của Giles**); thêm F-25 đến F-30; SC-4 có câu về Giles ở mức tối thiểu (chỉ nói có bài phản bác và có trả lời, không nêu lập luận). **Bài của Giles đã đọc (SRC-382, 2026-11-14): ông không bác kết luận "không có tấn công", chỉ bác việc xử lý sai; F-25 và SC-4 đã sửa theo đó (câu bản trước hiểu sai).** **Đã chốt thêm 2026-11-14 (cuối):** F-18 (số liệu Mỹ ước tính, SRC-385 đến 387) và F-22 (Hạ viện 416-0, Thượng viện 88-2, SRC-388). **Đã chốt từ hồ sơ Hải quân (2026-11-14):** F-07 và F-08 (SRC-383, 384: máy bay hỏng hạ cánh an toàn ở Đà Nẵng, hồ sơ Mỹ không ghi máy bay mất ngày 2/8, phía Việt nói bắn rơi: Lệch, nêu cả hai). **Vẫn Chờ:** số phi công chết ngày 5/8 và tên phi công thứ hai (F-18), rà lại cả kịch bản; owner nghe kịch bản và trả lời PB-19. Ghi chú cũ (2026-11-13): Xong: bản yêu cầu (15 PB) và bảng dữ kiện (22 dòng) bản 0.1. **Đã chốt thêm (2026-11-13):** F-01 (vị trí Maddox, không có khoảng cách chính xác ngày 2/8), F-03 (múi giờ G = Zulu +7; dùng giờ khớp nhau), F-06 (không dùng tên thuyền trưởng 336), F-14 (kết luận Hanyok đọc nguyên văn), F-17. **Còn Chờ:** phản bác của Giles (403), hồ sơ Hải quân Mỹ (503), số liệu Pierce Arrow phía Mỹ (F-18), tuyên bố máy bay (F-07, F-08, F-19), số phiếu (F-22) (SRC-377). **Kịch bản nháp theo cảnh 0.1 đã viết (2026-11-14), [S1](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/S1_gulf-of-tonkin-script.md): khoảng 6:48 lời dẫn, ba Shorts nháp; SC-4 đã có câu Giles tối thiểu; owner nghe thử.** **Đã duyệt bản yêu cầu (2026-11-13).** Thử lại 2026-11-13: Senate.gov (trang 404, trang số phiếu bị từ chối), history.house.gov (không có mục Vịnh Bắc Bộ), NHHC (503), FRUS (404): chưa có số phiếu và số liệu 5/8 từ nguồn Mỹ chính thức. **Việc kế:** thử lại các trang đó sau; hoặc owner tải về bản PDF của bài Hanyok và phản bác của Giles bằng trình duyệt và bỏ vào `Docs/Evidence/`; chốt F-03, F-06, F-14, F-18, F-22; owner duyệt bản yêu cầu; rồi mới viết kịch bản.


Cập nhật 2026-11-14 (tối): tìm được hai ảnh ứng viên trên trang NHHC cho VA-01 (NH 97908, Maddox 21/3/1964) và VA-02 (USN 711524, chụp từ Maddox 2/8/1964), kèm chính sách ảnh chính phủ của NHHC (SRC-391, SRC-392); chưa lưu file vào kho vì tải bằng dòng lệnh bị 404 và không vượt chặn. **Việc kế:** owner xem hai ảnh, nói "duyệt" hay "không dùng"; nếu duyệt, owner lưu ảnh từ trang NHHC vào `Review-Images/`; VA-03 (Nghị quyết, NARA) còn chưa kiểm. Owner chọn làm video đầu trước, kế hoạch YouTube (012C) sau.

Cập nhật 2026-11-14 (tối, sau): owner duyệt VA-01 và VA-02 (*"Duyệt cả hai"*). **Việc kế:** owner lưu hai ảnh vào `Review-Images/`; VA-03 chưa kiểm.

Cập nhật 2026-11-14 (đêm): owner đưa bản kịch bản kể từ phía Việt Nam (*"đúng phương châm của kênh hơn"*); đã đối chiếu từng câu với Facts.md và hồ sơ, ghi thành S1 bản 0.3 (1.600 chữ ≈ 10:40, có SC-6): sửa Herrick là chỉ huy nhóm đặc nhiệm, lời khai Turner Joy không gán nghề và không "vanished", bỏ "over the next hour", bỏ "on radio watch" và "within months" (không có nguồn), giữ vế Hanyok không thấy bằng chứng bị ép, bỏ kết luận về đêm 4/8 ở cuối và sửa câu McNamara (AP trích "we"). Danh sách ảnh 0.3 thêm VA-08 (hình phía Việt Nam, chưa có). **Việc kế:** owner nghe thử (PB-19), chọn cách có hình phía Việt Nam (VA-08), lưu VA-01 và VA-02.

Cập nhật 2026-11-14 (đêm, sau nữa): owner dán bản nhận xét S-1 ("chưa kể qua mắt người Việt") và nói cập nhật quy tắc ngách (*"xem xem rule của ngách có khác gì thì cập nhật lại nhé"*). Đã ghi [D-095](../../../../Docs/Decisions/D-095_amn13-story-begins-where-vietnamese-stood.md): Niche.md 0.2, Pilot-Brief 0.4 (PB-20, nối PB-13 và PB-16). S-1 0.3 chưa đạt PB-20 (mức 2; cảnh phía Mỹ SC-3 và SC-4 là 44% lời dẫn). **Việc kế:** owner duyệt hướng viết lại S-1 theo PB-20 (đưa Bột và Cát lên sớm, rút SC-3, nối SC-4 về Việt Nam); muốn có nhân vật Việt thật thì cần thêm lời kể trực tiếp (owner phỏng vấn).

Cập nhật 2026-11-14 (khuya): owner nói "lại S-1"; đã viết lại S-1 bản 0.4 theo PB-20 (1.572 chữ ≈ 10:28; cảnh phía Mỹ 33%, bản 0.3 là 44%; Hùng và Cát ở SC-1; thêm điều phía Việt kể về 2/8 và 5/8; bỏ thư Johnson và số ngư lôi khỏi lời dẫn). Facts.md thêm F-32 đến F-35, bổ sung F-20. **Việc kế:** owner nghe thử (PB-19, PB-20), quyết ba điểm ở mục 4 của S-1 (thứ tự phóng lôi, câu VOV "pretext", hình phía Việt VA-08); lưu VA-01 và VA-02.

Cập nhật 2026-11-14 (khuya, sau): owner giữ câu VOV 2025 "pretext" ở SC-4 (*"Giữ"*). Còn chờ owner: thứ tự phóng lôi (một bài báo), hình phía Việt VA-08, nghe thử PB-19 và PB-20, lưu VA-01 và VA-02.

Cập nhật 2026-11-14 (khuya, sau nữa): owner giữ thứ tự phóng lôi 339, 336, 333 (*"Giữ thứ tự"*); thẻ nguồn ghi Nhân Dân 2004. Còn chờ owner: hình phía Việt VA-08, nghe thử PB-19 và PB-20, lưu VA-01 và VA-02.

Cập nhật 2026-11-14 (khuya, cuối): owner chọn bản đồ vidkit và thẻ chữ cho hình phía Việt Nam (VA-08, *"Bản đồ + thẻ chữ"*). Còn chờ owner: nghe thử PB-19 và PB-20; lưu VA-01 và VA-02; VA-03 (Nghị quyết) mặc định thẻ chữ. **Việc kế sau nghe thử:** chốt kịch bản, rồi bản tiếng Việt (adapt) và giọng AI (cần owner duyệt công cụ).

Cập nhật 2026-11-14 (khuya, cuối nữa): owner tải cả trang NHHC "Maddox III (DD-731)"; đã lấy từ đó hai ảnh đã duyệt VA-01 và VA-02 lưu ở `Review-Images/` (409 KB và 1,0 MB, dưới 50 MiB). Bản trang tải về (html và thư mục tệp, 5 MB, gồm tập lệnh và css) để ngoài kho. Còn chờ owner: nghe thử PB-19 và PB-20.

Cập nhật 2026-11-14 (khuya, cuối cùng): owner nói "gen tất cả phân cảnh, đủ thì tui làm voice sau". Đã làm [Voice-Text.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Voice-Text.md) (lời đọc sáu cảnh, trích từ S1 0.4, 1.572 chữ). **Chưa dựng được hình** vì ba việc chặn: (1) hướng khung hình video dài (ngang 1920x1080 hay dọc 1080x1920): công cụ vẽ bản đồ `maps.py` chỉ dựng khung dọc 1080x1920, khung ngang cần mã mới qua `develop-vidkit`; (2) ngách chưa có `pack.json` và chưa có hồ sơ kênh `Channel/` (thẻ cuối, dòng nguồn, kiểu phụ đề); (3) quy trình `produce-video` đòi kịch bản qua rà soát và owner nghe thử trước khi dựng, và kit lấy độ dài cảnh từ giọng nên chỉ dựng và kiểm khung sau khi có giọng. **Việc kế:** owner chọn hướng khung hình; rồi mình tạo `pack.json`, `video-new`, vẽ bản đồ và màn hình radar, viết `scenes.json`, gửi ảnh phương án từng cảnh để owner chọn (use-vidkit bước 7) trước khi có giọng.

Cập nhật 2026-11-14 (khuya, rất cuối): owner chọn khung ngang ([D-096](../../../../Docs/Decisions/D-096_amn13-long-video-landscape.md)). Đã làm: `maps.py` có khóa `size` (mặc định vẫn dọc); vẽ ba bản đồ ngang (VA-04a đến c, tọa độ ở SRC-393) và bốn hình tự vẽ (radar, hai bản dịch, dải liên lạc, nền); hai ảnh Hải quân chuyển sang `images/`; bảng phân cảnh `Storyboard-0.1.jpg`; `pack.json` của ngách (bản đề xuất). **Chưa làm:** `video-new` và `scenes.json` (kit đọc kịch bản dạng bảng, cần bản kịch bản dạng kit sau khi chốt chữ, và độ dài cảnh lấy từ giọng); thẻ chữ và hiệu ứng chuyển động. **Việc kế:** owner xem bảng phân cảnh và `pack.json`; chốt kịch bản rồi thu giọng từng cảnh.

Cập nhật 2026-11-14 (đêm muộn): owner nói cần thêm hình và tìm cả web Việt Nam, không sợ bản quyền. Đã tìm ứng viên: 12 ảnh Mỹ phạm vi công cộng và 5 ảnh Việt ([Image-Candidates.html](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Image-Candidates.html)); chưa tải ảnh nào. **Phát hiện lớn:** lời hồi tưởng của chính Đại tá Nguyễn Xuân Bột về trận 2/8 (Báo Hải quân Việt Nam theo QĐND, 8/7/2024, SRC-395; F-36 đến F-38): đủ để viết lại SC-1 và SC-2 theo mắt người chỉ huy. **Việc kế:** owner duyệt ảnh theo mã U-nn, V-nn; owner quyết có viết lại SC-1 và SC-2 theo lời ông Bột (nếu có thì thu giọng sau); ghi quyết định về rủi ro bản quyền ảnh Việt (D-nnn).

Cập nhật 2026-11-14 (đêm muộn, sau nữa): owner nói "Viết lại"; S-1 lên bản 0.5: SC-1 và SC-2 viết lại theo lời hồi tưởng của Đại tá Bột (F-36 đến F-38, SRC-395), nêu hồ sơ Mỹ cạnh đó; 1.667 chữ ≈ 11:06; cảnh phía Mỹ 31%; Short B viết lại theo ông Bột; Voice-Text 0.2 và Storyboard cập nhật. Giọng nếu đã thu cho SC-1 và SC-2 phải thu lại (chưa thu). **Việc kế:** owner nghe thử (PB-19, PB-20); quyết số trong lời dẫn (sáu số so với giá trị thử năm); duyệt ảnh U-nn, V-nn; rồi thu giọng.

Cập nhật 2026-11-14 (đêm muộn, nữa): owner nói lấy luôn ảnh tài liệu và video, không sợ bản quyền ([D-097](../../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md)). Đã tải vào `images/`: 15 ảnh Mỹ phạm vi công cộng (VA-10 đến VA-21, VA-24, VA-27, VA-28), bốn tài liệu (VA-22 bản gốc Nghị quyết có chữ ký, VA-23 phiếu kiểm số Thượng viện, VA-25 và VA-26 hai tệp PDF), năm ảnh Việt có bản quyền (VA-30 đến VA-34): 25 MB. Phim: Wikimedia Commons không có phim phạm vi công cộng về vụ này; tìm được phim Lưu trữ Quốc gia "Press conferences on the Gulf of Tonkin incident" (5/8/1964, 23,5 phút, 372 MB, phạm vi công cộng, archive.org/details/111-lc-48220), đang tải về thư mục tạm để cắt đoạn dưới 50 MiB (D-028). Không tải phim từ YouTube (điều khoản YouTube). **Việc kế:** xem phim, chọn và cắt đoạn; owner xem ảnh và chọn cảnh dùng.

Cập nhật 2026-11-14 (đêm muộn, cuối): đã tải phim Lưu trữ Quốc gia 5/8/1964 (buổi họp báo ở Bộ Quốc phòng, bản đồ mục tiêu Pierce Arrow) và cắt bốn đoạn không tiếng vào `clips/` (VA-40 đến VA-43, 29 MB, SRC-398). Chưa có phim sự kiện trên biển (Commons không có); phim phía Việt (VTV) chưa lấy vì nằm trên YouTube. **Việc kế:** owner xem ảnh, tài liệu và đoạn phim, chọn cảnh dùng; nếu owner tự tải được phim VTV về `clips/` thì ghi nguồn rồi dùng.

Cập nhật 2026-11-14 (cuối ngày): owner bỏ phim VTV (*"Bỏ phim VTV đi"*); video đầu dùng ảnh, tài liệu và bốn đoạn phim Lưu trữ Quốc gia. **Việc kế, theo thứ tự:** (1) mình làm Storyboard 0.2 gán ảnh và phim thật vào từng cảnh để owner chọn; (2) owner nghe thử hoặc đọc to S-1 0.5 (PB-19, PB-20) và quyết số trong lời dẫn; (3) rà soát kịch bản bằng một phiên riêng (produce-video bước 4, owner chỉ định người rà); (4) chốt chữ rồi owner thu giọng từng cảnh (`SC-1.mp3` đến `SC-6.mp3`); (5) mình tạo kịch bản dạng kit, `video-new`, `scenes.json` và kiểm khung; (6) bản tiếng Việt sau.

Cập nhật 2026-11-14 (cuối ngày, sau): đã làm [Storyboard-0.2.jpg](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.2.jpg): ảnh, tài liệu và phim thật gán vào sáu cảnh, mỗi chỗ có phương án chính và dự phòng; VA-40 cắt lại bỏ đoạn đen. Chưa dựng chuyển động. **Việc kế:** owner xem bảng, đổi cảnh nào cần; owner nghe thử S-1 0.5 (PB-19, PB-20); rà soát kịch bản; chốt chữ; thu giọng.

Cập nhật 2026-11-14 (cuối ngày, nữa): owner nhờ làm bản tiếng Việt; đã viết [vi/S2_script_vi.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/vi/S2_script_vi.md) bản 0.1 (làm lại từ S-1 0.5, cùng sáu cảnh, cùng F-nn và VA-nn, bảng 20 tên riêng, 2.226 âm tiết ≈ 8 phút 15 giây). Chưa rà soát bằng phiên riêng, chưa nghe giọng. **Việc owner chọn (mục 3a):** cách đọc số hiệu tàu (từng chữ số hay "ba trăm ba mươi ba"), "Ma-đốc" hay "Maddox", chữ "hy sinh" cho "sacrificed". **Việc kế:** owner đọc to hai bản, duyệt; rà soát bằng phiên riêng; thu giọng.

Cập nhật 2026-11-14 (cuối ngày, sau nữa): owner chọn đọc số hiệu tàu từng chữ số ("ba ba ba..."; *"Từng chữ số"*). Còn chờ owner: "Ma-đốc" hay "Maddox", chữ "hy sinh" cho "sacrificed"; đọc to hai bản; số trong lời dẫn tiếng Anh.

Cập nhật 2026-11-14 (cuối ngày, chốt): owner ủy quyền *"tự quyết đi"*. Đã chốt (việc ghi lại, không cần hỏi): tiếng Việt dùng "Ma-đốc" và giữ "hy sinh những chiếc tàu của mình"; số trong lời dẫn tiếng Anh giữ sáu số (giá trị thử năm, chỉnh sau khi owner nghe thử); thứ tự rà soát giữ như cũ. **Việc kế:** owner đọc to hai bản và duyệt (việc của owner, không ủy quyền được); rà soát bằng phiên riêng cần owner chỉ định; rồi thu giọng.

Cập nhật 2026-11-14 (cuối ngày, văn phong): owner sửa tiêu chí ngách thành văn kể lịch sử có chất văn học, kèm chín nguyên tắc "AMN-13 — Narrative Voice" ([D-098](../../../../Docs/Decisions/D-098_amn13-cinematic-historical-prose.md); Niche.md 0.3; Pilot-Brief 0.5 có PB-21). Đã viết lại SC-1 đến SC-3 (Anh 0.6, Việt 0.2) theo đoạn mở mẫu của owner, thêm câu hỏi kết cảnh ở SC-5, tách đoạn SC-4; SC-4 đến SC-6 còn nặng tường thuật, cần vòng hai sau khi owner nghe thử. Voice-Text 0.3. **Giọng nếu đã thu cho SC-1 đến SC-3 phải thu lại** (chưa thu). **Việc kế:** owner đọc to hai bản (PB-19, PB-20, PB-21), quyết viết lại tiếp SC-4 đến SC-6; rà soát; thu giọng.

Cập nhật 2026-11-14 (cuối ngày, viết tiếp): owner nói "Viết tiếp"; đã viết lại SC-4 đến SC-6 theo văn phong mới ở cả hai bản (Anh 0.7: 1749 chữ, Việt 0.3: 2.272 âm tiết); SC-4 mở bằng "một bản tin chặn được, hai cách đọc", SC-6 mở bằng cuộc gặp McNamara và Giáp năm 1995, mỗi cảnh kết bằng một câu gợi hoặc một câu hỏi. Voice-Text 0.4. **Giọng nếu đã thu cho cảnh nào thì phải thu lại** (chưa thu). **Việc kế:** owner đọc to hai bản (PB-19, PB-20, PB-21) và duyệt; rà soát bằng phiên riêng cần owner chỉ định; rồi thu giọng.

Cập nhật 2026-11-14 (cuối ngày, bản văn owner đưa): owner dán một bản tiếng Việt mới và nhờ cập nhật; đã đưa vào [vi/S2_script_vi.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/vi/S2_script_vi.md) bản 0.4 (2.052 âm tiết), giữ nhịp và hình ảnh, sửa các chỗ lệch nguồn hoặc phán xét (mục 8 của tệp). Bản Anh 0.7 chưa theo giọng này. **Việc kế:** owner đọc bản Việt 0.4 và quyết có viết bản Anh theo cùng giọng; rà soát; thu giọng.

Cập nhật 2026-11-14 (cuối ngày, bản Anh owner đưa): đã đưa bản tiếng Anh owner dán vào S-1 bản 0.8 (1768 chữ ≈ 11:47, cảnh phía Mỹ 31%), giữ nhịp và hình ảnh, sửa các chỗ lệch nguồn (S-1 mục 4b: tên Việt có dấu, bỏ phán xét và chi tiết hiện trường không có nguồn, Giles và Hanyok theo nguồn). Hai bản Anh 0.8 và Việt 0.4 nay cùng giọng và cùng dữ kiện. Voice-Text 0.5. **Việc kế:** owner đọc to hai bản và duyệt; rà soát bằng phiên riêng cần owner chỉ định; rồi thu giọng.

Cập nhật 2026-11-15: owner tự sửa lời đọc bản Việt và nhờ kiểm dữ kiện; đã sửa 12 chỗ sai hoặc trái nguồn trên chính bản của owner (vi/S2_script_vi.md bản 0.5, mục 8): "nhanh hơn", phần hồ sơ Mỹ bị thiếu ở SC-2, thứ tự bắn, "không xác tàu, không tù binh", hai bản dịch "hai tàu" và "hai đồng chí", chi tiết ông Cát, câu McNamara. Lỗi "hy sinh" đối "đồng chí" cũng có ở bản Anh (S-1 0.9) và hình VA-05b: đã sửa cả hai. Các chỗ tạm chấp nhận (chi tiết hiện trường nhỏ, nội tâm, "hàng triệu") để nguyên, ghi ở mục 8. **Việc kế:** owner đọc to hai bản và duyệt; đổi chữ số sang chữ khi thu giọng; rà soát; thu giọng.

Cập nhật 2026-11-15: owner đổi tiêu chí viết kịch bản: *"Đừng kể cho khán giả điều đã xảy ra. Hãy đặt họ vào khoảnh khắc mà chưa ai biết điều gì sắp xảy ra"* và bám dữ kiện một phần ([D-099](../../../../Docs/Decisions/D-099_amn13-put-the-audience-in-the-moment.md); Niche.md 0.4; Pilot-Brief 0.6 có PB-22). Đã viết lại cả hai bản: S-1 1.0 (1163 chữ ≈ 7:45) và bản Việt 0.6 (1.485 âm tiết): SC-1 đến SC-5 ở thì hiện tại, SC-6 gom hậu kiến. Voice-Text 0.7. Bản này ngắn hơn mục tiêu 10 phút của brief; cách làm dài thêm mà vẫn trong khoảnh khắc: thêm cảnh nội bộ có nguồn (lời kể trực tiếp của người Việt phỏng vấn) hoặc giảm mục tiêu độ dài. **Việc kế:** owner đọc to hai bản; quyết độ dài; rà soát; thu giọng.
