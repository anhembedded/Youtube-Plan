# EPIC-012E — Tìm clip Public Domain hoặc CC0 cho ba shot của storyboard `gulf-of-tonkin-1964` (S06, S07, S24)

**Status:** ✅ Done (2026-11-19)
**Source:** Owner, chat 2026-11-19, khi duyệt storyboard: *"Có video thì lại hay hơn"* (S06), *"Có video thì ok hơn"* (S07), *"Cái hình này hơi nhiều, có tư liệu video k"* (S24), rồi *"OK, mở task đi bạn"*. Dịch: có clip chuyển động thì hay hơn ảnh tĩnh ở ba shot này.
**Risk:** 🟡 — clip có bản quyền hoặc giấy phép chưa rõ; chặn bằng quy tắc: chỉ ghi vào sổ khi đọc được trang giấy phép gốc
**Size:** M — tìm ở nhiều nguồn, mỗi clip cần trang giấy phép; số giờ chưa ước lượng (TODO)
**Epic:** [EPIC-012](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Storyboard [`06_VISUAL_STORYBOARD.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/long/en/06_VISUAL_STORYBOARD.md) §4.6 và §4.7 ghi ba shot chờ clip: S06 (cửa sông Gianh hoặc biển ven bờ ngày nay), S07 (tàu hải quân Mỹ rẽ sóng ban đêm), S24 (pháo hạm khai hỏa ban đêm). Thư mục `clips/` chỉ có hai nhóm clip khác (radar `VA-05d`, họp báo McNamara `VA-40` đến `VA-43`). Ngày 2026-11-19, Wikimedia Commons và senate.gov không kết nối được từ máy này, loc.gov chặn truy cập tự động bằng thử thách chống bot (không vượt qua), nên chưa thể đọc trang giấy phép gốc của nhiều nguồn ([D-144](../../../../Docs/Decisions/D-144_amn13-tonkin-cards-instead-of-unverified-portraits.md)).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa có clip nào cho ba shot | Sổ tư liệu `Image-Rights-List.md` chưa có mục phim ngoài `VA-05d` và `VA-40` đến `VA-43` | D-113, C5 |
| PRB-2 | Không xác minh được giấy phép tại trang gốc từ máy này | Nhiều trang chặn hoặc không kết nối | D-144 |
| PRB-3 | Clip quân sự dễ có giấy phép lẫn lộn (phim tư liệu do tư nhân quay, chỉ bản của chính phủ mới Public Domain) | Chủ sở hữu và ngày công bố khác nhau từng clip | R-9, D-113 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Giấy phép rõ | Mỗi clip có trang giấy phép gốc đọc được, ghi ngày kiểm | PRB-2, PRB-3 |
| CR-2 | Đúng nội dung shot | Clip đúng: tàu hải quân rẽ sóng ban đêm, pháo hạm bắn ban đêm, cửa sông hoặc biển ven bờ Việt Nam | PRB-1 |
| CR-3 | Dùng được | Cùng cỡ với các clip đã có (720×480, như `VA-40`), phim tư liệu những năm 1960 không có cao hơn; một đoạn ≥ 8 giây dùng được; ≤ 50 MiB mỗi file (D-028), file nguồn lớn hơn thì cắt đoạn dùng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. (2026-11-19) Mỗi shot S06, S07, S24 có một ứng viên đã xác minh (tên, link trang gốc, giấy phép nguyên văn, ngày kiểm, độ dài, độ phân giải, dung lượng), hoặc ghi "không tìm thấy" kèm danh sách nguồn đã tìm (trả lời CR-1, CR-2, PRB-1, PRB-2).
- [x] 2. (2026-11-19) Mỗi ứng viên được ghi vào `Image-Rights-List.md` ở trạng thái "chưa tải"; chỉ tải sau khi owner đồng ý (nêu tên file, nguồn, dung lượng) (trả lời PRB-3, CR-1).
- [x] 3. (2026-11-19) Clip đã tải (nếu có) đặt ở `clips/` với mã `VA-nn`, đã cắt đoạn dùng; storyboard cập nhật (cột "Tư liệu nguồn" đổi từ "Asset Spec mới" sang "Asset có sẵn") và trang xem duyệt tạo lại (trả lời CR-3, PRB-1).
- [x] 4. (2026-11-19) Clip có bản quyền hoặc giấy phép chưa rõ không dùng: dừng và hỏi owner với các lựa chọn (trả lời PRB-3, D-113).

## 4. Approach
Nguồn thử theo thứ tự: kho phim của Hải quân và Cục Lưu trữ Quốc gia Mỹ (tác phẩm của chính phủ liên bang), Internet Archive (chỉ phim ghi rõ Public Domain), nguồn CC0 khác. Nếu máy này không đọc được trang giấy phép, nhờ owner mở trang bằng trình duyệt của mình và dán dòng giấy phép. Phía Việt Nam (VNA, VOV) có bản quyền; chỉ owner quyết nhận rủi ro như D-097. Chưa chọn nguồn nào; đây là danh sách để thử, không phải kết luận.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Videos/gulf-of-tonkin-1964/Image-Rights-List.md` | Mục phim mới cho S06, S07, S24 |
| `.../gulf-of-tonkin-1964/clips/` | Các clip đã xác minh và owner đồng ý tải (nếu có) |
| `.../long/06_VISUAL_STORYBOARD.md` và `06_VISUAL_STORYBOARD_review.html` | Đổi tư liệu ba shot; tạo lại trang |

## 6. Verification
Tiêu chí 1: đạt ngày 2026-11-19. S24 có một ứng viên với giấy phép NARA "Undetermined" (xem `Image-Rights-List.md`); S06 và S07 "không tìm thấy" trong các nguồn đã thử, danh sách ở sổ. Tiêu chí 2: đạt (mục "Ứng viên clip" trong sổ). Tiêu chí 3: không có clip nào được tải (owner bỏ clip ở S24, chọn ảnh đẩy chậm ở S06 và S07); storyboard đã cập nhật và trang xem duyệt đã tạo lại. Tiêu chí 4: ứng viên S24 có giấy phép NARA "Undetermined": đã dừng và hỏi owner, owner chọn bỏ.

## Notes (written when done)
2026-11-19: tìm trên Internet Archive (kho FedFlix và usgovfilms) và danh mục NARA. Có một ứng viên cho S24 (phim USS Henderson 1965, pháo 5 inch bắn vào bờ biển Việt Nam, ban ngày; NARA ghi quyền sử dụng "Undetermined") và một phim yếu về tàu khu trục (`Greyhounds of the Sea`, CC0 theo Internet Archive, độ phân giải thấp, chưa xem). Không tìm thấy gì cho S06 (cửa sông Gianh) và S07 (tàu Mỹ ban đêm). Không tải file nào.

Quyết định của owner (2026-11-19): S24 *"Bỏ, dùng chớp pháo"* (nền tối, thẻ chữ, tiếng pháo; hiệu ứng chớp thêm ở PRO-006 mục 4); S06 và S07 *"dùng ảnh đẩy chậm FX-02"* (`VA-54`, `VA-01`). Task đóng: không có clip nào được dùng. Việc còn lại của S07 là khung nhỏ cho clip radar, ở PRO-006.
