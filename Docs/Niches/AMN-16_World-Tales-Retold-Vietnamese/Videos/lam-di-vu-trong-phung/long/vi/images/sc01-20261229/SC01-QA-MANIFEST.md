# SC01 QA manifest — 2026-12-29

Quy trình: visual-director brief BP-05 trong `BRIEF-SC01.md` → image-producer gen 36 frame tạo ảnh (12 `MASTER_KF` + 12 `NEW_IMG` + 12 `EDIT_FROM_KF`; 16 `VIDKIT_REFRAME` + 3 `HOLD` không gen) → image-QA độc lập DEF-1..8 → producer fix mọi Minor/Major valid → QA lại.

Owner yêu cầu fix hết Minor, không dùng `ACCEPT_MINOR`. Sau các vòng fix/QA, QA vòng 9 bị adjudication độc lập kiểm chứng vì một số finding trái brief hoặc quá chặt về tuổi/saturation/occlusion; kết quả adjudicated là PASS 29 · Minor 6 · Major 1. Bảy frame valid đã fix tiếp và QA độc lập cuối mở full-size 36/36, kết quả **PASS 36 · Minor 0 · Major 0 · Critical 0**.

**Trạng thái: chờ owner visual lock. QA nội bộ PASS không phải owner duyệt; chưa commit/push, chưa canonical hoá.**

| Frame | File trình owner | QA cuối | Kích thước | Bytes | MD5 |
|---|---|---|---:|---:|---|
| `SC01-KF01a` | [`SC01-KF01a-z1.png`](SC01-KF01a-z1.png) | PASS | 2048×1152 | 4601794 | `423e429a808d8ae07d66aa808a8d7d58` |
| `SC01-KF01d` | [`SC01-KF01d-r3.png`](SC01-KF01d-r3.png) | PASS | 2048×1152 | 3725701 | `0b40b956cd128cb039f2894b5d96232c` |
| `SC01-KF01e` | [`SC01-KF01e-t1.png`](SC01-KF01e-t1.png) | PASS | 2048×1152 | 3617580 | `62a3c52d3bc0af218ae9b729d3cab576` |
| `SC01-KF02_BLK` | [`SC01-KF02_BLK-u2.png`](SC01-KF02_BLK-u2.png) | PASS | 2048×1152 | 2859213 | `08554048d7e2fb9863eefa83aaa2bb7d` |
| `SC01-KF02a` | [`SC01-KF02a-y1.png`](SC01-KF02a-y1.png) | PASS | 2048×1152 | 3519793 | `94fb5badd71897a9223dfe9763257681` |
| `SC01-KF02b` | [`SC01-KF02b-w1.png`](SC01-KF02b-w1.png) | PASS | 2048×1152 | 3745879 | `461dc21746dd05830ea86a303962c757` |
| `SC01-KF03_H1` | [`SC01-KF03_H1-x2.png`](SC01-KF03_H1-x2.png) | PASS | 2048×1152 | 3819908 | `95b91d02c81f1a17a62166495fcca863` |
| `SC01-KF03a` | [`SC01-KF03a-y3.png`](SC01-KF03a-y3.png) | PASS | 2048×1152 | 3203437 | `e2c55c2b9e61397dd2c84ec359b9ce1c` |
| `SC01-KF03b` | [`SC01-KF03b-u2.png`](SC01-KF03b-u2.png) | PASS | 2048×1152 | 4106530 | `bc3448f4df25ed015c759a06f617eed5` |
| `SC01-KF03d` | [`SC01-KF03d-v1.png`](SC01-KF03d-v1.png) | PASS | 2048×1152 | 3925093 | `b57abb79193ac44ac84dc27ce06c5540` |
| `SC01-KF03f` | [`SC01-KF03f-x1.png`](SC01-KF03f-x1.png) | PASS | 2048×1152 | 4156367 | `9cb4bb4bd7c4c451156052a756f7a0c2` |
| `SC01-KF03g` | [`SC01-KF03g-x3.png`](SC01-KF03g-x3.png) | PASS | 2048×1152 | 3836534 | `83a62ac8438b8fe0c907e8a239bc7df5` |
| `SC01-KF04_H1` | [`SC01-KF04_H1-x2.png`](SC01-KF04_H1-x2.png) | PASS | 2048×1152 | 3898051 | `abf144ac920cc72c838c5aeade494fb4` |
| `SC01-KF04b` | [`SC01-KF04b-x1.png`](SC01-KF04b-x1.png) | PASS | 2048×1152 | 3686076 | `a1689f52fd7ae4cfc1d57af0773b08b8` |
| `SC01-KF04c` | [`SC01-KF04c-v1.png`](SC01-KF04c-v1.png) | PASS | 2048×1152 | 3514250 | `34090f822f74ea8dfa7e51bdefcc797b` |
| `SC01-KF04e` | [`SC01-KF04e-y3.png`](SC01-KF04e-y3.png) | PASS | 2048×1152 | 4250528 | `1997bc792a6516c75bf8c106a4cc4f62` |
| `SC01-KF04g` | [`SC01-KF04g-w1.png`](SC01-KF04g-w1.png) | PASS | 2048×1152 | 3715337 | `97ad36daa3926025504801318ec1a313` |
| `SC01-KF04h` | [`SC01-KF04h-w1.png`](SC01-KF04h-w1.png) | PASS | 2048×1152 | 3615856 | `334352b6c1a19ffd3b8dd49930993320` |
| `SC01-KF05a` | [`SC01-KF05a-w1.png`](SC01-KF05a-w1.png) | PASS | 2048×1152 | 2664960 | `f3532c431e5c243e3f1f151cf1ff0321` |
| `SC01-KF06a` | [`SC01-KF06a-z2.png`](SC01-KF06a-z2.png) | PASS | 2048×1152 | 3945838 | `92db653432a83e41fd10c167af5ace8a` |
| `SC01-KF06b` | [`SC01-KF06b-r2-s1-t1.png`](SC01-KF06b-r2-s1-t1.png) | PASS | 2048×1152 | 3692977 | `c7b1bb654bfc02cd88eff905c024a3b5` |
| `SC01-KF06c` | [`SC01-KF06c-x1.png`](SC01-KF06c-x1.png) | PASS | 2048×1152 | 3568732 | `21c008221f7c977673988bbc19f1612e` |
| `SC01-KF06g` | [`SC01-KF06g-z1.png`](SC01-KF06g-z1.png) | PASS | 2048×1152 | 3424798 | `c526f509c15634130945b3c813ed2a8d` |
| `SC01-KF07a` | [`SC01-KF07a-r2-s1-t1.png`](SC01-KF07a-r2-s1-t1.png) | PASS | 2048×1152 | 3721947 | `24ea7e74f256761871f53af959f80baf` |
| `SC01-KF07b` | [`SC01-KF07b-r3-s1-t1.png`](SC01-KF07b-r3-s1-t1.png) | PASS | 2048×1152 | 3674068 | `312e7097cc85676fda6a76a4323d4d58` |
| `SC01-KF08a` | [`SC01-KF08a-y1.png`](SC01-KF08a-y1.png) | PASS | 2048×1152 | 3506057 | `5f9e65e466abeb9fc16d7970ccc79aa5` |
| `SC01-KF09a` | [`SC01-KF09a-y1.png`](SC01-KF09a-y1.png) | PASS | 2048×1152 | 4198359 | `cb5a47dcf952bfaaf8753394f01ef366` |
| `SC01-KF09b` | [`SC01-KF09b-y2.png`](SC01-KF09b-y2.png) | PASS | 2048×1152 | 3344051 | `35213dabbe7aebda3ffec7d410a75ddb` |
| `SC01-KF09c` | [`SC01-KF09c-v1.png`](SC01-KF09c-v1.png) | PASS | 2048×1152 | 3956007 | `0a3829d72da02bbf36b34a48728d1ce7` |
| `SC01-KF10a` | [`SC01-KF10a-y1.png`](SC01-KF10a-y1.png) | PASS | 2048×1152 | 3927320 | `875d570eced0df17b832a8b9bca9cef3` |
| `SC01-KF10b` | [`SC01-KF10b-z1.png`](SC01-KF10b-z1.png) | PASS | 2048×1152 | 3593246 | `e6b35f4ab47fa22e5c00eabff8cc6627` |
| `SC01-KF11a` | [`SC01-KF11a-z1.png`](SC01-KF11a-z1.png) | PASS | 2048×1152 | 3646511 | `1b3a29c0207db47efc652c7ff968b0c2` |
| `SC01-KF11c` | [`SC01-KF11c-z2.png`](SC01-KF11c-z2.png) | PASS | 2048×1152 | 3466604 | `1d02bfe1a43b67fe7355f4ce5d617e0b` |
| `SC01-KF12a` | [`SC01-KF12a-y1.png`](SC01-KF12a-y1.png) | PASS | 2048×1152 | 3762165 | `1d0220cbb157f60d18ed3e1ffcafa7fb` |
| `SC01-KF12b` | [`SC01-KF12b-u1-v1.png`](SC01-KF12b-u1-v1.png) | PASS | 2048×1152 | 4787218 | `a070e20d9e87623e5f7e6873036b6ec7` |
| `SC01-KF12c` | [`SC01-KF12c-z2.png`](SC01-KF12c-z2.png) | PASS | 2048×1152 | 4821347 | `3d3def880db0f97acae83b32c9526b0f` |

## Khóa continuity đã áp dụng

- Chuỗi mũ: KF05a mũ trên gối Quý → KF06a mũ còn trong tay Quý → KF06c mũ trượt/rơi → KF08a/KF09a/KF09b mũ trên sàn. Wording brief KF06a cũ nói mũ đã rơi sàn; manifest này ghi chuỗi đã chốt để tránh gãy continuity, cần đồng bộ brief khi owner lock.

- KF03a là phòng đỏ hiện tại; KF03_H1/KF03b/KF03d/KF03f/KF03g là nhà vàng muted. Mâm cơm/ấm/đĩa ở KF03_H1/KF03g hợp brief; khóa chén sứ chỉ cấm ly thủy tinh/tách Tây có quai/đĩa lót.

- KF12a trang trắng sạch không chữ và KF12b vệt giấy hòa mờ là khóa/transition cố ý.


## Caveat / truy vết

- Các bản trung gian PNG còn trong thư mục để truy vết; chỉ dùng đúng 36 file trong bảng trên khi trình/dựng.

- Trong vòng fix cuối, một producer đã xóa toàn bộ `media-generation-*.webp` trung gian trong thư mục Scene 01, gồm cả vòng trước. Toàn bộ PNG candidate/input/benchmark không bị đụng; các WebP trung gian cũ không khôi phục được từ đĩa.

