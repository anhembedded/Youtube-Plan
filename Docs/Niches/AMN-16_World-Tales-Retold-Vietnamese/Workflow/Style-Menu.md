# AMN-16 — Menu chọn kiểu video

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.2 (2026-12-16): bổ sung `CLEAN` vs `EXPRESSIVE_TAGGED`, diễn xuất giọng kể `K1` có biến hóa, Voice Quality Gate & đồng bộ [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md) |
| Trạng thái | Cập nhật từ [Production-Standard](Production-Standard.md) & [`rules/03_STYLE_GUIDE.md`](../rules/03_STYLE_GUIDE.md); `Voice ID` & lựa chọn từng video luôn do Owner duyệt trước khi gen hàng loạt |
| Dùng khi | Mỗi video `AMN-16` chọn một lựa chọn ở mỗi mục dưới đây, ghi vào `03_DIRECTOR_BLUEPRINT.md` (hoặc `Pilot-Brief.md`) trước khi gen giọng hàng loạt và vẽ hình |
| Căn cứ | [D-228](../../../Decisions/D-228_amn16-production-standard.md), [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md), [D-224](../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md), [D-225](../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md), [D-226](../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md), [D-222](../../../Decisions/D-222_amn16-adult-audience.md) |

Cách dùng: đọc mục 1 (kiểu kể) trước, vì nó quyết số giọng, kiểu phụ đề và mức rủi ro; các mục 2 đến 7 chọn tiếp. Cột "Mặc định đề xuất" là đề xuất của trợ lý, không phải quyết định của owner.

## 1. Kiểu kể

| | K1. Lời dẫn trọn | K2. Lời dẫn + thoại nhân vật hư cấu | K3. Lời dẫn + thoại cả người thật |
| :--- | :--- | :--- | :--- |
| Là gì | Một người dẫn kể từ đầu đến cuối; không có thoại trực tiếp | Người dẫn nối truyện; nhân vật trong truyện (Ali Baba, Morgiana, Cassim...) nói trực tiếp. Người thật (Galland, Diyab) chỉ được nhắc trong lời dẫn | Như K2, thêm thoại trực tiếp của người thật (Galland, Diyab) trong khung nguồn gốc |
| Số giọng | 1 | Từ 2 trở lên (người dẫn và từng nhân vật) | Như K2, thêm giọng cho từng người thật |
| Phụ đề | Một dòng, một màu | Mỗi người nói một dòng riêng có tên và màu; karaoke tô từng từ ([Production-Standard §7](Production-Standard.md)) | Như K2 |
| Hình | Không cần hình riêng cho từng người nói | Mỗi cảnh đối thoại cần hình riêng trong tờ ghép (§7.1) | Như K2 |
| Rủi ro dữ kiện | Thấp: mọi câu là lời dẫn, có thể gắn nguồn | Thấp với phần truyện (hư cấu); khung nguồn gốc vẫn là lời dẫn có nguồn | **Cao:** lời nói của người thật là lời bịa, không có nguồn; video hứa nói về nguồn gốc nên người xem dễ tưởng là lời thật (PB-L11 của brief Ali Baba) |
| Khai nội dung AI | Khai hình AI | Khai hình AI; giọng nhân vật hư cấu là giọng tổng hợp | Khai hình AI; giọng AI đóng người thật nói điều họ chưa nói có thể cần khai thêm: chưa kiểm quy định của YouTube (Open question) |
| Rủi ro nhãn trẻ em (R-48) | Thấp nhất | Cao hơn: thoại nhân vật gần phim hoạt hình hơn | Như K2, cộng thêm rủi ro dữ kiện |
| Rủi ro "nội dung lặp lại" (R-49) | Cao hơn: dễ thành đọc lại truyện | Thấp hơn: có cách kể riêng | Thấp hơn |
| Công làm | Ít nhất: ví dụ Aladdin 22 dòng thoại, một giọng ([Voice-Lines](../Videos/aladdin-hanna-diyab-2026/Voice-Lines.md)) | Nhiều hơn: nhiều giọng, nhiều dòng, khóa thời gian từng dòng; chưa đo | Như K2, thêm kiểm từng lời của người thật; chưa đo |
| Hợp khi | Video ngắn dọc **hoặc** video dài kể mạch liền có ít câu thoại ngắn (tối ưu cá tính bạn kể chuyện & tiết kiệm đổi giọng, khi dùng kèm Audio Tags trong `§4`) | Video dài có nhiều cảnh đối thoại qua lại giữa các nhân vật | Chỉ khi ghi rõ trên màn hình "tái hiện, không phải lời thật", hoặc khi lời thoại lấy đúng từ nguồn đã đọc |
| Mặc định đề xuất | **Video ngắn** · **Thử trước trên video dài ít thoại (`K1` diễn xuất)** | **Video dài đối thoại nhiều lượt** | Không đặt làm mặc định |

Chú thích: K3 chỉ nên dùng với lời thoại có trích dẫn từ nguồn, hoặc có dòng "tái hiện" rõ trên màn hình. Nếu không, chuyển phần đó sang lời dẫn (K2).

## 2. Định dạng và độ dài
| Lựa chọn | Mô tả | Nguồn | Ghi chú |
| :--- | :--- | :--- | :--- |
| F1. Shorts dọc 9:16 | **Story Narrative Trailer (hướng mới, độ dài tùy video):** trích 1 cung cao trào dẫn sang Long (`Ali Baba Cassim Trailer v3.0`) · *Lịch sử:* `120–150 s` (`Aladdin` `EPIC-049`) | `Ali Baba short/vi v3.0` | Trailer không spoil kết cục, gắn Related Video sang Long |
| F2. Video dài ngang 16:9 | Khoảng 15 phút | Brief Ali Baba | Ngoài cụm Shorts; đo riêng, không trộn KPI |

## 3. Giọng đọc & Chế độ Diễn xuất (`Single Source` + Audio Tags)
| Lựa chọn | Mô tả | Nguồn | Ghi chú |
| :--- | :--- | :--- | :--- |
| G1. Giọng nhân bản của owner, chạy trên máy | Không tốn credit, không cần khóa API; rút bản sạch từ `§4` qua `strip_voice_tags.py --markdown` | [D-225](../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md) | Chưa có mẫu giọng gốc và giấy phép bằng văn bản |
| G2. Giọng TTS diễn xuất (ví dụ `Eleven v4` + Audio Tags) | Ghi trực tiếp 1 luồng section/subsection tại `§4` kèm Audio Tags trên `T-ID` (`D-212`); dùng `Scratch A/B` vượt **Voice Quality Gate** trước khi Owner chốt gen hàng loạt | [`Voice-Acting-and-Sound-Direction`](../Channel/Voice-Acting-and-Sound-Direction.md) · [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md) | Phải kiểm STT không đọc nhầm tag và không dùng `BANNED_TAGS` |
| G3. Nhiều giọng cho K2, K3 | Mỗi nhân vật một giọng, khóa từng dòng trên timeline | [Production-Standard §7](Production-Standard.md) | Chỉ tách vai khi `K1` diễn xuất không đủ phân biệt nhân vật |

Tốc độ giọng: giữ nhịp đọc tự nhiên của giọng đã được Owner nghe duyệt qua **Voice Quality Gate**; không ép tốc độ giả định (`rules/03 §3`).

## 4. Hình
| Lựa chọn | Mô tả | Nguồn | Ghi chú |
| :--- | :--- | :--- | :--- |
| H1. Tờ ghép `2×4` & *Motion-Comic* (`HERO` + `ACTING_SHEET` + `COMIC_PAGE`) | Kết hợp tờ ghép 8 cảnh, `ACTING_SHEET` cùng góc máy (`2×2`), mở panel `1→2→3`/`Split`/`Inset` và lớp môi trường `vidkit` (`CH-8`) | [`Visual-Storytelling-Direction`](../Channel/Visual-Storytelling-Direction.md) · [D-226](../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md) | Bắt buộc cho hình AI thế hệ mới; không dựng slideshow tĩnh đơn điệu |
| H2. Ảnh tư liệu thật (CC0 hoặc miền công cộng) | Ghi bảo tàng, thư viện và giấy phép | [Aladdin-Source-Rights](../Research/Aladdin-Source-Rights.md) | Nên pha với H1, không chỉ ảnh tĩnh |
| H3. Hình AI vẽ bằng Muse AI | Không overlay trên khung; khai ở mô tả và màn cuối | Owner chọn Muse AI (chat 2026-12-16) | Điều khoản của Muse AI chưa đọc |

## 5. Phụ đề và chữ
| Lựa chọn | Mô tả | Nguồn |
| :--- | :--- | :--- |
| P1. Phụ đề một dòng, chữ trơn | Cho K1 | [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) |
| P2. Phụ đề theo nhân vật có karaoke | Cho K2, K3; không hộp nền, dùng viền và bóng đổ | [Production-Standard §7.2](Production-Standard.md) |

## 6. Nhạc
| Lựa chọn | Mô tả | Nguồn | Ghi chú |
| :--- | :--- | :--- | :--- |
| N1. Không nhạc | Mặc định của video thử | [D-224](../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md) | Không rủi ro bản quyền nhạc |
| N2. Nhạc tự chế | Âm lượng khoảng 10 đến 15%; lập hồ sơ mã băm và ngày tạo | [Production-Standard §7.3](Production-Standard.md) | Hồ sơ không phải Content ID |

## 7. Màn cuối và khai báo
Cố định cho mọi video, không phải lựa chọn: màn cuối ghi công và nguồn theo [Production-Standard §8](Production-Standard.md); khai nội dung AI khi đăng; đăng Private kiểm nhãn trước khi Public ([§6](Production-Standard.md)).

## 8. Bản ghi lựa chọn mỗi video
Mẫu để chép vào `Pilot-Brief.md` của từng video:

| Mục | Chọn | Ngày, người duyệt |
| :--- | :--- | :--- |
| Kiểu kể (K1, K2, K3) | | |
| Định dạng (F1, F2) | | |
| Giọng (G1, G2, G3) | | |
| Hình (H1, H2, H3) | | |
| Phụ đề (P1, P2) | | |
| Nhạc (N1, N2) | | |

Gợi ý theo hai video đang có (không ràng buộc): Aladdin là K1, F1, G1, H1+H2, P1, N1 (đúng với bản VP-036); Ali Baba là K2, F2, G3, H1+H3, P2, N2 (đúng với bản 80 cảnh), kèm quyết định xử lý thoại của Galland và Diyab (PB-L11).
