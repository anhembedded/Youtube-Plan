# VP-098_vi: dựng lại test v11 của Làm Đĩ

Dự án vidkit (1920×1080) dựng lại bản test 35 giây (bản gốc 1280×720), theo tông giấy cũ và mực nâu của sheet neo, đã chốt ở [Chốt test v11](../../owner-review/Chot-test-v11.md). Khung tranh, thẻ chữ, tiêu đề và cây gia đình là lớp vidkit trong `timeline.json`; tiếng và phần lớn tranh lấy từ tệp [bản test](preview/Lam-Di-TEST-v11.mp4).

Giới hạn: giọng và nhạc đã trộn chung nên không sửa riêng được; tranh cắt từ video chỉ có 720p và được phóng lên 1080p; phụ đề karaoke của bản gốc không in lên hình (bản ngang chỉ mang phụ đề dạng track, D-186).

Đây không phải bản để đăng, nên `build-manifest.json` nằm trong `build/` (không vào Git) và chưa có `Publish-Pack.md`. Muốn đăng thì chạy lại `video-make`, commit manifest và viết gói đăng.

## Asset register

| ID | Asset & file | Source | Licence |
| :--- | :--- | :--- | :--- |
| `VA-01` | lớp học · `images/rebuild-v11/VA-01_lop-hoc.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-02` | nhà thổ, toàn cảnh · `images/rebuild-v11/VA-02_nha-tho.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-03` | Quý nhìn Huyền · `images/rebuild-v11/VA-03_nha-tho-quy.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-04` | Huyền ở nhà thổ · `images/rebuild-v11/VA-04_nha-tho-huyen.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-05` | bàn tay mở cuốn vở · `images/rebuild-v11/VA-05_cuon-vo.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-06` | Huyền viết dưới đèn · `images/rebuild-v11/VA-06_viet-vo.jpg` | Bộ inset trong assets/images/inset-detail (hình AI vẽ) | In-house |
| `VA-07` | bữa cơm nhà ông phán · `images/rebuild-v11/VA-07_bua-com.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-08` | Huyền hỏi mẹ · `images/rebuild-v11/VA-08_me-con-hoi.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-09` | mẹ chỉ tay · `images/rebuild-v11/VA-09_me-gat.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-10` | mẹ khoanh tay · `images/rebuild-v11/VA-10_me-khoanh-tay.jpg` | Cắt phần tranh từ Lam-Di-TEST-v11.mp4 (hình AI vẽ) | In-house |
| `VA-11` | tay mẹ gạt · `images/rebuild-v11/VA-11_tay-me-gat.jpg` | Bộ inset trong assets/images/inset-detail (hình AI vẽ) | In-house |
| `VA-12` | chân dung mẹ · `images/rebuild-v11/VA-12_chan-dung-me.jpg` | Cắt từ sheet neo mỹ thuật trong assets/images/neo-my-thuat (hình AI vẽ) | In-house |
| `VA-13` | chân dung cha · `images/rebuild-v11/VA-13_chan-dung-cha.jpg` | Cắt từ sheet neo mỹ thuật trong assets/images/neo-my-thuat (hình AI vẽ) | In-house |
| `VA-14` | chân dung vợ bé · `images/rebuild-v11/VA-14_chan-dung-vo-be.jpg` | Cắt từ sheet neo mỹ thuật trong assets/images/neo-my-thuat (hình AI vẽ) | In-house |
| `VA-15` | chân dung Huyền · `images/rebuild-v11/VA-15_chan-dung-huyen.jpg` | Cắt từ sheet neo mỹ thuật trong assets/images/neo-my-thuat (hình AI vẽ) | In-house |
| `VA-16` | chân dung anh trai · `images/rebuild-v11/VA-16_chan-dung-anh-trai.jpg` | Cắt từ sheet neo mỹ thuật trong assets/images/neo-my-thuat (hình AI vẽ) | In-house |
| `VA-17` | nền giấy cũ có mảng màu nước · `images/rebuild-v11/VA-17_nen-giay.jpg` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới); hai góc cắt từ sheet neo anh trai | In-house |
| `VA-18` | ô màu thẻ kem · `images/rebuild-v11/VA-18_mau-the.png` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VA-19` | ô màu nâu mực · `images/rebuild-v11/VA-19_mau-nau.jpg` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VA-20` | ô màu vàng đất · `images/rebuild-v11/VA-20_mau-vang-dat.jpg` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VA-21` | ô màu bóng đổ · `images/rebuild-v11/VA-21_mau-bong.jpg` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VA-22` | ô màu ấm hoà kiểu screen để chữ đen thành nâu · `images/rebuild-v11/VA-22_mau-am.jpg` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VA-23` | mảnh màu thẻ để đặt chữ · `images/rebuild-v11/VA-23_ruot-the.png` | Dự án tự vẽ bằng mã theo tông sheet neo (hình khối và màu, không phải ảnh AI mới) | In-house |
| `VO-01` | Câu T01 (giọng và nhạc đã trộn) · `voice/VO-01_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-02` | Câu T02 (giọng và nhạc đã trộn) · `voice/VO-02_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-03` | Câu T03 (giọng và nhạc đã trộn) · `voice/VO-03_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-04` | Câu T04 (giọng và nhạc đã trộn) · `voice/VO-04_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-05` | Câu T05 (giọng và nhạc đã trộn) · `voice/VO-05_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-06` | Câu T06 (giọng và nhạc đã trộn) · `voice/VO-06_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-07` | Câu T07 (giọng và nhạc đã trộn) · `voice/VO-07_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-08` | Câu T08 (giọng và nhạc đã trộn) · `voice/VO-08_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-09` | Câu T09 (giọng và nhạc đã trộn) · `voice/VO-09_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-10` | Câu T10 (giọng và nhạc đã trộn) · `voice/VO-10_v11.wav` | Đường tiếng của Lam-Di-TEST-v11.mp4 (giọng tổng hợp, nhạc tự soạn theo ghi chú chốt test) | In-house |
| `VO-11` | Câu T01, giọng riêng, đã cân mức · `voice/VO-11_T01_narrator_b01.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-12` | Câu T02, giọng riêng, đã cân mức · `voice/VO-12_T02_narrator_b01.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-13` | Câu T03, giọng riêng, đã cân mức · `voice/VO-13_T03_narrator_b01.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-14` | Câu T04, giọng riêng, đã cân mức · `voice/VO-14_T04_narrator_b02.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-15` | Câu T05, giọng riêng, đã cân mức · `voice/VO-15_T05_narrator_b02.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-16` | Câu T06, giọng riêng, đã cân mức · `voice/VO-16_T06_narrator_b03.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-17` | Câu T07, giọng riêng, đã cân mức · `voice/VO-17_T07_huyen_b03.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-18` | Câu T08, giọng riêng, đã cân mức · `voice/VO-18_T08_narrator_b03.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-19` | Câu T09, giọng riêng, đã cân mức · `voice/VO-19_T09_me_b04.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `VO-20` | Câu T10, giọng riêng, đã cân mức · `voice/VO-20_T10_narrator_b04.wav` | ElevenLabs `eleven_v4`, 2026-12-22, flow `hTpSkgUhNJOYVtUqTz2K`; giọng theo 05b của bản short | In-house |
| `BGM-02` | Nhạc nền piano và cello · `bgm/BGM-02_piano-cello-history-take1.mp3` | Kho nhạc chung `Docs/Resources/Audio/BGM/` | In-house |

## Full masters PG01–PG64 (2026-12-23)

Drive folder: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`) — https://drive.google.com/drive/folders/19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu

Owner duyệt 21 take Major ưu tiên 2 ngày 2026-12-23; canonical PG01–PG64 (69 trang gồm A/B), toàn khung 16:9 2048×1152, không dải phụ đề. Đường dẫn timeline tương đối thư mục `long/vi/` (nơi đặt register này); máy nhận pull main, tải file Drive về đúng `images/PGxx.webp` rồi mới build/lint.

## Masters (69)

| ID | PG | SC | Asset & file | Source | Licence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `VA-201` | PG01 | SC-01 | master take `PG01-full2` (toàn khung, owner duyệt 2026-12-23) · `images/PG01.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1sE-imeOGlN7YHeT6Q7IIQGTcoghRvDcA`; AI-generated in-house 2026-12-23 | In-house |
| `VA-202` | PG02 | SC-02 | master take `PG02-v5` · `images/PG02.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1OXTT4hhOkNqvShbcMucyYMsGhLJfIoVw`; AI-generated in-house 2026-12-23 | In-house |
| `VA-203` | PG03 | SC-03 | master take `PG03-v6` · `images/PG03.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1J4VEM8xdS2NMTeaW1lg8Sr4LworcPpH_`; AI-generated in-house 2026-12-23 | In-house |
| `VA-204` | PG04 | SC-04 | master take `PG04-full6` (toàn khung, owner duyệt 2026-12-23) · `images/PG04.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Fy7uVPsJ0rdIKdp36R_v0vtelCuvaUk6`; AI-generated in-house 2026-12-23 | In-house |
| `VA-205` | PG05 | SC-05 | master take `PG05-full5` (toàn khung, owner duyệt 2026-12-23) · `images/PG05.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1VnIh2uPDkQjl8GG24Y9YJvi1IgYns6L2`; AI-generated in-house 2026-12-23 | In-house |
| `VA-206` | PG06 | SC-06 | master take `PG06-full2` (toàn khung, owner duyệt 2026-12-23) · `images/PG06.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1RIwOxtce88r4JcGD1ZVlN33jab2Xm-2A`; AI-generated in-house 2026-12-23 | In-house |
| `VA-207` | PG07 | SC-07 | master take `PG07-full2` (toàn khung, owner duyệt 2026-12-23) · `images/PG07.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1lYuxhSFdrBFreuLoWC_2DeG9qTAxh1IX`; AI-generated in-house 2026-12-23 | In-house |
| `VA-208` | PG08 | SC-08 | master · `images/PG08.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1u4PNflwQ8WE4P25fbbfixro6CdxiJvEr`; AI-generated in-house 2026-12-23 | In-house |
| `VA-209` | PG09 | SC-09 | master · `images/PG09.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1vabebAOPy0po-jYy9dfEucV5t6TqpH6a`; AI-generated in-house 2026-12-23 | In-house |
| `VA-210` | PG10 | SC-10 | master · `images/PG10.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1AsemCxRnkbihXVnuXwW6lrD2DmKzMudt`; AI-generated in-house 2026-12-23 | In-house |
| `VA-211` | PG11 | SC-11 | master take `PG11-full9` (toàn khung, owner duyệt 2026-12-23) · `images/PG11.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1oXe4CeAtBZ_Utmzmg43RxZzcKbxBrq5P`; AI-generated in-house 2026-12-23 | In-house |
| `VA-212` | PG12 | SC-12 | master take `PG12-full4` (toàn khung, owner duyệt 2026-12-23) · `images/PG12.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1uKWuCGf4PvTAeFj9dVS18ZUevzhp0SmX`; AI-generated in-house 2026-12-23 | In-house |
| `VA-213` | PG13 | SC-13 | master take `PG13-full1` (toàn khung, owner duyệt 2026-12-23) · `images/PG13.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1tP9Vs2oQFDFcks9HFZzdw6h6UDxS-Hd9`; AI-generated in-house 2026-12-23 | In-house |
| `VA-214` | PG14 | SC-14 | master take `PG14-full9` (toàn khung, owner duyệt 2026-12-23) · `images/PG14.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1AUNUkhdpDqkavkcuHDcIRSdSlSrJIA2Y`; AI-generated in-house 2026-12-23 | In-house |
| `VA-215` | PG15 | SC-15 | master take `PG15-full3` (toàn khung, owner duyệt 2026-12-23) · `images/PG15.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1tlW0lv--fb45-fVy5MpgaIzqrNBUm2GA`; AI-generated in-house 2026-12-23 | In-house |
| `VA-216` | PG16 | SC-16 | master take `PG16-full8` (toàn khung, owner duyệt 2026-12-23) · `images/PG16.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1_VFAOqOTA4FFkl9aYqSav0Qak_AGjV-N`; AI-generated in-house 2026-12-23 | In-house |
| `VA-217` | PG17 | SC-17 | master take `PG17-full6` (toàn khung, owner duyệt 2026-12-23) · `images/PG17.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1DCs5A2JZ5JDuoSFkIgQN5Axydbm9b-22`; AI-generated in-house 2026-12-23 | In-house |
| `VA-218` | PG18 | SC-18 | master take `PG18-full2` (toàn khung, owner duyệt 2026-12-23) · `images/PG18.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1pqvzcrx6zM0aynvKDVlHoZhcGWBM4oGy`; AI-generated in-house 2026-12-23 | In-house |
| `VA-219` | PG19A | SC-19 | master take `PG19A-full3` (toàn khung, owner duyệt 2026-12-23) · `images/PG19A.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1RoIsU97yMmae660p6ylLShjlFOWZghup`; AI-generated in-house 2026-12-23 | In-house |
| `VA-220` | PG19B | SC-19 | master take `PG19B-full3` (toàn khung, owner duyệt 2026-12-23) · `images/PG19B.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1F0lkokQ8o48UxdaLN4hVFu2KbRzMVrBv`; AI-generated in-house 2026-12-23 | In-house |
| `VA-221` | PG20 | SC-20 | master take `PG20-full1` (toàn khung, owner duyệt 2026-12-23) · `images/PG20.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1ViQm7tV4_mIPpIuTMIBGG2vDW9YYDfTV`; AI-generated in-house 2026-12-23 | In-house |
| `VA-222` | PG21 | SC-21 | master · `images/PG21.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1TTSN9c7ZcT6C-jgyvPf-71bGp5VZ3Oyf`; AI-generated in-house 2026-12-23 | In-house |
| `VA-223` | PG22 | SC-22 | master take `PG22-full4` (toàn khung, owner duyệt 2026-12-23) · `images/PG22.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `17hxZ_Qg7dUIijiPavZjrhc626x6C-HFv`; AI-generated in-house 2026-12-23 | In-house |
| `VA-224` | PG23 | SC-23 | master · `images/PG23.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1XUvNIDZi-5iH_G9KLCMADHPaPSnpAp9m`; AI-generated in-house 2026-12-23 | In-house |
| `VA-225` | PG24 | SC-24 | master take `PG24-v5` · `images/PG24.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1rlcygZ93hUwPsMsD-lVRwWuwuzynm8aR`; AI-generated in-house 2026-12-23 | In-house |
| `VA-226` | PG25 | SC-25 | master take `PG25-v4` · `images/PG25.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1izZNoCd-p7NW9vQCugI2I3wwm-51_wo1`; AI-generated in-house 2026-12-23 | In-house |
| `VA-227` | PG26 | SC-26 | master take `PG26-v9` · `images/PG26.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1qX2wFRE3vOgFKFVkixYnLYZ9nOg3qTwi`; AI-generated in-house 2026-12-23 | In-house |
| `VA-228` | PG27 | SC-27 | master take `PG27-v9` · `images/PG27.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1t1qZJfu97LNDrFdrCPvEvqzgV9xiZvqx`; AI-generated in-house 2026-12-23 | In-house |
| `VA-229` | PG28 | SC-28 | master take `PG28-v7` · `images/PG28.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1vqJ0x__uiy7VU1C2HSP4TWFChNKLro_3`; AI-generated in-house 2026-12-23 | In-house |
| `VA-230` | PG29 | SC-29 | master · `images/PG29.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1-r9VbHGQ9fNT25OJmKPpC6wcfADpeAzp`; AI-generated in-house 2026-12-23 | In-house |
| `VA-231` | PG30 | SC-30 | master · `images/PG30.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1YGvtIVer1mZfk9vmhEqVsyVBeNwfPHlK`; AI-generated in-house 2026-12-23 | In-house |
| `VA-232` | PG31A | SC-31 | master · `images/PG31A.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1RyCCvTLJctWIFpZdbgOzmXc1kFjpw1X2`; AI-generated in-house 2026-12-23 | In-house |
| `VA-233` | PG31B | SC-31 | master · `images/PG31B.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Q25MJ1P_UKZvEOTF7JdVv8satraRF_Kf`; AI-generated in-house 2026-12-23 | In-house |
| `VA-234` | PG32A | SC-32 | master take `PG32A-v6` · `images/PG32A.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1I3TaiYxfHCUiKFwOx1xm_Z7HJOuoS-CJ`; AI-generated in-house 2026-12-23 | In-house |
| `VA-235` | PG32B | SC-32 | master take `PG32B-v8` · `images/PG32B.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1sor50bJ4hWbsKhx-LCHidAy2-FxLzl3U`; AI-generated in-house 2026-12-23 | In-house |
| `VA-236` | PG33 | SC-33 | master · `images/PG33.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `12dJ-Cs6_ahBD6-0TuI-laCJcqtp66jOe`; AI-generated in-house 2026-12-23 | In-house |
| `VA-237` | PG34 | SC-34 | master · `images/PG34.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `12hdka1bzrQgFacyD1-wK_nCRykn7isw8`; AI-generated in-house 2026-12-23 | In-house |
| `VA-238` | PG35 | SC-35 | master · `images/PG35.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1x9SxMluF4z2JFD9Dp6UuYv86Ezg_oAG0`; AI-generated in-house 2026-12-23 | In-house |
| `VA-239` | PG36 | SC-36 | master · `images/PG36.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1idVdTYlIuIzmPwPFHkXu3sBimXU1ctYy`; AI-generated in-house 2026-12-23 | In-house |
| `VA-240` | PG37 | SC-37 | master · `images/PG37.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `115Xcwiyg5zcj6o18MtDO0oT4t1Ko3GxZ`; AI-generated in-house 2026-12-23 | In-house |
| `VA-241` | PG38 | SC-38 | master · `images/PG38.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1hT-MeWYjnsLiljuLWMHnbtkquE6mi2E7`; AI-generated in-house 2026-12-23 | In-house |
| `VA-242` | PG39 | SC-39 | master · `images/PG39.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1NpBXWFkwrjYwhAxJ0b1WzIYsXWz1m3qf`; AI-generated in-house 2026-12-23 | In-house |
| `VA-243` | PG40 | SC-40 | master · `images/PG40.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1F5JB8CypZVT4pjgtLGF4_BCXoeQqzWKl`; AI-generated in-house 2026-12-23 | In-house |
| `VA-244` | PG41 | SC-41 | master · `images/PG41.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1dgu3081MwAhAMbjVTpL7JuuwB4QfFByF`; AI-generated in-house 2026-12-23 | In-house |
| `VA-245` | PG42 | SC-42 | master · `images/PG42.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `19wkfaNOa7buZXIfeKN5wQoWfhCTORDQP`; AI-generated in-house 2026-12-23 | In-house |
| `VA-246` | PG43A | SC-43 | master · `images/PG43A.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1q5NoR45WEzbwPa5YwF87o3GtsTfZIpKv`; AI-generated in-house 2026-12-23 | In-house |
| `VA-247` | PG43B | SC-43 | master take `PG43B-v5` · `images/PG43B.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1um47nHCJaxlDwn3bSNIBvsu_IN4j5PG2`; AI-generated in-house 2026-12-23 | In-house |
| `VA-248` | PG44A | SC-44 | master take `PG44A-full5` (toàn khung, owner duyệt 2026-12-23) · `images/PG44A.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1UwpwubmGsWaVH_e5M8ksTaXoGy-IxJLq`; AI-generated in-house 2026-12-23 | In-house |
| `VA-249` | PG44B | SC-44 | master · `images/PG44B.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `17xNngEIQzXrUN4y673AvVhQRL7Z_1X2m`; AI-generated in-house 2026-12-23 | In-house |
| `VA-250` | PG45 | SC-45 | master · `images/PG45.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1_NkiZmQHp3Y2BoITVuiKHyqteoBhpPih`; AI-generated in-house 2026-12-23 | In-house |
| `VA-251` | PG46 | SC-46 | master take `PG46-v4` · `images/PG46.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1WGmjN6Urx_zSDaDfqTkCqKLJYsBCA4OE`; AI-generated in-house 2026-12-23 | In-house |
| `VA-252` | PG47 | SC-47 | master take `PG47-v31` · `images/PG47.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1NfsRE-vunwCib746oMfvajJb6t5S4VY7`; AI-generated in-house 2026-12-23 | In-house |
| `VA-253` | PG48 | SC-48 | master take `PG48-v7` · `images/PG48.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1vkyLEBvQqfnlAL0Tbc8Z2tEW_Cwi-ZtX`; AI-generated in-house 2026-12-23 | In-house |
| `VA-254` | PG49 | SC-49 | master take `PG49-v9` · `images/PG49.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1ZwvjZ3Bs0_tahQEWs1ei_d4_Uy1N_JcO`; AI-generated in-house 2026-12-23 | In-house |
| `VA-255` | PG50 | SC-50 | master take `PG50-v14` · `images/PG50.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `103LHGhjt1pDVSnd3_0UB5t6pZPkNg4Ru`; AI-generated in-house 2026-12-23 | In-house |
| `VA-256` | PG51 | SC-51 | master · `images/PG51.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `17RNqGEHiPFg80ZyHj0tnd7yX-9zgG5V2`; AI-generated in-house 2026-12-23 | In-house |
| `VA-257` | PG52 | SC-52 | master · `images/PG52.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1IumhliLeHpw_63UMXOK8PFMXlJsHS-sT`; AI-generated in-house 2026-12-23 | In-house |
| `VA-258` | PG53 | SC-53 | master take `PG53-full1` (toàn khung, owner duyệt 2026-12-23) · `images/PG53.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1k5mSjQwtZbGHW31IgmCdLuLTPzV0av8I`; AI-generated in-house 2026-12-23 | In-house |
| `VA-259` | PG54 | SC-54 | master take `PG54-v5` · `images/PG54.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1pfyG4yrzDQErBNgz1QHKJtPfnmFiiXb-`; AI-generated in-house 2026-12-23 | In-house |
| `VA-260` | PG55 | SC-55 | master · `images/PG55.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1MImi88eRTAewX5xdZGr7kFd5-wS87et5`; AI-generated in-house 2026-12-23 | In-house |
| `VA-261` | PG56 | SC-56 | master take `PG56-v5` · `images/PG56.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1qeHtE-lo22UVFSQLKo4jaTgOa0UBT7Mn`; AI-generated in-house 2026-12-23 | In-house |
| `VA-262` | PG57 | SC-57 | master · `images/PG57.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1_AzgMnQm_teQKu3ze5MvV04AW5_yHRBj`; AI-generated in-house 2026-12-23 | In-house |
| `VA-263` | PG58 | SC-58 | master · `images/PG58.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Ki-S9NE0TmDPukL3FfwLL09K2ld2LUQc`; AI-generated in-house 2026-12-23 | In-house |
| `VA-264` | PG59 | SC-59 | master take `PG59-full2` (toàn khung, owner duyệt 2026-12-23) · `images/PG59.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1zmFwhvSxgMfdpNQhswDa95yO3VExYuTy`; AI-generated in-house 2026-12-23 | In-house |
| `VA-265` | PG60 | SC-60 | master · `images/PG60.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1q90e3WwoucnwqBZiAYPaPTyoOfqriybN`; AI-generated in-house 2026-12-23 | In-house |
| `VA-266` | PG61 | SC-61 | master take `PG61-v3` · `images/PG61.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `18DWevNRR9N7CCJJxWE5MKS8FwOsCqCid`; AI-generated in-house 2026-12-23 | In-house |
| `VA-267` | PG62 | SC-62 | master take `PG62-v3` · `images/PG62.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1-lMlIyq8zQsYFTwNk6xErNUPDffiMYMI`; AI-generated in-house 2026-12-23 | In-house |
| `VA-268` | PG63 | SC-63 | master · `images/PG63.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1f3gW0-eZNyDKpbTeye9m2RpMu3osIfIr`; AI-generated in-house 2026-12-23 | In-house |
| `VA-269` | PG64 | SC-64 | master · `images/PG64.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1jnniWO4AGI7Y4g_jQa43nFFko16_zGNl`; AI-generated in-house 2026-12-23 | In-house |

## Character anchors (reference, không vào timeline)

| ID | Asset & file | Source | Licence |
| :--- | :--- | :--- | :--- |
| `VA-301` | anchor · `../../assets/anchors/01-huyen-anchor.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Ar16i018IEr_aFwhDObtoGG19RvKIXvJ`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-302` | anchor · `../../assets/anchors/02-quy-anchor.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Nptqm4faPvyACrSl2Qg9xt_zq67ihGMm`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-303` | anchor · `../../assets/anchors/03-nguoi-ke-toi-anchor.jpg` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1Z-Jkdgyv5wZjLaV2cgPsKYjCReWOsgbf`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-304` | anchor · `../../assets/anchors/04-cha-huyen-ong-phan-anchor.jpg` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1uDRlUDnjGPY-NKkplPgR1cGOFoAOhndL`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-305` | anchor · `../../assets/anchors/05-me-huyen-anchor.jpg` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1TXfKMVn61lYiFB0f36a4qezRvnwATHQ-`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-306` | anchor · `../../assets/anchors/06-vo-be-cua-cha-anchor.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1GBq66TSWOrAZdTTcgvPEOM6YSYfoOsKk`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-307` | anchor · `../../assets/anchors/07-kim-anchor.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1_kHezD-fzMitazWMZ6LAOk8_B5XRSFmo`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-308` | anchor · `../../assets/anchors/08-tan-anchor.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1vVY-mBaNRh6rcRgueuUSU7B-Ax2IYNwq`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-309` | anchor · `../../assets/anchors/09-luu-anchor.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1bZ2El11Pl05NpeO9775fKxXxzx2cxR8X`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-310` | anchor · `../../assets/anchors/10-ba-chu-anchor.webp` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1hjZP8DalVdR1PlgwR8Nk4F8B7I2zNhd8`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-311` | anchor · `../../assets/anchors/11-kim-huyen-wedding-anchor.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1dnOPwr5cbosK1ry4LTQ8wRFQGSY4Gok6`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-312` | anchor · `../../assets/anchors/12-huyen-den-do-anchor.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1JEGIzf_Fgkpt8Xd6G8Q0e_hwB4htLp38`; AI-generated in-house 2026-12-22/23 | In-house |
| `VA-313` | anchor Lưu chuẩn owner · `../../assets/anchors/09-luu-anchor-owner.png` | Google Drive: `AMN-16_lam-di-masters` (id `19OQ7GPTJF0AQIwBLk-h--TnptTArhAAu`), file id `1wWVUOxs0roeLi6LGyTEvRgaEtBKOvZFu`; owner gửi 2026-12-23, thắng `09-luu-anchor.webp` cũ, cảnh có Lưu bắt buộc đính refer | In-house |

## Take map Major ưu tiên 2 (owner duyệt 2026-12-23)

- PG02 ← `PG02-v5.webp` · sha256 `fb9e45ea0922c0b9cd6a9677b0dea4688f878b3fe8348bdf073e66c793ef3be1`
- PG03 ← `PG03-v6.webp` · sha256 `78a6dea348115caf30531b795efb8f72947ec56b8afa5792922191d19acf36ba`
- PG12 ← `PG12-v4.webp` · sha256 `4161b4af9c480a98dcfeddb3218ae2b9bb99998d6ac95bc371b8c36cf284e128`
- PG13 ← `PG13-v8.webp` · sha256 `29f161ea3f66fc0b10a21afd29f87f4cfad70661e3bf33c3b4eaf345489762ed`
- PG24 ← `PG24-v5.webp` · sha256 `369e566f1351d28711b4068bae2b037a0ea2d3561a377d2e67f178d94d768838`
- PG25 ← `PG25-v4.webp` · sha256 `5eb145cb75e0542710a8110b6b5aad1f3d912a980aba60da4cb1c6692acb17ba`
- PG26 ← `PG26-v9.webp` · sha256 `ce36ef10718dc994dce5c9a9378b0b073e61b66262208ab6305ab097cc548c2e`
- PG27 ← `PG27-v9.webp` · sha256 `4839c20069ef9b0facadcc6e7d233f3480f8be6fe05190b8d068be9db8c8f096`
- PG28 ← `PG28-v7.webp` · sha256 `c4411568c20d3c904f84a2e791de8846d00f94ee630b833614bdbbaec3b2a6ee`
- PG32A ← `PG32A-v6.webp` · sha256 `64028db727d22e28cad3d609327b040fb8b5e3d61d3a6b1a921b41a9d5f1396d`
- PG32B ← `PG32B-v8.webp` · sha256 `586ef37be8a334220145f8410e5d94459e0e1abc69b796b870e9221cc15f3c0b`
- PG43B ← `PG43B-v5.webp` · sha256 `759f29771e5650cb8ea9f44c23c589d5571ee09a5027c52af94581b43287ba13`
- PG46 ← `PG46-v4.webp` · sha256 `8040f2253bd668d6401034d519caa9ea1245c4f5e199e2c7fc1e7975ab1abc48`
- PG47 ← `PG47-v31.webp` · sha256 `0918f5df567cd44eecff10ad73a077e817f1e39e36284cd702b22787fe748e33`
- PG48 ← `PG48-v7.webp` · sha256 `1da6717ca289debc18b52b4e75fd44c25173274b7b5c3e787589cd3b62ca16b0`
- PG49 ← `PG49-v9.webp` · sha256 `1ae141fc57c050aca09330d2501ec4c174fc47adb8bfcb5bbfce1d8ad421e96e`
- PG50 ← `PG50-v14.webp` · sha256 `46a4ec80990d5ed6ebc41ebbf02460890c38c23108d173fc7c4a09e8b020e264`
- PG54 ← `PG54-v5.webp` · sha256 `185de97c452575b53f441a6499c7f70bd67f92cb11cb50b06b513ccc321519e9`
- PG56 ← `PG56-v5.webp` · sha256 `db47aed63398707af10a79b6821f281b6d0a76c031263131fd2f9bd762749ff7`
- PG61 ← `PG61-v3.webp` · sha256 `192ed776ff52c45815750dcc251dbbedfb1bc8780593fdd855e2e94d7524bad4`
- PG62 ← `PG62-v3.webp` · sha256 `37b84f8e71379097fa52e21a1ee9df9b938bbb8d56b20b23104b058cc01d5a07`

## Take map toàn khung + Lưu anchor (owner duyệt 2026-12-23)

20 trang gen lại toàn khung (bỏ band phụ đề, Huyền tóc dài đúng tuổi, Lưu theo anchor owner), canonical `images/PGxx.webp` 2048×1152, Drive file id giữ nguyên (update tại chỗ), md5 Drive khớp local 20/20. Anchor Lưu owner `VA-313` file id `1wWVUOxs0roeLi6LGyTEvRgaEtBKOvZFu`, folder đủ 82 file (69 master + 13 anchor).

- PG01 ← `PG01-full2.webp` · sha256 `ed6b88cc568e26493c4c1d82a731b77fc84bf9f911ac99a1f54ee5f454592f51` · Drive file id `1sE-imeOGlN7YHeT6Q7IIQGTcoghRvDcA`
- PG04 ← `PG04-full6.webp` · sha256 `2d57bca4b31668fe4bf106a482d09eba8c6f13f7353d8668cac708a36c778a04` · Drive file id `1Fy7uVPsJ0rdIKdp36R_v0vtelCuvaUk6`
- PG05 ← `PG05-full5.webp` · sha256 `c48f1baae158c54d6cd532fd58110fc8ed329ff650400ddd6eb99b758f692bc3` · Drive file id `1VnIh2uPDkQjl8GG24Y9YJvi1IgYns6L2`
- PG06 ← `PG06-full2.webp` · sha256 `ac2c2c80cfb486bc83e5444f2a2da44fe36162eed84d6b1cb8bfe5dccdc7b28a` · Drive file id `1RIwOxtce88r4JcGD1ZVlN33jab2Xm-2A`
- PG07 ← `PG07-full2.webp` · sha256 `60464c95af8163920bfc0afbc2f920615bdc92c1628e96855f539b8a94982c40` · Drive file id `1lYuxhSFdrBFreuLoWC_2DeG9qTAxh1IX`
- PG11 ← `PG11-full9.webp` · sha256 `703ba10bfe163a6da887cc2df730ce6ebeb20ab31aea34e855e1a65d6a08d607` · Drive file id `1oXe4CeAtBZ_Utmzmg43RxZzcKbxBrq5P`
- PG12 ← `PG12-full4.webp` · sha256 `fdc377878c458b639e3f0abc88beaf5544e511af516fb78155382c5ca23b6237` · Drive file id `1uKWuCGf4PvTAeFj9dVS18ZUevzhp0SmX`
- PG13 ← `PG13-full1.webp` · sha256 `bd9cf57dfcd7d6e41513b292db28b9cf3c3a7e6c8278ddc0a25780b3bdc92383` · Drive file id `1tP9Vs2oQFDFcks9HFZzdw6h6UDxS-Hd9`
- PG14 ← `PG14-full9.webp` · sha256 `68eddecadd8898009416495769f42a85474964b773b80a196d7192953595e3a6` · Drive file id `1AUNUkhdpDqkavkcuHDcIRSdSlSrJIA2Y`
- PG15 ← `PG15-full3.webp` · sha256 `96d25bbe0dc889996d98c6fbd4b40d71fb7735faa2ea365f260651b6fb733c3d` · Drive file id `1tlW0lv--fb45-fVy5MpgaIzqrNBUm2GA`
- PG16 ← `PG16-full8.webp` · sha256 `27c2f6b5e1c46a19203e53e7130649713a639af80ae8e1f1365fea894a690ae0` · Drive file id `1_VFAOqOTA4FFkl9aYqSav0Qak_AGjV-N`
- PG17 ← `PG17-full6.webp` · sha256 `8c53f81b77d34808baa27dc43597c6fbfe91bb0f5820e1e0f30b89f72862f70c` · Drive file id `1DCs5A2JZ5JDuoSFkIgQN5Axydbm9b-22`
- PG18 ← `PG18-full2.webp` · sha256 `f88cca180684c13a64445067c3e7be4fb3b5a45b6a26132ed6fe591ff94bceef` · Drive file id `1pqvzcrx6zM0aynvKDVlHoZhcGWBM4oGy`
- PG19A ← `PG19A-full3.webp` · sha256 `e4e07975f620444f4722a5a8ac61e814aff3a1af108436bcf4e0c966c8891716` · Drive file id `1RoIsU97yMmae660p6ylLShjlFOWZghup`
- PG19B ← `PG19B-full3.webp` · sha256 `4a4eaf5fd6e78a7a3bdeb855d266733033adfaa1830f232976324f8e1976bfdf` · Drive file id `1F0lkokQ8o48UxdaLN4hVFu2KbRzMVrBv`
- PG20 ← `PG20-full1.webp` · sha256 `384c9349a2062d9242203d680f4f59f5037db9a6bc04eb008b4936f3c7a3c6ab` · Drive file id `1ViQm7tV4_mIPpIuTMIBGG2vDW9YYDfTV`
- PG22 ← `PG22-full4.webp` · sha256 `4188ca2b60bdc14e9e13fe7ad9196c6792840f147c7a8423f0b04b017fb516e0` · Drive file id `17hxZ_Qg7dUIijiPavZjrhc626x6C-HFv`
- PG44A ← `PG44A-full5.webp` · sha256 `2289ccaec5fd3cf8f9a0a38cce8bc8b239649d2c8676a0d5c82b6ff6d33bbed4` · Drive file id `1UwpwubmGsWaVH_e5M8ksTaXoGy-IxJLq`
- PG53 ← `PG53-full1.webp` · sha256 `aa1fa25196d215927c59f71644c892d2acbf00d847aa036d18b5454db5d18319` · Drive file id `1k5mSjQwtZbGHW31IgmCdLuLTPzV0av8I`
- PG59 ← `PG59-full2.webp` · sha256 `be63e141bbbb7e87ffbf4c28f236d45c22e25f9efd8709f6f5d721197c1fa18e` · Drive file id `1zmFwhvSxgMfdpNQhswDa95yO3VExYuTy`

## Inset toàn phim (VA-4xx, owner duyệt push 2026-12-23)

528 hình distinct bản timeline đang dùng (inset gen + crop panel), review độc lập từng chương hết REVISE, gen theo ý đồ điện ảnh, đính refer master/anchor/style. Bytes ở Google Drive `AMN-16_lam-di-masters/insets/<chương>/` (folder insets id `1q6x4Hairt_DITBxH8MnTTvguQSZ7PpzU`), verify 528/528 md5+size khớp local 2026-12-23. Chi tiết từng file (VA id, timeline path, Drive folder/file id, md5, size) ở `insets-manifest.tsv` cạnh register này; máy nhận pull main, đọc manifest, tải Drive về đúng `images/insets/<chương>/<file>` rồi mới dựng timeline.

| ID | Chương | Số hình | Timeline path | Drive folder | Nguồn | Licence |
|---|---|---:|---|---|---|---|
| `VA-401`–`VA-470` | inset/crop SC01-07 | 70 | `images/insets/sc01-07/` | Google Drive: `AMN-16_lam-di-masters/insets/sc01-07` (id `177lgJJaA8eQp3YQ4OIHOLUtPRi5F_I2f`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |
| `VA-471`–`VA-640` | inset/crop SC08-21 | 170 | `images/insets/sc08-21/` | Google Drive: `AMN-16_lam-di-masters/insets/sc08-21` (id `1EJBevjaybsyrZ1BVvdMwQrb3x1mtvcdh`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |
| `VA-641`–`VA-740` | inset/crop SC22-33 | 100 | `images/insets/sc22-33/` | Google Drive: `AMN-16_lam-di-masters/insets/sc22-33` (id `1YdKZ8KH4JQ1lRfAPqGSRMtat0bJQHejx`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |
| `VA-741`–`VA-821` | inset/crop SC34-43 | 81 | `images/insets/sc34-43/` | Google Drive: `AMN-16_lam-di-masters/insets/sc34-43` (id `1CV59w5l7TRlSBZpFMy5YH6oCjJ84Kw7o`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |
| `VA-822`–`VA-880` | inset/crop SC44-54 | 59 | `images/insets/sc44-54/` | Google Drive: `AMN-16_lam-di-masters/insets/sc44-54` (id `1bv-dX8V40awR711J-Mb2362h-BW0DdXO`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |
| `VA-881`–`VA-928` | inset/crop SC55-64 | 48 | `images/insets/sc55-64/` | Google Drive: `AMN-16_lam-di-masters/insets/sc55-64` (id `13jEFmPicI7tCkmy7c8HgLP9gpoPYGh_C`), file id từng hình trong `insets-manifest.tsv` | AI-generated in-house 2026-12-23 | In-house |

Beat/job điện ảnh + timeline draft + review từng chương ở `beats/` (BEATS-*.md, REVIEW-*.md, timeline-*.json); contact sheet manifest ở `CONTACT-SHEETS-MANIFEST.md`. Voice SC08–64 chưa có, timeline SC08–64 là draft chờ voice; T002/T012 cần gen lại voice theo câu “phố đèn đỏ”.
