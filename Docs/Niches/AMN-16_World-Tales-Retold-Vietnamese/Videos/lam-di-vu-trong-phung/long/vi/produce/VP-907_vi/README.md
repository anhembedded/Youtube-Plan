# VP-907 — Làm Đĩ SC01 animatic

Clone từ VP-906 (cinematic-fullbleed), timeline chỉ cảnh 01: 51 nhịp hình, 34 take, voice locked-2026-12-27 đủ 35/35 câu (tổng VO 180,8 s), BGM-35 chia 4 đoạn mức theo 06b (hook / màn đen tựa / nhà người kể / phòng đèn đỏ), SFX + ambience theo cue ASC-01 (19 foley + bed room tone/jazz qua tường/phố đêm/mưa/J-cut trống trường), hero 2.5D KF01a + KF06a (parallax nhỏ theo QA Minor), hạt đỏ đúng màu phòng + candle-bokeh nhà người kể. Tổng 249,2 s. Preview 480p@10fps: -14,6 LUFS, TP -1,4 dBTP. Chưa commit/push, chờ owner duyệt.

Camera fix 2026-12-30 (sau pull VidKit `e0814a032`): khóa `ease` sai → `easing`; các clip cùng master dùng một đường camera liên tục (zoom/pan/focal khớp vị trí + vận tốc ở chỗ nối, `linear` để factory ghim `camera_seconds` theo slot), zoom ≥1,02 khi pan để crop không clamp đảo focal; clip đơn `smooth`. Lint còn 2 cảnh báo `LINT-CAM-CONT` có chủ ý: thoát hero depth KF01a→KF01b và thoát macro KF06d→KF06e, cả hai qua dissolve.
