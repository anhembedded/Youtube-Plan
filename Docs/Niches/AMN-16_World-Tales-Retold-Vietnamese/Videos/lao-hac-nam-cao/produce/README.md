# Produce — Lão Hạc

Script dựng test FFmpeg tại đây; final vidkit 1920×1080 / dọc 1080×1920 chỉ sau owner duyệt giọng + final.
Export Windows: H.264 High/yuv420p, `-c:v libx264 -profile:v high -pix_fmt yuv420p -color_range tv -movflags +faststart`.
Không nén video; file lớn chia phần MP4 + ghép Windows.
