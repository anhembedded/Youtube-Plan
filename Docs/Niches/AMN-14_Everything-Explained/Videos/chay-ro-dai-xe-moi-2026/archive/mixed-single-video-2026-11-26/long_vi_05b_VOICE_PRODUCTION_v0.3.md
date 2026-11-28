> **[ARCHIVED — SUPERSEDED BY D-170 (2026-11-27)]** Bản nháp hỗn hợp một video đơn lẻ cũ (`long/vi/05b_VOICE_PRODUCTION.md`); lưu trữ để đối chiếu lịch sử.

# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** Xe máy mới mua: Chạy rô-đai thế nào cho đúng? (`chay-ro-dai-xe-moi-2026`)
- **Định dạng:** Bản dài 16:9
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-14_Everything-Explained` (`ConMeoBietBoi` · `TOPIC-09`)
- **Phiên bản:** `v0.3` (Đồng bộ 1:1 với `05_SCRIPT.md` `v0.3` — gỡ toàn bộ từ ngầm định kỹ thuật cho chuẩn lớp 9, `VD-12`)
- **Ngày lập:** 2026-11-26
- **Trạng thái:** 🟢 Pass (`QG-5`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [ ] Giọng đọc AI (Theo nhà cung cấp đã được duyệt trong danh mục công cụ của dự án).
- [x] Giọng đọc người thật / Owner tự thu (theo `Q-035`, `D-045` và `03_STYLE_GUIDE.md §2`).

### Thông số Kỹ thuật:
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | Giọng thật của Owner (`Nathan Tran`) — micro gần, thu khô trong phòng yên tĩnh | Giọng người anh/kỹ sư nói chuyện đời thường với người lần đầu mua xe |
| **Tốc độ đọc mục tiêu (WPM)** | `~145` từ/phút (trong dải `120–145` WPM của `Profile B`) | Nhịp chắc gọn, dễ hiểu với người chưa biết gì về máy móc |
| **Sắc thái biểu cảm** | Thẳng thắn thực dụng kết hợp tò mò (`~80%` kể trực diện; `~20%` tổng hợp lắng đọng ở `B14–B17`) | Giải thích bằng hình dung trước khi gọi tên, không giảng bài |
| **Xử lý âm thanh thô** | Lọc ồn phòng nhẹ, De-ess vừa phải, High-pass `80 Hz`, chuẩn hóa đầu ra `-14 LUFS` / `<= -2.0 dBTP` khi trộn `vidkit` (`D-135`) | Sạch, rõ phụ âm trên loa điện thoại |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

| Từ ngữ gốc trong kịch bản | Cách viết / Đọc chuẩn cho Owner (và AI dry-run nếu dùng) | Chuẩn quốc tế / Ý nghĩa | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| `rô-đai` | rô-đai | `/roʊ.daj/` (Việt hóa từ *rodage*) | Thuật ngữ quen dùng tiếng Việt |
| `xi-lanh` | xi-lanh | `/si.laŋ/` (Việt hóa từ *cylindre*) | Chiếc ống kim loại rỗng đốt xăng (`B03`) |
| `piston` | pít-tông | `/ˈpɪs.tən/` | Cục kim loại trụ tròn chạy lên xuống (`B03`) |
| `xéc-măng` | xéc-măng | `/sɛk.maŋ/` (Việt hóa từ *segment*) | Hai nhóm vòng mỏng quanh thân piston (`B03`) |
| `crosshatch` | cờ-rót-hát *(hoặc đọc tiếng Anh rõ nhẹ /ˈkrɒs.hætʃ/)* | `/ˈkrɒs.hætʃ/` | Đường rãnh chéo giữ dầu (`B04`) |
| `Honda` | Hon-đa | `/ˈhɒn.də/` | Hãng xe máy |
| `Wave Alpha` | Uây An-pha | `/weɪv ˈæl.fə/` | Mẫu xe số Honda VN |
| `Vision` | Vi-dần | `/ˈvɪʒ.ən/` | Mẫu xe tay ga Honda VN |
| `Winner X` | Uyn-nơ Ích | `/ˈwɪn.ər ɛks/` | Mẫu xe côn tay Honda VN |
| `Yamaha Exciter` | Ya-ma-ha Ích-xai-tơ | `/ˈjɑː.mə.hɑː ɪkˈsaɪ.tər/` | Mẫu xe côn tay Yamaha (`B11`) |
| `Maldives` | Man-đi-vơ *(hoặc Man-đai)* | `/ˈmɔːl.diːvz/` | Thị trường bản HDSD `SRC-490` |
| `VinFast Feliz` | Vin-phát Phê-lít | `/vɪn.fɑːst feɪˈlis/` | Mẫu xe máy điện (`B12`) |
| `ki-lô-mét` | ki-lô-mét | `/ˈkɪl.ə.miː.tər/` | Đọc trọn tiếng Việt rõ ràng |
| `5.000` / `7.500` vòng/phút | năm nghìn / bảy nghìn năm trăm vòng mỗi phút | — | Tốc độ quay của máy (`B11`) |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Bản Đọc Sạch (`SRC-153`, `GUIDE_VOICEOVER_WRITING.md §4.3`)

- **Nguyên tắc tách bản đọc:** Toàn bộ khối ```text``` dưới đây đã **gỡ sạch mọi mã `[F-n]`/`[I-n]`/`[H-n]`/`[U-n]`**, không dùng thẻ SSML `<break>`, không ghi `[pause x.xs]` trong lời đọc (`strip_voice_tags.py` clean).
- **Ghi chú `video-retime` cho khâu dựng `vidkit` (`Profile B` `1.0–2.5 s` Room Tone):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ ~1.2 s Room Tone nhẹ sau Beat B02 (cuối SEQ-01, ~0:40).`
  - `[Ghi chú dựng — Khoảng lặng 2]: Chèn/giữ ~1.5 s Room Tone nhẹ ở chuyển tiếp Beat B10 -> B11 (cuối SEQ-03, ~5:15).`
  - `[Ghi chú dựng — Khoảng lặng 3]: Chèn/giữ ~1.8 s Room Tone nhẹ sau Beat B15 (cuối SEQ-04, ~8:15).`

---

### Bản đọc Sạch theo từng Beat (`B01` – `B17`)

#### `B01` (`0:00–0:25`)
```text
Xe mới mua thì cứ chạy nhẹ nhàng là tốt? Không hẳn.
Xe đời mới gia công chính xác rồi thì không cần rô-đai? Cũng chưa chắc.
Nếu Bạn vừa có chiếc xe đầu tiên của mình thì, có những điều cần hiểu trước khi quyết định cách sử dụng và chăm sóc nó.

Trước hết hãy xem hết video này vì tôi hứa nó sẽ ...
```

#### `B02` (`0:25–0:40`)
```text
Tập này ta nói về xe số, xe tay ga và xe côn tay (hiện chiếc exciter và ghi dòng chữ xe bắt chó).
Còn xe máy điện chạy bằng pin và mô-tơ nên cấu tạo khác hẳn.

Nhưng vì sao một chiếc xe xăng mới tại cửa hàng lại cần chạy rô-đai?

Câu trả lời nằm bên trong một chiếc ống kim loại nhỏ ngay giữa động cơ.
```
*(Ghi chú dựng — Khoảng lặng 1: giữ `~1.2 s` Room Tone nhẹ sau câu cuối `B02` trước khi vào `B03`.)*

#### `B03` (`0:40–1:15`)
```text
Hãy tưởng tượng bên trong máy xe xăng có một chiếc ống kim loại rỗng để đốt cháy xăng.

Chiếc ống đó gọi là xi-lanh.

Chạy lên xuống khít sát bên trong ống là một cục kim loại trụ tròn gọi là pít-tông.

Mỗi lần xăng nổ ở phía trên, cục pít-tông bị đẩy tụt xuống để kéo bánh xe quay.

Nhưng nó không cọ trần vào thành ống. Quanh thân nó có hai nhóm vòng kim loại mỏng, gọi là xéc-măng: vòng trên giữ kín hơi nổ, vòng dưới gạt đều lớp dầu nhớt.

Vì mấy mặt kim loại này mới lần đầu ép vào nhau, những cây số đầu quyết định độ êm lâu dài.
```

#### `B04` (`1:15–1:55`)
```text
Nhìn bằng mắt thường, mặt trong của ống xi-lanh trông rất bóng.

Nhưng khi soi thật gần, nhà máy lại cố ý mài các đường rãnh chéo li ti đan nhau, gọi là vân crosshatch. 

Nếu thành ống trơn tuột như mặt gương, dầu nhớt sẽ trượt hết xuống đáy. Mấy rãnh nhỏ đó giữ lại một màng dầu cực mỏng để các vòng xéc-măng trượt lên xuống mà không bị khô cháy. Hiểu lớp dầu mỏng này, bạn sẽ thấy vì sao xe mới cần chạy nhẹ nhàng đúng hướng dẫn để mọi thứ ăn khớp nhịp nhàng.
```

#### `B05` (`1:55–2:20`)
```text
Hiện đại hơn nữa, các đỉnh nhọn vi mô trên bề mặt đó đã được nhà máy mài bằng sẵn trước khi giao xe. Giống như san phẳng ngọn núi chỉ để lại thung lũng sâu bên dưới chứa dầu. Vì thế, câu nói xe đời mới làm chuẩn rồi thì khỏi rô-đai là chưa đủ. Làm bề mặt kỹ chỉ giúp mau khớp hơn. Nó không bỏ hẳn bước chạy rà, và chạy rà cũng không phải cố làm hỏng máy.
```

#### `B06` (`2:20–2:45`)
```text
Ta đã hiểu vì sao máy mới vẫn cần thời gian khớp với nhau. Nhưng khi dắt xe ra đường thật, bạn chạy chậm cỡ nào, chở nặng ra sao hay có cần đứng nổ máy chờ không. Cùng xem ngay những việc nên làm và tránh.
```

#### `B07` (`2:45–3:25`)
```text
Trước hết là quy định ghi trong sách và trang hỏi đáp của Hon-đa Việt Nam. Trong năm trăm cây số đầu, bạn tránh vặn hết ga và tránh thốc ga tăng tốc đột ngột. Đừng chạy đường dài mãi ở đúng một tốc độ. Về tải nặng, Hon-đa khuyên không chở quá sáu mươi phần trăm sức chở tối đa của xe, tức cỡ hơn nửa mức tải cho phép. Nhớ đây là sức nặng chở trên xe trong ví dụ của Hon-đa, không phải độ vặn tay ga hay luật chung cho mọi hãng.
```

#### `B08` (`3:25–4:05`)
```text
Tài liệu kỹ thuật động cơ giải thích phần nào lý do phía sau. Khi bạn thay đổi tốc độ vừa phải, máy được chạy qua nhiều mức nặng nhẹ khác nhau thay vì đứng mãi một nhịp. Lực đẩy từ hơi xăng cháy cũng góp phần ép mấy vòng xéc-măng áp sát thành ống hơn ở một số tình huống. Đó là suy luận liên quan, không phải nguyên nhân duy nhất. Còn theo khuyến cáo của hãng xe, thốc ga hay chở quá nặng sớm dễ khiến chỗ kim loại mới cọ vào nhau bị nóng gắt và quá sức.
```

#### `B09` (`4:05–4:45`)
```text
Tiếp theo là thói quen dựng chống đứng nổ máy tại chỗ hàng chục phút để chạy rà. Bạn không cần làm vậy. Trang hỏi đáp Hon-đa Việt Nam nêu rõ nổ máy tại chỗ để rô-đai là không cần thiết. Khi xe đứng yên, gió tạt qua làm nguội máy rất kém, nhất là các mẫu làm mát bằng gió tự nhiên dù bạn bật quạt hay xối nước. Lúc đó phần truyền lực kéo bánh xe cũng đứng im, không chạy làm quen cùng máy. Ngay cả xe có két nước và quạt làm mát cũng có hệ thống riêng, nên đừng đánh đồng mọi dòng xe.
```

#### `B10` (`4:45–5:15`)
```text
Cuối cùng là chuyện thay nhớt lần đầu. Khi mặt kim loại mới cọ nhẹ vào nhau, vài hạt bụi kim loại siêu nhỏ có thể rơi ra. Theo sổ tay bảo dưỡng hãng xe, dầu nhớt và tấm lọc sẽ gom giữ các hạt bụi này lại. Vì vậy hãy xem đúng mốc thay nhớt trong sổ tay xe. Đừng đoán mò. Nhưng giữa hàng loạt con số và mẹo truyền miệng ngoài kia, đâu mới là thứ nên tin.
```
*(Ghi chú dựng — Khoảng lặng 2: giữ `~1.5 s` Room Tone nhẹ sau `B10` trước khi sang `B11`.)*

#### `B11` (`5:15–6:00`)
```text
Mở bảng so sánh từng mẫu xe ra mới thấy vì sao không có một con số chung. Ba mẫu Hon-đa tại Việt Nam là Uây An-pha, Vi-dần và Uyn-nơ Ích đều ghi năm trăm cây số đầu và thay nhớt ở một nghìn cây. Còn bản hướng dẫn tiếng Anh của Ya-ma-ha Ích-xai-tơ một năm lăm lưu hành ở Man-đi-vơ ghi tới một nghìn sáu trăm cây số. Sách chia hai chặng giữ tốc độ quay của máy dưới năm nghìn rồi bảy nghìn năm trăm vòng mỗi phút. Kiểu xe số, tay ga hay côn tay không tự quyết định quy trình. Ta không biết hết tính toán nội bộ của hãng, nên cứ mở đúng sách mẫu xe mình mà theo.
```

#### `B12` (`6:00–6:30`)
```text
Ngoài động cơ ra, còn hai thứ ảnh hưởng trực tiếp tới an toàn là lốp và phanh mới. Khi đúc lốp cao su ở nhà máy, có loại lốp vẫn còn lớp chất chống dính khuôn nên lúc đầu bám đường chưa tốt nhất, kể cả trên xe điện Vin-phát Phê-lít. Không phải mọi lốp đều phủ lớp đó giống nhau, nhưng vẫn nên chạy tăng dần từ tốn theo hãng lốp. Còn má phanh và đĩa phanh mới giống hai mặt chưa ôm khít hoàn toàn, cần thời gian bóp phanh êm để ăn khớp đều. Lốp và phanh tách biệt hẳn với động cơ. Bởi vậy bạn nhớ tránh phanh gấp và ôm cua gắt lúc mới nhận xe.
```

#### `B13` (`6:30–7:05`)
```text
Giờ ta đối chiếu ba lời khuyên trên mạng. Lời khuyên thứ nhất là chạy rùa bò đều ga hai mươi đến hai mươi lăm cây số giờ. Chạy chậm không sai, nhưng giữ mãi một tốc độ lại lệch hướng dẫn thay đổi tốc độ của Hon-đa. Thứ hai là dựng xe nổ máy tại chỗ nhiều phút để rô-đai. Như đã đối chiếu, Hon-đa nêu việc đó không cần thiết để chạy rà, dù không phải lệnh cấm nổ máy mọi lúc.
```

#### `B14` (`7:05–7:40`)
```text
Lời khuyên thứ ba là bắt buộc thay nhớt ngay ở ba trăm cây số. Thay sớm hay không tùy bạn, nhưng biến nó thành luật chung lại lệch lịch bảo dưỡng của bốn mẫu xe vừa xem. Còn trào lưu kéo hết ga thật gắt ngay từ đầu thì sao. Video không khuyến nghị cách đó vì trái hướng dẫn nhẹ nhàng trong sổ tay phổ thông, và bạn nên làm theo tài liệu hãng.
```

#### `B15` (`7:40–8:15`)
```text
Sau tất cả, điều quan trọng nhất không phải là học vẹt mấy mẹo truyền miệng. Chạy rô-đai tồn tại để máy, lốp và phanh mới có thời gian ổn định an toàn từ những cây số đầu. Khi đã hiểu chuyện gì diễn ra bên trong ống xi-lanh và dưới mặt lốp, bạn tự biết vì sao phải mở đúng sổ tay thay vì nghe một công thức chung cho mọi xe.
```
*(Ghi chú dựng — Khoảng lặng 3: giữ `~1.8 s` Room Tone nhẹ sau câu cuối `B15` trước khi vào Checklist `B16`.)*

#### `B16` (`8:15–8:45`)
```text
Trước khi chạy chiếc xe mới, bạn chỉ cần nhớ đúng ba bước gọn này. Một là xem xe mình chạy xăng hay chạy điện. Hai là giữ nguyên tắc chung: chạy tăng dần nhẹ nhàng, tránh thốc ga và phanh gấp. Sau đó, tra đúng giới hạn và lịch thay nhớt trong sổ tay của mẫu xe và hãng linh kiện đó. Ba là luôn lấy sách hãng để kiểm chứng mọi lời khuyên bên ngoài.
```

#### `B17` (`8:45–9:00`)
```text
Còn với xe máy điện không có ống xi-lanh hay pít-tông, bộ phận tạo lực của nó chạy thế nào và cần giữ gì lúc mới mua lại là chuyện khác. Hãy bình luận mẫu xe bạn đang đi và đăng ký kênh để mình mổ xẻ tiếp ở tập sau.

Còn bây giờ hãy mở đúng sách hướng dẫn theo xe và ghi lại ba mục: giai đoạn chạy làm quen máy, giới hạn lúc chạy và mốc bảo dưỡng đầu. Bởi không có một con số chung cho tất cả.
```

---

## 4. Kiểm tra Bản thu Thử (Audio Dry Run Checklist — Chờ Owner đọc to & thu âm)
- [ ] Owner đọc to toàn bộ bản `05_SCRIPT.md` / `05b_VOICE_PRODUCTION.md` `v0.3` để đo tốc độ đọc thật (WPM) và đánh dấu chỗ vấp lưỡi.
- [ ] Không bị nuốt âm hoặc phát âm sai bất kỳ tên mẫu xe / thuật ngữ nào trong từ điển phiên âm §2.
- [ ] Đã kiểm sạch thẻ cấm bằng `.github/scripts/strip_voice_tags.py`.
