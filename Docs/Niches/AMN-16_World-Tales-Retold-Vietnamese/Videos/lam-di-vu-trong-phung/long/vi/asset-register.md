# VP-098_vi: dựng lại test v11 của Làm Đĩ

Dự án vidkit dựng lại bản test 35 giây (1280×720) đã chốt ở [Chốt test v11](../../owner-review/Chot-test-v11.md). Tranh và tiếng lấy từ chính tệp [bản test](preview/Lam-Di-TEST-v11.mp4).

Giới hạn: giọng và nhạc đã trộn chung nên không sửa riêng được; tranh chỉ có 720p; tiêu đề vàng ghép lại từ khung sau; phụ đề karaoke của bản gốc không in lên hình (bản ngang chỉ mang phụ đề dạng track, D-186).

Đây không phải bản để đăng, nên `build-manifest.json` nằm trong `build/` (không vào Git) và chưa có `Publish-Pack.md`. Muốn đăng thì chạy lại `video-make`, commit manifest và viết gói đăng.

## Asset register

| ID | Asset & file | Source | Licence |
| :--- | :--- | :--- | :--- |
| `VA-01` | lớp học · `images/rebuild-v11/VA-01_lop-hoc.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-02` | nhà thổ, một khung · `images/rebuild-v11/VA-02_nha-tho.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-03` | nhà thổ, hai khung · `images/rebuild-v11/VA-03_nha-tho-hai-khung.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-04` | cuốn vở · `images/rebuild-v11/VA-04_cuon-vo.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-05` | thẻ chặng 1/4 · `images/rebuild-v11/VA-05_the-chang-1.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-06` | bữa cơm nhà ông phán · `images/rebuild-v11/VA-06_bua-com.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-07` | mẹ con, hai khung · `images/rebuild-v11/VA-07_me-con.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-08` | phả hệ: vợ cả · `images/rebuild-v11/VA-08_pha-he-1.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-09` | phả hệ: thêm cha · `images/rebuild-v11/VA-09_pha-he-2.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-10` | phả hệ: thêm vợ bé · `images/rebuild-v11/VA-10_pha-he-3.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-11` | phả hệ đầy đủ · `images/rebuild-v11/VA-11_pha-he-day-du.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-12` | mẹ gạt, ba khung · `images/rebuild-v11/VA-12_ba-khung.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-13` | mẹ gạt, ba khung và ô bàn tay · `images/rebuild-v11/VA-13_ba-khung-tay-gat.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
| `VA-14` | thẻ câu Lấy chồng sẽ rõ · `images/rebuild-v11/VA-14_cau-lay-chong.jpg` | Cắt từ Lam-Di-TEST-v11.mp4 (hình AI vẽ, bản test của người làm) | In-house |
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
