# LH-VI-44 — Video test 5 phút QC-43, chạy vidkit trên PC repo Youtube-Plan

Owner duyệt layout 42 (2026-12-28). Phạm vi test: SC01–07, VO-001..028, ~5:07 (SC01–08 là 6:20 nên cắt SC08 cho đúng ~5 phút).
Theo QC-43: hình layout42 ngang SC01/03/06 (20% trên trống cho sub, góc dưới trống cho inset, không che mặt/Cậu Vàng), inset/badge mỗi cảnh chỉ hiện 4,5s đúng dòng setup rồi tắt trước punchline, polygon inset ngang 24% rộng góc dưới / dọc 40% bên trái đáy 78%, chuyển cảnh từng cảnh DOC-37 (crossfade/slide/wipe/circle), karaoke theo pack AMN-16.

## Chạy trên PC (repo D:\GitHub\Youtube-Plan)
Giải nén gói này vào gốc repo (giữ nguyên cây Docs/...), rồi chạy trong terminal tại gốc repo:

```bat
vidkit video-check Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lao-hac-nam-cao\produce\VP-999_vi-ngang
vidkit video-make Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lao-hac-nam-cao\produce\VP-999_vi-ngang --quality sample
vidkit video-make Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lao-hac-nam-cao\produce\VP-999_vi-doc --quality sample
```

Lưu ý thật: Muse không có kênh terminal trên PC owner (Windows app chặn terminal/scripting) nên không tự bấm chạy vidkit trên PC được; gói đã kiểm video-check/lint ở máy Muse bằng vidkit nguồn repo, bản xem thử LH-VI-VIDEO-44 render tương đương để duyệt ngay. Chưa đăng.
