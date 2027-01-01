# Chỉ mục Thông số & Tiêu chuẩn Kênh (`AMN-16`: *World Tales Retold in Vietnamese*)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.3 (2027-01-01: bổ sung `CH-11` nhận diện thương hiệu kênh **VĂN VỞ NỔI LOẠN** & `brand-kit/`) · 1.2 (2027-01-01: bổ sung `CH-10` đóng gói series dài, chiến lược Tập Mũi Nhọn & End Screen chuẩn `PRO-026`) · 1.1 (2026-12-27: bổ sung `CH-9`/`AX-9` phim kể chuyện minh họa, người dẫn kể ý đồ thay ảnh AI theo chỉ đạo Owner; 1.0 2026-12-16: chuẩn hóa hồ sơ kênh tách khỏi [`../Research/Discover.md`](../Research/Discover.md) & đồng bộ nâng cấp Narrator Personality · Meme · Voice Acting theo [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md)) |
| Trạng thái | **Chính thức (Official)** — Hồ sơ kênh cấp Ngách cho `AMN-16` (áp dụng cho cả cụm Shorts De-risk và video dài; không áp đặt sang ngách khác) |
| Ngách | [AMN-16 — World Tales Retold in Vietnamese](../Niche.md) (nghiên cứu cơ sở: [Research/Discover.md](../Research/Discover.md)) |
| Luật Tầng 0 | [`rules/00..03`](../rules/00_PROJECT_CONSTITUTION.md) · [`Workflow/Production-Standard.md`](../Workflow/Production-Standard.md) · [`Workflow/Style-Menu.md`](../Workflow/Style-Menu.md) |
| Quyết định cơ sở | [D-222](../../../Decisions/D-222_amn16-adult-audience.md), [D-223](../../../Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md), [D-225](../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md), [D-226](../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md), [D-228](../../../Decisions/D-228_amn16-production-standard.md), [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md) |

---

## 1. Sổ đăng ký Tiêu chuẩn Kênh (`CH-1` đến `CH-11`)

| Mã | Hạng mục | Tóm tắt cấu hình chuẩn | Tài liệu chi tiết |
| :--- | :--- | :--- | :--- |
| **CH-1** | **Khán giả & Định vị** | **Kênh kể chuyện có chiều sâu** cho người lớn tại Việt Nam (`Not Made for Kids` · [D-222](../../../Decisions/D-222_amn16-adult-audience.md)), không phải kênh kiến thức; Long kể nhập vai, Short (độ dài tùy video) là Story Trailer dẫn về Long. | [Editorial-and-Trust §1.1](Editorial-and-Trust.md#11-ch-1-đến-ch-5--định-vị-cá-tính-người-kể--văn-hóa-meme) |
| **CH-2** | **Cá tính Người kể (*Narrator Personality*)** | Người bạn mê truyện có chính kiến, quan sát tinh tế, hài tình huống/*deadpan*/tương phản; tham khảo tinh thần gần gũi của *Vui Vẻ* / *Văn Vở*, không sao chép. | [Editorial-and-Trust §1.1](Editorial-and-Trust.md#11-ch-1-đến-ch-5--định-vị-cá-tính-người-kể--văn-hóa-meme) |
| **CH-3** | **Meme & Văn hóa Gen Z Việt Nam** | Bắt buộc nghiên cứu thực tế theo ngữ cảnh & ngày tra cứu trước khi khóa kịch bản (`MF-nn`); báo cáo trung thực nếu nền tảng bị chặn; **0** quota meme cứng. | [Editorial-and-Trust §1.1](Editorial-and-Trust.md#11-ch-1-đến-ch-5--định-vị-cá-tính-người-kể--văn-hóa-meme) |
| **CH-4** | **Ranh giới `[NO-HUMOR ZONE]` & Chứng cứ** | Tách bạch lời bình hiện đại khỏi dữ kiện nguồn gốc `[F/I/H/U]`; ngắt hài đột ngột trước cái chết, tang lễ, nô lệ. | [Editorial-and-Trust §1.1](Editorial-and-Trust.md#11-ch-1-đến-ch-5--định-vị-cá-tính-người-kể--văn-hóa-meme) |
| **CH-5** | **Dấu hiệu Tin cậy & Màn cuối** | Nêu nguồn quan trọng ngay trong lời dẫn; màn cuối tách bạch công đóng góp thật của người & AI + nguồn đã đọc thật (`Production-Standard §8`). | [Editorial-and-Trust §1.1](Editorial-and-Trust.md#11-ch-1-đến-ch-5--định-vị-cá-tính-người-kể--văn-hóa-meme) |
| **CH-6** | **Diễn xuất Giọng & Audio Tags (`Voice Acting`)** | 5 yếu tố diễn xuất mỗi cụm beat; dùng 1 luồng section/subsection `§4` chứa sẵn Audio Tags (`D-212`, rút `CLEAN` tự động bằng `strip_voice_tags.py`); loại bỏ `BANNED_TAGS`, không gắn tag máy móc, không tự đổi `Voice ID`. | [Voice-Acting-and-Sound-Direction](Voice-Acting-and-Sound-Direction.md) · [Chuẩn giọng cảm xúc, cân âm, sạch nối](Voice-Emotion-Standard.md) |
| **CH-7** | **Kiểm định Kỹ thuật & Cổng Giọng đọc** | Chạy `check_voice_sync.py` + `strip_voice_tags.py` cho đồng bộ kỹ thuật; bắt buộc qua **Voice Quality Gate** trên audio thật + duyệt của Owner trước khi gen hàng loạt. | [Voice-Acting-and-Sound-Direction §4](Voice-Acting-and-Sound-Direction.md#4-cổng-chất-lượng-giọng-đọc-voice-quality-gate--nghe-kiểm-thực-tế) |
| **CH-8** | **Đạo diễn Cảnh truyện Chuyển động (`Motion-Comic` & Sơn dầu)** | Áp dụng *Motion-Comic & Cinematic Storytelling* (`Visual-Storytelling-Direction.md`, tiếp thu grammar từ `AMN-15` `pilot01`): phối hợp `HERO_PLATE`, `ACTING_SHEET` (khóa góc máy đổi diễn xuất), `COMIC_PAGE` (`1→2→3` / `Split` / `Inset`) và lớp môi trường `vidkit` (`Particles`, `LightSweep`, `Vignette`, `Gloom`); **0 slideshow tĩnh đơn điệu**; chất sơn dầu người lớn (`D-226`), không hộp nền phụ đề. | [Visual-Storytelling-Direction](Visual-Storytelling-Direction.md) · [visual-references/README.md](visual-references/README.md) |
| **CH-9** | **Phim kể chuyện minh họa — Người dẫn kể ý đồ** | `AMN-16` là **phim kể chuyện có minh họa hình ảnh và âm thanh**, sản xuất bằng ảnh AI gen. **Không áp dụng máy móc `show don't tell`:** ảnh AI không diễn được ý đồ ngầm, tâm lý, nhân quả và bước ngoặt, nên các lớp nghĩa đó **bắt buộc nằm trong lời người dẫn kể rõ**. Hình ảnh chỉ minh họa bối cảnh, không khí, nhân vật và vật chứng lớn; không để chi tiết cốt truyện quan trọng chỉ nằm trong block hình. Thoại nhân vật giữ ở câu chốt, mạch truyện do người dẫn gánh. | [Editorial-and-Trust §2 `AX-9`](Editorial-and-Trust.md#2-bộ-nguyên-tắc-trải-nghiệm-khán-giả-ax-1-đến-ax-9) · [Visual-Storytelling-Direction §0](Visual-Storytelling-Direction.md) |
| **CH-10** | **Đóng gói Series, Tập Mũi Nhọn & End Screen chuẩn** | Chia tập theo cảm xúc do chủ kênh chốt; ưu tiên đăng **tập mũi nhọn** hay/ức chế nhất trước (mỗi tập đứng độc lập); đầu tư hook/thoại nối khi tăng chất lượng; **End Screen `15–20 s` chuẩn `PRO-026`** (cấm dùng `OUTRO-01` của `AMN-8`, cấm đè lên câu quote/credit tác phẩm). | [Series-Packaging-and-End-Screen.md](Series-Packaging-and-End-Screen.md) |
| **CH-11** | **Nhận diện Thương hiệu (`VĂN VỞ NỔI LOẠN`)** | Tên kênh **`VĂN VỞ NỔI LOẠN`** · Slogan ***Chữ nghĩa đàng hoàng, tư tưởng bất trị.*** · Ấn triện đỏ `#B22222` / giấy cũ `#EDE3C8` / đen mực `#1A1612` · `Source Serif 4` + `Be Vietnam Pro` · `#VanVoNoiLoan`. Đủ `24` tệp trong `brand-kit/`. | [Brand-Identity.md](Brand-Identity.md) · [brand-kit/](brand-kit/README.md) |

---

## 2. Nguyên tắc Trải nghiệm Khán giả (`AX-1` đến `AX-9`)

Chi tiết định nghĩa và cách áp dụng tại [Editorial-and-Trust §2](Editorial-and-Trust.md#2-bộ-nguyên-tắc-trải-nghiệm-khán-giả-ax-1-đến-ax-9).
