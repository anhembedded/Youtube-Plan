# 06 — Đạo diễn Hình ảnh Tập phim (`Cinematic Full-Bleed`) · *Lão Hạc* (`AMN-16`, `long/vi`)
<!-- SCHEMA: VISUAL_DIRECTION_V2 -->
<!-- REQUIRED: EPISODE, MODE, SCRIPT_PATH, TIMING_SOURCE, NICHE_RULE, STATUS -->

- **Tập / Định dạng / Tỷ lệ:** *Lão Hạc* — Nam Cao (`lao-hac-nam-cao`) · `16:9` dài (`94` cảnh + `Epilogue 14 s`)
- **Chế độ dựng:** **`Cinematic Full-Bleed Multi-Keyframe`** (`VP-906`, mặc định kênh `AMN-16`)
  - *Ghi chú lịch sử:* bản `LH-VI-SCRIPT-51` cũ yêu cầu chừa `20% trên` trống cho thanh karaoke nền đen và khung `inset` góc dưới — quy chuẩn hiện hành của kênh (`AMN-16/rules/15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md`) **không** chừa dải trống hay đè ô inset lên tranh nguồn `16:9`; phụ đề là lớp overlay hậu kỳ. Toàn bộ `312` shot nguồn đã được nâng cấp sang `BP-05` `7` trụ đầy đủ.
- **Nguồn kịch bản khóa:** [`05_SCRIPT.md`](05_SCRIPT.md) (`2026-12-29`, `94` cảnh, `402` `T-ID` nguyên văn `LH-VI-SCRIPT-51`)
- **Nguồn thời lượng:** ước lượng tạm `*` (**`3829.5 s` ≈ `63.8` phút**, từ `3,35` từ/s `LH-VI-SCRIPT-51` — retime theo `durations.json` khi có giọng `eleven_v4` thật)
- **Quy chuẩn ngách & tham chiếu:** [`../../../../rules/visual-director.md`](../../../../rules/visual-director.md) · [`../../../../Channel/visual-references/README.md`](../../../../Channel/visual-references/README.md) (`BP-06`, `BP-05`) · khóa lịch sử riêng tập: [`RETRO-IMAGE-DIRECTION.md`](RETRO-IMAGE-DIRECTION.md) · anchor chuẩn tại [`../../assets/anchors/README.md`](../../assets/anchors/README.md)
- **Trạng thái:** 🟡 Draft (`Blueprint ready` — chờ Owner duyệt trước khi gen batch `16:9` mới)

---

## 0. Khóa chung toàn tập
- **Quy mô phân rã 3 tầng:** **`312` ảnh cần tạo** (`312` shot gốc từ `LH-VI-SCRIPT-51`) + **`312` nhịp `0 gen`** (`VIDKIT_REFRAME` / `HOLD`) = **`624` nhịp hình**, TB **`6.1 s`/nhịp** (`0` cảnh vượt `20 s/KF`).
- **Tư duy chống minh họa chữ:** mỗi khung kể quyền lực, sự cách biệt giai cấp, hoặc điều nhân vật không nói thành lời (`supplement / counterpoint / withhold`); qua test tắt tiếng.
- **Ảnh nguồn sạch:** không chữ/số/UI/watermark trong tranh; **không** chừa dải phụ đề đáy hay `20% trên` trống.
- **Trần kỹ thuật (`cinematic-presentation.md`):** zoom mặt/cảnh thường `≤ 1.06`, `quiet-hold ≤ 1.04`, `ending-hold ≤ 1.05`, `macro-push ≤ 1.12` (chỉ vật chứng); pan `±0.03`; grain `≤ 0.015`; `0` hạt mưa/bụi procedural.
- **`[NO-HUMOR ZONE]`:** `SC01` (hook mở đầu) & **`SC50–SC94`** (từ lúc Cậu Vàng bị đưa đi tới hết tập) + `Epilogue` — cấm đùa hình/tiếng, cấm hiệu ứng phô diễn; `SC49` là đệm chuyển giọng.

---

## 1. Visual Production Bible

### 1a. Anchor Nhân vật `3` lớp (`12` vai `LH-NV-01..12` — nguồn chuẩn [`../../assets/anchors/README.md`](../../assets/anchors/README.md))
| Mã | Nhân vật | Identity (tuổi, vóc, đặc điểm cố định) | State / Trang phục khóa | Relationship / Quyền lực khung | Trạng thái anchor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `LH-NV-01` | **Lão Hạc** | Nam già ~60–65t, gầy khắc khổ, râu thưa bạc | Áo cánh nâu sẫm bạc dần → vá vai (`SC55+`) → sạch nhất (`SC72–80`) | Trung tâm lương tri, nhỏ bé trước cổng lớn/sân vắng | Owner-approved bố cục (`22/12`) |
| `LH-NV-02` | **Cậu Vàng** | Chó vàng ta lông mượt vừa, ánh mắt thông minh hiền | Lông gọn → gầy (`SC42–48`) → dây thừng gai (`SC49–50`) → vắng mặt | Cầu nối tình cảm cha–con, ngang tầm mắt lão | Chờ Owner chốt cuối |
| `LH-NV-03` | **Ông giáo** | Nam ~30–35t, trí thức nghèo plain, mắt ấm hay áy náy | Áo sơ mi trắng ngà sờn / áo dài the khi dạy học & tang lễ `SC85` | Nhân chứng đứng rìa, bị kẹp giữa lý trí và tình người | Chờ Owner chốt cuối |
| `LH-NV-04` | **Vợ ông giáo** | Nữ ~28–35t, tóc búi gọn thấp, nét hiền mệt thực tế | Áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + khăn mỏ quạ / khăn tang trắng `SC85` | Giữ thực tế cơm áo, tay vẫn múc canh chia sẻ | Chờ Owner chốt cuối |
| `LH-NV-05` | **Binh Tư** | Nam ~30–35t, vóc chắc, mặt plain không phản diện | Áo cánh nâu đất vá vai + quần đen xắn gối + khăn tang `SC85` | Tấm gương hối hận cuối truyện | Chờ Owner chốt cuối |
| `LH-NV-06` | **Con trai Lão Hạc** | Nam ~20–24t (hồi tưởng, không đặt tên) | Áo cánh xanh chàm sờn + tay nải (`SC12`: áo the cũ + khăn xếp) | Hiện diện qua khoảng trống/sợi chờ đợi | Chờ Owner chốt cuối |
| `LH-NV-07` | **Hàng xóm / làng** | Quần chúng nông thôn Bắc Bộ 1940s plain | Áo cánh nâu đất/chàm xám, quần lá tọa (nam) / váy đụp đen (nữ), khăn mỏ quạ, chân đất | Áp lực dư luận đầu ngõ → nhân chứng tang lễ | Chờ Owner chốt cuối |
| `LH-NV-08` | **Người bán cá** | **NAM** (`chú`, cấm nữ), vui vẻ lanh lợi | Áo cánh nâu xanh xắn tay + thúng cá tre + nón lá | Nhịp đời chợ quê ấm nóng → đối chứng trống vắng `SC59` | Owner-approved mẫu (`27/12`) |
| `LH-NV-09` | **Học trò** | Bé trai/trẻ làng ~8–11t, mắt sáng | Áo cánh vải thô nâu nhạt/xám vá + quần đùi đen + chân đất | Phản chiếu ngây thơ (`SC07` ↔ `SC91`) | QC đạt `27/12`, chờ chốt cuối |
| `LH-NV-10` | **Người mua Cậu Vàng** | Nam trung niên bình thường thản nhiên | Áo cánh chàm xanh đen cũ + quần đen + dây thừng gai | Sự bình thường tàn nhẫn của giao dịch | QC đạt `27/12`, chờ chốt cuối |
| `LH-NV-11` | **Người gạ mua vườn** | Nam trung niên tính toán bóng bẩy hơn dân làng | Áo dài vải the xám bóng + quần trắng ngà + nón dứa | Giai cấp môi giới đứng ngoài cổng | QC đạt `27/12`, chờ chốt cuối |
| `LH-NV-12` | **Cô gái (hồi tưởng)** | Nữ ~18–20t mộc mạc kín đáo | Áo tứ thân nâu non + yếm trắng + khăn mỏ quạ, **0 trang sức vàng** | Ký ức thách cưới bất thành (`SC12`) | QC đạt `27/12`, chờ chốt cuối |

### 1b. Costume, Occasion Styling & Body-State Continuity Matrix (`94` cảnh — Check #1–5)
| Cảnh | Không gian / Giờ / Dịp đặc biệt | Nhân vật chính (`kiểu + màu + chất liệu`, đủ `6` lớp nếu nghi lễ) | Nhân vật phụ & Đạo cụ | Trạng thái cơ thể | Đường cong / Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SC01` | Sân đất & hiên nhà tranh vách đất ông giáo sáng sớm (ánh sáng lạnh mờ) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen + chân đất · Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất | Chén trà sành bốc khói chao nghiêng (`SC01`) | Hốt hoảng mặt tái (`SC01` — KHÔNG vẽ Lão Hạc) | **`[NO-HUMOR ZONE]`** |
| `SC02` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC03` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC04` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC05` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC06` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC07` | Lớp học làng gỗ tre cạnh sân đa (buổi sáng nắng dịu) | Ông giáo: áo dài the thâm sờn cài kín cổ + quần vải đen dài + guốc mộc; tóc chải gọn *(face identity ONLY nếu khác neo)* | Học trò `LH-NV-09` (bé trai): áo cánh vải thô nâu nhạt/xám có miếng vá sạch + quần đùi đen + chân đất; bảng đen phấn trắng, sách cũ, cửa sổ nhìn sang sân nhà lão | Tươi sáng (`SC07/43`) → vắng lạnh (`SC66/91`); giữ góc cửa sổ đối chiếu cùng trục | `Mode A` |
| `SC08` | Chợ quê sáng sớm dưới tán đa (ánh sáng sớm hơi sương) | Lão Hạc: áo cánh dài tay vải nâu sẫm cài kín cúc + quần vải đen dài + khăn vải xám vắt vai + chân đất chai sần | **Người bán cá `LH-NV-08` (NAM — `chú`):** áo cánh vải nâu xanh bạc màu xắn tay + quần đen xắn ống + nón lá cũ đội/treo lưng + gánh thúng cá tre đan, lá chuối xanh, ít xu lẻ | Khô ráo; `SC08` rôm rả có Cậu đi kèm/chờ → `SC59` trống vắng, lão gầy hơn rõ rệt | `Mode A` |
| `SC09` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC10` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC11` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC12` | Hồi tưởng sepia gian bếp & sân nhỏ ngày thách cưới hụt (ngày râm cũ) | **[Check #5 — Lễ cưới hụt thôn quê nghèo]** Lão Hạc: áo cánh vải nâu sẫm lành nhất cài cúc vải tết + quần lá tọa đen + đầu trần *(face identity ONLY)* · Con trai `LH-NV-06`: áo the thâm sờn + khăn xếp đen cũ + quần trắng ngà + dép cao su mòn · Cô gái `LH-NV-12`: áo tứ thân vải nâu non + yếm trắng vải thô + **váy đụp đen + tóc đen vấn khăn mỏ quạ đen gọn + mặt mộc không son phấn + chân đất + 0 trang sức vàng cưới** *(nhấn nhà nghèo không kham nổi sính lễ)* | Cơi trầu quả cau, bát nước vối giản dị (vật chứng thách cưới bất thành) | Khô ráo, sắc sepia ấm cũ; giữ đối lập giữa mong muốn lập gia đình và cái nghèo chặn cửa | `Mode A` |
| `SC13` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · túi vải đựng xu bạc · giấy vườn gấp gọn/lá thư | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC14` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC15` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC16` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | `Mode A` |
| `SC17` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC18` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC19` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC20` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC21` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC22` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC23` | Gian nhà tranh vách đất nhỏ có bàn thờ tổ tiên ngày giỗ (sáng trong) | **[Check #5 — Ngày giỗ thôn quê Bắc Bộ]** Lão Hạc: **áo dài vải thô nâu sẫm sạch phẳng cài kín cúc + khăn xếp đen cũ đội đầu** + quần vải đen + chân đất *(face identity ONLY — CẤM giữ đầu trần mặc định anchor)* · Vợ ông giáo (nếu xuất hiện): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + khăn mỏ quạ đen + chân đất | Bát hương gốm thô địa phương (tro rơm sạch, hương bài), chén nước lã, nải chuối xanh, đĩa xôi nhỏ; Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) nằm yên mép cửa không sủa | Khô sạch, trang nghiêm yên ắng; tạo hình đổi để phân biệt ngày giỗ với ngày thường làm thuê | `Mode A` |
| `SC24` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | `Mode A` |
| `SC25` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng cũ gọn cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC26` | Nhà tranh vách đất dột / hiên đất Bắc Bộ ngày mưa (ánh sáng xám lạnh, phản chiếu ướt trên sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Ẩm ướt mưa phùn/giọt dột mái rạ; vai áo sẫm nước nhẹ | `Mode A` |
| `SC27` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC28` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC29` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC30` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC31` | Trong nhà tranh vách đất lão Hạc — chõng tre góc tối (ban ngày/chiều dịu) | Lão Hạc: áo cánh vải nâu cũ nhăn xộc xệch + quần lá tọa đen nhàu + chăn chiên xám mỏng đắp nửa thân trên chõng tre | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ, xắn tay) + quần vải đen · Vợ ông giáo (`SC32`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + bát cháo sành bốc khói; ấm thuốc đất, bát Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) đặt cạnh | Mệt lả, mồ hôi lấm tấm trán, môi khô; giữ nét hiền và kiên nhẫn không bi lụy quá đà | `Mode A` |
| `SC32` | Trong nhà tranh vách đất lão Hạc — chõng tre góc tối (ban ngày/chiều dịu) | Lão Hạc: áo cánh vải nâu cũ nhăn xộc xệch + quần lá tọa đen nhàu + chăn chiên xám mỏng đắp nửa thân trên chõng tre | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ, xắn tay) + quần vải đen · Vợ ông giáo (`SC32`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + bát cháo sành bốc khói; ấm thuốc đất, bát Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) đặt cạnh | Mệt lả, mồ hôi lấm tấm trán, môi khô; giữ nét hiền và kiên nhẫn không bi lụy quá đà | `Mode A` |
| `SC33` | Trong nhà tranh vách đất lão Hạc — chõng tre góc tối (ban ngày/chiều dịu) | Lão Hạc: áo cánh vải nâu cũ nhăn xộc xệch + quần lá tọa đen nhàu + chăn chiên xám mỏng đắp nửa thân trên chõng tre | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ, xắn tay) + quần vải đen · Vợ ông giáo (`SC32`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + bát cháo sành bốc khói; ấm thuốc đất, bát Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) đặt cạnh | Mệt lả, mồ hôi lấm tấm trán, môi khô; giữ nét hiền và kiên nhẫn không bi lụy quá đà | `Mode A` |
| `SC34` | Trong nhà tranh vách đất lão Hạc — chõng tre góc tối (ban ngày/chiều dịu) | Lão Hạc: áo cánh vải nâu cũ nhăn xộc xệch + quần lá tọa đen nhàu + chăn chiên xám mỏng đắp nửa thân trên chõng tre | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ, xắn tay) + quần vải đen · Vợ ông giáo (`SC32`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + bát cháo sành bốc khói; ấm thuốc đất, bát Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) đặt cạnh | Mệt lả, mồ hôi lấm tấm trán, môi khô; giữ nét hiền và kiên nhẫn không bi lụy quá đà | `Mode A` |
| `SC35` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC36` | Cổng tre vườn nhà lão Hạc buổi sáng nắng gắt | Lão Hạc: áo cánh vải nâu sờn vá vai + quần vải đen xắn gấu + chân đất; dáng đứng giữ chặt cổng | **Người gạ mua vườn `LH-NV-11` (NAM):** áo dài vải the xám bóng (mịn hơn vải dân làng) + quần vải trắng ngà + guốc/dép da tốt + nón dứa cầm tay *(đối lập giai cấp rõ)* | Khô, lão hơi mệt sau trận ốm; khoảng cách hai người rõ rệt qua thanh cổng tre | `Mode A` |
| `SC37` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · túi vải đựng xu bạc | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC38` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · túi vải đựng xu bạc | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | `Mode A` |
| `SC39` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC40` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC41` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) sạch gọn (`SC02–41`) · ấm sành, chén trà cũ | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC42` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC43` | Lớp học làng gỗ tre cạnh sân đa (buổi sáng nắng dịu) | Ông giáo: áo dài the thâm sờn cài kín cổ + quần vải đen dài + guốc mộc; tóc chải gọn *(face identity ONLY nếu khác neo)* | Học trò `LH-NV-09` (bé trai): áo cánh vải thô nâu nhạt/xám có miếng vá sạch + quần đùi đen + chân đất; bảng đen phấn trắng, sách cũ, cửa sổ nhìn sang sân nhà lão | Tươi sáng (`SC07/43`) → vắng lạnh (`SC66/91`); giữ góc cửa sổ đối chiếu cùng trục | `Mode A` |
| `SC44` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC45` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC46` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC47` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC48` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · Cậu Vàng (chó cỏ vàng ta, lông ngắn, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita) hơi gầy (`SC42–48`) | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | `Mode A` |
| `SC49` | Sân đất & cổng tre nhà tranh vách đất lão Hạc buổi trưa nắng gắt lạnh | Lão Hạc: áo cánh nâu sồng sờn bạc cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất; hai tay run nắm dây thừng/mép áo | **Người mua Cậu Vàng `LH-NV-10` (NAM):** áo cánh vải chàm xanh đen cũ cài cúc vải tết + quần lá tọa đen + dây thừng gai cầm tay · Cậu Vàng `LH-NV-02` (chó cỏ vàng ta, lông ngắn sát da, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita): hơi gầy, quấn vòng dây gai cũ; bát cơm góc hiên, năm đồng xu để bàn (`SC50`) | Đẫm mồ hôi nắng trưa gắt (`SC49`) → lạnh trắng lặng đứng bất động (`SC50`, **`[NO-HUMOR ZONE]`**) | **`[ĐỆM CHUYỂN]`** |
| `SC50` | Sân đất & cổng tre nhà tranh vách đất lão Hạc buổi trưa nắng gắt lạnh | Lão Hạc: áo cánh nâu sồng sờn bạc cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất; hai tay run nắm dây thừng/mép áo | **Người mua Cậu Vàng `LH-NV-10` (NAM):** áo cánh vải chàm xanh đen cũ cài cúc vải tết + quần lá tọa đen + dây thừng gai cầm tay · Cậu Vàng `LH-NV-02` (chó cỏ vàng ta, lông ngắn sát da, mõm chữ V, đuôi tôm — KHÔNG Shiba/Akita): hơi gầy, quấn vòng dây gai cũ; bát cơm góc hiên, năm đồng xu để bàn (`SC50`) | Đẫm mồ hôi nắng trưa gắt (`SC49`) → lạnh trắng lặng đứng bất động (`SC50`, **`[NO-HUMOR ZONE]`**) | **`[NO-HUMOR ZONE]`** |
| `SC51` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | đạo cụ mộc tre/sành đúng bối cảnh làng quê 1940s | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC52` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC53` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | ấm sành, chén trà cũ | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC54` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng sờn mép tay cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC55` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · túi vải đựng xu bạc · ấm sành, chén trà cũ | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC56` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC57` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | đạo cụ mộc tre/sành đúng bối cảnh làng quê 1940s | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC58` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | túi vải đựng xu bạc | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC59` | Chợ quê sáng sớm dưới tán đa (ánh sáng sớm hơi sương) | Lão Hạc: áo cánh dài tay vải nâu sẫm cài kín cúc + quần vải đen dài + khăn vải xám vắt vai + chân đất chai sần | **Người bán cá `LH-NV-08` (NAM — `chú`):** áo cánh vải nâu xanh bạc màu xắn tay + quần đen xắn ống + nón lá cũ đội/treo lưng + gánh thúng cá tre đan, lá chuối xanh, ít xu lẻ | Khô ráo; `SC08` rôm rả có Cậu đi kèm/chờ → `SC59` trống vắng, lão gầy hơn rõ rệt | **`[NO-HUMOR ZONE]`** |
| `SC60` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | đạo cụ mộc tre/sành đúng bối cảnh làng quê 1940s | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC61` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | bát sứ mẻ/gáo cơm, đũa tre | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC62` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | đạo cụ mộc tre/sành đúng bối cảnh làng quê 1940s | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC63` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · mảnh sành đựng than hồng | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC64` | Nhà tranh vách đất / sân hàng rào tre Bắc Bộ ban đêm (ánh đèn dầu lạc vàng ấm cô độc + xanh chàm ngoài sân) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · mảnh sành đựng than hồng | Khô ráo yên tĩnh, bóng đổ sâu; áo nhăn tự nhiên theo giờ tối | **`[NO-HUMOR ZONE]`** |
| `SC65` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC66` | Lớp học làng gỗ tre cạnh sân đa (buổi sáng nắng dịu) | Ông giáo: áo dài the thâm sờn cài kín cổ + quần vải đen dài + guốc mộc; tóc chải gọn *(face identity ONLY nếu khác neo)* | Học trò `LH-NV-09` (bé trai): áo cánh vải thô nâu nhạt/xám có miếng vá sạch + quần đùi đen + chân đất; bảng đen phấn trắng, sách cũ, cửa sổ nhìn sang sân nhà lão | Tươi sáng (`SC07/43`) → vắng lạnh (`SC66/91`); giữ góc cửa sổ đối chiếu cùng trục | **`[NO-HUMOR ZONE]`** |
| `SC67` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất · ấm sành, chén trà cũ | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC68` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · túi vải đựng xu bạc | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC69` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | túi vải đựng xu bạc · giấy vườn gấp gọn/lá thư | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC70` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | túi vải đựng xu bạc · giấy vườn gấp gọn/lá thư | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC71` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Lão Hạc: áo cánh nâu sồng **bạc màu, vá vai rõ** cài cúc vải tết + quần lá tọa đen xắn gấu + chân đất chai sần · Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | túi vải đựng xu bạc | Khô ráo đời thường; dấu hiệu gầy/bạc màu tăng dần từ `SC26` → `SC62` | **`[NO-HUMOR ZONE]`** |
| `SC72` | Sân đất quét sạch → hàng rào cuối xóm (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Chổi tre quét sân đất sạch sẽ (`SC72`) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC73` | Trong nhà tranh vách đất ông giáo nhìn sang cổng nhà lão vắng `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen + chân đất *(KHÔNG vẽ Lão Hạc — chỉ bóng sân/cổng vắng)* | Vợ ông giáo (`SC74`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen · mâm cơm nghèo / thư bặt tin (`SC73`) | Khô lạnh, lo âu lặng lẽ trong nhà ông giáo | **`[NO-HUMOR ZONE]`** |
| `SC74` | Trong nhà tranh vách đất ông giáo nhìn sang cổng nhà lão vắng `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen + chân đất *(KHÔNG vẽ Lão Hạc — chỉ bóng sân/cổng vắng)* | Vợ ông giáo (`SC74`): áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen · mâm cơm nghèo / thư bặt tin (`SC73`) | Khô lạnh, lo âu lặng lẽ trong nhà ông giáo | **`[NO-HUMOR ZONE]`** |
| `SC75` | Sân đất quét sạch → hàng rào cuối xóm (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Cổng tre/hàng rào làng vắng & gậy tre (`SC76`) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC76` | Sân đất quét sạch → hàng rào cuối xóm (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Cổng tre/hàng rào làng vắng & gậy tre (`SC76`) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC77` | Sân đất quét sạch → hàng rào → ngưỡng cửa nhà Binh Tư (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất · gói giấy nhỏ buộc lạt đựng bột đắng (`withhold`, không phô diễn) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC78` | Sân đất quét sạch → hàng rào → ngưỡng cửa nhà Binh Tư (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất · gói giấy nhỏ buộc lạt đựng bột đắng (`withhold`, không phô diễn) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC79` | Sân đất quét sạch → hàng rào → ngưỡng cửa nhà Binh Tư (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất · gói giấy nhỏ buộc lạt đựng bột đắng (`withhold`, không phô diễn) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC80` | Sân đất quét sạch → hàng rào cuối xóm (sáng/chiều nhạt) `[NO-HUMOR ZONE]` | Lão Hạc: **áo cánh dài tay vải nâu sẫm sạch nhất, cài kín cúc vải tết ngay ngắn** + quần lá tọa đen phẳng + chân đất *(diện mạo gọn gàng khác thường trước lúc đi)* | Cổng tre/hàng rào làng vắng & gậy tre (`SC76`) | Khô sạch, điềm tĩnh đến lạnh người; không mồ hôi rối, không nét hoảng loạn | **`[NO-HUMOR ZONE]`** |
| `SC81` | Ngõ vắng đêm đèn tắt (`SC81–82`) → cổng đóng & cửa mở sáng (`SC83–84`) `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà nhàu (mới ngủ dậy `SC83`) → khoác áo cánh vải nâu xám khi sang mở cửa (`SC84`) + quần vải đen + dép/chân đất · Binh Tư (`SC83–84`): áo cánh vải nâu đất vá vai + quần đen xắn gối | Đèn dầu tắt khói nhẹ, cánh cổng tre khép, chồng vở chưa chấm (`SC82`); **`SC84` WITHHOLD tuyệt đối:** không cận thi thể biến dạng/co giật — chỉ khung cửa gỗ mở hé, bóng râm sâu và nét sững lặng của ông giáo/Binh Tư | Lạnh ẩm sương sớm (`SC83–84`), mắt trũng thiếu ngủ (`SC82`) | **`[NO-HUMOR ZONE]`** |
| `SC82` | Ngõ vắng đêm đèn tắt (`SC81–82`) → cổng đóng & cửa mở sáng (`SC83–84`) `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà nhàu (mới ngủ dậy `SC83`) → khoác áo cánh vải nâu xám khi sang mở cửa (`SC84`) + quần vải đen + dép/chân đất · Binh Tư (`SC83–84`): áo cánh vải nâu đất vá vai + quần đen xắn gối | Đèn dầu tắt khói nhẹ, cánh cổng tre khép, chồng vở chưa chấm (`SC82`); **`SC84` WITHHOLD tuyệt đối:** không cận thi thể biến dạng/co giật — chỉ khung cửa gỗ mở hé, bóng râm sâu và nét sững lặng của ông giáo/Binh Tư | Lạnh ẩm sương sớm (`SC83–84`), mắt trũng thiếu ngủ (`SC82`) | **`[NO-HUMOR ZONE]`** |
| `SC83` | Ngõ vắng đêm đèn tắt (`SC81–82`) → cổng đóng & cửa mở sáng (`SC83–84`) `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà nhàu (mới ngủ dậy `SC83`) → khoác áo cánh vải nâu xám khi sang mở cửa (`SC84`) + quần vải đen + dép/chân đất · Binh Tư (`SC83–84`): áo cánh vải nâu đất vá vai + quần đen xắn gối | Đèn dầu tắt khói nhẹ, cánh cổng tre khép, chồng vở chưa chấm (`SC82`); **`SC84` WITHHOLD tuyệt đối:** không cận thi thể biến dạng/co giật — chỉ khung cửa gỗ mở hé, bóng râm sâu và nét sững lặng của ông giáo/Binh Tư | Lạnh ẩm sương sớm (`SC83–84`), mắt trũng thiếu ngủ (`SC82`) | **`[NO-HUMOR ZONE]`** |
| `SC84` | Ngõ vắng đêm đèn tắt (`SC81–82`) → cổng đóng & cửa mở sáng (`SC83–84`) `[NO-HUMOR ZONE]` | Ông giáo: sơ mi vải phin trắng ngà nhàu (mới ngủ dậy `SC83`) → khoác áo cánh vải nâu xám khi sang mở cửa (`SC84`) + quần vải đen + dép/chân đất · Binh Tư (`SC83–84`): áo cánh vải nâu đất vá vai + quần đen xắn gối | Đèn dầu tắt khói nhẹ, cánh cổng tre khép, chồng vở chưa chấm (`SC82`); **`SC84` WITHHOLD tuyệt đối:** không cận thi thể biến dạng/co giật — chỉ khung cửa gỗ mở hé, bóng râm sâu và nét sững lặng của ông giáo/Binh Tư | Lạnh ẩm sương sớm (`SC83–84`), mắt trũng thiếu ngủ (`SC82`) | **`[NO-HUMOR ZONE]`** |
| `SC85` | Nhà tranh vách đất lão Hạc & sân đất sáng ngày lo hậu sự `[NO-HUMOR ZONE]` | **[Check #5 — Tang lễ nông thôn Bắc Bộ 1940s]** Ông giáo: **áo dài the đen cài kín + khăn tang vải xô trắng thô quấn đầu + guốc mộc** *(face identity ONLY)* · Binh Tư: **áo cánh vải nâu đất sạch cài cúc vải tết + dải tang trắng thô quấn đầu + quần lá tọa đen + chân đất** · Vợ ông giáo: **áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + khăn tang trắng vải xô mỏng vấn đầu + chân đất** *(CẤM mũ rơm/dây rơm — con trai ruột vắng mặt)* | Hàng xóm áo nâu/chàm sờn không trang sức; bát hương gốm thô khói nhang, đèn dầu lạc leo lét, chiếu cói phủ gọn (tục đặt đất), túi tiền ba mươi đồng bọc vải nâu (lo trọn không phiền làng) | Khô lạnh, mắt đỏ sưng kìm khóc; tuyệt đối trang nghiêm, 0 tạo hình lòe loẹt hay biểu cảm kịch | **`[NO-HUMOR ZONE]`** |
| `SC86` | Sân đất & hiên nhà tranh vách đất ông giáo sáng sớm (ánh sáng lạnh mờ) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen + chân đất · Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất | Điếu cày tre & mảnh than hồng (`SC87` callback xin lửa) | Rũ vai khóc ân hận không gào (`SC86–87`) | **`[NO-HUMOR ZONE]`** |
| `SC87` | Sân đất & hiên nhà tranh vách đất ông giáo sáng sớm (ánh sáng lạnh mờ) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen + chân đất · Binh Tư: áo cánh nâu đất vá vai cài cúc vải tết + quần lá tọa đen xắn gối + chân đất | Điếu cày tre & mảnh than hồng (`SC87` callback xin lửa) | Rũ vai khóc ân hận không gào (`SC86–87`) | **`[NO-HUMOR ZONE]`** |
| `SC88` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất · *(Lão Hạc vắng mặt — chỉ hồi ức sân trống & hai suất cơm, KHÔNG vẽ lão còn sống)* | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp · bát sứ mẻ/gáo cơm, đũa tre | Khô ráo, tĩnh tại sau biến cố; không xuất hiện Lão Hạc | **`[NO-HUMOR ZONE]`** |
| `SC89` | Vườn rau ba sào xanh mát buổi sáng (nắng sớm trong) | Ông giáo: sơ mi vải phin trắng ngà xắn tay + quần vải đen xắn gấu + chân đất · Binh Tư: áo cánh vải nâu đất vá vai + quần đen xắn gối + chân đất | Cuốc sắt cán tre, thùng tưới rau tôn/gáo dừa; Người gạ mua vườn (`LH-NV-11`, hậu cảnh cổng): áo dài vải the xám bóng đi ngang gật đầu chào không vào | Lấm đất nhẹ ở gấu quần/bàn tay; nhịp bình lặng tiếp nối lời hứa | **`[NO-HUMOR ZONE]`** |
| `SC90` | Trong nhà tranh vách đất ông giáo — hòm gỗ mở bên cửa sổ sáng nhạt | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen · Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi thấp | Hòm gỗ cũ mở hé, **giấy vườn ba sào + lá thư viết sẵn** đặt song song cạnh nhau | Khô ráo, tĩnh tại; nét mặt dịu trầm | **`[NO-HUMOR ZONE]`** |
| `SC91` | Lớp học làng gỗ tre cạnh sân đa (buổi sáng nắng dịu) | Ông giáo: áo dài the thâm sờn cài kín cổ + quần vải đen dài + guốc mộc; tóc chải gọn *(face identity ONLY nếu khác neo)* | Học trò `LH-NV-09` (bé trai): áo cánh vải thô nâu nhạt/xám có miếng vá sạch + quần đùi đen + chân đất; bảng đen phấn trắng, sách cũ, cửa sổ nhìn sang sân nhà lão | Tươi sáng (`SC07/43`) → vắng lạnh (`SC66/91`); giữ góc cửa sổ đối chiếu cùng trục | **`[NO-HUMOR ZONE]`** |
| `SC92` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | Vợ ông giáo: áo cánh vải thô nâu sẫm cài cúc vải tết + váy đụp đen + tóc búi gọn thấp | Khô ráo, tĩnh tại sau biến cố; không xuất hiện Lão Hạc | **`[NO-HUMOR ZONE]`** |
| `SC93` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | bát sứ mẻ/gáo cơm, đũa tre | Khô ráo, tĩnh tại sau biến cố; không xuất hiện Lão Hạc | **`[NO-HUMOR ZONE]`** |
| `SC94` | Sân đất / vườn tre / nhà tranh vách đất Bắc Bộ ban ngày (nắng xiên ấm hoặc sáng dịu) | Ông giáo: sơ mi vải phin trắng ngà (cúc xà cừ nhỏ) + quần vải đen dài + chân đất | đạo cụ mộc tre/sành đúng bối cảnh làng quê 1940s | Khô ráo, tĩnh tại sau biến cố; không xuất hiện Lão Hạc | **`[NO-HUMOR ZONE]`** |

### 1c. Motif Vật chứng & Không gian lặp (vòng mở → đóng)
| Vật chứng / Không gian | Chuỗi cảnh | Dịch chuyển ý nghĩa |
| :--- | :--- | :--- |
| **Hai suất cơm / bát góc hiên** | `SC03 → SC08 → SC34 → SC50 → SC56 → SC88 → SC93` | Từ phân công ấm áp → khoảng trống không ai ăn nữa |
| **Cánh cổng tre & then rào** | `SC01 → SC17 → SC50 → SC54 → SC75 → SC83 → SC84 → SC92` | Từ ranh giới hàng xóm → chữ "gõ cửa sớm hơn" |
| **Túi tiền `30` đồng & giấy vườn `3` sào** | `SC13 → SC14 → SC35 → SC38 → SC58 → SC69 → SC71 → SC90` | Từ nỗi lo cha nghèo → di chúc giữ danh dự con người |
| **Chén trà nóng** | `SC01 → SC68 → SC87` | Cú sốc mở đầu → lời xin lửa cuối cùng |
| **Đèn dầu & chữ "mai"** | `SC28 → SC38 → SC48 → SC81 → SC82` | Ánh sáng dè sẻn → ân hận khép lại không kịp |
| **Sân nắng vàng → sân vắng** | `SC02 → SC07 → SC50 → SC72 → SC93 → Epilogue` | Thế giới ấm nhỏ → im lặng sau một đời tử tế |
| **Mảnh sành than hồng & gói bột đắng** | `SC63–64 → SC78–79 → SC87` | Hơi ấm còn xin được → thứ độc xin lặng lẽ (`withhold`) |

---

## 2. Đạo diễn từng Cảnh (`94` cảnh — bảng điều phối chi tiết tại `subframes/`)

- [`subframes/SC01-24.md`](subframes/SC01-24.md) · [`subframes/SC25-49.md`](subframes/SC25-49.md) · [`subframes/SC50-72.md`](subframes/SC50-72.md) · [`subframes/SC73-94.md`](subframes/SC73-94.md)

| Cảnh | Tên cảnh | Nhịp / Tạo mới / `0 gen` | Giây `*` | `s`/nhịp | Chiến lược | Lô `subframes/` | Cue `06b` | Câu hỏi kịch tính / Ý đồ |
| :--- | :--- | :---: | ---: | ---: | :---: | :--- | :--- | :--- |
| `SC01` | Cụ Hạc không còn nữa rồi | `8` / **`4`** / `4` | `45.2` | `5.7` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-01` | Hook giật: tin dữ đến ngay giây đầu, rồi mới quay lại ngày còn cười được với nhau. |
| `SC02` | Cậu nghe thấy đấy | `10` / **`5`** / `5` | `59.8` | `6.0` | `counterpoint` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-02` | Giới thiệu tác phẩm/tác giả sớm (T011) sau hook; hài tình huống: thầy giáo bị cậu chó nhìn cho quê. |
| `SC03` | Hai suất, sòng phẳng | `6` / **`3`** / `3` | `39.0` | `6.5` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-03` | Setup hài hai suất cơm; punchline “sòng phẳng”, reaction ông giáo không có suất. |
| `SC04` | Phải phép với ai | `6` / **`3`** / `3` | `31.2` | `5.2` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-04` | Giải nghĩa chữ “cậu”: hài nhẹ chuyển sang cảm động, gieo động cơ con trai vắng mặt. |
| `SC05` | Mặt ông hứa rồi | `6` / **`3`** / `3` | `37.5` | `6.2` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-05` | Hài vợ chồng: setup khuyên/hứa, pause trước punchline “mặt ông thì… hứa rồi chứ còn gì nữa”, giữ đủ từ nối thì…thì/nhưng/đâu/chứ. |
| `SC06` | Ai trông cụ | `4` / **`2`** / `2` | `28.0` | `7.0` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-06` | Callback phân công: cậu trông lão, nỗi buồn cũng có người trực ca; hài tinh tế, ấm. |
| `SC07` | Cậu thuộc bài hơn cả lớp | `8` / **`4`** / `4` | `45.5` | `5.7` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-07` | Hài lớp học, sân khấu học trò: đứa hay hỏi là bé trai, thoại giao tiếp trực tiếp với thầy. |
| `SC08` | Đầu cá và lời mặc cả | `10` / **`5`** / `5` | `65.8` | `6.6` | `counterpoint` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-08` | Sân khấu người bán cá nam: hỏi–đáp giao tiếp thật, tươi tỉnh chợ sớm, lão gọi “chú” cấm “cô”; callback gói lá chuối/hai miệng ăn. |
| `SC09` | Bát canh của nhà bên kia | `8` / **`4`** / `4` | `49.4` | `6.2` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-09` | Callback “mặt hứa rồi”: vợ cứng miệng mà mềm tay, gieo lòng tốt của nhà ông giáo. |
| `SC10` | Chỗ của cậu, không ai giành | `8` / **`4`** / `4` | `48.2` | `6.0` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-10` | Hài trật tự bữa cơm: cậu là chủ nhà, khách là thầy giáo; ấm áp trước khi đời lão thắt lại. |
| `SC11` | Con cụ đâu, sao bặt thư | `10` / **`5`** / `5` | `56.5` | `5.7` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-11` | Mở động cơ chính: con trai bặt thư, vườn và cậu là của con để lại; hook giữ vườn/giữ tiền. |
| `SC12` | Đám cưới hụt | `8` / **`4`** / `4` | `54.8` | `6.8` | `withhold` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-12` | Hồi tưởng nguyên nhân con trai bỏ đi; cô gái không thoại, không bịa số phận. |
| `SC13` | Tiền của con, không đụng vào | `8` / **`4`** / `4` | `48.8` | `6.1` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-13` | Khóa nguyên tắc giữ tiền: lời khuyên vô tâm của ông giáo đối đầu lời hứa của lão. |
| `SC14` | Vườn của con, tôi trông hộ | `8` / **`4`** / `4` | `44.3` | `5.5` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-14` | Vườn xanh đối lập người gầy: lão tự nhận mình chỉ là người trông hộ. |
| `SC15` | Gói cá trong lá chuối | `8` / **`4`** / `4` | `43.1` | `5.4` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-15` | Hài ấm mùa gặt: lương của cậu trả bằng cơm; callback gói lá chuối cảnh 08. |
| `SC16` | Đêm trăng, hai người bạn già | `6` / **`3`** / `3` | `38.1` | `6.4` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-16` | Truyền cảm: lão kể chuyện con cho cậu nghe, cậu là người nghe thay con. |
| `SC17` | Mượn cậu trông nhà | `8` / **`4`** / `4` | `43.1` | `5.4` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-17` | Sân khấu hàng xóm: cậu có vị thế trong xóm, đi làm cũng phải thưa chủ. |
| `SC18` | Binh Tư bị cậu xét duyệt | `8` / **`4`** / `4` | `50.6` | `6.3` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-18` | Giới thiệu Binh Tư và nếp sống đối nghịch; hài xét duyệt, gieo mầm cho cảnh 77–79. |
| `SC19` | Gà lạc và tiếng sủa cả xóm | `6` / **`3`** / `3` | `37.2` | `6.2` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-19` | Hàng xóm vừa kêu vừa khen: dư luận làng vô tâm chứ không ác. |
| `SC20` | Đầu ngõ bàn tán | `8` / **`4`** / `4` | `49.1` | `6.1` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-20` | Dư luận làng + gieo mầm người gạ vườn; lão đi xuyên qua lời bàn tán. |
| `SC21` | Tôi cũng từng cười | `6` / **`3`** / `3` | `33.0` | `5.5` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-21` | Ông giáo tự soi: người dạy học trò đừng trêu bạn khác mình lại cười lão. |
| `SC22` | Chải lông, dặn cậu đón chủ | `8` / **`4`** / `4` | `47.9` | `6.0` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-22` | Tưởng tượng ngày con về và đám cưới chỉ là mơ của lão, nói rõ là tưởng tượng. |
| `SC23` | Ngày giỗ, cậu không sủa | `6` / **`3`** / `3` | `36.9` | `6.1` | `counterpoint` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-23` | Nỗi vắng trong nhà lão: vợ mất, con đi xa, may còn cậu. |
| `SC24` | Ngóng thư đầu ngõ | `6` / **`3`** / `3` | `37.5` | `6.2` | `supplement` | [`SC01-24.md`](subframes/SC01-24.md) | `ASC-24` | Chữ “mai” gieo mầm: thư không đến, lão vẫn chờ sang ngày khác. |
| `SC25` | Vợ tôi nhìn xa hơn tôi | `6` / **`3`** / `3` | `35.4` | `5.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-25` | Vợ thấy trước điều sắp gãy: túng đến mức phải chọn; hook hồi sau. |
| `SC26` | Mái dột, cậu sợ bẩn | `6` / **`3`** / `3` | `34.2` | `5.7` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-26` | Mưa dầm, vườn ngập: lão lo vườn và cậu trước lo mình. |
| `SC27` | Việc thuê thưa dần | `6` / **`3`** / `3` | `38.4` | `6.4` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-27` | Kinh tế thắt lại: không ai gọi việc, suất cậu vẫn không bị cắt. |
| `SC28` | Gạo đáy thùng | `6` / **`3`** / `3` | `36.9` | `6.1` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-28` | Nhà ông giáo cũng túng: lời khuyên suông đối đầu bát cháo thật. |
| `SC29` | Lời khuyên vô tâm | `6` / **`3`** / `3` | `41.4` | `6.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-29` | Ông giáo khuyên tiêu tiền của con, lão đáp một câu làm ông im cả tối. |
| `SC30` | Tiền ấy là lời hứa | `6` / **`3`** / `3` | `35.4` | `5.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-30` | Vợ giải nghĩa tiền của con là lời hứa, bắt tiêu là bắt thất hứa. |
| `SC31` | Lão ốm, cậu giữ yên | `6` / **`3`** / `3` | `39.6` | `6.6` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-31` | Lão ốm sốt, cậu nằm im giữ yên cả nhà; hài tắt dần thành lo. |
| `SC32` | Bát cháo sang thăm | `6` / **`3`** / `3` | `38.1` | `6.4` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-32` | Bát cháo vợ nấu, tay lão run mà câu “tự lo được” không run; hook bậc thang. |
| `SC33` | Thuốc đắng, cơm cho cậu trước | `6` / **`3`** / `3` | `40.5` | `6.8` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-33` | Hàng xóm mang thuốc; người ốm lo cơm cậu trước khi lo thuốc mình. |
| `SC34` | Bát cháo chia đôi | `6` / **`3`** / `3` | `39.0` | `6.5` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-34` | Đỉnh ấm bi: nửa bát cho cậu, mọi câu đùa tự tắt. |
| `SC35` | Bán vườn đi mà dưỡng bệnh | `6` / **`3`** / `3` | `39.9` | `6.6` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-35` | Người gạ vườn lẫn trong đoàn thăm bệnh gợi bán vườn lần một. |
| `SC36` | Người gạ mua vườn | `6` / **`3`** / `3` | `39.3` | `6.5` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-36` | Gạ lần hai giá cao hơn, lão đóng cổng: bán vườn là bán chỗ con quay về. |
| `SC37` | Từng đồng một | `6` / **`3`** / `3` | `41.1` | `6.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-37` | Tiền dành dụm của lão vơi dần, tiền của con ở riêng không ai chạm. |
| `SC38` | Đêm đếm xu | `6` / **`3`** / `3` | `40.8` | `6.8` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-38` | Đêm quyết định thầm lặng: lão tính cả việc không muốn làm nhất. |
| `SC39` | Sợ nhất ăn hết tiền của con | `8` / **`4`** / `4` | `42.8` | `5.3` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-39` | Lão nói rõ nỗi sợ và úp mở “cách khác, không phiền ai”; hook treo. |
| `SC40` | Áo thừa của vợ tôi | `6` / **`3`** / `3` | `35.7` | `6.0` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-40` | Giúp người tự trọng phải khéo: vợ sửa áo cũ, nói là áo thừa. |
| `SC41` | Bình thản đáng sợ | `6` / **`3`** / `3` | `36.6` | `6.1` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-41` | Lão bình thản úp mở cách khác; ông giáo lo mà không moi được lời nào. |
| `SC42` | Cậu gầy, không bỏ đi | `6` / **`3`** / `3` | `37.2` | `6.2` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-42` | Cậu gầy theo lão mà không bỏ sang nhà khác; trung thành làm lão đau hơn đói. |
| `SC43` | Trẻ con hỏi cậu | `6` / **`3`** / `3` | `31.5` | `5.2` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-43` | Học trò hỏi cậu, câu hỏi trong veo chạm đúng chỗ đau. |
| `SC44` | Vợ tôi gói khoai, dặn để ý | `6` / **`3`** / `3` | `34.8` | `5.8` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-44` | Vợ dặn đừng hẹn mai; ông giáo cười xòa, câu dặn ám mãi về sau. |
| `SC45` | Chăm kỹ như sắp chia tay | `8` / **`4`** / `4` | `47.3` | `5.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-45` | Lão tắm chải cậu kỹ bất thường; người mua ghé cổng gieo suspense. |
| `SC46` | Bữa cá ngon bất thường | `6` / **`3`** / `3` | `41.1` | `6.9` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-46` | Bán cá lần hai: bữa cá ngon là lời tạm biệt đội lốt bữa cơm. |
| `SC47` | Dặn cậu phải ngoan | `6` / **`3`** / `3` | `34.8` | `5.8` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-47` | Lão dặn cậu như dặn con trước ngày xa nhà; không badge, không hài. |
| `SC48` | Chữ mai của tôi | `6` / **`3`** / `3` | `35.7` | `6.0` | `supplement` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-48` | Ông giáo hẹn mai vì bận chấm bài; chữ mai đắt giá nhất đời ông. |
| `SC49` | Người mua đến nhà, gọi cậu về ăn | `8` / **`4`** / `4` | `43.4` | `5.4` | `counterpoint` | [`SC25-49.md`](subframes/SC25-49.md) | `ASC-49` | Cao trào: cậu tin lão chạy về; sự bình thường của người mua làm cảnh đau hơn. |
| `SC50` | Cậu bị đưa đi | `6` / **`3`** / `3` | `39.6` | `6.6` | `withhold` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-50` | Cậu bị đưa khỏi cổng, sân trống; từ đây hài giảm mạnh, chỉ còn ấm và xuống. |
| `SC51` | Lão sang nhà tôi khóc | `6` / **`3`** / `3` | `36.9` | `6.1` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-51` | Lão thú nhận đã bán cậu và đã lừa cậu; khóc như cha đẩy con ra cửa. |
| `SC52` | Tin tôi như tin một người cha | `6` / **`3`** / `3` | `36.9` | `6.1` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-52` | Sửa chủ thể đúng: cậu tin lão như tin một người cha, vậy mà lão đưa cậu đi. |
| `SC53` | Chỉ cậu Vàng là của tôi | `6` / **`3`** / `3` | `38.1` | `6.4` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-53` | Lão giải thích lựa chọn: vườn của con, tiền của con, chỉ cậu là của lão. |
| `SC54` | Đêm khóc bên hàng rào | `6` / **`3`** / `3` | `34.8` | `5.8` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-54` | Ông giáo nghe khóc qua rào mà không sang, sợ lão xấu hổ; chữ mai lại hẹn. |
| `SC55` | Mọi câu đùa hết hạn | `6` / **`3`** / `3` | `37.8` | `6.3` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-55` | Ông giáo tự thu hồi mọi câu đùa về cậu; năm đồng để riêng gieo câu hỏi treo. |
| `SC56` | Một bát nhỏ, chỗ đối diện trống | `6` / **`3`** / `3` | `37.8` | `6.3` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-56` | Bữa cơm hai suất thành một suất, sòng phẳng thành cô độc. |
| `SC57` | Vườn vẫn xanh, người xiêu dần | `6` / **`3`** / `3` | `35.7` | `6.0` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-57` | Lão yếu vẫn nhổ cỏ giữ vườn xanh; cây không biết chủ đang yếu đi. |
| `SC58` | Yên lòng, khoản để riêng | `6` / **`3`** / `3` | `41.4` | `6.9` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-58` | Năm đồng cộng tiền dành dụm thành khoản để riêng; yên lòng làm người bên cạnh bất an. |
| `SC59` | Chợ phiên thiếu bóng cậu | `8` / **`4`** / `4` | `44.9` | `5.6` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-59` | Callback bán cá lần ba: gói thêm miếng cá mà không biết gói cho ai. |
| `SC60` | Trẻ con để dành cá | `6` / **`3`** / `3` | `35.1` | `5.9` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-60` | Học trò mang cá cho cậu, lòng tốt trẻ con không biết cậu đã đi xa. |
| `SC61` | Ăn dè sẻn, chia phần để dành | `6` / **`3`** / `3` | `37.2` | `6.2` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-61` | Lão ăn ít chia phần, như thu xếp hành lý cho chuyến đi xa. |
| `SC62` | Yếu dần, không ai gọi việc | `6` / **`3`** / `3` | `36.0` | `6.0` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-62` | Lão vịn vách đi dọc hiên, cổng làng không ai gọi; làng quên một con người. |
| `SC63` | Xin lửa | `8` / **`4`** / `4` | `47.9` | `6.0` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-63` | Câu lỡ lời của vợ: lão xin lửa, bị chạm tự trọng, rút lui từ đây. |
| `SC64` | Than hồng trong mảnh sành | `8` / **`4`** / `4` | `47.3` | `5.9` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-64` | Vợ ân hận ngay tối ấy: lão không giận, lão chỉ không sang nữa. |
| `SC65` | Mang khoai sang chuộc lỗi | `6` / **`3`** / `3` | `41.7` | `7.0` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-65` | Vợ chồng mang khoai gạo sang xin lỗi, lão tha thứ mà vẫn giữ khoảng cách. |
| `SC66` | Lớp thiếu tiếng sủa, đêm gió | `6` / **`3`** / `3` | `36.3` | `6.0` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-66` | Lớp yên là dấu hiệu mất mát; đêm gió không tiếng sủa đáp lại. |
| `SC67` | Binh Tư sang hỏi cậu đâu | `6` / **`3`** / `3` | `40.8` | `6.8` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-67` | Binh Tư hỏi tự nhiên chạm vết thương; gieo quan hệ để cảnh 77 lão sang nhà anh ta. |
| `SC68` | Tôi đưa tiền, lão chặn tay | `8` / **`4`** / `4` | `45.8` | `5.7` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-68` | Tiền giúp bị chặn lại: lão chặn lòng thương hại, ông giáo lạnh người. |
| `SC69` | Gửi ba mươi đồng và giấy vườn | `8` / **`4`** / `4` | `48.8` | `6.1` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-69` | Lão gửi tiền và giấy vườn, gửi cả phần đời còn lại vào tay hàng xóm. |
| `SC70` | Dặn hai việc | `6` / **`3`** / `3` | `39.3` | `6.5` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-70` | Dặn giấy vườn trao con, ba mươi đồng giữ riêng; hook khoản tiền lo việc gì. |
| `SC71` | Ba mươi đồng lo hậu sự | `6` / **`3`** / `3` | `40.5` | `6.8` | `supplement` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-71` | Lão dặn tiền lo việc cuối, đừng phiền hàng xóm; hàm ý, không mô tả cách thức. |
| `SC72` | Quét sân sạch sẽ lạ thường | `6` / **`3`** / `3` | `30.9` | `5.1` | `counterpoint` | [`SC50-72.md`](subframes/SC50-72.md) | `ASC-72` | Sân sạch như người chuẩn bị rời nhà, câu yên lòng làm lạnh gáy. |
| `SC73` | Lá thư bặt tin một năm | `6` / **`3`** / `3` | `35.1` | `5.9` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-73` | Hàng xóm có thư gửi con, nhà lão bặt thư; hai cánh cổng hai số phận. |
| `SC74` | Bữa cơm vợ chồng tôi | `6` / **`3`** / `3` | `35.1` | `5.9` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-74` | Vợ giục sang ở với lão, ông giáo lại hẹn mai; chữ mai lặp lại đáng sợ. |
| `SC75` | Lời chào cuối qua hàng rào | `6` / **`3`** / `3` | `40.2` | `6.7` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-75` | Lời chào bình thường đến đau lòng, ông giáo yên tâm giả tạo đi dạy. |
| `SC76` | Bóng lão về phía cuối xóm | `6` / **`3`** / `3` | `39.3` | `6.5` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-76` | Trẻ con ngừng đọc nhìn bóng lão; ông giáo gọi với, lão không quay đầu. |
| `SC77` | Ngưỡng cửa nhà Binh Tư | `8` / **`4`** / `4` | `43.7` | `5.5` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-77` | Lão khép nép ngưỡng cửa nhà Binh Tư, bước qua là quyết định không quay lại. |
| `SC78` | Xin ít bột đắng | `6` / **`3`** / `3` | `38.4` | `6.4` | `withhold` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-78` | Từ đây cắt hẳn hài/meme/badge vui; gói khăn kín chỉ hàm ý, không mở, không thấy bột. |
| `SC79` | Lời dặn của Binh Tư | `6` / **`3`** / `3` | `33.6` | `5.6` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-79` | Binh Tư dặn cẩn thận mà không hiểu mình đang dặn điều gì. |
| `SC80` | Ghé nhìn vườn lần cuối | `6` / **`3`** / `3` | `39.9` | `6.6` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-80` | Vườn nguyên vẹn là lời chào gửi người vắng mặt; lão gật đầu với vườn. |
| `SC81` | Đèn tắt sớm, tôi không gõ | `6` / **`3`** / `3` | `42.0` | `7.0` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-81` | Cửa đóng đèn tắt, ông giáo đi qua không gõ; tôn trọng yên tĩnh thành ân hận. |
| `SC82` | Đêm trằn trọc, chữ mai | `6` / **`3`** / `3` | `36.6` | `6.1` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-82` | Đêm cuối chữ mai đè nặng ngực, gió qua rào không tiếng sủa đáp. |
| `SC83` | Sáng hôm sau, cổng vẫn đóng | `6` / **`3`** / `3` | `36.6` | `6.1` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-83` | Callback buổi sáng cảnh 01: người làng trước cổng đóng, không ai bàn tán nữa. |
| `SC84` | Cánh cửa mở ra | `6` / **`3`** / `3` | `42.3` | `7.0` | `withhold` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-84` | Máy dừng ngưỡng cửa, không vào trong, không trực diện; hàm ý trọn vẹn. |
| `SC85` | Lo hậu sự đúng lời dặn | `8` / **`4`** / `4` | `48.2` | `6.0` | `counterpoint` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-85` | Người từng bàn tán nay lặng lẽ lo việc; không ai cười nữa. |
| `SC86` | Binh Tư khóc, không phải lỗi của anh | `6` / **`3`** / `3` | `39.0` | `6.5` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-86` | Binh Tư tự trách, ông giáo nói câu an ủi cũng là nói cho chính mình. |
| `SC87` | Hiểu ra, và câu xin lửa | `8` / **`4`** / `4` | `44.9` | `5.6` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-87` | Hiểu ra mọi dấu hiệu quá muộn; vợ nấu cháo rồi nhớ ra đặt xuống khóc. |
| `SC88` | Callback: suất cơm, phân công, yên lòng | `8` / **`4`** / `4` | `43.7` | `5.5` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-88` | Mọi câu đùa ngày trước quay lại đảo nghĩa, không còn ai cười. |
| `SC89` | Đến lượt tôi trông hộ | `6` / **`3`** / `3` | `41.7` | `7.0` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-89` | Ông giáo và Binh Tư chăm vườn; người gạ vườn đi qua không gạ nữa. |
| `SC90` | Giấy vườn, lá thư, lời hẹn | `6` / **`3`** / `3` | `41.7` | `7.0` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-90` | Giấy vườn và lá thư chờ người về, cánh cổng chưa được phép đóng. |
| `SC91` | Trẻ con hỏi lại | `6` / **`3`** / `3` | `34.2` | `5.7` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-91` | Đứa hay hỏi thuộc bài thật, sân bên kia vắng; lời tiễn biệt trong veo. |
| `SC92` | Một người như thế ấy, hãy gõ cửa | `6` / **`3`** / `3` | `41.7` | `7.0` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-92` | Đỉnh tự trách và lời hứa gõ cửa; không giảng đạo lý dài, để hành động nói. |
| `SC93` | Sân vắng, hai suất vắng người | `6` / **`3`** / `3` | `41.7` | `7.0` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-93` | Sân nắng chiều, hai suất vắng người; ông giáo không gọi cậu là chó nữa. |
| `SC94` | Câu hỏi cho khán giả, credits | `8` / **`4`** / `4` | `47.0` | `5.9` | `supplement` | [`SC73-94.md`](subframes/SC73-94.md) | `ASC-94` | Hỏi khán giả, mời bình luận/theo dõi kênh Truyện Thế Giới; credits tĩnh hai cột khai AI và dàn giọng. |

---

## 3. Danh sách `Hero 2.5D` chọn lọc (`12` khung đinh)
| ID | Mô tả & Thời lượng | Lớp `bg / subject / fg` | Hướng parallax | Yêu cầu kiểm halo/mask |
| :--- | :--- | :--- | :--- | :--- |
| `SC01-KF01a` | SC01-KF01a (5.8s) — chén trà nóng bốc khói tiền cảnh / cổng tre bật mở / Binh Tư | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC12-KF01a` | SC12-KF01a (5.0s) — hồi tưởng sepia cô gái bên bếp lửa khói mờ | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC23-KF01a` | SC23-KF01a (4.5s) — khói trầm bàn thờ ngày giỗ / Cậu Vàng lặng bên ngưỡng | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC34-KF01a` | SC34-KF01a (4.5s) — bát cháo chia đôi / ánh sáng cửa sổ cắt ngang chõng tre | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC49-KF01a` | SC49-KF01a (5.0s) — bát cơm gọi về tiền cảnh / Cậu chạy về giữa sân / người mua mờ xa | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC50-KF01a` | SC50-KF01a (5.0s) — bát trống góc hiên / lão đứng lặng / bóng người mua xa dần | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC54-KF01a` | SC54-KF01a (4.5s) — hàng rào tre chia đôi hai bóng người trong đêm | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC69-KF01a` | SC69-KF01a (4.5s) — tay trao túi ba mươi đồng & giấy vườn qua ánh đèn dầu | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC78-KF01a` | SC78-KF01a (4.5s) — ngưỡng cửa tối Binh Tư / gói bột đắng ngoài tiêu điểm | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC84-KF01a` | SC84-KF01a (5.0s) — khe cửa mở hé lạnh buổi sớm (withhold sâu trong nhà) | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC89-KF01a` | SC89-KF01a (5.0s) — luống rau xanh thẳng hàng / cổng người gạ mua đi qua | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |
| `SC93-KF01a` | SC93-KF01a (5.0s) — sân nắng chiều vắng hai suất / gió qua lũy tre | `fg` đạo cụ/rào tre mờ · `mg` nhân vật chính · `bg` sân/cổng/vườn sâu | Chậm ngang `±0.02` | Soi kỹ mép tóc/vai/nan tre và ánh đèn dầu |

---

## 4. Chế độ tùy chọn: `Comic Page` (`PG##/G#`)
Không áp dụng (tập này dùng **`Cinematic Full-Bleed 16:9`**, `VP-906`).


---

## 5. Bảng take đã duyệt (`371` hình = `312` gốc + `59` bổ sung nhịp 4–5s, `SC01–SC94`)

Toàn bộ `312/312` khung `a` gốc (`MASTER_KF` / `NEW_IMG` / `EDIT_FROM_KF`, `2560×1440` PNG) đã được owner duyệt theo từng lô, ghi tại `IMAGE_QA_LOG.md` mục 41 (SC90 theo bản v2 sửa thao tác mở rương). Ảnh take lưu trên Google Drive tại thư mục [`takes-lao-hac-sc01-94-2026-12-29`](https://drive.google.com/drive/folders/1MhRPQ7h6fPw6aPS7FTSmgGMKRxaQOb9D) (giữ cấu trúc thư mục theo cảnh `scXX-20261229/`, verify đủ `371/371` file sau khi bổ sung 59 take ngày 2026-12-30, khớp dung lượng bản local). Binary PNG không push qua GitHub connector; bản local trong `images/` là bản canonical, Drive là bản lưu take đã duyệt. Chỉ các file trong bảng này là take dùng cho dựng phim; ảnh preview/thừa/fail không nằm trong bảng và không được dùng.

| Mã khung | File take (canonical, local) | Trạng thái |
| :--- | :--- | :--- |
| `SC01-KF01a` | [`images/sc01-20261229/SC01-KF01a.png`](images/sc01-20261229/SC01-KF01a.png) | owner-approved 2026-12-29 |
| `SC01-KF02a` | [`images/sc01-20261229/SC01-KF02a.png`](images/sc01-20261229/SC01-KF02a.png) | owner-approved 2026-12-29 |
| `SC01-KF03a` | [`images/sc01-20261229/SC01-KF03a.png`](images/sc01-20261229/SC01-KF03a.png) | owner-approved 2026-12-29 |
| `SC01-KF04a` | [`images/sc01-20261229/SC01-KF04a.png`](images/sc01-20261229/SC01-KF04a.png) | owner-approved 2026-12-29 |
| `SC02-KF01a` | [`images/sc02-20261229/SC02-KF01a.png`](images/sc02-20261229/SC02-KF01a.png) | owner-approved 2026-12-29 |
| `SC02-KF02a` | [`images/sc02-20261229/SC02-KF02a.png`](images/sc02-20261229/SC02-KF02a.png) | owner-approved 2026-12-29 |
| `SC02-KF03a` | [`images/sc02-20261229/SC02-KF03a.png`](images/sc02-20261229/SC02-KF03a.png) | owner-approved 2026-12-29 |
| `SC02-KF04a` | [`images/sc02-20261229/SC02-KF04a.png`](images/sc02-20261229/SC02-KF04a.png) | owner-approved 2026-12-29 |
| `SC02-KF05a` | [`images/sc02-20261229/SC02-KF05a.png`](images/sc02-20261229/SC02-KF05a.png) | owner-approved 2026-12-29 |
| `SC03-KF01a` | [`images/sc03-20261229/SC03-KF01a.png`](images/sc03-20261229/SC03-KF01a.png) | owner-approved 2026-12-29 |
| `SC03-KF02a` | [`images/sc03-20261229/SC03-KF02a.png`](images/sc03-20261229/SC03-KF02a.png) | owner-approved 2026-12-29 |
| `SC03-KF03a` | [`images/sc03-20261229/SC03-KF03a.png`](images/sc03-20261229/SC03-KF03a.png) | owner-approved 2026-12-29 |
| `SC04-KF01a` | [`images/sc04-20261229/SC04-KF01a.png`](images/sc04-20261229/SC04-KF01a.png) | owner-approved 2026-12-29 |
| `SC04-KF02a` | [`images/sc04-20261229/SC04-KF02a.png`](images/sc04-20261229/SC04-KF02a.png) | owner-approved 2026-12-29 |
| `SC04-KF03a` | [`images/sc04-20261229/SC04-KF03a.png`](images/sc04-20261229/SC04-KF03a.png) | owner-approved 2026-12-29 |
| `SC05-KF01a` | [`images/sc05-20261229/SC05-KF01a.png`](images/sc05-20261229/SC05-KF01a.png) | owner-approved 2026-12-29 |
| `SC05-KF02a` | [`images/sc05-20261229/SC05-KF02a.png`](images/sc05-20261229/SC05-KF02a.png) | owner-approved 2026-12-29 |
| `SC05-KF03a` | [`images/sc05-20261229/SC05-KF03a.png`](images/sc05-20261229/SC05-KF03a.png) | owner-approved 2026-12-29 |
| `SC06-KF01a` | [`images/sc06-20261229/SC06-KF01a.png`](images/sc06-20261229/SC06-KF01a.png) | owner-approved 2026-12-29 |
| `SC06-KF02a` | [`images/sc06-20261229/SC06-KF02a.png`](images/sc06-20261229/SC06-KF02a.png) | owner-approved 2026-12-29 |
| `SC07-KF01a` | [`images/sc07-20261229/SC07-KF01a.png`](images/sc07-20261229/SC07-KF01a.png) | owner-approved 2026-12-29 |
| `SC07-KF02a` | [`images/sc07-20261229/SC07-KF02a.png`](images/sc07-20261229/SC07-KF02a.png) | owner-approved 2026-12-29 |
| `SC07-KF03a` | [`images/sc07-20261229/SC07-KF03a.png`](images/sc07-20261229/SC07-KF03a.png) | owner-approved 2026-12-29 |
| `SC07-KF04a` | [`images/sc07-20261229/SC07-KF04a.png`](images/sc07-20261229/SC07-KF04a.png) | owner-approved 2026-12-29 |
| `SC08-KF01a` | [`images/sc08-20261229/SC08-KF01a.png`](images/sc08-20261229/SC08-KF01a.png) | owner-approved 2026-12-29 |
| `SC08-KF02a` | [`images/sc08-20261229/SC08-KF02a.png`](images/sc08-20261229/SC08-KF02a.png) | owner-approved 2026-12-29 |
| `SC08-KF03a` | [`images/sc08-20261229/SC08-KF03a.png`](images/sc08-20261229/SC08-KF03a.png) | owner-approved 2026-12-29 |
| `SC08-KF04a` | [`images/sc08-20261229/SC08-KF04a.png`](images/sc08-20261229/SC08-KF04a.png) | owner-approved 2026-12-29 |
| `SC08-KF05a` | [`images/sc08-20261229/SC08-KF05a.png`](images/sc08-20261229/SC08-KF05a.png) | owner-approved 2026-12-29 |
| `SC09-KF01a` | [`images/sc09-20261229/SC09-KF01a.png`](images/sc09-20261229/SC09-KF01a.png) | owner-approved 2026-12-29 |
| `SC09-KF02a` | [`images/sc09-20261229/SC09-KF02a.png`](images/sc09-20261229/SC09-KF02a.png) | owner-approved 2026-12-29 |
| `SC09-KF03a` | [`images/sc09-20261229/SC09-KF03a.png`](images/sc09-20261229/SC09-KF03a.png) | owner-approved 2026-12-29 |
| `SC09-KF04a` | [`images/sc09-20261229/SC09-KF04a.png`](images/sc09-20261229/SC09-KF04a.png) | owner-approved 2026-12-29 |
| `SC10-KF01a` | [`images/sc10-20261229/SC10-KF01a.png`](images/sc10-20261229/SC10-KF01a.png) | owner-approved 2026-12-29 |
| `SC10-KF02a` | [`images/sc10-20261229/SC10-KF02a.png`](images/sc10-20261229/SC10-KF02a.png) | owner-approved 2026-12-29 |
| `SC10-KF03a` | [`images/sc10-20261229/SC10-KF03a.png`](images/sc10-20261229/SC10-KF03a.png) | owner-approved 2026-12-29 |
| `SC10-KF04a` | [`images/sc10-20261229/SC10-KF04a.png`](images/sc10-20261229/SC10-KF04a.png) | owner-approved 2026-12-29 |
| `SC11-KF01a` | [`images/sc11-20261229/SC11-KF01a.png`](images/sc11-20261229/SC11-KF01a.png) | owner-approved 2026-12-29 |
| `SC11-KF02a` | [`images/sc11-20261229/SC11-KF02a.png`](images/sc11-20261229/SC11-KF02a.png) | owner-approved 2026-12-29 |
| `SC11-KF03a` | [`images/sc11-20261229/SC11-KF03a.png`](images/sc11-20261229/SC11-KF03a.png) | owner-approved 2026-12-29 |
| `SC11-KF04a` | [`images/sc11-20261229/SC11-KF04a.png`](images/sc11-20261229/SC11-KF04a.png) | owner-approved 2026-12-29 |
| `SC11-KF05a` | [`images/sc11-20261229/SC11-KF05a.png`](images/sc11-20261229/SC11-KF05a.png) | owner-approved 2026-12-29 |
| `SC12-KF01a` | [`images/sc12-20261229/SC12-KF01a.png`](images/sc12-20261229/SC12-KF01a.png) | owner-approved 2026-12-29 |
| `SC12-KF02a` | [`images/sc12-20261229/SC12-KF02a.png`](images/sc12-20261229/SC12-KF02a.png) | owner-approved 2026-12-29 |
| `SC12-KF03a` | [`images/sc12-20261229/SC12-KF03a.png`](images/sc12-20261229/SC12-KF03a.png) | owner-approved 2026-12-29 |
| `SC12-KF04a` | [`images/sc12-20261229/SC12-KF04a.png`](images/sc12-20261229/SC12-KF04a.png) | owner-approved 2026-12-29 |
| `SC13-KF01a` | [`images/sc13-20261229/SC13-KF01a.png`](images/sc13-20261229/SC13-KF01a.png) | owner-approved 2026-12-29 |
| `SC13-KF02a` | [`images/sc13-20261229/SC13-KF02a.png`](images/sc13-20261229/SC13-KF02a.png) | owner-approved 2026-12-29 |
| `SC13-KF03a` | [`images/sc13-20261229/SC13-KF03a.png`](images/sc13-20261229/SC13-KF03a.png) | owner-approved 2026-12-29 |
| `SC13-KF04a` | [`images/sc13-20261229/SC13-KF04a.png`](images/sc13-20261229/SC13-KF04a.png) | owner-approved 2026-12-29 |
| `SC14-KF01a` | [`images/sc14-20261229/SC14-KF01a.png`](images/sc14-20261229/SC14-KF01a.png) | owner-approved 2026-12-29 |
| `SC14-KF02a` | [`images/sc14-20261229/SC14-KF02a.png`](images/sc14-20261229/SC14-KF02a.png) | owner-approved 2026-12-29 |
| `SC14-KF03a` | [`images/sc14-20261229/SC14-KF03a.png`](images/sc14-20261229/SC14-KF03a.png) | owner-approved 2026-12-29 |
| `SC14-KF04a` | [`images/sc14-20261229/SC14-KF04a.png`](images/sc14-20261229/SC14-KF04a.png) | owner-approved 2026-12-29 |
| `SC15-KF01a` | [`images/sc15-20261229/SC15-KF01a.png`](images/sc15-20261229/SC15-KF01a.png) | owner-approved 2026-12-29 |
| `SC15-KF02a` | [`images/sc15-20261229/SC15-KF02a.png`](images/sc15-20261229/SC15-KF02a.png) | owner-approved 2026-12-29 |
| `SC15-KF03a` | [`images/sc15-20261229/SC15-KF03a.png`](images/sc15-20261229/SC15-KF03a.png) | owner-approved 2026-12-29 |
| `SC15-KF04a` | [`images/sc15-20261229/SC15-KF04a.png`](images/sc15-20261229/SC15-KF04a.png) | owner-approved 2026-12-29 |
| `SC16-KF01a` | [`images/sc16-20261229/SC16-KF01a.png`](images/sc16-20261229/SC16-KF01a.png) | owner-approved 2026-12-29 |
| `SC16-KF02a` | [`images/sc16-20261229/SC16-KF02a.png`](images/sc16-20261229/SC16-KF02a.png) | owner-approved 2026-12-29 |
| `SC16-KF03a` | [`images/sc16-20261229/SC16-KF03a.png`](images/sc16-20261229/SC16-KF03a.png) | owner-approved 2026-12-29 |
| `SC17-KF01a` | [`images/sc17-20261229/SC17-KF01a.png`](images/sc17-20261229/SC17-KF01a.png) | owner-approved 2026-12-29 |
| `SC17-KF02a` | [`images/sc17-20261229/SC17-KF02a.png`](images/sc17-20261229/SC17-KF02a.png) | owner-approved 2026-12-29 |
| `SC17-KF03a` | [`images/sc17-20261229/SC17-KF03a.png`](images/sc17-20261229/SC17-KF03a.png) | owner-approved 2026-12-29 |
| `SC17-KF04a` | [`images/sc17-20261229/SC17-KF04a.png`](images/sc17-20261229/SC17-KF04a.png) | owner-approved 2026-12-29 |
| `SC18-KF01a` | [`images/sc18-20261229/SC18-KF01a.png`](images/sc18-20261229/SC18-KF01a.png) | owner-approved 2026-12-29 |
| `SC18-KF02a` | [`images/sc18-20261229/SC18-KF02a.png`](images/sc18-20261229/SC18-KF02a.png) | owner-approved 2026-12-29 |
| `SC18-KF03a` | [`images/sc18-20261229/SC18-KF03a.png`](images/sc18-20261229/SC18-KF03a.png) | owner-approved 2026-12-29 |
| `SC18-KF04a` | [`images/sc18-20261229/SC18-KF04a.png`](images/sc18-20261229/SC18-KF04a.png) | owner-approved 2026-12-29 |
| `SC19-KF01a` | [`images/sc19-20261229/SC19-KF01a.png`](images/sc19-20261229/SC19-KF01a.png) | owner-approved 2026-12-29 |
| `SC19-KF02a` | [`images/sc19-20261229/SC19-KF02a.png`](images/sc19-20261229/SC19-KF02a.png) | owner-approved 2026-12-29 |
| `SC19-KF03a` | [`images/sc19-20261229/SC19-KF03a.png`](images/sc19-20261229/SC19-KF03a.png) | owner-approved 2026-12-29 |
| `SC20-KF01a` | [`images/sc20-20261229/SC20-KF01a.png`](images/sc20-20261229/SC20-KF01a.png) | owner-approved 2026-12-29 |
| `SC20-KF02a` | [`images/sc20-20261229/SC20-KF02a.png`](images/sc20-20261229/SC20-KF02a.png) | owner-approved 2026-12-29 |
| `SC20-KF03a` | [`images/sc20-20261229/SC20-KF03a.png`](images/sc20-20261229/SC20-KF03a.png) | owner-approved 2026-12-29 |
| `SC20-KF04a` | [`images/sc20-20261229/SC20-KF04a.png`](images/sc20-20261229/SC20-KF04a.png) | owner-approved 2026-12-29 |
| `SC21-KF01a` | [`images/sc21-20261229/SC21-KF01a.png`](images/sc21-20261229/SC21-KF01a.png) | owner-approved 2026-12-29 |
| `SC21-KF02a` | [`images/sc21-20261229/SC21-KF02a.png`](images/sc21-20261229/SC21-KF02a.png) | owner-approved 2026-12-29 |
| `SC21-KF03a` | [`images/sc21-20261229/SC21-KF03a.png`](images/sc21-20261229/SC21-KF03a.png) | owner-approved 2026-12-29 |
| `SC22-KF01a` | [`images/sc22-20261229/SC22-KF01a.png`](images/sc22-20261229/SC22-KF01a.png) | owner-approved 2026-12-29 |
| `SC22-KF02a` | [`images/sc22-20261229/SC22-KF02a.png`](images/sc22-20261229/SC22-KF02a.png) | owner-approved 2026-12-29 |
| `SC22-KF03a` | [`images/sc22-20261229/SC22-KF03a.png`](images/sc22-20261229/SC22-KF03a.png) | owner-approved 2026-12-29 |
| `SC22-KF04a` | [`images/sc22-20261229/SC22-KF04a.png`](images/sc22-20261229/SC22-KF04a.png) | owner-approved 2026-12-29 |
| `SC23-KF01a` | [`images/sc23-20261229/SC23-KF01a.png`](images/sc23-20261229/SC23-KF01a.png) | owner-approved 2026-12-29 |
| `SC23-KF02a` | [`images/sc23-20261229/SC23-KF02a.png`](images/sc23-20261229/SC23-KF02a.png) | owner-approved 2026-12-29 |
| `SC23-KF03a` | [`images/sc23-20261229/SC23-KF03a.png`](images/sc23-20261229/SC23-KF03a.png) | owner-approved 2026-12-29 |
| `SC24-KF01a` | [`images/sc24-20261229/SC24-KF01a.png`](images/sc24-20261229/SC24-KF01a.png) | owner-approved 2026-12-29 |
| `SC24-KF02a` | [`images/sc24-20261229/SC24-KF02a.png`](images/sc24-20261229/SC24-KF02a.png) | owner-approved 2026-12-29 |
| `SC24-KF03a` | [`images/sc24-20261229/SC24-KF03a.png`](images/sc24-20261229/SC24-KF03a.png) | owner-approved 2026-12-29 |
| `SC25-KF01a` | [`images/sc25-20261229/SC25-KF01a.png`](images/sc25-20261229/SC25-KF01a.png) | owner-approved 2026-12-29 |
| `SC25-KF02a` | [`images/sc25-20261229/SC25-KF02a.png`](images/sc25-20261229/SC25-KF02a.png) | owner-approved 2026-12-29 |
| `SC25-KF03a` | [`images/sc25-20261229/SC25-KF03a.png`](images/sc25-20261229/SC25-KF03a.png) | owner-approved 2026-12-29 |
| `SC26-KF01a` | [`images/sc26-20261229/SC26-KF01a.png`](images/sc26-20261229/SC26-KF01a.png) | owner-approved 2026-12-29 |
| `SC26-KF02a` | [`images/sc26-20261229/SC26-KF02a.png`](images/sc26-20261229/SC26-KF02a.png) | owner-approved 2026-12-29 |
| `SC26-KF03a` | [`images/sc26-20261229/SC26-KF03a.png`](images/sc26-20261229/SC26-KF03a.png) | owner-approved 2026-12-29 |
| `SC27-KF01a` | [`images/sc27-20261229/SC27-KF01a.png`](images/sc27-20261229/SC27-KF01a.png) | owner-approved 2026-12-29 |
| `SC27-KF02a` | [`images/sc27-20261229/SC27-KF02a.png`](images/sc27-20261229/SC27-KF02a.png) | owner-approved 2026-12-29 |
| `SC27-KF03a` | [`images/sc27-20261229/SC27-KF03a.png`](images/sc27-20261229/SC27-KF03a.png) | owner-approved 2026-12-29 |
| `SC28-KF01a` | [`images/sc28-20261229/SC28-KF01a.png`](images/sc28-20261229/SC28-KF01a.png) | owner-approved 2026-12-29 |
| `SC28-KF02a` | [`images/sc28-20261229/SC28-KF02a.png`](images/sc28-20261229/SC28-KF02a.png) | owner-approved 2026-12-29 |
| `SC28-KF03a` | [`images/sc28-20261229/SC28-KF03a.png`](images/sc28-20261229/SC28-KF03a.png) | owner-approved 2026-12-29 |
| `SC29-KF01a` | [`images/sc29-20261229/SC29-KF01a.png`](images/sc29-20261229/SC29-KF01a.png) | owner-approved 2026-12-29 |
| `SC29-KF02a` | [`images/sc29-20261229/SC29-KF02a.png`](images/sc29-20261229/SC29-KF02a.png) | owner-approved 2026-12-29 |
| `SC29-KF03a` | [`images/sc29-20261229/SC29-KF03a.png`](images/sc29-20261229/SC29-KF03a.png) | owner-approved 2026-12-29 |
| `SC30-KF01a` | [`images/sc30-20261229/SC30-KF01a.png`](images/sc30-20261229/SC30-KF01a.png) | owner-approved 2026-12-29 |
| `SC30-KF02a` | [`images/sc30-20261229/SC30-KF02a.png`](images/sc30-20261229/SC30-KF02a.png) | owner-approved 2026-12-29 |
| `SC30-KF03a` | [`images/sc30-20261229/SC30-KF03a.png`](images/sc30-20261229/SC30-KF03a.png) | owner-approved 2026-12-29 |
| `SC31-KF01a` | [`images/sc31-20261229/SC31-KF01a.png`](images/sc31-20261229/SC31-KF01a.png) | owner-approved 2026-12-29 |
| `SC31-KF02a` | [`images/sc31-20261229/SC31-KF02a.png`](images/sc31-20261229/SC31-KF02a.png) | owner-approved 2026-12-29 |
| `SC31-KF03a` | [`images/sc31-20261229/SC31-KF03a.png`](images/sc31-20261229/SC31-KF03a.png) | owner-approved 2026-12-29 |
| `SC32-KF01a` | [`images/sc32-20261229/SC32-KF01a.png`](images/sc32-20261229/SC32-KF01a.png) | owner-approved 2026-12-29 |
| `SC32-KF02a` | [`images/sc32-20261229/SC32-KF02a.png`](images/sc32-20261229/SC32-KF02a.png) | owner-approved 2026-12-29 |
| `SC32-KF03a` | [`images/sc32-20261229/SC32-KF03a.png`](images/sc32-20261229/SC32-KF03a.png) | owner-approved 2026-12-29 |
| `SC33-KF01a` | [`images/sc33-20261229/SC33-KF01a.png`](images/sc33-20261229/SC33-KF01a.png) | owner-approved 2026-12-29 |
| `SC33-KF02a` | [`images/sc33-20261229/SC33-KF02a.png`](images/sc33-20261229/SC33-KF02a.png) | owner-approved 2026-12-29 |
| `SC33-KF03a` | [`images/sc33-20261229/SC33-KF03a.png`](images/sc33-20261229/SC33-KF03a.png) | owner-approved 2026-12-29 |
| `SC34-KF01a` | [`images/sc34-20261229/SC34-KF01a.png`](images/sc34-20261229/SC34-KF01a.png) | owner-approved 2026-12-29 |
| `SC34-KF02a` | [`images/sc34-20261229/SC34-KF02a.png`](images/sc34-20261229/SC34-KF02a.png) | owner-approved 2026-12-29 |
| `SC34-KF03a` | [`images/sc34-20261229/SC34-KF03a.png`](images/sc34-20261229/SC34-KF03a.png) | owner-approved 2026-12-29 |
| `SC35-KF01a` | [`images/sc35-20261229/SC35-KF01a.png`](images/sc35-20261229/SC35-KF01a.png) | owner-approved 2026-12-29 |
| `SC35-KF02a` | [`images/sc35-20261229/SC35-KF02a.png`](images/sc35-20261229/SC35-KF02a.png) | owner-approved 2026-12-29 |
| `SC35-KF03a` | [`images/sc35-20261229/SC35-KF03a.png`](images/sc35-20261229/SC35-KF03a.png) | owner-approved 2026-12-29 |
| `SC36-KF01a` | [`images/sc36-20261229/SC36-KF01a.png`](images/sc36-20261229/SC36-KF01a.png) | owner-approved 2026-12-29 |
| `SC36-KF02a` | [`images/sc36-20261229/SC36-KF02a.png`](images/sc36-20261229/SC36-KF02a.png) | owner-approved 2026-12-29 |
| `SC36-KF03a` | [`images/sc36-20261229/SC36-KF03a.png`](images/sc36-20261229/SC36-KF03a.png) | owner-approved 2026-12-29 |
| `SC37-KF01a` | [`images/sc37-20261229/SC37-KF01a.png`](images/sc37-20261229/SC37-KF01a.png) | owner-approved 2026-12-29 |
| `SC37-KF02a` | [`images/sc37-20261229/SC37-KF02a.png`](images/sc37-20261229/SC37-KF02a.png) | owner-approved 2026-12-29 |
| `SC37-KF03a` | [`images/sc37-20261229/SC37-KF03a.png`](images/sc37-20261229/SC37-KF03a.png) | owner-approved 2026-12-29 |
| `SC38-KF01a` | [`images/sc38-20261229/SC38-KF01a.png`](images/sc38-20261229/SC38-KF01a.png) | owner-approved 2026-12-29 |
| `SC38-KF02a` | [`images/sc38-20261229/SC38-KF02a.png`](images/sc38-20261229/SC38-KF02a.png) | owner-approved 2026-12-29 |
| `SC38-KF03a` | [`images/sc38-20261229/SC38-KF03a.png`](images/sc38-20261229/SC38-KF03a.png) | owner-approved 2026-12-29 |
| `SC39-KF01a` | [`images/sc39-20261229/SC39-KF01a.png`](images/sc39-20261229/SC39-KF01a.png) | owner-approved 2026-12-29 |
| `SC39-KF02a` | [`images/sc39-20261229/SC39-KF02a.png`](images/sc39-20261229/SC39-KF02a.png) | owner-approved 2026-12-29 |
| `SC39-KF03a` | [`images/sc39-20261229/SC39-KF03a.png`](images/sc39-20261229/SC39-KF03a.png) | owner-approved 2026-12-29 |
| `SC39-KF04a` | [`images/sc39-20261229/SC39-KF04a.png`](images/sc39-20261229/SC39-KF04a.png) | owner-approved 2026-12-29 |
| `SC40-KF01a` | [`images/sc40-20261229/SC40-KF01a.png`](images/sc40-20261229/SC40-KF01a.png) | owner-approved 2026-12-29 |
| `SC40-KF02a` | [`images/sc40-20261229/SC40-KF02a.png`](images/sc40-20261229/SC40-KF02a.png) | owner-approved 2026-12-29 |
| `SC40-KF03a` | [`images/sc40-20261229/SC40-KF03a.png`](images/sc40-20261229/SC40-KF03a.png) | owner-approved 2026-12-29 |
| `SC41-KF01a` | [`images/sc41-20261229/SC41-KF01a.png`](images/sc41-20261229/SC41-KF01a.png) | owner-approved 2026-12-29 |
| `SC41-KF02a` | [`images/sc41-20261229/SC41-KF02a.png`](images/sc41-20261229/SC41-KF02a.png) | owner-approved 2026-12-29 |
| `SC41-KF03a` | [`images/sc41-20261229/SC41-KF03a.png`](images/sc41-20261229/SC41-KF03a.png) | owner-approved 2026-12-29 |
| `SC42-KF01a` | [`images/sc42-20261229/SC42-KF01a.png`](images/sc42-20261229/SC42-KF01a.png) | owner-approved 2026-12-29 |
| `SC42-KF02a` | [`images/sc42-20261229/SC42-KF02a.png`](images/sc42-20261229/SC42-KF02a.png) | owner-approved 2026-12-29 |
| `SC42-KF03a` | [`images/sc42-20261229/SC42-KF03a.png`](images/sc42-20261229/SC42-KF03a.png) | owner-approved 2026-12-29 |
| `SC43-KF01a` | [`images/sc43-20261229/SC43-KF01a.png`](images/sc43-20261229/SC43-KF01a.png) | owner-approved 2026-12-29 |
| `SC43-KF02a` | [`images/sc43-20261229/SC43-KF02a.png`](images/sc43-20261229/SC43-KF02a.png) | owner-approved 2026-12-29 |
| `SC43-KF03a` | [`images/sc43-20261229/SC43-KF03a.png`](images/sc43-20261229/SC43-KF03a.png) | owner-approved 2026-12-29 |
| `SC44-KF01a` | [`images/sc44-20261229/SC44-KF01a.png`](images/sc44-20261229/SC44-KF01a.png) | owner-approved 2026-12-29 |
| `SC44-KF02a` | [`images/sc44-20261229/SC44-KF02a.png`](images/sc44-20261229/SC44-KF02a.png) | owner-approved 2026-12-29 |
| `SC44-KF03a` | [`images/sc44-20261229/SC44-KF03a.png`](images/sc44-20261229/SC44-KF03a.png) | owner-approved 2026-12-29 |
| `SC45-KF01a` | [`images/sc45-20261229/SC45-KF01a.png`](images/sc45-20261229/SC45-KF01a.png) | owner-approved 2026-12-29 |
| `SC45-KF02a` | [`images/sc45-20261229/SC45-KF02a.png`](images/sc45-20261229/SC45-KF02a.png) | owner-approved 2026-12-29 |
| `SC45-KF03a` | [`images/sc45-20261229/SC45-KF03a.png`](images/sc45-20261229/SC45-KF03a.png) | owner-approved 2026-12-29 |
| `SC45-KF04a` | [`images/sc45-20261229/SC45-KF04a.png`](images/sc45-20261229/SC45-KF04a.png) | owner-approved 2026-12-29 |
| `SC46-KF01a` | [`images/sc46-20261229/SC46-KF01a.png`](images/sc46-20261229/SC46-KF01a.png) | owner-approved 2026-12-29 |
| `SC46-KF02a` | [`images/sc46-20261229/SC46-KF02a.png`](images/sc46-20261229/SC46-KF02a.png) | owner-approved 2026-12-29 |
| `SC46-KF03a` | [`images/sc46-20261229/SC46-KF03a.png`](images/sc46-20261229/SC46-KF03a.png) | owner-approved 2026-12-29 |
| `SC47-KF01a` | [`images/sc47-20261229/SC47-KF01a.png`](images/sc47-20261229/SC47-KF01a.png) | owner-approved 2026-12-29 |
| `SC47-KF02a` | [`images/sc47-20261229/SC47-KF02a.png`](images/sc47-20261229/SC47-KF02a.png) | owner-approved 2026-12-29 |
| `SC47-KF03a` | [`images/sc47-20261229/SC47-KF03a.png`](images/sc47-20261229/SC47-KF03a.png) | owner-approved 2026-12-29 |
| `SC48-KF01a` | [`images/sc48-20261229/SC48-KF01a.png`](images/sc48-20261229/SC48-KF01a.png) | owner-approved 2026-12-29 |
| `SC48-KF02a` | [`images/sc48-20261229/SC48-KF02a.png`](images/sc48-20261229/SC48-KF02a.png) | owner-approved 2026-12-29 |
| `SC48-KF03a` | [`images/sc48-20261229/SC48-KF03a.png`](images/sc48-20261229/SC48-KF03a.png) | owner-approved 2026-12-29 |
| `SC49-KF01a` | [`images/sc49-20261229/SC49-KF01a.png`](images/sc49-20261229/SC49-KF01a.png) | owner-approved 2026-12-29 |
| `SC49-KF02a` | [`images/sc49-20261229/SC49-KF02a.png`](images/sc49-20261229/SC49-KF02a.png) | owner-approved 2026-12-29 |
| `SC49-KF03a` | [`images/sc49-20261229/SC49-KF03a.png`](images/sc49-20261229/SC49-KF03a.png) | owner-approved 2026-12-29 |
| `SC49-KF04a` | [`images/sc49-20261229/SC49-KF04a.png`](images/sc49-20261229/SC49-KF04a.png) | owner-approved 2026-12-29 |
| `SC50-KF01a` | [`images/sc50-20261229/SC50-KF01a.png`](images/sc50-20261229/SC50-KF01a.png) | owner-approved 2026-12-29 |
| `SC50-KF02a` | [`images/sc50-20261229/SC50-KF02a.png`](images/sc50-20261229/SC50-KF02a.png) | owner-approved 2026-12-29 |
| `SC50-KF03a` | [`images/sc50-20261229/SC50-KF03a.png`](images/sc50-20261229/SC50-KF03a.png) | owner-approved 2026-12-29 |
| `SC51-KF01a` | [`images/sc51-20261229/SC51-KF01a.png`](images/sc51-20261229/SC51-KF01a.png) | owner-approved 2026-12-29 |
| `SC51-KF02a` | [`images/sc51-20261229/SC51-KF02a.png`](images/sc51-20261229/SC51-KF02a.png) | owner-approved 2026-12-29 |
| `SC51-KF03a` | [`images/sc51-20261229/SC51-KF03a.png`](images/sc51-20261229/SC51-KF03a.png) | owner-approved 2026-12-29 |
| `SC52-KF01a` | [`images/sc52-20261229/SC52-KF01a.png`](images/sc52-20261229/SC52-KF01a.png) | owner-approved 2026-12-29 |
| `SC52-KF02a` | [`images/sc52-20261229/SC52-KF02a.png`](images/sc52-20261229/SC52-KF02a.png) | owner-approved 2026-12-29 |
| `SC52-KF03a` | [`images/sc52-20261229/SC52-KF03a.png`](images/sc52-20261229/SC52-KF03a.png) | owner-approved 2026-12-29 |
| `SC53-KF01a` | [`images/sc53-20261229/SC53-KF01a.png`](images/sc53-20261229/SC53-KF01a.png) | owner-approved 2026-12-29 |
| `SC53-KF02a` | [`images/sc53-20261229/SC53-KF02a.png`](images/sc53-20261229/SC53-KF02a.png) | owner-approved 2026-12-29 |
| `SC53-KF03a` | [`images/sc53-20261229/SC53-KF03a.png`](images/sc53-20261229/SC53-KF03a.png) | owner-approved 2026-12-29 |
| `SC54-KF01a` | [`images/sc54-20261229/SC54-KF01a.png`](images/sc54-20261229/SC54-KF01a.png) | owner-approved 2026-12-29 |
| `SC54-KF02a` | [`images/sc54-20261229/SC54-KF02a.png`](images/sc54-20261229/SC54-KF02a.png) | owner-approved 2026-12-29 |
| `SC54-KF03a` | [`images/sc54-20261229/SC54-KF03a.png`](images/sc54-20261229/SC54-KF03a.png) | owner-approved 2026-12-29 |
| `SC55-KF01a` | [`images/sc55-20261229/SC55-KF01a.png`](images/sc55-20261229/SC55-KF01a.png) | owner-approved 2026-12-29 |
| `SC55-KF02a` | [`images/sc55-20261229/SC55-KF02a.png`](images/sc55-20261229/SC55-KF02a.png) | owner-approved 2026-12-29 |
| `SC55-KF03a` | [`images/sc55-20261229/SC55-KF03a.png`](images/sc55-20261229/SC55-KF03a.png) | owner-approved 2026-12-29 |
| `SC56-KF01a` | [`images/sc56-20261229/SC56-KF01a.png`](images/sc56-20261229/SC56-KF01a.png) | owner-approved 2026-12-29 |
| `SC56-KF02a` | [`images/sc56-20261229/SC56-KF02a.png`](images/sc56-20261229/SC56-KF02a.png) | owner-approved 2026-12-29 |
| `SC56-KF03a` | [`images/sc56-20261229/SC56-KF03a.png`](images/sc56-20261229/SC56-KF03a.png) | owner-approved 2026-12-29 |
| `SC57-KF01a` | [`images/sc57-20261229/SC57-KF01a.png`](images/sc57-20261229/SC57-KF01a.png) | owner-approved 2026-12-29 |
| `SC57-KF02a` | [`images/sc57-20261229/SC57-KF02a.png`](images/sc57-20261229/SC57-KF02a.png) | owner-approved 2026-12-29 |
| `SC57-KF03a` | [`images/sc57-20261229/SC57-KF03a.png`](images/sc57-20261229/SC57-KF03a.png) | owner-approved 2026-12-29 |
| `SC58-KF01a` | [`images/sc58-20261229/SC58-KF01a.png`](images/sc58-20261229/SC58-KF01a.png) | owner-approved 2026-12-29 |
| `SC58-KF02a` | [`images/sc58-20261229/SC58-KF02a.png`](images/sc58-20261229/SC58-KF02a.png) | owner-approved 2026-12-29 |
| `SC58-KF03a` | [`images/sc58-20261229/SC58-KF03a.png`](images/sc58-20261229/SC58-KF03a.png) | owner-approved 2026-12-29 |
| `SC59-KF01a` | [`images/sc59-20261229/SC59-KF01a.png`](images/sc59-20261229/SC59-KF01a.png) | owner-approved 2026-12-29 |
| `SC59-KF02a` | [`images/sc59-20261229/SC59-KF02a.png`](images/sc59-20261229/SC59-KF02a.png) | owner-approved 2026-12-29 |
| `SC59-KF03a` | [`images/sc59-20261229/SC59-KF03a.png`](images/sc59-20261229/SC59-KF03a.png) | owner-approved 2026-12-29 |
| `SC59-KF04a` | [`images/sc59-20261229/SC59-KF04a.png`](images/sc59-20261229/SC59-KF04a.png) | owner-approved 2026-12-29 |
| `SC60-KF01a` | [`images/sc60-20261229/SC60-KF01a.png`](images/sc60-20261229/SC60-KF01a.png) | owner-approved 2026-12-29 |
| `SC60-KF02a` | [`images/sc60-20261229/SC60-KF02a.png`](images/sc60-20261229/SC60-KF02a.png) | owner-approved 2026-12-29 |
| `SC60-KF03a` | [`images/sc60-20261229/SC60-KF03a.png`](images/sc60-20261229/SC60-KF03a.png) | owner-approved 2026-12-29 |
| `SC61-KF01a` | [`images/sc61-20261229/SC61-KF01a.png`](images/sc61-20261229/SC61-KF01a.png) | owner-approved 2026-12-29 |
| `SC61-KF02a` | [`images/sc61-20261229/SC61-KF02a.png`](images/sc61-20261229/SC61-KF02a.png) | owner-approved 2026-12-29 |
| `SC61-KF03a` | [`images/sc61-20261229/SC61-KF03a.png`](images/sc61-20261229/SC61-KF03a.png) | owner-approved 2026-12-29 |
| `SC62-KF01a` | [`images/sc62-20261229/SC62-KF01a.png`](images/sc62-20261229/SC62-KF01a.png) | owner-approved 2026-12-29 |
| `SC62-KF02a` | [`images/sc62-20261229/SC62-KF02a.png`](images/sc62-20261229/SC62-KF02a.png) | owner-approved 2026-12-29 |
| `SC62-KF03a` | [`images/sc62-20261229/SC62-KF03a.png`](images/sc62-20261229/SC62-KF03a.png) | owner-approved 2026-12-29 |
| `SC63-KF01a` | [`images/sc63-20261229/SC63-KF01a.png`](images/sc63-20261229/SC63-KF01a.png) | owner-approved 2026-12-29 |
| `SC63-KF02a` | [`images/sc63-20261229/SC63-KF02a.png`](images/sc63-20261229/SC63-KF02a.png) | owner-approved 2026-12-29 |
| `SC63-KF03a` | [`images/sc63-20261229/SC63-KF03a.png`](images/sc63-20261229/SC63-KF03a.png) | owner-approved 2026-12-29 |
| `SC63-KF04a` | [`images/sc63-20261229/SC63-KF04a.png`](images/sc63-20261229/SC63-KF04a.png) | owner-approved 2026-12-29 |
| `SC64-KF01a` | [`images/sc64-20261229/SC64-KF01a.png`](images/sc64-20261229/SC64-KF01a.png) | owner-approved 2026-12-29 |
| `SC64-KF02a` | [`images/sc64-20261229/SC64-KF02a.png`](images/sc64-20261229/SC64-KF02a.png) | owner-approved 2026-12-29 |
| `SC64-KF03a` | [`images/sc64-20261229/SC64-KF03a.png`](images/sc64-20261229/SC64-KF03a.png) | owner-approved 2026-12-29 |
| `SC64-KF04a` | [`images/sc64-20261229/SC64-KF04a.png`](images/sc64-20261229/SC64-KF04a.png) | owner-approved 2026-12-29 |
| `SC65-KF01a` | [`images/sc65-20261229/SC65-KF01a.png`](images/sc65-20261229/SC65-KF01a.png) | owner-approved 2026-12-29 |
| `SC65-KF02a` | [`images/sc65-20261229/SC65-KF02a.png`](images/sc65-20261229/SC65-KF02a.png) | owner-approved 2026-12-29 |
| `SC65-KF03a` | [`images/sc65-20261229/SC65-KF03a.png`](images/sc65-20261229/SC65-KF03a.png) | owner-approved 2026-12-29 |
| `SC66-KF01a` | [`images/sc66-20261229/SC66-KF01a.png`](images/sc66-20261229/SC66-KF01a.png) | owner-approved 2026-12-29 |
| `SC66-KF02a` | [`images/sc66-20261229/SC66-KF02a.png`](images/sc66-20261229/SC66-KF02a.png) | owner-approved 2026-12-29 |
| `SC66-KF03a` | [`images/sc66-20261229/SC66-KF03a.png`](images/sc66-20261229/SC66-KF03a.png) | owner-approved 2026-12-29 |
| `SC67-KF01a` | [`images/sc67-20261229/SC67-KF01a.png`](images/sc67-20261229/SC67-KF01a.png) | owner-approved 2026-12-29 |
| `SC67-KF02a` | [`images/sc67-20261229/SC67-KF02a.png`](images/sc67-20261229/SC67-KF02a.png) | owner-approved 2026-12-29 |
| `SC67-KF03a` | [`images/sc67-20261229/SC67-KF03a.png`](images/sc67-20261229/SC67-KF03a.png) | owner-approved 2026-12-29 |
| `SC68-KF01a` | [`images/sc68-20261229/SC68-KF01a.png`](images/sc68-20261229/SC68-KF01a.png) | owner-approved 2026-12-29 |
| `SC68-KF02a` | [`images/sc68-20261229/SC68-KF02a.png`](images/sc68-20261229/SC68-KF02a.png) | owner-approved 2026-12-29 |
| `SC68-KF03a` | [`images/sc68-20261229/SC68-KF03a.png`](images/sc68-20261229/SC68-KF03a.png) | owner-approved 2026-12-29 |
| `SC68-KF04a` | [`images/sc68-20261229/SC68-KF04a.png`](images/sc68-20261229/SC68-KF04a.png) | owner-approved 2026-12-29 |
| `SC69-KF01a` | [`images/sc69-20261229/SC69-KF01a.png`](images/sc69-20261229/SC69-KF01a.png) | owner-approved 2026-12-29 |
| `SC69-KF02a` | [`images/sc69-20261229/SC69-KF02a.png`](images/sc69-20261229/SC69-KF02a.png) | owner-approved 2026-12-29 |
| `SC69-KF03a` | [`images/sc69-20261229/SC69-KF03a.png`](images/sc69-20261229/SC69-KF03a.png) | owner-approved 2026-12-29 |
| `SC69-KF04a` | [`images/sc69-20261229/SC69-KF04a.png`](images/sc69-20261229/SC69-KF04a.png) | owner-approved 2026-12-29 |
| `SC70-KF01a` | [`images/sc70-20261229/SC70-KF01a.png`](images/sc70-20261229/SC70-KF01a.png) | owner-approved 2026-12-29 |
| `SC70-KF02a` | [`images/sc70-20261229/SC70-KF02a.png`](images/sc70-20261229/SC70-KF02a.png) | owner-approved 2026-12-29 |
| `SC70-KF03a` | [`images/sc70-20261229/SC70-KF03a.png`](images/sc70-20261229/SC70-KF03a.png) | owner-approved 2026-12-29 |
| `SC71-KF01a` | [`images/sc71-20261229/SC71-KF01a.png`](images/sc71-20261229/SC71-KF01a.png) | owner-approved 2026-12-29 |
| `SC71-KF02a` | [`images/sc71-20261229/SC71-KF02a.png`](images/sc71-20261229/SC71-KF02a.png) | owner-approved 2026-12-29 |
| `SC71-KF03a` | [`images/sc71-20261229/SC71-KF03a.png`](images/sc71-20261229/SC71-KF03a.png) | owner-approved 2026-12-29 |
| `SC72-KF01a` | [`images/sc72-20261229/SC72-KF01a.png`](images/sc72-20261229/SC72-KF01a.png) | owner-approved 2026-12-29 |
| `SC72-KF02a` | [`images/sc72-20261229/SC72-KF02a.png`](images/sc72-20261229/SC72-KF02a.png) | owner-approved 2026-12-29 |
| `SC72-KF03a` | [`images/sc72-20261229/SC72-KF03a.png`](images/sc72-20261229/SC72-KF03a.png) | owner-approved 2026-12-29 |
| `SC73-KF01a` | [`images/sc73-20261229/SC73-KF01a.png`](images/sc73-20261229/SC73-KF01a.png) | owner-approved 2026-12-29 |
| `SC73-KF02a` | [`images/sc73-20261229/SC73-KF02a.png`](images/sc73-20261229/SC73-KF02a.png) | owner-approved 2026-12-29 |
| `SC73-KF03a` | [`images/sc73-20261229/SC73-KF03a.png`](images/sc73-20261229/SC73-KF03a.png) | owner-approved 2026-12-29 |
| `SC74-KF01a` | [`images/sc74-20261229/SC74-KF01a.png`](images/sc74-20261229/SC74-KF01a.png) | owner-approved 2026-12-29 |
| `SC74-KF02a` | [`images/sc74-20261229/SC74-KF02a.png`](images/sc74-20261229/SC74-KF02a.png) | owner-approved 2026-12-29 |
| `SC74-KF03a` | [`images/sc74-20261229/SC74-KF03a.png`](images/sc74-20261229/SC74-KF03a.png) | owner-approved 2026-12-29 |
| `SC75-KF01a` | [`images/sc75-20261229/SC75-KF01a.png`](images/sc75-20261229/SC75-KF01a.png) | owner-approved 2026-12-29 |
| `SC75-KF02a` | [`images/sc75-20261229/SC75-KF02a.png`](images/sc75-20261229/SC75-KF02a.png) | owner-approved 2026-12-29 |
| `SC75-KF03a` | [`images/sc75-20261229/SC75-KF03a.png`](images/sc75-20261229/SC75-KF03a.png) | owner-approved 2026-12-29 |
| `SC76-KF01a` | [`images/sc76-20261229/SC76-KF01a.png`](images/sc76-20261229/SC76-KF01a.png) | owner-approved 2026-12-29 |
| `SC76-KF02a` | [`images/sc76-20261229/SC76-KF02a.png`](images/sc76-20261229/SC76-KF02a.png) | owner-approved 2026-12-29 |
| `SC76-KF03a` | [`images/sc76-20261229/SC76-KF03a.png`](images/sc76-20261229/SC76-KF03a.png) | owner-approved 2026-12-29 |
| `SC77-KF01a` | [`images/sc77-20261229/SC77-KF01a.png`](images/sc77-20261229/SC77-KF01a.png) | owner-approved 2026-12-29 |
| `SC77-KF02a` | [`images/sc77-20261229/SC77-KF02a.png`](images/sc77-20261229/SC77-KF02a.png) | owner-approved 2026-12-29 |
| `SC77-KF03a` | [`images/sc77-20261229/SC77-KF03a.png`](images/sc77-20261229/SC77-KF03a.png) | owner-approved 2026-12-29 |
| `SC77-KF04a` | [`images/sc77-20261229/SC77-KF04a.png`](images/sc77-20261229/SC77-KF04a.png) | owner-approved 2026-12-29 |
| `SC78-KF01a` | [`images/sc78-20261229/SC78-KF01a.png`](images/sc78-20261229/SC78-KF01a.png) | owner-approved 2026-12-29 |
| `SC78-KF02a` | [`images/sc78-20261229/SC78-KF02a.png`](images/sc78-20261229/SC78-KF02a.png) | owner-approved 2026-12-29 |
| `SC78-KF03a` | [`images/sc78-20261229/SC78-KF03a.png`](images/sc78-20261229/SC78-KF03a.png) | owner-approved 2026-12-29 |
| `SC79-KF01a` | [`images/sc79-20261229/SC79-KF01a.png`](images/sc79-20261229/SC79-KF01a.png) | owner-approved 2026-12-29 |
| `SC79-KF02a` | [`images/sc79-20261229/SC79-KF02a.png`](images/sc79-20261229/SC79-KF02a.png) | owner-approved 2026-12-29 |
| `SC79-KF03a` | [`images/sc79-20261229/SC79-KF03a.png`](images/sc79-20261229/SC79-KF03a.png) | owner-approved 2026-12-29 |
| `SC80-KF01a` | [`images/sc80-20261229/SC80-KF01a.png`](images/sc80-20261229/SC80-KF01a.png) | owner-approved 2026-12-29 |
| `SC80-KF02a` | [`images/sc80-20261229/SC80-KF02a.png`](images/sc80-20261229/SC80-KF02a.png) | owner-approved 2026-12-29 |
| `SC80-KF03a` | [`images/sc80-20261229/SC80-KF03a.png`](images/sc80-20261229/SC80-KF03a.png) | owner-approved 2026-12-29 |
| `SC81-KF01a` | [`images/sc81-20261229/SC81-KF01a.png`](images/sc81-20261229/SC81-KF01a.png) | owner-approved 2026-12-29 |
| `SC81-KF02a` | [`images/sc81-20261229/SC81-KF02a.png`](images/sc81-20261229/SC81-KF02a.png) | owner-approved 2026-12-29 |
| `SC81-KF03a` | [`images/sc81-20261229/SC81-KF03a.png`](images/sc81-20261229/SC81-KF03a.png) | owner-approved 2026-12-29 |
| `SC82-KF01a` | [`images/sc82-20261229/SC82-KF01a.png`](images/sc82-20261229/SC82-KF01a.png) | owner-approved 2026-12-29 |
| `SC82-KF02a` | [`images/sc82-20261229/SC82-KF02a.png`](images/sc82-20261229/SC82-KF02a.png) | owner-approved 2026-12-29 |
| `SC82-KF03a` | [`images/sc82-20261229/SC82-KF03a.png`](images/sc82-20261229/SC82-KF03a.png) | owner-approved 2026-12-29 |
| `SC83-KF01a` | [`images/sc83-20261229/SC83-KF01a.png`](images/sc83-20261229/SC83-KF01a.png) | owner-approved 2026-12-29 |
| `SC83-KF02a` | [`images/sc83-20261229/SC83-KF02a.png`](images/sc83-20261229/SC83-KF02a.png) | owner-approved 2026-12-29 |
| `SC83-KF03a` | [`images/sc83-20261229/SC83-KF03a.png`](images/sc83-20261229/SC83-KF03a.png) | owner-approved 2026-12-29 |
| `SC84-KF01a` | [`images/sc84-20261229/SC84-KF01a.png`](images/sc84-20261229/SC84-KF01a.png) | owner-approved 2026-12-29 |
| `SC84-KF02a` | [`images/sc84-20261229/SC84-KF02a.png`](images/sc84-20261229/SC84-KF02a.png) | owner-approved 2026-12-29 |
| `SC84-KF03a` | [`images/sc84-20261229/SC84-KF03a.png`](images/sc84-20261229/SC84-KF03a.png) | owner-approved 2026-12-29 |
| `SC85-KF01a` | [`images/sc85-20261229/SC85-KF01a.png`](images/sc85-20261229/SC85-KF01a.png) | owner-approved 2026-12-29 |
| `SC85-KF02a` | [`images/sc85-20261229/SC85-KF02a.png`](images/sc85-20261229/SC85-KF02a.png) | owner-approved 2026-12-29 |
| `SC85-KF03a` | [`images/sc85-20261229/SC85-KF03a.png`](images/sc85-20261229/SC85-KF03a.png) | owner-approved 2026-12-29 |
| `SC85-KF04a` | [`images/sc85-20261229/SC85-KF04a.png`](images/sc85-20261229/SC85-KF04a.png) | owner-approved 2026-12-29 |
| `SC86-KF01a` | [`images/sc86-20261229/SC86-KF01a.png`](images/sc86-20261229/SC86-KF01a.png) | owner-approved 2026-12-29 |
| `SC86-KF02a` | [`images/sc86-20261229/SC86-KF02a.png`](images/sc86-20261229/SC86-KF02a.png) | owner-approved 2026-12-29 |
| `SC86-KF03a` | [`images/sc86-20261229/SC86-KF03a.png`](images/sc86-20261229/SC86-KF03a.png) | owner-approved 2026-12-29 |
| `SC87-KF01a` | [`images/sc87-20261229/SC87-KF01a.png`](images/sc87-20261229/SC87-KF01a.png) | owner-approved 2026-12-29 |
| `SC87-KF02a` | [`images/sc87-20261229/SC87-KF02a.png`](images/sc87-20261229/SC87-KF02a.png) | owner-approved 2026-12-29 |
| `SC87-KF03a` | [`images/sc87-20261229/SC87-KF03a.png`](images/sc87-20261229/SC87-KF03a.png) | owner-approved 2026-12-29 |
| `SC87-KF04a` | [`images/sc87-20261229/SC87-KF04a.png`](images/sc87-20261229/SC87-KF04a.png) | owner-approved 2026-12-29 |
| `SC88-KF01a` | [`images/sc88-20261229/SC88-KF01a.png`](images/sc88-20261229/SC88-KF01a.png) | owner-approved 2026-12-29 |
| `SC88-KF02a` | [`images/sc88-20261229/SC88-KF02a.png`](images/sc88-20261229/SC88-KF02a.png) | owner-approved 2026-12-29 |
| `SC88-KF03a` | [`images/sc88-20261229/SC88-KF03a.png`](images/sc88-20261229/SC88-KF03a.png) | owner-approved 2026-12-29 |
| `SC88-KF04a` | [`images/sc88-20261229/SC88-KF04a.png`](images/sc88-20261229/SC88-KF04a.png) | owner-approved 2026-12-29 |
| `SC89-KF01a` | [`images/sc89-20261229/SC89-KF01a.png`](images/sc89-20261229/SC89-KF01a.png) | owner-approved 2026-12-29 |
| `SC89-KF02a` | [`images/sc89-20261229/SC89-KF02a.png`](images/sc89-20261229/SC89-KF02a.png) | owner-approved 2026-12-29 |
| `SC89-KF03a` | [`images/sc89-20261229/SC89-KF03a.png`](images/sc89-20261229/SC89-KF03a.png) | owner-approved 2026-12-29 |
| `SC90-KF01a` | [`images/sc90-20261229/SC90-KF01a.png`](images/sc90-20261229/SC90-KF01a.png) | owner-approved 2026-12-29 |
| `SC90-KF02a` | [`images/sc90-20261229/SC90-KF02a.png`](images/sc90-20261229/SC90-KF02a.png) | owner-approved 2026-12-29 |
| `SC90-KF03a` | [`images/sc90-20261229/SC90-KF03a.png`](images/sc90-20261229/SC90-KF03a.png) | owner-approved 2026-12-29 |
| `SC91-KF01a` | [`images/sc91-20261229/SC91-KF01a.png`](images/sc91-20261229/SC91-KF01a.png) | owner-approved 2026-12-29 |
| `SC91-KF02a` | [`images/sc91-20261229/SC91-KF02a.png`](images/sc91-20261229/SC91-KF02a.png) | owner-approved 2026-12-29 |
| `SC91-KF03a` | [`images/sc91-20261229/SC91-KF03a.png`](images/sc91-20261229/SC91-KF03a.png) | owner-approved 2026-12-29 |
| `SC92-KF01a` | [`images/sc92-20261229/SC92-KF01a.png`](images/sc92-20261229/SC92-KF01a.png) | owner-approved 2026-12-29 |
| `SC92-KF02a` | [`images/sc92-20261229/SC92-KF02a.png`](images/sc92-20261229/SC92-KF02a.png) | owner-approved 2026-12-29 |
| `SC92-KF03a` | [`images/sc92-20261229/SC92-KF03a.png`](images/sc92-20261229/SC92-KF03a.png) | owner-approved 2026-12-29 |
| `SC93-KF01a` | [`images/sc93-20261229/SC93-KF01a.png`](images/sc93-20261229/SC93-KF01a.png) | owner-approved 2026-12-29 |
| `SC93-KF02a` | [`images/sc93-20261229/SC93-KF02a.png`](images/sc93-20261229/SC93-KF02a.png) | owner-approved 2026-12-29 |
| `SC93-KF03a` | [`images/sc93-20261229/SC93-KF03a.png`](images/sc93-20261229/SC93-KF03a.png) | owner-approved 2026-12-29 |
| `SC94-KF01a` | [`images/sc94-20261229/SC94-KF01a.png`](images/sc94-20261229/SC94-KF01a.png) | owner-approved 2026-12-29 |
| `SC94-KF02a` | [`images/sc94-20261229/SC94-KF02a.png`](images/sc94-20261229/SC94-KF02a.png) | owner-approved 2026-12-29 |
| `SC94-KF03a` | [`images/sc94-20261229/SC94-KF03a.png`](images/sc94-20261229/SC94-KF03a.png) | owner-approved 2026-12-29 |
| `SC94-KF04a` | [`images/sc94-20261229/SC94-KF04a.png`](images/sc94-20261229/SC94-KF04a.png) | owner-approved 2026-12-29 |

### 5.1. Take bổ sung nhịp 4–5s (`59` hình, owner-approved 2026-12-30)

47 `EDIT_FROM_KF` + 12 `NEW_IMG` theo `subframes/SUBFRAME-EXPANSION-4-5S.md` (211 `VIDKIT_REFRAME` là nhịp cắt cận 0 gen, không có file take riêng). QA độc lập hết Major sau các vòng sửa, gồm `SC50-KF02c` v2 gen lại sau khi owner bắt "kịch quá". Tổng take dùng dựng phim: **371**.

| Mã khung | File take (canonical, local) | Loại | Trạng thái |
| :--- | :--- | :--- | :--- |
| `SC01-KF03c` | [`images/sc01-20261229/SC01-KF03c.png`](images/sc01-20261229/SC01-KF03c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC03-KF03c` | [`images/sc03-20261229/SC03-KF03c.png`](images/sc03-20261229/SC03-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC05-KF02c` | [`images/sc05-20261229/SC05-KF02c.png`](images/sc05-20261229/SC05-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC06-KF01d` | [`images/sc06-20261229/SC06-KF01d.png`](images/sc06-20261229/SC06-KF01d.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC12-KF03c` | [`images/sc12-20261229/SC12-KF03c.png`](images/sc12-20261229/SC12-KF03c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC16-KF01c` | [`images/sc16-20261229/SC16-KF01c.png`](images/sc16-20261229/SC16-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC19-KF02c` | [`images/sc19-20261229/SC19-KF02c.png`](images/sc19-20261229/SC19-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC23-KF01c` | [`images/sc23-20261229/SC23-KF01c.png`](images/sc23-20261229/SC23-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC24-KF03c` | [`images/sc24-20261229/SC24-KF03c.png`](images/sc24-20261229/SC24-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC27-KF03c` | [`images/sc27-20261229/SC27-KF03c.png`](images/sc27-20261229/SC27-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC28-KF02c` | [`images/sc28-20261229/SC28-KF02c.png`](images/sc28-20261229/SC28-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC29-KF02c` | [`images/sc29-20261229/SC29-KF02c.png`](images/sc29-20261229/SC29-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC31-KF02c` | [`images/sc31-20261229/SC31-KF02c.png`](images/sc31-20261229/SC31-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC32-KF01c` | [`images/sc32-20261229/SC32-KF01c.png`](images/sc32-20261229/SC32-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC33-KF01c` | [`images/sc33-20261229/SC33-KF01c.png`](images/sc33-20261229/SC33-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC34-KF02c` | [`images/sc34-20261229/SC34-KF02c.png`](images/sc34-20261229/SC34-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC35-KF03c` | [`images/sc35-20261229/SC35-KF03c.png`](images/sc35-20261229/SC35-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC36-KF02c` | [`images/sc36-20261229/SC36-KF02c.png`](images/sc36-20261229/SC36-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC37-KF01c` | [`images/sc37-20261229/SC37-KF01c.png`](images/sc37-20261229/SC37-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC37-KF02c` | [`images/sc37-20261229/SC37-KF02c.png`](images/sc37-20261229/SC37-KF02c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC38-KF03c` | [`images/sc38-20261229/SC38-KF03c.png`](images/sc38-20261229/SC38-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC41-KF02c` | [`images/sc41-20261229/SC41-KF02c.png`](images/sc41-20261229/SC41-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC42-KF03c` | [`images/sc42-20261229/SC42-KF03c.png`](images/sc42-20261229/SC42-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC46-KF02c` | [`images/sc46-20261229/SC46-KF02c.png`](images/sc46-20261229/SC46-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC49-KF03c` | [`images/sc49-20261229/SC49-KF03c.png`](images/sc49-20261229/SC49-KF03c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC50-KF01c` | [`images/sc50-20261229/SC50-KF01c.png`](images/sc50-20261229/SC50-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC50-KF02c` | [`images/sc50-20261229/SC50-KF02c.png`](images/sc50-20261229/SC50-KF02c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC51-KF02c` | [`images/sc51-20261229/SC51-KF02c.png`](images/sc51-20261229/SC51-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC52-KF03c` | [`images/sc52-20261229/SC52-KF03c.png`](images/sc52-20261229/SC52-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC53-KF01c` | [`images/sc53-20261229/SC53-KF01c.png`](images/sc53-20261229/SC53-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC55-KF02c` | [`images/sc55-20261229/SC55-KF02c.png`](images/sc55-20261229/SC55-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC56-KF01c` | [`images/sc56-20261229/SC56-KF01c.png`](images/sc56-20261229/SC56-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC58-KF03c` | [`images/sc58-20261229/SC58-KF03c.png`](images/sc58-20261229/SC58-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC61-KF01c` | [`images/sc61-20261229/SC61-KF01c.png`](images/sc61-20261229/SC61-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC63-KF03c` | [`images/sc63-20261229/SC63-KF03c.png`](images/sc63-20261229/SC63-KF03c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC65-KF01c` | [`images/sc65-20261229/SC65-KF01c.png`](images/sc65-20261229/SC65-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC66-KF03c` | [`images/sc66-20261229/SC66-KF03c.png`](images/sc66-20261229/SC66-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC67-KF02c` | [`images/sc67-20261229/SC67-KF02c.png`](images/sc67-20261229/SC67-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC69-KF04c` | [`images/sc69-20261229/SC69-KF04c.png`](images/sc69-20261229/SC69-KF04c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC70-KF03c` | [`images/sc70-20261229/SC70-KF03c.png`](images/sc70-20261229/SC70-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC71-KF01c` | [`images/sc71-20261229/SC71-KF01c.png`](images/sc71-20261229/SC71-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC75-KF03c` | [`images/sc75-20261229/SC75-KF03c.png`](images/sc75-20261229/SC75-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC76-KF03c` | [`images/sc76-20261229/SC76-KF03c.png`](images/sc76-20261229/SC76-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC77-KF01c` | [`images/sc77-20261229/SC77-KF01c.png`](images/sc77-20261229/SC77-KF01c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC78-KF03c` | [`images/sc78-20261229/SC78-KF03c.png`](images/sc78-20261229/SC78-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC80-KF02c` | [`images/sc80-20261229/SC80-KF02c.png`](images/sc80-20261229/SC80-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC81-KF03c` | [`images/sc81-20261229/SC81-KF03c.png`](images/sc81-20261229/SC81-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC82-KF01c` | [`images/sc82-20261229/SC82-KF01c.png`](images/sc82-20261229/SC82-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC83-KF03c` | [`images/sc83-20261229/SC83-KF03c.png`](images/sc83-20261229/SC83-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC84-KF01c` | [`images/sc84-20261229/SC84-KF01c.png`](images/sc84-20261229/SC84-KF01c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC84-KF02c` | [`images/sc84-20261229/SC84-KF02c.png`](images/sc84-20261229/SC84-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC85-KF02c` | [`images/sc85-20261229/SC85-KF02c.png`](images/sc85-20261229/SC85-KF02c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC86-KF02c` | [`images/sc86-20261229/SC86-KF02c.png`](images/sc86-20261229/SC86-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC89-KF01c` | [`images/sc89-20261229/SC89-KF01c.png`](images/sc89-20261229/SC89-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC90-KF01c` | [`images/sc90-20261229/SC90-KF01c.png`](images/sc90-20261229/SC90-KF01c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
| `SC90-KF03c` | [`images/sc90-20261229/SC90-KF03c.png`](images/sc90-20261229/SC90-KF03c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC92-KF01c` | [`images/sc92-20261229/SC92-KF01c.png`](images/sc92-20261229/SC92-KF01c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC93-KF02c` | [`images/sc93-20261229/SC93-KF02c.png`](images/sc93-20261229/SC93-KF02c.png) | `EDIT_FROM_KF` | owner-approved 2026-12-30 |
| `SC94-KF01c` | [`images/sc94-20261229/SC94-KF01c.png`](images/sc94-20261229/SC94-KF01c.png) | `NEW_IMG` | owner-approved 2026-12-30 |
