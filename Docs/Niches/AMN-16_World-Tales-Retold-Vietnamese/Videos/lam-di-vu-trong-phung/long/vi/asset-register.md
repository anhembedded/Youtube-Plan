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
