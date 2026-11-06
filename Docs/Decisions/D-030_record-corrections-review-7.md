# D-030 — Sửa ghi chép sau kiểm độc lập lần 7: tách phần owner đã duyệt và phần trợ lý đề xuất (D-027, D-028, D-029)

**Scope:** ghi chép của D-027, D-028, D-029 và sổ phê duyệt `Docs/README.md` §3
**Date:** 2026-11-06
**Status:** Accepted. Owner xác nhận bốn điểm ở §2: *"ok"* (chat, 2026-11-06, SRC-201), trả lời danh sách bốn câu hỏi có hoặc không
**Decided by:** Trợ lý, theo kiểm độc lập lần 7 (S-2 §10): ghi chép không được nói owner duyệt điều owner chưa nói.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |
| 🔵 Assistant proposal | trợ lý đề xuất hoặc tự chọn; chờ owner xác nhận nếu là việc của owner |

## 1. Context
Kiểm độc lập lần 7 chỉ ra: dòng phê duyệt của D-028 ghi owner duyệt "trợ lý dựng bản cuối, phụ đề theo SRT owner tạo", trong khi câu trích của owner (SRC-187) chỉ nói lưu video, sửa quy tắc, và owner tự cho phần mềm tạo phụ đề; owner không chọn phương án A (trợ lý dựng). Phụ đề VA-24 thật ra do trợ lý làm, sau câu hỏi của owner (SRC-188). D-029 ghi toàn bộ là quyết định của owner, nhưng con số 48 px, đáy y 1460 là trợ lý chọn sau câu "cân nhắc dời sub xuống luôn". D-027 đổi chữ ghi nguồn mà D-020 (owner duyệt) ghi rõ.

## 2. Ghi lại cho đúng
| Điểm | Owner đã nói | Trợ lý đã làm | Chờ owner |
| :--- | :--- | :--- | :--- |
| Lưu video trong repo, mỗi file dưới 50 MiB | 🟢 "vẫn lưu video, sửa quy tắt đi" (SRC-187) | Sửa CLAUDE.md, thêm kiểm cỡ file | — |
| Trợ lý dựng bản cuối thay người dựng thuê ngoài (thay một phần D-021) | Không nói thẳng; owner đã xem và góp ý bốn bản v1 đến v4 (Results §2) | 🔵 Dựng v1 đến v5 | Có hoặc không |
| Trợ lý làm phụ đề VA-24 từ file giọng | Hỏi "hay tui post voice, để bạn làm phụ đề luôn?" (SRC-188) | 🔵 Làm VA-24 | Có hoặc không |
| Kiểu dựng D-029 | 🟢 "chọn D" (SRC-198); "cân nhắc dời sub xuống luôn" (SRC-199) | 🔵 Chọn số: phụ đề 48 px, đáy y 1460, lấn 200 px vào vùng giao diện | Có hoặc không với hai con số |
| Dòng ghi nguồn ảnh 1918 (D-027) | 🟢 D-020 ghi "Photo: H. Parmentier, 1918" | 🔵 Đổi thành "Source: H. Parmentier, 1918", vì chú thích Fig. 2 và Fig. 167 không ghi người chụp (SRC-172, đã xem cả hai dòng chú thích của Fig. 167 trên bản scan) | Có hoặc không; D-027 sửa §3 của D-020 |

## 3. Ước tính dung lượng (sửa D-028 §3)
Số đo thay ước tính: mỗi bản cuối khoảng 36 MB (đo, v1 đến v4), không phải 15 MB. Loạt 20 video, mỗi video 36 MB bản cuối và khoảng 20 MB mẫu, là khoảng 1,1 GB: vượt mức GitHub khuyên (dưới 1 GB, SRC-186), và lịch sử git giữ mọi bản đã commit. Từ nay chỉ giữ bản cuối mới nhất trong thư mục `final/`; các bản v1 đến v4 bỏ khỏi thư mục (vẫn còn trong lịch sử). Owner quyết trước loạt thử: giảm bitrate, bỏ mẫu của video đã đăng, hay lưu video ngoài repo.

## 4. Consequences
- Sổ phê duyệt `Docs/README.md` §3 sửa dòng của D-028; nhật ký quyết định ghi D-030.
- Ảnh hưởng (mã): C7, D-020, D-021, D-027, D-028, D-029.
