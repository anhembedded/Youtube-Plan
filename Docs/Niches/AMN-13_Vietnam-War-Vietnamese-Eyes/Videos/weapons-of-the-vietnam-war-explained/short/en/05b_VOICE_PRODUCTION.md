# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟢 Sẵn sàng tiền kỳ (`QG-5 PASS` sau đối chiếu `AA-22`/`AA-23` · **`153` từ đọc thực tế @ `165 WPM` = `55.6 s` VO + `4.0 s` khoảng lặng = `1:08` cửa sổ** · *Chờ Owner cấp phép/chạy TTS tại Tầng 8*)
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, `Pass C`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** nhịp ngắn `9:16`, hoặc giọng người thật do Owner chọn ở Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` | Gọn, sắc, tò mò tự nhiên; giữ chất đối chiếu bảo tàng trên feed dọc thay vì gào thét câu view. |
| **Engine / Model & Ngôn ngữ** | `ElevenLabs` · English (`en`) *(không nhúng `[ ]` audio tags)* | Dùng câu ngắn dứt khoát và tách `T01..T12` theo `D-212`. |
| **Tốc độ đọc tham chiếu (Speed / WPM)** | `1.0 – 1.05` (`165 WPM` `basis=effective`, vùng chuẩn `160–180 WPM`) | Bắt nhịp nhanh của Shorts/Reels nhưng vẫn kịp cho mắt nhìn hình đối sánh `VA-08` vs `VA-07/41`. |
| **Sắc thái biểu cảm** | Tò mò ngay từ câu mở `0:01` (`Puzzle Pieces Clicking`), rõ ràng khách quan khi lật trang `DIA` (`B04–05`). | Không nhấn giọng giật gân; giữ ranh giới phi thao tác. |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz`, chuẩn đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Thuật ngữ / Tên gốc trong `05` | Chữ viết trong `TTS` (`05b`) | Hướng dẫn đọc / `/IPA/` tham khảo | Mục cần nghe kiểm tại Tầng 8 |
| :--- | :--- | :--- | :--- |
| `PPSh-41` | `P-P-Sh-forty-one` | `pee-pee-esh FORTY-one` | Đảm bảo âm `Sh` rõ ràng, không vấp chữ (`B02`). |
| `Z1` / `MAT-49` | `Z-One`, `M-A-T-forty-nine` | `zee WUN`, `em ay tee FORTY-nine` | Đọc tách từng chữ cái `M-A-T` gọn trong `1` hơi (`B03`). |
| `K-50M` | `K-Fifty-M` | `kay FIFTY em` | Giữ trọng âm sạch cạnh trang `VA-41` (`B05`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp `video-retime` (`D-212`)

- Không nhúng `<break>`, `[pause]` hay thẻ diễn xuất `[ ]` vào văn bản TTS; `T01..T12` xuất từng câu riêng đặt `start` trên `timeline.json`.

| Khoảng lặng / Hold | Vị trí (`Beat` & Thời điểm) | Thời lượng | Mục đích & Nền âm thanh đi kèm |
| :--- | :--- | :---: | :--- |
| **Hold 1** | Đầu **`B01`** (`0:00.0 – 0:01.0`) | **`1.0 s`** | Mắt lướt feed bắt cặp đối xứng `1941 vs 1962` trước khi câu hỏi vang lên. |
| **Hold 2** | Đầu **`B04`** (`0:36.0 – 0:37.0`) | **`1.0 s`** | Mở trang `VA-41` (`DIA DST-1110H-394-76, p. 81`) đủ rõ để mắt đọc tiêu đề. |
| **Funnel Hold** | Cuối **`B06`** (`1:06.0 – 1:08.0`) | **`2.0 s`** | Giữ collage & vùng chạm Related Video (`D-088`) sạch trong safe zone `9:16`. |

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — `T01..T12`)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | Same gun barrel, two different silhouettes. | `T01_narrator_two_silhouettes.mp3` |
| `T02` | `B01` | Narrator | Why did this nineteen sixty-two firearm carry traces of three countries? | `T02_narrator_three_countries_q.mp3` |
| `T03` | `B02` | Narrator | Start in nineteen forty-one, when Soviet factories built a World War Two submachine gun called the P-P-Sh-forty-one. | `T03_narrator_ppsh41_1941.mp3` |
| `T04` | `B02` | Narrator | China later built its own copy—the Type Fifty—and supplied it south. | `T04_narrator_type50_south.mp3` |
| `T05` | `B03` | Narrator | In nineteen sixty-two, North Vietnam's Z-One workshop shortened the barrel shroud for jungle mobility. | `T05_narrator_z1_short_shroud.mp3` |
| `T06` | `B03` | Narrator | Engineers swapped seventy-one-round drums for curved magazines and a wire stock inspired by France's M-A-T-forty-nine. | `T06_narrator_mat49_wire_stock.mp3` |
| `T07` | `B04` | Narrator | That origin isn't rumor. | `T07_narrator_not_rumor.mp3` |
| `T08` | `B04` | Narrator | It's inside American intelligence archives. | `T08_narrator_intel_archives.mp3` |
| `T09` | `B05` | Narrator | Page eighty-one of the Defense Intelligence Agency's recognition guide logs the K-Fifty-M beside its foreign ancestors. | `T09_narrator_dia_p81_log.mp3` |
| `T10` | `B05` | Narrator | Open files still leave factory totals unconfirmed, yet this object captures wartime adaptation. | `T10_narrator_totals_unconfirmed.mp3` |
| `T11` | `B06` | Narrator | Across Vietnam, dozens of weapons carried stories just as layered. | `T11_narrator_dozens_layered.mp3` |
| `T12` | `B06` | Narrator | Explore the full collection in The Weapons of the Vietnam War Explained. | `T12_narrator_funnel_bridge.mp3` |

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` — Kiểm khớp `AA-22`)

### `B01` (`0:00.0 – 0:08.0` · `non_vo=1.0s` + `18` từ = `6.5s` trong `7s` khả dụng)
```text
Same gun barrel, two different silhouettes. Why did this nineteen sixty-two firearm carry traces of three countries?
```

### `B02` (`0:08.0 – 0:22.0` · `35` từ = `12.7s` trong `14s` khả dụng)
```text
Start in nineteen forty-one, when Soviet factories built a World War Two submachine gun called the P-P-Sh-forty-one. China later built its own copy—the Type Fifty—and supplied it south.
```

### `B03` (`0:22.0 – 0:36.0` · `37` từ = `13.5s` trong `14s` khả dụng)
```text
In nineteen sixty-two, North Vietnam's Z-One workshop shortened the barrel shroud for jungle mobility. Engineers swapped seventy-one-round drums for curved magazines and a wire stock inspired by France's M-A-T-forty-nine.
```

### `B04` (`0:36.0 – 0:42.0` · `non_vo=1.0s` + `9` từ = `3.3s` trong `5s` khả dụng)
```text
That origin isn't rumor. It's inside American intelligence archives.
```

### `B05` (`0:42.0 – 0:56.0` · `32` từ = `11.6s` trong `14s` khả dụng)
```text
Page eighty-one of the Defense Intelligence Agency's recognition guide logs the K-Fifty-M beside its foreign ancestors. Open files still leave factory totals unconfirmed, yet this object captures wartime adaptation.
```

### `B06` (`0:56.0 – 1:08.0` · `22` từ = `8.0s` trong `10s` khả dụng + `non_vo=2.0s` cuối)
```text
Across Vietnam, dozens of weapons carried stories just as layered. Explore the full collection in The Weapons of the Vietnam War Explained.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| **Thời lượng tính (`Calculated`)** | **`55.6 s` lời + `4.0 s` khoảng lặng tách riêng = `59.6 s` hoạt động trong cửa sổ `68 s` (`1:08`)** | `05_SCRIPT.md` (`153` từ đọc đã mở gạch nối @ `165 WPM` `basis=effective`); toàn bộ `6/6` beat vừa khung. |
| **Giọng thử / Giọng cấu hình / Nghe kiểm tra** | *Chưa đo (`Unmeasured / Pending Owner TTS`)* | Thu `T01..T12` (`D-212`) và kiểm phát âm thực tế tại Tầng 8 trước `HG-3`. |
