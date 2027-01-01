# D-252 — Chuẩn đóng gói Series (`CH-10`), `BP-07`, `PRO-026` & Full Score `stem-v3` cho *Làm Đĩ* (`AMN-16`)

**Scope:** [`AMN-16`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Niche.md) · *Làm Đĩ* (`VP-907_vi`) · [`CH-10`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/Series-Packaging-and-End-Screen.md) · [`BP-07`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/README.md) · [`PRO-026`](../../Tasks/proposal/PRO-026.md)
**Date:** 2027-01-01
**Status:** Accepted
**Decided by:** Owner (`Nathan Tran`) trong chat ngày 2027-01-01

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã đo hoặc xác nhận từ tệp nguồn |
| 🟢 Owner decision | chủ kênh chốt trực tiếp |

## 1. Context

Sau khi dựng hoàn chỉnh `VP-907_vi` (`22` phần / `2:04:36`, `SC-01..20` + `Epilogue 60 s`), các vấn đề chất lượng thực tế được chủ kênh phát hiện trực tiếp khi nghe/xem bản dựng gồm:
- Độ phủ nhạc nền ban đầu thấp (`27.5%`), một bài `BGM-45` chiếm gần `39%` tổng thời lượng nhạc, `Epilogue` rơi mức âm lượng (`-25.7 LUFS` ở `0–50 s`) và có đường nối lặp `BGM-39`.
- Tiếng ồn trắng do `SFX` bị đẩy gain quá mức trên các file nền nhỏ (đã khắc phục ở commit `7d38c4cb`, trần `+6.0 dB`).
- Giao diện chữ `FX-22` / `FX-29` thiếu chất điện ảnh văn học thập niên 1930.
- Chiến lược tách video dài thành từng tập nhỏ để đăng thử trên YouTube cần chuẩn hóa mở/kết mà không cắt phá mạch cảm xúc.

## 2. Decisions (🟢 Owner decision)

1. **Full Score `Option C` & bộ trộn `stem-v3` (`9ec96936`):** tạo thêm `10` bản nhạc không lời mới (`BGM-47..56`, `960.24 s`, chi `13,204` tín dụng `eleven_music_v2_5` trên gói Creator), nén trước `LRA` cho `BGM-36/44/45`, nâng độ phủ nhạc lên `67.3%`, thay đoạn nối `BGM-39` bằng `BGM-56`, áp `stem-v3` (`ratio=1.8`, `POCKET_EQ_BGM -1.5 dB`, `bed_below_db: [0, 30]`, `lint.bed_db_range: [10, 16]`) và dùng bản mưa ấm `SFX-88_warm`.
2. **Thẩm mỹ chữ điện ảnh `PRO-026` — `Accepted B` (`582260cd`):** áp kiểu chữ văn học thập niên 1930 (`SourceSerif4`, đường chỉ đồng, nền tối mờ dịu) cho toàn bộ `8/8` lớp phủ `FX-22` / `FX-29` trên `VP-907_vi`.
3. **Chiến lược Series & Tập Mũi Nhọn (`CH-10` + `BP-07`):**
   - **Không** áp công thức chia `7` tập cứng; chủ kênh tự quyết điểm cắt tập theo cảm xúc sau khi xem `22` MKV từng cảnh.
   - Ưu tiên **chất lượng hơn tiết kiệm tín dụng**: được phép tạo thêm lời thoại nối/mở/kết mới khi cần nâng trải nghiệm.
   - Đăng **một tập hay/gây tò mò nhất trước** (*Cold-Entry / Flagship*); chọn **`SC-03` — “Quần trắng bị gọi là đĩ”** làm **Tập #1**, kèm nguyên văn Hook & CTA đã khóa tại [SERIES_EP01_SC03.md](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/SERIES_EP01_SC03.md).
   - Chuẩn hóa bộ `5` màn hình `SCR-01..05` (`BP-07`), trong đó `SCR-01` & `SCR-04` riêng cho Tập #1 dùng **ảnh đẹp cuốn hút nhất của Huyền (cô dâu / Phố Đèn Đỏ)** thay vì nền đạo cụ mờ quá tối.
4. **Dâng nhạc ở đoạn trống lời mở/kết (`Cách C`):** hiện tại dùng điều chỉnh mức nhạc thủ công theo đoạn ở `SCR-01` và `SCR-04` để nghe êm tự nhiên, không gây bơm/giật nhạc giữa câu thoại; chưa bật cơ chế tự động toàn cục khi chưa đo đủ trường hợp `[NO-HUMOR ZONE]`.

## 3. Consequences

- Toàn bộ quy chuẩn kênh mới nằm ở [`CH-10`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/Series-Packaging-and-End-Screen.md) và [`BP-07`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Channel/visual-references/README.md).
- Thiết kế âm thanh của *Làm Đĩ* được đồng bộ tại [06b_AUDIO_DESIGN.md §6](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/06b_AUDIO_DESIGN.md#6-cập-nhật-sản-xuất-thực-tế-2027-01-01--option-c-stem-v3--trần-sfx).
- Biên bản kiểm định hợp nhất lưu tại [08_FINAL_QC.md](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/08_FINAL_QC.md).
- Tập #1 (`SC-03`) đang ở bước hoàn thiện màn hình `v2` → dựng master `1080p` → kiểm định độc lập trước khi trình chủ kênh duyệt đăng.
