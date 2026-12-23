# 06b — Audio Design · Làm Đĩ (AMN-16)

> Đồng bộ với [05_SCRIPT.md](05_SCRIPT.md) bản 64 cảnh / 236 câu (`T001–T232` + `T135.1`, `T135.2`, `T142.1`, `T180.1`), phân tích cảnh của 05B và panel/grid của [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) (**69 trang/187 grid, nguồn gen/vidkit duy nhất**; `06_VISUAL_STORYBOARD.md` 157 panel chỉ tham chiếu ý đồ, không neo cue theo). File này là **nguồn sự thật duy nhất cho tiếng** và cue map duy nhất; không gen ảnh/giọng, không khóa mix ở bước này.

## 0. Trạng thái và cách đọc

- **Stock: đã sẵn sàng đủ `21/21` file (`15` tái dùng + `6` mới `SFX-74..79` đã gen & đăng ký `2026-12-23`, `Docs/Resources/Audio/`) ở §3.** *(Các dòng cue §2 giữ nguyên brief đạo diễn gốc.)*
- **Giây là provisional:** hold/lặng neo theo T-ID và khoảng nghỉ khai báo trong script/05B; retime theo take thật khi đo giọng. Gain/LUFS: pending, khóa ở mix; nguyên tắc tạm: thoại luôn rõ, ambience/BGM duck dưới thoại, SFX vật chứng nghe được nhưng không phóng đại.
- **Quan hệ với hình:** `lead` tiếng đi trước hình/thoại để mở không gian hoặc báo chuyển; `land` rơi đúng hành động/điểm chuyển; `answer` đáp lại câu/hình vừa qua (kể cả đáp bằng im lặng); `cross` vắt qua cắt cảnh/panel. `withhold` = cố ý không có cue ở lớp đó.
- **Panel/shot:** `EST` = establishing toàn cảnh; `G1/G2/G3/G4…` = grid theo **comic 69 trang/187 grid** (không theo 157 panel ý đồ của 06). Tên cue thống nhất `A##-EST` / `A##-V` / `A##-0/1/2…`; tóm tắt cue trong comic chỉ là liên kết, lệch file này thì file này thắng. SC-22 hình pháo giấy là counterpoint thị giác, tiếng cố ý không pháo/trống chiêng minh họa.
- **Phủ T-ID:** mỗi cảnh có một cue lớp giọng neo trọn dải T-ID của cảnh; cue ambience/BGM/SFX/lặng neo thêm vào T-ID cụ thể. T-ID không có cue riêng nghĩa là chỉ có giọng + nền đã ghi, không chèn tiếng minh họa cho câu đó.

## 1. Đạo diễn tiếng ngược — nguyên tắc khóa

Tiếng đồng đạo diễn với hình từ cùng một phân tích cảnh (Huyền/nhân vật muốn gì, giấu gì, khán giả dịch chuyển hiểu biết ở đâu, thoại đã nói gì thì tiếng cấm lặp). Mỗi cảnh chọn một trong ba việc, không làm cả ba cho đầy:

- **Supplement** — tiếng cho thấy điều thoại/hình giấu: khoảng cách, quyền lực, thời gian trôi, thế giới vẫn chạy khi nhân vật đau (kéo cắt vải SC-21, nhạc vọng xuống bếp SC-33/34).
- **Counterpoint** — tiếng đi ngược bề mặt câu: tiệc ồn quanh cô dâu im lặng (SC-23), Kim khoe to trong lúc khách liếc nhau (SC-29), thành phố bình minh sạch sẽ sau đêm đèn đỏ (SC-60).
- **Withhold** — rút tiếng để khán giả tự nghe điều không ai nói: phòng trống SC-20/32, trang trắng SC-15/16, gương phủ SC-45, câu hỏi cuối SC-61/62.

**Cấm minh họa thoại (không ngoại lệ vì "cảnh có thật"):** thoại nhắc mưa không chèn mưa (SC-15, 38, 43, 52, 58 và ẩn dụ "đứng dưới mưa" ở T142.1); câu buồn không dâng strings/piano buồn; đám cưới không pháo/trống chiêng minh họa (SC-22); nhắc ô tô không tiếng ô tô (SC-19), nhắc tàu không còi tàu (SC-18, 41, 47), tim đập không trống tim (SC-07, 17, 35), tiền/vé không leng keng khoe (SC-18, 40 chỉ cân tiểu ly là hành động trên hình). Tiếng chỉ vào khi nó đổi hiểu biết, đổi khoảng cách, hoặc là vật chứng đang hành động trên hình. Tiếng không lộ điều hình giấu: không cười/then cửa gợi dục ở SC-07, không lộ mặt Tân bằng sting ở SC-25, không đọc chữ trong vở/sổ bằng SFX giấy kịch tính.

**Establishing acoustic space 2–4s mỗi cảnh:** trước thoại đầu, 2–4 giây dựng không gian bằng room tone/khoảng cách (phòng rộng hay hẹp, phố xa hay gần, nhà có người hay trống), rồi rút xuống dưới thoại hoặc cắt. Đây là định vị, không phải nhạc mở cảnh; cảnh nối không gian cũ thì establishing ngắn 2s và `cross` nền cũ sang.

**Bốn lớp, chọn lọc:** (1) giọng — lớp chính, hài/đau nằm ở nhịp đọc và lặng, không thêm laugh track hay sting; (2) ambience — không gian và thời gian, được phép biến mất; (3) BGM — hiếm, chỉ ở điểm chuyển chặng/khép vòng (SC-09 mỏng rồi cắt, SC-63/64 ấm mỏng), không blanket bed, không dâng theo cảm xúc câu; nhạc khiêu vũ/phòng khách là nhạc trong thế giới (diegetic) thuộc ambience, luôn xa và có thể bị cửa/rèm chặn; (4) SFX — chỉ vật chứng hành động. **Im lặng là cue có thời lượng và mục đích**, ghi rõ lớp nào còn chạy trong lúc lặng và câu/hình nào mở lại cảnh.

**Motif âm vật chứng** (cùng một vật, đổi nghĩa qua các chặng):

| Motif | Đường đi | Nghĩa đổi |
|---|---|---|
| Vở/sách, lật trang, ngòi bút | SC-02 đặt vở → 03 lật trang → 13/14 sách Lưu → 17 thư trong sách → 20 sách mở không ai đọc → 30 gạch lề vở → 44 sổ nợ viết tên khác → 45 một dòng mặt sau vở → 52/53 viết lại đời → 57 ôm vở → 59 bìa sau | vật bị phán xét thành quyền tự kể; sổ nợ là mặt trái của cuốn vở |
| Rèm/vải | SC-10 cổng/rèm nhà → 12 rèm tiệm may → 27 sau rèm phòng khách → 28 rèm ren quán cà phê → 41 rèm cửa sổ kéo sập | rèm mở ra đời mới, rồi thành bức tường từ chối |
| Then cửa/cửa/gõ cửa | SC-05 cửa buồng khép → 17 guốc dừng trước cửa → 35 gõ không đáp → 39 cửa bếp → 58 then cài khô khốc | cửa nào cũng có người gác; chỉ cửa bếp và cửa đèn đỏ mở cho Huyền |
| Ly/chén | SC-08 chén sứ dừng sau "Ăn đi" → 23–29 ly tiệc → 46 ấm trà khách đạo đức giả | ly càng ồn, Huyền càng bị định giá |
| Nhẫn/cân | SC-26 nhẫn Tân liếc giá → 37 hai nhẫn đặt xuống/đẩy trả → 40 cân tiểu ly bán hồi môn | tình và hồi môn cùng bị cân |
| Sổ nợ/ngòi bút bà chủ | SC-43 sổ mở → 44 ghi tên khác → 47 sang tay → 48 biên thêm dòng → 53 đối chiếu vở | cái lồng không khóa; sự thật trên vở là thứ duy nhất không vào sổ |
| Ghế kéo/ghế trống | SC-27 Kim kéo ghế đặt vợ cạnh Tân → 32 ghế trống giữa hai vợ chồng | nước cờ của Kim quay lại thành khoảng cách |
| Kéo cắt | SC-05 cắt chỉ thay câu trả lời → 21 cắt vải cưới át tang tóc | lễ giáo cắt đứt câu hỏi, rồi cắt luôn nỗi đau |
| Đồng hồ | SC-04 nhà ông phán → 19 định hôn → 31/36 nhà Kim/Tân | thời gian của người có quyền; biến mất ở vùng không đùa |

**Hài tỉnh bơ:** chỉ ở giọng người dẫn (SC-03, 08, 12, 13, 17, 18, 19, 23, 25, 27, 29, 38, 46, 53, 60) và đối đáp sắc của nhân vật trưởng thành; tiếng không đỡ hài — không sting, không cười nền, không nhạc nhí nhảnh. Câu đùa rơi vào nền đang chạy bình thường, lặng 0,45–0,7s sau punchline cho khán giả tự cười, rồi cảnh đi tiếp như không có gì. **Vùng không đùa khóa chặt SC-20, 21, 42, 45, 56:** không hài, không BGM, không SFX nhấn bi kịch; cùng tiết chế ở SC-07, 15, 16, 32, 37. **SC-07 học trò:** tuyệt đối không tiếng cười, thì thầm, then cửa hay bất kỳ tiếng gợi dục nào từ phòng bên — chỉ im lặng cố ý sau khi nền đêm rút hết, để khán giả nghe đúng điều cô bé bị cấm biết.

**Cập nhật script đợt này:** T135.1/T135.2 (SC-31) tích tụ tai tiếng bằng nền rút dần, không giọt nước minh họa; T142.1 (SC-32) bình luận đời của người dẫn ở close-mic khô, phòng trống, không mưa ẩn dụ; T180.1 (SC-44) bà chủ trả lời thay mẹ — quạt dừng, giấy sổ mở, đối âm với kéo cắt chỉ SC-05; SC-34 bát canh và nhạc vọng, lòng tốt bị từ chối để bảo vệ người hầu; SC-49 mệt mỏi không bệnh — không ho, không thuốc, không phòng khám, chỉ nhịp trang điểm lặp và nợ vẫn tính; SC-63 bỏ tên kênh — không jingle, không sting logo, không đọc tên kênh bằng tiếng.

## 2. Cue map theo cảnh (64/64)

### SC-01 — Mở khung, gặp lại (T001–T004)
- **Phân tích:** Quý/người kể muốn nhận ra người quen; Huyền giấu toàn bộ quá khứ sau một câu điều kiện. Dịch chuyển: từ tò mò phán xét sang bị buộc đọc hết. Cấm lặp: không tả lại đèn đỏ/son bằng nhạc gợi cảm hay tiếng làng chơi ồn ào.
- **Chiến lược:** withhold — hook nằm ở giọng và cú hẫng, không gian rút dần khi cửa hé.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A01-EST | trước T001 | EST | ambience | lead | 3s phố đêm xa, cắt gần hết khi cửa hé | pending — phố đêm thưa, khoảng cách xa, không mưa, không nhạc |
| A01-V | T001–T004 | G1→G3 | giọng | land | nghỉ script; lặng quanh T003 "Huyền?" | take 05b pending đo |
| A01-1 | cuối T002 | G3 mũ rơi | SFX | answer | chạm nỉ khẽ 0,3s, không phóng đại | pending — mũ phớt chạm gạch, góc gần, khô |
| A01-0 | T001–T004 | toàn cảnh | BGM | withhold | không nhạc toàn cảnh | không cue |

### SC-02 — Thẻ câu hỏi (T005–T009)
- **Phân tích:** Quý muốn một thủ phạm; Huyền giấu quá khứ và giành quyền kể bằng cuốn vở. Dịch chuyển: phán xét → lắng nghe. Cấm lặp: không phấn son/sa ngã minh họa câu hỏi của Quý.
- **Chiến lược:** supplement bằng vật chứng vở; phòng càng yên, vở càng nặng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A02-EST | trước T005 | EST | ambience | lead | 2s room tone phòng đèn đỏ, khoảng trống giữa hai người | pending — phòng nhỏ, tiếng ngoài cửa rất xa |
| A02-V | T005–T009 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A02-1 | T008 "đặt lên bàn" | G3 vở | SFX | land | vở chạm gỗ khẽ, giữ nền qua T009 | pending — bìa vở sờn trên bàn gỗ, một chạm |
| A02-0 | T005–T009 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-03 — Nàng Thơ trường học (T010–T016)
- **Phân tích:** lớp học muốn giữ Huyền thành hình ảnh sạch; Quý giấu thơ tám khổ. Dịch chuyển: khán giả bị kéo ra khỏi truyện để tự soi thói phán xét (T011), rồi trả về lớp học. Cấm lặp: không nhạc học trò trong trẻo minh họa áo trắng.
- **Chiến lược:** counterpoint bằng cắt tiếng — phá tường thứ tư là cú cắt âm, không phải thêm tiếng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A03-EST | T010 L-cut đè EST | EST | ambience | cross | 3s lớp học sáng rất thấp dưới giọng Huyền | pending — lớp học xa, giấy vở, không trống trường minh họa |
| A03-V | T010–T016 | G1→G3 | giọng | land | T011 close-mic khô, nghỉ 0,85s | take 05b pending đo |
| A03-1 | T011 | G1 đóng băng | ambience+BGM | answer | cắt toàn bộ nền/nhạc suốt T011, chỉ giọng khô | không cue — im lặng có mục đích: khán giả nghe chính mình |
| A03-2 | đầu T012 | G2 | SFX | lead | lật trang vở khẽ trả không gian lớp học | pending — một trang giấy, motif vở |
| A03-3 | cuối T016 | G3→SC-04 | ambience | cross | nền lớp tắt, đồng hồ quả lắc SC-04 vào thay | pending — xem A04-EST |

### SC-04 — Nhà ông phán (T017–T020)
- **Phân tích:** cha muốn uy quyền chỉn chu; nhà giấu nếp gia trưởng sau đồ Tây. Huyền ở mép cửa bắt đầu thắc mắc. Cấm lặp: không nhạc Pháp/đèn điện minh họa "Âu hóa".
- **Chiến lược:** supplement — đồng hồ quả lắc là thời gian của lễ giáo, đều và không thương lượng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A04-EST | trước T017 | EST | ambience | lead/cross | 3s phòng khách, đồng hồ quả lắc rõ rồi duck | pending — đồng hồ gỗ, room tone nhà giàu yên |
| A04-V | T017–T020 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A04-1 | T019 | G2 mẹ/vợ bé | SFX | answer | quạt gấp của vợ bé phẩy một nhịp rất khẽ, mẹ không tiếng | pending — quạt giấy, góc xa; đối lập hai người đàn bà |
| A04-0 | T017–T020 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-05 — Câu hỏi bị gạt (T021–T027)
- **Phân tích:** Huyền muốn một câu trả lời; mẹ giấu nỗi buồn của chính mình sau lễ giáo. Điểm chuyển: kim khựng. Cấm lặp: không mẹ khóc, không nhạc thương.
- **Chiến lược:** supplement — kim khâu đều rồi khựng, kéo cắt chỉ trả lời thay mẹ; motif này SC-44 bà chủ mới trả lời thành tiếng (T180.1).
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A05-EST | trước T021 | EST | ambience | lead | 3s nắng chiều yên, kim khâu đều rất khẽ | pending — phòng trong nhà, vải/kim góc gần |
| A05-V | T021–T027 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A05-1 | T023 | G2 kim khựng | SFX | land | kim dừng hẳn, lặng nền 0,6s trước T024 | pending — không tiếng mới, chỉ cắt nhịp kim |
| A05-2 | T027 | G2/G3 cửa buồng | SFX | answer/cross | cửa khép + kéo cắt chỉ tách một tiếng, rồi im; sang SC-06 | pending — kéo cắt chỉ khô, một tiếng duy nhất |
| A05-0 | T021–T027 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-06 — Bạn bè bàn tán (T028–T030)
- **Phân tích:** bạn bè muốn tỏ ra biết; thật ra không ai biết gì. Huyền giấu rối bời sau tiếng cười theo. Cấm lặp: không thì thầm gợi dục rõ chữ, không cười khúc khích phóng đại.
- **Chiến lược:** counterpoint — vòng bạn ồn ở xa, Huyền ở tiền cảnh yên; khoảng trống giữa hai vùng tiếng là nội dung.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A06-EST | trước T028 | EST | ambience | lead | 2s sân trường râm, rì rào xa không rõ chữ | pending — sân trường, lá bàng, giọng xa đã làm mờ |
| A06-V | T028–T030 | G1→G2 | giọng | land | nghỉ script | take 05b pending đo |
| A06-1 | T030 | G2 Huyền ngoài vòng | ambience | answer | rì rào rút xa dần, chỉ còn nắng yên quanh Huyền | pending — cùng nền A06-EST, hạ khoảng cách |
| A06-0 | T028–T030 | toàn cảnh | BGM/SFX | withhold | không trống ra chơi, không cười minh họa | không cue |

### SC-07 — Cấm đoán càng tò mò (T031–T033)
- **Phân tích:** Huyền muốn biết điều cả nhà giấu; người lớn giấu bằng im lặng cố ý. Dịch chuyển: cấm đoán thành tò mò thao thức. Cấm lặp: sách giáo khoa không trả lời — tiếng cũng không trả lời thay.
- **Chiến lược:** withhold tuyệt đối. Học trò trong trẻo: **không tiếng cười, thì thầm, then cửa hay bất kỳ tiếng gợi dục nào** dù thoại T031 nhắc then cài; chỉ im lặng cố ý.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A07-EST | trước T031 | EST | ambience | lead | 3s đêm tĩnh, côn trùng rất xa rồi rút hết trước T031 | pending — đêm nhà ống, xa và mỏng |
| A07-V | T031–T033 | G1→G2 | giọng | land | chậm, nghỉ cuối 0,85s | take 05b pending đo |
| A07-1 | T031–T033 | G1/G2 | im lặng | answer | nền rút hết; lặng cố ý quanh "im lặng một cách cố ý", giữ qua T033 | không cue — im lặng là nội dung cảnh |
| A07-0 | T031–T033 | toàn cảnh | BGM/SFX | withhold | không nhạc, không then cửa, không cười, không tim đập | không cue |

### SC-08 — Hai mặt trong nhà (T034–T039)
- **Phân tích:** cha muốn uy quyền, giấu thiên vị vợ bé; Huyền muốn công bằng, giấu sợ. Điểm chuyển T037 "Ăn đi". Cấm lặp: không giảng lễ giáo thêm bằng nhạc trang trọng.
- **Chiến lược:** supplement — chén đũa đang sống bỗng dừng; im lặng cả bàn là câu trả lời, hài tỉnh bơ T038 rơi vào im lặng đó.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A08-EST | trước T034 | EST | ambience | lead | 3s bàn ăn sáng, chén sứ/đũa rất khẽ | pending — bữa sáng nhà giàu, góc bàn |
| A08-V | T034–T039 | G1→G3 | giọng | land | lặng 0,8s trước T037, 1,0s sau | take 05b pending đo |
| A08-1 | sau T037 | G3 toàn bàn | SFX+im lặng | answer | đũa chùng một nhịp rồi dừng hẳn; lặng 1,0s chỉ room tone | pending — sứ/đũa dừng, không tiếng mới |
| A08-0 | T034–T039 | toàn cảnh | BGM | withhold | không nhạc, không sting cho T038 | không cue |

### SC-09 — Lễ giáo và tân thời va nhau (T040–T042)
- **Phân tích:** phố phô trương đổi mới, giấu khoảng trống không ai dạy cô gái tự giữ mình. Dịch chuyển: say màu tân thời → thấy thiếu bản đồ. Cấm lặp: danh sách son/giày/nhạc khiêu vũ không cần tiếng tương ứng từng món.
- **Chiến lược:** counterpoint — phố sống ở establishing rồi rút; nhạc mỏng chỉ vào ở T042 như câu hỏi, cắt ngay cuối cảnh.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A09-EST | trước T040 | EST | ambience | lead | 3s phố Hà Nội xa, chuông tàu điện một lần duy nhất | pending — phố 1930s xa, không nhạc khiêu vũ minh họa |
| A09-V | T040–T042 | G1→G3 | giọng | land | lặng 0,6s trước T042 | take 05b pending đo |
| A09-1 | T042 | G3 Huyền nhìn dòng người | BGM | answer | một lớp mỏng vào dưới T042, cắt cuối cảnh, không dâng | pending — brief: dây/piano tối giản, chưa chọn stock, không buồn sẵn |
| A09-2 | T040–T041 | G1/G2 | SFX | withhold | không gót giày/son/tạp chí minh họa danh sách | không cue |

### SC-10 — Chặng 2, ra đời (T043–T044)
- **Phân tích:** Huyền tròn hai mươi, muốn biết mình là ai ngoài "gái ngoan"; nhà giấu cô sau rèm/cổng hai mươi năm. Dịch chuyển: sau rèm → không gian công cộng. Cấm lặp: không đọc thẻ chương bằng nhạc trailer.
- **Chiến lược:** supplement bằng ngưỡng cửa — tiếng nhà rút sau lưng, phố mở phía trước.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A10-EST | trước T043 | EST | ambience | lead | 3s cổng sắt, phố sáng phía ngoài, nhà yên phía trong | pending — hai vùng không gian trong một nền |
| A10-V | T043–T044 | G1→G2 | giọng | land | lặng cuối 0,85s như cổng mở | take 05b pending đo |
| A10-1 | T044 | G2 bước qua ngưỡng | SFX | land/cross | bước chân qua ngưỡng cổng, nối vào quán cà phê SC-11 | pending — giày trên gạch, một hai bước, khô |
| A10-0 | T043–T044 | toàn cảnh | BGM | withhold | không nhạc chặng | không cue |

### SC-11 — Bạn gái tân thời (T045–T052)
- **Phân tích:** bạn gái muốn kéo Huyền ra phố, giấu rủi ro; Huyền muốn đi, giấu sợ mẹ. Điểm chuyển T051 nhìn guốc mộc. Cấm lặp: không nhạc khiêu vũ rủ rê minh họa.
- **Chiến lược:** supplement — quán cà phê sáng là thế giới mới; quyết định nằm ở khoảng lặng trước bước chân, không ở nhạc.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A11-EST | trước T045 | EST | ambience | lead | 2s quán cà phê sáng, tách thìa xa | pending — quán ban ngày, không nhạc khiêu vũ |
| A11-V | T045–T052 | G1→G3 | giọng | land | lặng 0,7s ở T051 | take 05b pending đo |
| A11-1 | T049–T050 | G2 tách xoay | SFX | answer | tách chạm đĩa khẽ khi Huyền ngập ngừng, dừng ở T050 | pending — sứ nhỏ, góc gần |
| A11-2 | cuối T052 | G3 guốc mộc | SFX | land/cross | guốc nhấc bước đi, nối tiệm may SC-12 | pending — guốc mộc trên nền quán |
| A11-0 | T045–T052 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-12 — Đổi áo, đổi đời (T053–T056)
- **Phân tích:** Huyền muốn được nhìn như người lớn theo cách của mình; Quý muốn được thấy mà giấu mình sau cột điện. Dịch chuyển: đẹp trong gương → bị nhìn ngoài đời, và người thật sắp bước vào nhà. Cấm lặp: không xuýt xoa son áo bằng nhạc lộng lẫy.
- **Chiến lược:** counterpoint hài tỉnh bơ — phố bình thường, Quý hụt hơi, người dẫn trêu khô không sting.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A12-EST | trước T053 | EST | ambience | lead | 2s tiệm may ấm yên, vải khẽ | pending — tiệm may ban ngày, room tone |
| A12-V | T053–T056 | G1→G3 | giọng | land | nghỉ script; lặng 0,5s sau câu trêu T055 | take 05b pending đo |
| A12-1 | T053 | G1 rèm/gương | SFX | land | rèm tiệm may mở khẽ một lần (motif rèm mở ra đời mới) | pending — vải rèm, góc gần |
| A12-2 | T054–T056 | G2/G3 phố | ambience | cross | phố xa vào khi ra ngoài, cửa nhà hé sáng cuối T056 | pending — phố chiều thưa |
| A12-0 | T053–T056 | toàn cảnh | BGM | withhold | không nhạc, không sting cột điện | không cue |

### SC-13 — Lưu xuất hiện (T057–T061)
- **Phân tích:** Lưu muốn ở nhờ và giữ lễ, giấu tình cảm; Huyền muốn được nghe hết câu. Điểm chuyển T061 im lặng không bị lấp. Cấm lặp: không tô Lưu thành thánh bằng nhạc ấm.
- **Chiến lược:** supplement — sách sờn gáy và trà là nhịp của sự lắng nghe; khoảng cách hai đầu bàn thu dần bằng độ gần của tiếng chén.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A13-EST | trước T057 | EST | ambience | lead | 3s phòng khách nhà ông phán, cổng mở xa | pending — room tone nhà giàu, đồng hồ rất xa |
| A13-V | T057–T061 | G1→G3 | giọng | land | lặng 0,6s trước T061 | take 05b pending đo |
| A13-1 | T060 | G3 bàn trà | SFX | answer | sách đặt xuống/trà rót khẽ theo nhịp các lần tới, không minh họa từng chi tiết | pending — sách bìa mềm, chén trà nhỏ |
| A13-0 | T057–T061 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-14 — Gần gũi (T062–T068)
- **Phân tích:** cả hai muốn trốn hôn nhân sắp đặt, giấu sợ nghèo/sợ cha. Điểm chuyển T067 lời hứa không đổi chác. Cấm lặp: không sến, không thì thầm gợi tình, không nhạc lãng mạn.
- **Chiến lược:** withhold — đèn dầu, sách giữa bàn như biên giới; lặng trước T064/T067 là nơi quyết định.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A14-EST | trước T062 | EST | ambience | lead | 3s bàn sách đêm yên, nhà ngủ xa | pending — phòng nhỏ đêm, gần như tĩnh |
| A14-V | T062–T068 | G1→G3 | giọng | land | lặng 0,6s trước T064 và T067 | take 05b pending đo |
| A14-1 | T062 | G1 sách mở | SFX | land | một trang sách lật khẽ rồi dừng, sách ở lại giữa bàn | pending — giấy cũ, motif sách |
| A14-0 | T062–T068 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-15 — Đêm không ngủ (T069–T070)
- **Phân tích:** thiếu hiểu biết và cấm đoán đẩy hai người trẻ qua ranh giới; người dẫn giấu chi tiết đúng như cuốn vở bỏ trống. Cấm lặp: không gợi dục bằng tiếng, không nhạc/giọng run.
- **Chiến lược:** withhold gần như tuyệt đối — thoại nhắc mưa nhưng **không tiếng mưa minh họa**; hành lang trống và vệt sáng dưới cửa gánh cảnh.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A15-EST | trước T069 | EST | ambience | lead | 4s hành lang tối gần như tĩnh, nền đêm rút dần | pending — room tone đêm, không mưa, không côn trùng thơ mộng |
| A15-V | T069–T070 | G1→G2 | giọng | land | lặng 1,2s giữa hai câu; T070 hạ dần | take 05b pending đo |
| A15-1 | T070 | G2 vệt sáng cửa | im lặng | answer | nền rút hết ở nửa sau T070, giữ lặng cuối cảnh | không cue — trang trắng bắt đầu bằng im lặng |
| A15-0 | T069–T070 | toàn cảnh | BGM/SFX | withhold | không nhạc, không mưa, không then cửa, không bước chân gợi ý | không cue |

### SC-16 — Vượt ranh giới (T071–T073)
- **Phân tích:** Huyền muốn tính chuyện thật, giấu hoảng; người dẫn từ chối kể điều vở không ghi. Điểm chuyển T073 Huyền chủ động. Cấm lặp: không kể thêm bằng tiếng điều script đã từ chối kể.
- **Chiến lược:** supplement bằng buổi sáng bình thường — thế giới không đổi, chỉ cô gái đổi; nắng không cần tiếng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A16-EST | trước T071 | EST | ambience | lead | 3s phòng sáng sớm yên, nhà thức xa rất thấp | pending — sáng trong nhà, mỏng |
| A16-V | T071–T073 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A16-1 | T071 | G1 nửa trang trắng | SFX | land | vở mở khẽ, bút đặt ngang một chạm; không viết | pending — giấy/bút, motif vở bỏ trống |
| A16-0 | T071–T073 | toàn cảnh | BGM | withhold | không nhạc, không chim hót minh họa nắng | không cue |

### SC-17 — Giấu giếm (T074–T076)
- **Phân tích:** Huyền giấu thư trong sách; mẹ giấu nghi ngờ sau câu hỏi sách. Điểm chuyển T076 câu đáp quá ngoan tự tố cáo. Cấm lặp: không tim đập, không nhạc căng.
- **Chiến lược:** supplement bằng khoảng cách — guốc mẹ ngoài hành lang dừng trước cửa; nguy hiểm nghe được trước khi thấy.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A17-EST | trước T074 | EST | ambience | lead | 3s hành lang chiều, nhà yên, đồng hồ xa | pending — nhà ông phán buổi chiều |
| A17-V | T074–T076 | G1→G3 | giọng | land | lặng 0,7s trước T076 | take 05b pending đo |
| A17-1 | cuối T074 | G1 khe cửa | SFX | lead | guốc mẹ ngoài hành lang tiến gần rồi dừng trước cửa, trước T075 | pending — guốc gỗ hành lang, khoảng cách rõ |
| A17-2 | T076 | G3 mép thư | im lặng | answer/cross | lặng nhà 1s sau câu đáp; lật sách khẽ nối SC-18 | pending — giấy sách một chạm ở chuyển cảnh |
| A17-0 | T074–T076 | toàn cảnh | BGM | withhold | không nhạc, không tim đập | không cue |

### SC-18 — Bàn trốn (T077–T082)
- **Phân tích:** hai người muốn trốn, giấu sợ tiền không đủ. Điểm chuyển T082 thứ Năm đến trước thứ Bảy. Cấm lặp: không reo vui vé tàu, không còi tàu minh họa kế hoạch.
- **Chiến lược:** supplement — tiền ít nghe được qua tiếng đếm dừng sớm; hài khô T079–T080 không đỡ tiếng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A18-EST | trước T077 | EST | ambience | lead | 3s góc phố vắng cuối chiều, nhà giàu mờ xa | pending — phố thưa, không còi tàu |
| A18-V | T077–T082 | G1→G3 | giọng | land | lặng 0,8s trước T082 | take 05b pending đo |
| A18-1 | T077–T078 | G1 khăn tiền | SFX | land | xu/giấy tiền khẽ khi đếm, dừng hẳn trước T079 | pending — tiền nhỏ trong khăn tay, góc gần |
| A18-2 | T082 | G3 giấy hẹn | ambience | answer/cross | nền phố rút, cửa phòng khách đóng nối SC-19 | pending — cửa gỗ xa một tiếng ở chuyển cảnh |
| A18-0 | T077–T082 | toàn cảnh | BGM | withhold | không nhạc hy vọng | không cue |

### SC-19 — Tin định hôn (T083–T092)
- **Phân tích:** cha muốn mối giàu, giấu chưa từng hỏi vợ; Huyền muốn được thương, giấu chuyện Lưu. Điểm chuyển T090 hỏi ngược về mẹ. Cấm lặp: không ô tô minh họa xi-vi, không quát tháo/nhạc cao trào.
- **Chiến lược:** supplement — đồng hồ quả lắc đều suốt cảnh là quyền lực; lặng sau T090 đồng hồ hạ cảm giác như cả nhà nín thở.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A19-EST | trước T083 | EST | ambience | lead | 3s phòng khách tối thứ Năm, đồng hồ rõ rồi duck | pending — đồng hồ quả lắc, trà nguội yên |
| A19-V | T083–T092 | G1→G4 | giọng | land | lặng 0,9s trước T090, 1,2s sau | take 05b pending đo |
| A19-1 | T090–T091 | G3→G4 khăn gấp | ambience | answer | đồng hồ hạ thấp trong lặng sau T090, trở lại đều ở T092 | pending — cùng nền A19-EST, automation gain |
| A19-2 | T091 | G4 tay mẹ | SFX | land | vải khăn gấp đi gấp lại rất khẽ dưới thoại | pending — vải mềm, góc gần |
| A19-0 | T083–T092 | toàn cảnh | BGM/SFX | withhold | không nhạc, không ô tô, không đập bàn phóng đại | không cue |

### SC-20 — Lưu tuyệt vọng (T093–T096) [NO-HUMOR]
- **Phân tích:** Lưu tưởng mọi đường đã tắt; lá thư giục trốn đến muộn chưa bóc. Dịch chuyển: kế hoạch trốn → mất mát không cứu được. Cấm lặp: không lãng mạn hóa, không nhạc dâng, không tiếng ra đi minh họa.
- **Chiến lược:** withhold toàn cảnh — phòng trống, sách mở, thư chưa bóc; im lặng là diễn xuất chính.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A20-EST | trước T093 | EST | ambience | lead | 4s phòng trọ trống, máy đứng yên, gần như tĩnh | pending — room tone phòng nhỏ, không côn trùng thơ mộng |
| A20-V | T093–T096 | G1→G2 | giọng | land | lặng 1,4s sau T094, 1,6s sau T096 | take 05b pending đo |
| A20-1 | T094–T096 | G1/G2 | im lặng | answer | chỉ room tone trong hai khoảng lặng, không lớp nào lấp | không cue |
| A20-2 | cuối T096→SC-21 | G2 thư chưa bóc | SFX | cross | kéo cắt vải rất xa, lạnh, vào ở cuối lặng | pending — xem A21-EST |
| A20-0 | T093–T096 | toàn cảnh | BGM/SFX | withhold | không nhạc, không hài, không SFX nhấn | không cue |

### SC-21 — Tang tóc lặng (T097–T100) [NO-HUMOR]
- **Phân tích:** mẹ muốn giữ thể diện, giấu thương con; Huyền giấu khóc sau câu vâng. Dịch chuyển: đau buồn bị cấm hiện diện. Cấm lặp: không diễn khóc bằng tiếng, không nhạc tang.
- **Chiến lược:** counterpoint lạnh — kéo cắt vải cưới chạy đều qua nỗi đau; thế giới không dừng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A21-EST | trước T097 | EST | ambience | lead/cross | 3s phòng khách ban ngày, kéo cắt vải đều từ xa vào gần | pending — kéo thợ may, vải gấm, nhà yên |
| A21-V | T097–T100 | G1→G3 | giọng | land | lặng 0,9s sau T098, 1,2s sau T099 | take 05b pending đo |
| A21-1 | T097–T100 | G1→G3 | SFX | cross | kéo cắt vải tiếp tục qua T099 "Con nín", không dừng theo cảm xúc | pending — cùng nguồn A21-EST, đều như máy |
| A21-0 | T097–T100 | toàn cảnh | BGM | withhold | không nhạc, không hài | không cue |

### SC-22 — Chặng 3, lấy chồng (T101–T102)
- **Phân tích:** nhà muốn xong việc gả; Huyền giấu trống rỗng sau nghi lễ, nghe pháo như cửa nhà khép. Dịch chuyển: thương cảm → dự cảm lồng mới. Cấm lặp: thoại đã nói pháo/trống chiêng — **không pháo, không trống chiêng, không nhạc cưới minh họa**.
- **Chiến lược:** withhold/counterpoint — cổng và xe hoa trong im lặng gần như trống; sự vắng tiếng vui là nội dung.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A22-EST | trước T101 | EST | ambience | lead | 3s cổng nhà, phố xa rất thấp, không lễ hội | pending — sân gạch, xe đỗ yên, khoảng cách xa |
| A22-V | T101–T102 | G1→G2 | giọng | land | lặng 0,6s trước T102 | take 05b pending đo |
| A22-1 | T102 | G2 bánh xe/cổng | SFX | answer/cross | bánh xe lăn khẽ qua nắng, cổng khép sau; chúc tụng SC-23 vào xa | pending — bánh xe/gỗ cổng, khô, không pháo |
| A22-0 | T101–T102 | toàn cảnh | BGM/SFX | withhold | không nhạc cưới, không pháo/trống chiêng | không cue |

### SC-23 — Đám cưới nhà giàu (T103–T106)
- **Phân tích:** Kim muốn khoe; Huyền không có thoại, giấu trống rỗng bằng im lặng tuyệt đối. Dịch chuyển: hôn nhân lộ thành giao dịch. Cấm lặp: không diễn vui cưới quanh cô dâu.
- **Chiến lược:** counterpoint — tiệc ồn ở establishing rồi rút dần tới gần im ở ô Huyền; hài tỉnh bơ T105 rơi giữa tiệc đang hạ.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A23-EST | trước T103 | EST | ambience | lead | 3s tiệc cưới xa, ly chạm/chúc tụng mờ chữ | pending — tiệc nhà giàu, giọng xa đã làm mờ |
| A23-V | T103–T106 | G1→G3 | giọng | land | lặng 0,7s trước T106 | take 05b pending đo |
| A23-1 | T105→T106 | G2→G3 | ambience | answer | tiệc hạ dần, gần im ở T106; chỉ room tone quanh Huyền | pending — cùng nền A23-EST, rút khoảng cách |
| A23-0 | T103–T106 | toàn cảnh | BGM | withhold | không nhạc buồn, không nhạc cưới | không cue |

### SC-24 — Ở riêng như bà hoàng (T107–T110)
- **Phân tích:** Kim muốn vợ thành vật trang trí; Huyền hỏi thật vì chưa hiểu vai của mình. Dịch chuyển: tự do ban phát = giam lỏng sang trọng. Cấm lặp: không xa hoa minh họa thêm.
- **Chiến lược:** supplement — nhà rộng trống nghe được: quạt máy đều, tiếng vọng phòng lớn, hội chỉ vọng rất xa cuối cảnh.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A24-EST | trước T107 | EST | ambience | lead | 3s nhà riêng rộng trống, quạt máy đều | pending — phòng lớn vắng, quạt trần/máy 1930s |
| A24-V | T107–T110 | G1→G3 | giọng | land | lặng 0,6s sau T109 | take 05b pending đo |
| A24-1 | cuối T110 | G3 ghế trống | ambience | lead/cross | ly khách vọng rất xa sau cửa, nối đèn phòng khách SC-25 | pending — ly/nhạc phòng khách bị chặn bởi cửa |
| A24-0 | T107–T110 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-25 — Kim sùng Âu hóa (T111–T113)
- **Phân tích:** Kim muốn địa vị, giấu lệ thuộc vốn; một vị khách sắp đổi giá món hàng. Dịch chuyển: khoe vợ → lệ thuộc Tân. Cấm lặp: thoại ví vợ như ô tô, không chèn ô tô/nhạc tán tỉnh.
- **Chiến lược:** supplement diegetic — nhạc phòng khách nhỏ là thế giới Kim dựng; hạ một nhịp khi bóng khách mới xuất hiện, không sting, không lộ mặt Tân bằng tiếng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A25-EST | trước T111 | EST | ambience | lead/cross | 2s phòng khách đèn chùm, nhạc khiêu vũ trong phòng rất nhỏ, ly chạm | pending — nhạc diegetic xa, chưa chọn stock |
| A25-V | T111–T113 | G1→G3 | giọng | land | lặng 0,5s trước "có một người" T113 | take 05b pending đo |
| A25-1 | T113 | G3 bóng ở cửa | ambience | answer/cross | nhạc hạ một nhịp, giữ nền sang SC-26 | pending — cùng nền A25-EST |
| A25-0 | T111–T113 | toàn cảnh | BGM (score) | withhold | không nhạc nền ngoài nhạc trong phòng | không cue |

### SC-26 — Tân xuất hiện (T114–T116)
- **Phân tích:** Tân muốn Huyền và muốn Kim lệ thuộc, giấu tính toán sau hào hoa. Dịch chuyển: khách quý → kẻ săn mồi định giá. Cấm lặp: không nhạc tán tỉnh, không nhẫn lóe bằng tiếng.
- **Chiến lược:** counterpoint — phòng khách vẫn vui vẻ bình thường trong lúc ánh mắt nhẩm giá; lời khen treo trong lặng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A26-EST | trước T114 | EST | ambience | cross | 2s nối nền phòng khách SC-25, duck dưới thoại | pending — cùng nguồn A25-EST |
| A26-V | T114–T116 | G1→G3 | giọng | land | lặng 0,6s sau T115 | take 05b pending đo |
| A26-1 | T114 | G1 kéo ghế/rót rượu | SFX | land | ghế kéo khẽ + rượu rót khi Kim vội đón, một nhịp duy nhất | pending — ghế gỗ, ly rượu, góc vừa |
| A26-0 | T114–T116 | toàn cảnh | BGM (score) | withhold | không nhạc tán tỉnh | không cue |

### SC-27 — Chồng đưa vợ ra giao thiệp (T117–T121)
- **Phân tích:** Kim muốn mối làm ăn, giấu ý đồ sau câu mơ hồ "chu đáo"; Huyền muốn nghe chồng nói thẳng giới hạn. Dịch chuyển: giao thiệp xã giao → chồng đẩy vợ vào bàn cờ. Cấm lặp: không giải thích ẩn ý bằng tiếng, hài "dịch cabin" T120 không sting.
- **Chiến lược:** supplement — sau rèm gần như im, tiệc xa bị rèm chặn; chân ghế rít là tiếng chính của cảnh, motif ghế.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A27-EST | trước T117 | EST | ambience | lead | 2s góc phòng sau rèm, nhạc/ly tiệc vọng xa bị chặn | pending — tiệc sau rèm/vách, tiền cảnh yên |
| A27-V | T117–T121 | G1→G3 | giọng | land | lặng 0,8s trước T119 | take 05b pending đo |
| A27-1 | T120 | G3 kéo ghế | SFX | land | chân ghế rít một tiếng dài trên gạch hoa khi Kim đặt Huyền cạnh Tân | pending — ghế gỗ trên gạch, góc gần, không phóng đại |
| A27-2 | T121 | G3 Kim lùi ra | ambience | answer/cross | tiệc xa trở lại rất thấp, nối bàn cà phê SC-28 | pending — cùng nền A27-EST |
| A27-0 | T117–T121 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-28 — Vụng trộm bắt đầu (T122–T128)
- **Phân tích:** Tân muốn chinh phục; Huyền giấu cô đơn sau câu đùa sắc — cô ngã vì được hỏi han, không vì lời ngọt. Cấm lặp: không gợi dục literal, không nhạc lãng mạn.
- **Chiến lược:** supplement — quán cà phê bình thường, đối đáp sắc tự mang hài; nền hạ ở ô cuối khi nụ cười tắt.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A28-EST | trước T122 | EST | ambience | lead | 3s quán cà phê ban ngày, thìa chạm tách thỉnh thoảng | pending — quán Hà Nội, cửa kính phố xa |
| A28-V | T122–T128 | G1→G3 | giọng | land | lặng 0,8s trước T128 | take 05b pending đo |
| A28-1 | T123–T127 | G2 đối đáp | SFX | answer | tách đặt xuống khẽ ở nhịp đối đáp, không minh họa chạm tay | pending — tách cà phê sứ, thưa |
| A28-2 | T128 | G3 tách nguội | ambience | answer | nền quán hạ dần, rèm ren khép không tiếng nhấn | pending — cùng nền A28-EST |
| A28-0 | T122–T128 | toàn cảnh | BGM | withhold | không nhạc lãng mạn | không cue |

### SC-29 — Kim khen vợ tân thời (T129–T131)
- **Phân tích:** Kim muốn tự hào; khán giả biết nhiều hơn nhân vật. Dịch chuyển: tự hào thành châm biếm. Cấm lặp: không hình/tiếng minh họa "giao thiệp rộng".
- **Chiến lược:** counterpoint — Kim lớn tiếng tiền cảnh, khách trao ánh mắt sau lưng; "Rộng thật" T130 rơi vào im lặng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A29-EST | trước T129 | EST | ambience | lead | 2s phòng khách đông bạn bè, cười/ly xa | pending — tiệc nhà Kim, giọng mờ |
| A29-V | T129–T131 | G1→G2 | giọng | land | lặng 0,7s trước T130 | take 05b pending đo |
| A29-1 | sau T130 | G2 khách liếc nhau | ambience | answer | cười khách tắt dần, hai chữ phẳng ở lại trong nền mỏng | pending — cùng nền A29-EST, rút nhanh |
| A29-0 | T129–T131 | toàn cảnh | BGM | withhold | không nhạc, không sting | không cue |

### SC-30 — Say men tự do (T132–T134)
- **Phân tích:** Huyền muốn trả thù và muốn được yêu, không phân biệt nổi; tự do vay mượn đòi lãi bằng tự vấn. Cấm lặp: thoại đã tự hỏi, nhạc không trả lời thay.
- **Chiến lược:** withhold — nhạc hội xa tắt trước câu hỏi trong gương; ngòi bút gạch lề vở là tiếng duy nhất còn lại.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A30-EST | trước T132 | EST | ambience | lead | 3s bàn trang điểm đêm, nhạc hội xa tắt dần | pending — hội sau cửa, rút hết trước T133 |
| A30-V | T132–T134 | G1→G3 | giọng | land | lặng 0,9s trước T133 | take 05b pending đo |
| A30-1 | T132 | G1 quà/nữ trang | SFX | land | hộp quà/vòng chạm khẽ một nhịp, không leng keng khoe | pending — hộp cứng, vòng ngọc, góc gần |
| A30-2 | T134 | G3 gạch lề vở | SFX | land/cross | ngòi bút gạch mạnh rồi dừng; nối lá thư SC-31 | pending — bút trên giấy, motif vở |
| A30-0 | T133–T134 | G2/G3 | BGM | withhold | nhạc tắt hẳn, im lặng là câu trả lời chưa có | không cue |

### SC-31 — Dấu hiệu bị phát hiện (T135–T138)
- **Phân tích:** Kim muốn kiểm soát tai tiếng; người hầu sợ; lá thư là vật chứng. **T135.1/T135.2 là nhân quả tích tụ** — tin đồn quán cà phê, về muộn, nước hoa lạ — không nhảy cóc tới lá thư. Cấm lặp: không nhạc căng, không giọt nước minh họa "giọt nước tràn ly".
- **Chiến lược:** supplement bằng rút nền — mỗi giọt tai tiếng làm nhà yên thêm một nấc; gõ bàn của Kim chậm dần rồi dừng trước lá thư.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A31-EST | trước T135 | EST | ambience | lead | 2s hành lang/phòng khách sáng, nhà yên, đồng hồ xa | pending — nhà Kim buổi sáng, ly chưa rửa yên |
| A31-V | T135, T135.1, T135.2, T136–T138 | G1→G3 | giọng | land | lặng 0,6s trước T137; 0,5s ở "đọc lại lần nữa" T138 | take 05b pending đo |
| A31-1 | T135 | G1 Kim gõ bàn | SFX | land | ngón tay gõ nhịp lên bàn, chậm dần qua T135.1 | pending — gõ gỗ khẽ, không đều như đồng hồ |
| A31-2 | T135.1–T135.2 | G1 | ambience | answer | nền nhà rút từng nấc theo tích tụ, gần tĩnh trước T136; không tiếng quán cà phê hồi tưởng minh họa | pending — cùng nền A31-EST, automation |
| A31-3 | T137–T138 | G2/G3 thư | SFX | land/cross | phong bì xé khẽ, giấy gấp làm tư; giày nện gạch nối SC-32 | pending — giấy thư, giày trên gạch hoa |
| A31-0 | T135–T138 | toàn cảnh | BGM | withhold | không nhạc căng, không sting lá thư | không cue |

### SC-32 — Kim bắt gặp (T139–T144)
- **Phân tích:** Kim muốn sĩ diện; Huyền muốn được công nhận là người. Điểm chuyển T142; **T142.1 là bình luận đời của người dẫn** nói với anh em, không phải thoại trong phòng. Cấm lặp: không khóc, không nhạc, ẩn dụ "đứng dưới mưa" không chèn mưa.
- **Chiến lược:** withhold đỉnh chặng — phòng trống, ghế trống SC-27 quay lại; T142.1 close-mic khô như phá tường nhẹ, nền phòng rút để khán giả nghe người dẫn, rồi trả phòng lạnh cho T143.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A32-EST | trước T139 | EST | ambience | lead/cross | 3s phòng khách ban ngày sáng lạnh, gần như tĩnh | pending — room tone phòng lớn trống |
| A32-V | T139–T144 (gồm T142.1) | G1→G4 | giọng | land | lặng 0,8s trước T142, 1,2s sau; T142.1 khô, gần | take 05b pending đo |
| A32-1 | T139 | G1 thư ném xuống bàn | SFX | land | giấy chạm bàn trang điểm khẽ, không phóng đại quát tháo | pending — phong bì/giấy trên gỗ |
| A32-2 | T142.1 | G3 giữ nguyên | ambience | answer | nền phòng rút hết, chỉ giọng người dẫn; trả room tone lạnh ở T143 | không cue — im lặng phòng là khung cho bình luận |
| A32-3 | sau T144 | G4 ghế trống | im lặng+SFX | answer/cross | giữ 1s lặng; chổi tre SC-33 vào rất khẽ cuối lặng | pending — xem A33-EST |
| A32-0 | T139–T144 | toàn cảnh | BGM | withhold | không nhạc toàn cảnh, không mưa ẩn dụ | không cue |

### SC-33 — Giáng xuống con sen (T145–T146)
- **Phân tích:** hình phạt là xóa địa vị; mọi cánh cửa đóng vì sĩ diện, không ai muốn cứu. Dịch chuyển: vợ nhà giàu → con sen. Cấm lặp: không nhấn thương hại bằng nhạc sướt, không đùa trên nỗi đau.
- **Chiến lược:** counterpoint — chổi bếp đều ở tiền cảnh, nhạc khiêu vũ vọng xuống từ phòng khách là thế giới đã xóa tên cô.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A33-EST | trước T145 | EST | ambience | lead/cross | 3s xó bếp sáng sớm, chổi tre xa vào gần | pending — bếp lạnh, cửa khép |
| A33-V | T145–T146 | G1→G3 | giọng | land | lặng 0,7s giữa hai câu | take 05b pending đo |
| A33-1 | T145 | G1 quét bếp | SFX | land | chổi đều, dừng đúng lúc cửa phòng khách đóng ở T146 | pending — chổi tre trên nền bếp |
| A33-2 | T146 | G2 cửa đóng | ambience | answer | nhạc khiêu vũ vọng rất xa sau cửa/trần, bị chặn, không rõ giai điệu | pending — nhạc diegetic xa, chưa chọn stock |
| A33-0 | T145–T146 | toàn cảnh | BGM (score) | withhold | không nhạc nền | không cue |

### SC-34 — Nhẫn nhục chờ tha thứ (T147–T149)
- **Phân tích:** người hầu muốn thương; Huyền bảo vệ người hầu bằng từ chối bát canh. Dịch chuyển: nhẫn nhục → nhận ra Kim giận vì mất mặt, quyết định liều tìm Tân. Cấm lặp: không sướt mướt, không bệnh tật/tủi thân minh họa.
- **Chiến lược:** supplement nhỏ — bát canh nóng là hơi ấm duy nhất; nhạc vọng xuống bếp nhắc thời gian chờ không có hồi đáp.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A34-EST | trước T147 | EST | ambience | lead | 2–3s bếp tối dần, nước nhỏ giọt xa, nhạc vọng rất thấp | pending — bếp đêm, nhạc phòng khách bị chặn |
| A34-V | T147–T149 | G1→G3 | giọng | land | lặng 0,6s trước T148 | take 05b pending đo |
| A34-1 | T147 | G1 bát canh | SFX | land | bát đặt xuống khẽ, hơi ấm bằng độ gần tiếng sứ | pending — bát sứ trên mâm, góc gần |
| A34-2 | T148 | G2 Huyền từ chối | im lặng | answer | nền rút, lặng ngắn sau "mất việc" cho lòng tốt bị chặn lại | không cue |
| A34-3 | T149 | G3 bát nguội/cửa bếp | ambience | answer/cross | nhạc vọng rút hết, cửa bếp hé sáng nối cửa nhà Tân SC-35 | pending — cùng nền A34-EST |
| A34-0 | T147–T149 | toàn cảnh | BGM (score) | withhold | không nhạc nền | không cue |

### SC-35 — Tìm Tân cầu cứu (T150–T152)
- **Phân tích:** Huyền bám lời hứa kẻ săn mồi vì không còn cửa nào; giấu sợ sau câu nhắc lời hứa. Cấm lặp: không tim đập, không nhạc cầu cứu.
- **Chiến lược:** withhold — gõ cửa và khoảng không ai đáp là hình chính; cắt sang SC-36 trên im lặng đó.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A35-EST | trước T150 | EST | ambience | lead | 3s phố chiều, nhà Tân mặt tiền kín, phố xa | pending — phố nhà giàu thưa |
| A35-V | T150–T152 | G1→G3 | giọng | land | lặng 0,8s sau gõ cửa; 0,7s không ai đáp sau T151 | take 05b pending đo |
| A35-1 | cuối T150 | G1 gõ cửa | SFX | land | gõ ba tiếng trên gỗ, khô, không vang kịch | pending — cửa gỗ nhà giàu, góc vừa |
| A35-2 | T151–T152 | G2/G3 khe cửa | im lặng | answer/cross | nền phố rút, giữ nguyên khung trong lặng chờ đáp | không cue |
| A35-0 | T150–T152 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-36 — Tân thoái thác (T153–T156)
- **Phân tích:** Tân muốn thoát êm, giấu hèn sau danh dự/gia đình/chuyến Pháp; Huyền muốn một lời thật. Chuyển ở T155 tự thú dăm bảy cô. Cấm lặp: không diễn ác bằng tiếng, không vali/Pháp minh họa.
- **Chiến lược:** supplement lạnh — phòng sang mà trống, đồng hồ đều như lịch trình đã chốt không có cô.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A36-EST | trước T153 | EST | ambience | lead | 2–3s phòng khách nhà Tân, đồng hồ, room tone sang lạnh | pending — phòng lớn yên |
| A36-V | T153–T156 | G1→G3 | giọng | land | lặng 0,6s sau T153 | take 05b pending đo |
| A36-1 | T156 | G3 ngăn kéo | SFX | lead/cross | ngăn kéo mở khẽ dẫn sang nhẫn SC-37, hộp chưa mở | pending — gỗ ngăn kéo, góc vừa |
| A36-0 | T153–T156 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-37 — Hai nhẫn kim cương (T157–T158)
- **Phân tích:** Tân muốn mua yên ổn; Huyền giấu đau sau hành động đẩy nhẫn trả. Dịch chuyển: tình cảm → giao dịch bị từ chối. Cấm lặp: không trầm buồn, không nhẫn lóe sáng bằng tiếng chuông.
- **Chiến lược:** withhold mặt người và nhạc — vật chứng gánh cảnh, hai tiếng nhẫn chạm gỗ là toàn bộ cao trào.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A37-EST | trước T157 | EST | ambience | lead | 2s mặt bàn tối, lặng 1,0s trước T157 | pending — room tone rất thấp |
| A37-V | T157–T158 | G1→G2 | giọng | land | lặng 0,8s giữa hai câu | take 05b pending đo |
| A37-1 | T157 | G1 nhẫn đặt xuống | SFX | land | hai nhẫn chạm gỗ khẽ, nhẹ như thanh toán | pending — kim loại nhỏ trên gỗ, góc gần, khô |
| A37-2 | T158 | G2 đẩy nhẫn trả | SFX | answer | nhẫn trượt về phía Tân rồi dừng; giữ lặng sau câu | pending — cùng nguồn A37-1, một trượt duy nhất |
| A37-0 | T157–T158 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-38 — Từ chối và bỏ về (T159–T161)
- **Phân tích:** Huyền muốn giữ kiêu hãnh, giấu cạn kiệt; từ sắc sảo sang trống rỗng, vẫn phải lê về nhà Kim. Cấm lặp: thoại nhắc mưa đêm/áo ướt — **không tiếng mưa minh họa**, không khóc theo mưa.
- **Chiến lược:** counterpoint hài tỉnh bơ T161 trên phố đêm khô và thưa; kiêu hãnh nghe được vì thế giới không đỡ buồn.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A38-EST | trước T159 | EST | ambience | lead | 3s ngưỡng cửa nhà Tân, phố đêm thưa rất thấp | pending — phố đêm, không mưa, không mái hiên gõ |
| A38-V | T159–T161 | G1→G3 | giọng | land | lặng cuối 0,85s | take 05b pending đo |
| A38-1 | T160 | G2 phố vắng | ambience | answer | nền rút thêm, bước chân xa dần không nhấn | pending — cùng nền A38-EST |
| A38-2 | T161 | G3 cổng nhà Kim | im lặng | answer/cross | lặng cuối cảnh, cửa bếp SC-39 vào bằng room tone | không cue |
| A38-0 | T159–T161 | toàn cảnh | BGM/SFX | withhold | không nhạc, không mưa | không cue |

### SC-39 — Xó bếp dài ngày (T162–T163)
- **Phân tích:** Huyền muốn một ánh nhìn công nhận, giấu nhục; chịu đựng chuyển thành quyết tâm tự khép cửa. Cấm lặp: không hô quyết tâm bằng nhạc lên.
- **Chiến lược:** supplement thời gian — bếp quen tối hơn SC-33, nước nhỏ giọt đều rồi dừng khi quyết định thành hình.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A39-EST | trước T162 | EST | ambience | lead | 3s xó bếp tối, cửa bếp là lối vào duy nhất | pending — bếp đêm, nước nhỏ giọt xa |
| A39-V | T162–T163 | G1→G2 | giọng | land | nghỉ cuối 0,85s | take 05b pending đo |
| A39-1 | T162 | G1 vào cửa bếp | SFX | land | then/cửa bếp khẽ một tiếng, không khóa kịch | pending — cửa gỗ bếp, motif cửa |
| A39-2 | cuối T163 | G2 gương mờ | ambience | answer/cross | nhỏ giọt dừng, vệt sáng bếp nối tiệm vàng SC-40 | pending — cùng nền A39-EST |
| A39-0 | T162–T163 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-40 — Bán nữ trang (T164–T166)
- **Phân tích:** Huyền muốn tự quyết, giấu sợ; hồi môn thành vé tàu, tự cắt đường lui. Cấm lặp: không diễn tiếc của, không tiền leng keng khoe.
- **Chiến lược:** supplement vật chứng — cân tiểu ly là hành động định giá cuối cùng cô tự chọn, khác hai nhẫn bị trả giá.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A40-EST | trước T164 | EST | ambience | lead | 2–3s tiệm vàng, phố ngoài cửa xa | pending — quầy gỗ, room tone lạnh lùng |
| A40-V | T164–T166 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A40-1 | T165 | G2 cân tiểu ly | SFX | land | cân leng keng ngắn khi đặt vòng/kiềng, dừng trước câu nói | pending — cân tiểu ly kim loại, góc gần |
| A40-2 | T166 | G3 tiền/vé | SFX | answer | giấy tiền đếm khẽ hai lần, cất vào áo; không khoe | pending — giấy tiền nhỏ |
| A40-0 | T164–T166 | toàn cảnh | BGM | withhold | không nhạc hành trình | không cue |

### SC-41 — Đường tìm người (T167–T170)
- **Phân tích:** Huyền muốn tìm lại người, giấu hy vọng đang cạn theo tiền. Điểm chuyển: rèm gác hai kéo sập. Cấm lặp: không nhạc hành trình, không tàu/xe minh họa từng chặng.
- **Chiến lược:** supplement cạn dần — phố Sài Gòn xa lạ thưa dần theo tiền; tiếng rèm vải là câu trả lời duy nhất.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A41-EST | trước T167 | EST | ambience | lead | 3s ga/phố Sài Gòn xa, đông mà không gần | pending — phố lạ ban ngày, khoảng cách xa |
| A41-V | T167–T170 | G1→G3 | giọng | land | lặng 0,6s trước T170 | take 05b pending đo |
| A41-1 | T167 | G1 nhà trọ/hỏi đường | ambience | answer | nền phố mỏng dần qua các vệt ngày, không cắt minh họa | pending — cùng nền A41-EST, rút dần |
| A41-2 | T168–T169 | G2 cửa nhà Tân | SFX | land | gõ cửa khẽ, cửa hé rồi khép lễ phép máy móc | pending — cửa gỗ sơn, motif cửa |
| A41-3 | T170 | G3 rèm gác hai | SFX | land/cross | rèm vải kéo sập một tiếng, rồi phố đêm SC-42 | pending — vải rèm cửa sổ, góc xa vừa |
| A41-0 | T167–T170 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-42 — Chặng 4, trụy lạc (T171–T172) [NO-HUMOR]
- **Phân tích:** mọi đường về đóng; người lạ xuất hiện đúng lúc yếu nhất. Huyền muốn lối ra, giấu tuyệt vọng. Cấm lặp: không nhạc bi, không gợi may rủi/cứu rỗi.
- **Chiến lược:** withhold — phố đêm rộng và thưa, Huyền nhỏ ở mép khung tiếng; bà chủ chưa có tiếng riêng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A42-EST | trước T171 | EST | ambience | lead | 4s phố đêm Sài Gòn rộng, đèn xa, lặng 0,8s trước T171 | pending — phố đêm thưa, không xe kéo minh họa câu |
| A42-V | T171–T172 | G1→G2 | giọng | land | ngắt rõ từng mệnh đề mất mát | take 05b pending đo |
| A42-1 | T172 | G2 ngưỡng cửa sáng | ambience | lead | nền phố rút, room tone nhà trọ ấm rất thấp vào trước SC-43 | pending — cửa mở xa, chưa rõ người |
| A42-0 | T171–T172 | toàn cảnh | BGM | withhold | không nhạc, không hài | không cue |

### SC-43 — Không còn đường lui (T173–T178)
- **Phân tích:** bà chủ muốn trói nợ, giấu bẫy sau lòng tốt; Huyền muốn được cưu mang. Dịch chuyển: cơm nóng thành sổ nợ. Cấm lặp: không bà chủ ác lộ liễu, thoại nhắc mưa mái tôn không chèn mưa.
- **Chiến lược:** supplement ru ngủ — quạt giấy và bát đũa ấm vừa đủ để khán giả cũng bị ru; quạt dừng khi cái khóa hiện hình.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A43-EST | trước T173 | EST | ambience | lead/cross | 3s nhà trọ, bàn ăn nóng, quạt giấy đều | pending — phòng trong ấm, bát đũa khẽ |
| A43-V | T173–T178 | G1→G3 | giọng | land | lặng cuối cảnh | take 05b pending đo |
| A43-1 | T175 | G2 sổ nợ | SFX | land | sổ đặt xuống bàn thay bát cơm, giấy khẽ; ánh sáng lạnh hơn bằng nền rút | pending — sổ giấy bìa cứng, motif sổ |
| A43-2 | T178 | G3 áo mới/phấn son | ambience | answer/cross | quạt giấy dừng, lặng chờ; ngòi bút SC-44 vào sau | pending — cùng nền A43-EST |
| A43-0 | T173–T178 | toàn cảnh | BGM/SFX | withhold | không nhạc, không mưa mái tôn | không cue |

### SC-44 — Vào làng chơi (T179–T183)
- **Phân tích:** Huyền gọi tên chuỗi mua bán đời mình và giữ lại tên thật; bà chủ **trả lời thay mẹ ở T180.1** — câu hỏi SC-05 cuối cùng có người đáp, đáp bằng giá cả. Dịch chuyển: nạn nhân → người gọi tên hệ thống. Cấm lặp: không trầm ngâm minh họa T183, không tiếng khách/cười làng chơi.
- **Chiến lược:** supplement đối âm — quạt dừng, sổ mở cho T180.1; ngòi bút ghi tên khác là tiếng của cái khóa, đối lập kéo cắt chỉ thay câu trả lời ở SC-05.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A44-EST | trước T179 | EST | ambience | lead | 2–3s phòng trong kín đáo, cửa khép, room tone | pending — phòng nhỏ yên, không khách |
| A44-V | T179–T183 (gồm T180.1) | G1→G3 | giọng | land | lặng ngắn trước T180.1 và trước T181 | take 05b pending đo |
| A44-1 | T180 | G2 sổ nợ mở | SFX | land | sổ mở, trang giấy khẽ khi bà chủ tỉnh bơ đáp | pending — sổ nợ, motif sổ |
| A44-2 | T180.1 | G2 bà chủ | ambience | answer | quạt/nền rút hết, chỉ giọng đời tỉnh bơ; lặng 0,6s sau cho câu trả lời thay mẹ ngấm | không cue — im lặng quanh câu đáp |
| A44-3 | T182 | G3 ngòi bút | SFX | land/cross | chấm mực, nét bút chậm trên giấy; nối trang vở SC-45 | pending — ngòi bút mực, góc gần |
| A44-0 | T179–T183 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-45 — Đêm đầu tiên (T184) [NO-HUMOR]
- **Phân tích:** Huyền không soi gương vì sợ gặp chính mình; quyết định tỉnh táo chuyển thành sợ hãi lặng. Cấm lặp: không gương vỡ, không khóc, không nhạc/ly/cười minh họa phòng khách dù thoại nhắc.
- **Chiến lược:** withhold tuyệt đối — gương phủ, một dòng mặt sau vở, lặng 1,6s bắt buộc.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A45-EST | trước T184 | EST | ambience | lead | 4s phòng nhỏ đèn đỏ dịu, gần như tĩnh | pending — room tone phòng đóng cửa |
| A45-V | T184 | G1→G2 | giọng | land | rất chậm, ngắt trước "hôm nay tôi không soi gương"; lặng 1,6s cuối | take 05b pending đo |
| A45-1 | T184 | G2 tay viết | SFX | land | ngòi bút viết một dòng rồi dừng hẳn | pending — bút trên vở cũ, motif vở |
| A45-2 | cuối T184→SC-46 | G2 gương phủ | im lặng | answer/cross | giữ nguyên khung suốt lặng; chén khách SC-46 xâm nhập sau | không cue |
| A45-0 | T184 | toàn cảnh | BGM/SFX | withhold | không nhạc, không hài, không gợi dục, không tiếng phòng khách | không cue |

### SC-46 — Khách đủ hạng (T185–T189)
- **Phân tích:** khách muốn đạo đức ban ngày và thú vui ban đêm, giấu giả tạo; châm biếm chỉ nhắm khách, không nhắm Huyền. Dịch chuyển: cười → khinh. Cấm lặp: không phô bày Huyền bằng tiếng, không tag sarcastic bằng sting.
- **Chiến lược:** counterpoint — bàn trà khách tiền cảnh, Huyền vắng/mờ; tương phản T186 hô đạo đức / T187 gọi trà là tiếng cười, không đỡ thêm.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A46-EST | trước T185 | EST | ambience | lead/cross | 2–3s bàn trà nhà đèn đỏ, chén khẽ, cười khàn xa | pending — phòng khách đêm, giọng mờ |
| A46-V | T185–T189 | G1→G3 | giọng | land | lặng 0,5s giữa T186 và T187 | take 05b pending đo |
| A46-1 | T187 | G2 ấm trà | SFX | land | ấm/chén trà chạm khẽ đúng câu gọi thêm trà | pending — ấm trà sứ, motif ly/chén |
| A46-2 | T188–T189 | G3 khách ra về | ambience | answer | nền thưa dần tới khuya, "Tiện thật" buông phẳng vào nền mỏng | pending — cùng nền A46-EST |
| A46-0 | T185–T189 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-47 — Sành sỏi dần (T190–T192)
- **Phân tích:** nụ cười nghề nuốt mặt thật; nợ sang tay đưa cô về Hà Nội. Huyền muốn sống sót, giấu mặt thật sau mặt nạ khớp. Cấm lặp: không buồn minh họa khi chuyển cảnh, không gợi dục.
- **Chiến lược:** supplement gương — hộp phấn đóng là mặt nạ khớp; chuyển nền ga ngắn cuối cảnh, không nhạc hành trình.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A47-EST | trước T190 | EST | ambience | lead | 3s bàn trang điểm, gương sáng, phòng yên | pending — room tone phòng nhỏ |
| A47-V | T190–T192 | G1→G3 | giọng | land | giữ một nhịp sau T191 cho mặt nạ khớp | take 05b pending đo |
| A47-1 | T191 | G2 cười trong gương | SFX | land | nắp hộp phấn đóng khẽ sau câu đáp lễ phép máy móc | pending — hộp phấn nhỏ, góc gần |
| A47-2 | T192 | G3 sổ sang tay/ga | ambience | cross | sổ giấy trao tay khẽ, nền ga tàu ngắn và xa cuối cảnh | pending — giấy sổ + ga xa, không còi tàu |
| A47-0 | T190–T192 | toàn cảnh | BGM | withhold | không nhạc buồn | không cue |

### SC-48 — Tiền và tủi nhục (T193–T194)
- **Phân tích:** bà chủ muốn sổ nợ trói người; Huyền muốn biết mình còn nợ bao nhiêu đời. Dịch chuyển: tiền thành cái lồng không khóa. Cấm lặp: số tiền đọc như sổ sách, không nhấn tủi nhục bằng nhạc.
- **Chiến lược:** supplement đếm — ba đồng đặt xuống ba lần, ngòi bút biên thêm dòng khép cảnh; sổ luôn thắng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A48-EST | trước T193 | EST | ambience | lead | 2–3s phòng nhỏ Hà Nội, bàn và sổ nợ | pending — room tone đêm |
| A48-V | T193–T194 | G1→G2 | giọng | land | lặng cuối cảnh | take 05b pending đo |
| A48-1 | T193 | G1 đếm tiền | SFX | land | tiền giấy/đồng khẽ theo khoản, ba đồng cuối đặt thẳng hàng | pending — đồng tiền nhỏ trên bàn |
| A48-2 | T194 | G2 biên sổ | SFX | answer/cross | ngòi bút bà chủ biên dòng mới, sổ khép; nối gương SC-49 | pending — ngòi bút sổ nợ, motif sổ |
| A48-0 | T193–T194 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-49 — Mệt mỏi (T195–T197)
- **Phân tích:** Huyền **mệt mỏi dần vì thức khuya tiếp khách, không bệnh**; muốn được nghỉ, giấu sợ nụ cười hết hạn. Bà chủ muốn giữ người làm: nghỉ một hôm, nợ vẫn tính. Cấm lặp: không ho, không thuốc, không phòng khám, không run giọng minh họa sợ hãi.
- **Chiến lược:** supplement nhịp lặp — trang điểm buổi sáng chậm và đều như ca làm không nghỉ; khăn gấp lại là quyết định đứng dậy đi tiếp.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A49-EST | trước T195 | EST | ambience | lead/cross | 2–3s phòng nhỏ buổi sáng, nhà đèn đỏ yên sau đêm | pending — room tone sáng, phố xa rất thấp |
| A49-V | T195–T197 | G1→G2 | giọng | land | lặng 0,6s trước T197 | take 05b pending đo |
| A49-1 | T195–T196 | G1 gương trang điểm | SFX | land | hộp phấn/lược chạm khẽ, nhịp chậm đều, dừng ở câu hỏi trong gương | pending — đồ trang điểm nhỏ, góc gần |
| A49-2 | T197 | G2 khăn gấp | SFX | answer/cross | bước chân bà chủ qua cửa không dừng, khăn gấp khẽ, Huyền đứng dậy | pending — bước chân hành lang xa, vải khăn |
| A49-0 | T195–T197 | toàn cảnh | BGM/SFX | withhold | không nhạc, không tiếng bệnh/thuốc | không cue |

### SC-50 — Bạn cũ xa lánh (T198–T201)
- **Phân tích:** bạn gái muốn chối quen để giữ sạch tiếng, giấu nhận ra thật; Huyền giấu đau bằng đồng ý với lời chối. Dịch chuyển: xã hội chối cô ngay cả khi nhận ra. Cấm lặp: không sốc/khóc bằng tiếng.
- **Chiến lược:** counterpoint — phố đông vẫn trôi, hai người đứng yên trong một khoảng lặng ngắn; bước chân bạn rảo nhanh là câu trả lời.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A50-EST | trước T198 | EST | ambience | lead | 3s phố Hà Nội ban ngày đông, Huyền nhỏ giữa dòng người | pending — phố ngày, giọng xa mờ |
| A50-V | T198–T201 | G1→G3 | giọng | land | lặng 0,6s trước T200 | take 05b pending đo |
| A50-1 | T199 | G2 bạn quay đi | ambience | answer | nền phố mỏng quanh hai người trong lặng, đám đông vẫn trôi xa | pending — cùng nền A50-EST, rút tiền cảnh |
| A50-2 | T201 | G3 Huyền đứng lại | SFX | answer | bước chân bạn/chồng rảo nhanh xa dần, Huyền không bước theo | pending — giày trên vỉa hè, khoảng cách tăng |
| A50-0 | T198–T201 | toàn cảnh | BGM | withhold | không nhạc buồn | không cue |

### SC-51 — Nhớ Nàng Thơ (T202–T203)
- **Phân tích:** áo trắng ngả vàng là bằng chứng một đời khác không mặc vừa nữa; Huyền muốn giữ, giấu tiếc nuối sau câu thực tế. Dịch chuyển: thương hại → phẩm giá tự giữ. Cấm lặp: không hồi tưởng lớp học bằng tiếng, không nhạc tiếc nuối.
- **Chiến lược:** withhold — phòng tối, vải áo và đáy rương là toàn bộ tiếng; vật chứng tự nói.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A51-EST | trước T202 | EST | ambience | lead | 3s phòng nhỏ tối, gần như tĩnh | pending — room tone đêm |
| A51-V | T202–T203 | G1→G2 | giọng | land | lặng 1s sau T203 | take 05b pending đo |
| A51-1 | T202 | G1 đáy rương | SFX | land | nắp rương mở khẽ, vải áo dài trắng giở ra | pending — gỗ rương, vải cũ, góc gần |
| A51-2 | T203 | G2 gấp áo | SFX | answer | tay vuốt nếp áo rồi gấp lại cẩn thận, dừng trong lặng | pending — vải mềm, một hai nhịp |
| A51-0 | T202–T203 | toàn cảnh | BGM | withhold | không nhạc, không tiếng lớp học hồi tưởng | không cue |

### SC-52 — Cuốn vở bắt đầu (T204–T205)
- **Phân tích:** Huyền lấy lại quyền đặt tên mình; từ bị kể thành tự kể. Thoại nhắc đêm mưa — không mưa minh họa. Cấm lặp: không cảm hứng văn chương bằng nhạc dâng.
- **Chiến lược:** supplement ngòi bút — trang trắng đầu vở, chữ đầu tiên rõ và không run; tên thật viết ra sau khi SC-44 phải giấu tên.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A52-EST | trước T204 | EST | ambience | lead | 3s bàn đèn dầu đêm yên, phòng đóng | pending — room tone đêm, không mưa mái tôn |
| A52-V | T204–T205 | G1→G2 | giọng | land | lặng 1s sau "lần này thôi" trong T205 | take 05b pending đo |
| A52-1 | T204 | G1 lật trang trắng | SFX | lead | gạt dòng rời rạc cũ, lật tới trang trắng đầu vở | pending — giấy vở học trò, motif vở |
| A52-2 | T205 | G2 ngòi bút | SFX | land | ngòi bút chạm trang đầu, viết đều không run | pending — bút mực trên giấy, góc gần |
| A52-0 | T204–T205 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-53 — Viết để cảnh tỉnh (T206–T209)
- **Phân tích:** lời viết gửi người chưa gặp; câu hỏi bị gạt SC-05 nay có người nghe là khán giả. Huyền giấu tuyệt vọng sau lời dặn bình tĩnh. Cấm lặp: không giảng đạo thêm, hài tiền dầu T208 không sting.
- **Chiến lược:** counterpoint hai cuốn sổ — ngòi bút vở đều qua nhiều đêm, sổ nợ ở mép khung chỉ nghe tiếng giấy khi bà chủ ghi tiền dầu.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A53-EST | trước T206 | EST | ambience | lead | 2–3s trang vở dưới đèn dầu, phòng đêm yên | pending — room tone đêm nối SC-52 |
| A53-V | T206–T209 | G1→G3 | giọng | land | nghỉ script | take 05b pending đo |
| A53-1 | T206–T208 | G1/G2 viết nhiều đêm | SFX | cross | ngòi bút đều, đèn thấp dần bằng nền mỏng đi; không đếm đêm minh họa | pending — bút giấy liên tục thấp |
| A53-2 | T208 | G2 tiền dầu | SFX | answer | sổ nợ giở khẽ một lần ở mép khung, khô như biên bản | pending — sổ giấy, motif sổ đối chiếu vở |
| A53-3 | T209 | G3 hai cuốn sổ | im lặng | answer | ngòi bút dừng ở "trừ sự thật", lặng ngắn cuối cảnh | không cue |
| A53-0 | T206–T209 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-54 — Quay lại khung mở (T210)
- **Phân tích:** vòng truyện khép, cuốn vở đổi chủ; Huyền trao quyền kể, giấu run rẩy sau mắt khô. Cấm lặp: không lặp cảnh mở nguyên xi bằng tiếng, không run giọng theo tay run.
- **Chiến lược:** supplement bookend — cùng phòng đèn đỏ SC-01 nhưng góc ngược và yên hơn; vở trao tay là tiếng chính.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A54-EST | trước T210 | EST | ambience | lead | 3s phòng đèn đỏ yên, ba người quanh bàn | pending — room tone nối A02-EST, mỏng hơn |
| A54-V | T210 | G1→G2 | giọng | land | ngắt trước "Tay cô run", lặng 1s cuối | take 05b pending đo |
| A54-1 | T210 | G2 trao vở | SFX | land | bìa vở chạm tay người kể, tay Huyền rút khỏi bìa | pending — vở sờn gáy, motif vở đổi chủ |
| A54-0 | T210 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-55 — Lời Huyền gửi lại (T211–T213)
- **Phân tích:** Huyền từ chối thương hại, đòi kể đúng kể cả chỗ sai; giấu sợ bị sửa thành nạn nhân sạch. Dịch chuyển: khán giả bỏ vai thương hại, nhận vai phải kể đúng. Cấm lặp: không cầu xin bằng nhạc.
- **Chiến lược:** withhold — cận mặt, phòng yên, ba câu không cắt tiếng; lặng dài sau T213 là điều kiện của cô.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A55-EST | trước T211 | EST | ambience | lead | 2s không gian phòng cận, gần như tĩnh | pending — room tone rất thấp |
| A55-V | T211–T213 | G1→G2 | giọng | land | lặng 1,2s sau T213 | take 05b pending đo |
| A55-1 | T213 | G2 vở trong tay người kể | im lặng | answer | nền rút hết, giữ vở và Huyền mờ phía sau trong lặng | không cue |
| A55-0 | T211–T213 | toàn cảnh | BGM/SFX | withhold | không nhạc, không SFX nhấn | không cue |

### SC-56 — Quý lặng người (T214–T216) [NO-HUMOR]
- **Phân tích:** Quý nhận ra mình yêu hình bóng Nàng Thơ, chưa từng hỏi con người; Huyền không tha thứ cũng không kết tội, chỉ ghi nhận muộn. Cấm lặp: không khóc thay Quý, không nhạc tha thứ.
- **Chiến lược:** withhold — mũ dưới đất bookend SC-01 nằm yên; khoảng trống giữa hai người nghe được.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A56-EST | trước T214 | EST | ambience | lead | 3s phòng yên, mũ dưới đất giữa hai người | pending — room tone nối SC-54/55 |
| A56-V | T214–T216 | G1→G3 | giọng | land | lặng 0,8s trước T216, lặng dài sau "Muộn thôi" | take 05b pending đo |
| A56-1 | T214–T216 | G1→G3 | im lặng | answer | không lớp nào lấp; mũ không được nhặt, không tiếng chạm | không cue |
| A56-0 | T214–T216 | toàn cảnh | BGM | withhold | không nhạc, không hài | không cue |

### SC-57 — Người kể khép vở (T217)
- **Phân tích:** mũ rơi đổi nghĩa từ cú sốc thành bằng chứng không ai đỡ nổi; hai người mang vở ra ngoài. Cấm lặp: không kết luận bi tráng bằng nhạc.
- **Chiến lược:** supplement bước ra — vở ôm hai tay, mũ ở lại tiền cảnh không tiếng; lặng 1,5s theo script.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A57-EST | trước T217 | EST | ambience | lead | 2–3s cửa phòng, hai người quay lưng, mũ tiền cảnh | pending — room tone phòng đèn đỏ |
| A57-V | T217 | G1→G2 | giọng | land | lặng 1,5s sau câu | take 05b pending đo |
| A57-1 | T217 | G1 ôm vở | SFX | land | bìa vở áp vào tay/áo khẽ, nặng bằng độ gần | pending — vở cũ, góc gần |
| A57-2 | cuối T217 | G2 bước ra | SFX | cross | bước chân hai người xa dần, mũ ở lại không tiếng; nối cửa SC-58 | pending — giày trên nền phòng ra phố |
| A57-0 | T217 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-58 — Đêm mưa phố vắng (T218)
- **Phân tích:** cửa khép chia hai thế giới: Huyền ở lại bên trong hệ thống, người kể mang vở ra ngoài. Thoại nhắc mưa/đường ướt — không mưa minh họa. Cấm lặp: không tả mưa buồn bằng tiếng.
- **Chiến lược:** supplement then cửa — một tiếng cài khô khốc là toàn bộ phán quyết; vệt đèn đỏ trên đường ướt không cần tiếng nước.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A58-EST | trước T218 | EST | ambience | lead/cross | 3s phố đêm vắng thưa, cửa gỗ chiếm khung | pending — phố đêm, không mưa rơi |
| A58-V | T218 | G1 duy nhất | giọng | land | giữ nguyên suốt câu, zoom chậm | take 05b pending đo |
| A58-1 | đầu T218 | G1 cửa khép | SFX | land | cửa gỗ khép + then cài khô khốc một tiếng, motif then cửa khép vòng | pending — cửa/then gỗ, khô, góc vừa |
| A58-2 | cuối T218 | G1 vệt sáng đỏ | ambience | answer | nền phố rút tới gần tĩnh, Huyền không còn tiếng | pending — cùng nền A58-EST |
| A58-0 | T218 | toàn cảnh | BGM | withhold | không nhạc sướt | không cue |

### SC-59 — Trang vở cuối (T219–T220)
- **Phân tích:** điều kiện T010 thành lời dặn khán giả mang về; khán giả đã đi hết vòng nên câu nặng hơn lần đầu. Cấm lặp: không nhấn echo bằng nhạc/hồi tưởng tiếng.
- **Chiến lược:** withhold riêng tư — bàn viết đêm, bìa sau mở, giọng đọc vở chậm hơn T010; giấy là tiếng duy nhất.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A59-EST | trước T219 | EST | ambience | lead | 2–3s bàn viết người kể ban đêm yên | pending — room tone phòng nhỏ |
| A59-V | T219–T220 | G1→G2 | giọng | land | lặng 1,2s sau T220 | take 05b pending đo |
| A59-1 | T219 | G1 lật bìa sau | SFX | land | lật tới bìa sau khẽ, tay giữ yên trang cuối | pending — giấy vở cũ, motif vở |
| A59-0 | T219–T220 | toàn cảnh | BGM | withhold | không nhạc | không cue |

### SC-60 — Bình minh Hà Nội (T221)
- **Phân tích:** bi kịch cá nhân đặt cạnh sự vô can của thành phố sạch sẽ buổi sáng; xã hội tự rửa tay. Cấm lặp: không mỉa quá tay bằng nhạc châm biếm.
- **Chiến lược:** counterpoint — phố bình minh sống bình thường, hai người đi ngược dòng trong nền đó; hài chua nằm ở giọng, không ở tiếng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A60-EST | trước T221 | EST | ambience | lead | 3–4s phố bình minh rộng, người/xe bắt đầu ngày mới xa | pending — phố sáng thưa, không minh họa từng món hàng |
| A60-V | T221 | G1 duy nhất | giọng | land | nghỉ cuối 0,85s | take 05b pending đo |
| A60-1 | T221 | G1 lia chậm | ambience | cross | nền sáng giữ đều, cửa đèn đỏ tắt ở mép khung không tiếng | pending — cùng nền A60-EST |
| A60-0 | T221 | toàn cảnh | BGM | withhold | không nhạc bình minh dâng | không cue |

### SC-61 — Thẻ đúc kết (T222–T226)
- **Phân tích:** câu hỏi lỗi ở ai chuyển từ một thủ phạm sang cả hệ thống; bốn chặng khép vòng. Vật chứng quanh vở: áo trắng gấp, nhẫn, sổ nợ — **không gói thuốc**. Cấm lặp: không tổng kết bi phẫn bằng nhạc, không liệt kê vật chứng bằng SFX từng món.
- **Chiến lược:** withhold — mặt bàn yên, mỗi cụm câu hỏi một khoảng lặng; khán giả tự nghe hệ thống trong im lặng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A61-EST | trước T222 | EST | ambience | lead | 2–3s mặt bàn người kể, vở khép giữa khung, sáng xa | pending — room tone sáng mỏng |
| A61-V | T222–T226 | G1→G3 | giọng | land | lặng 0,6s sau mỗi câu hỏi T224–T226 | take 05b pending đo |
| A61-1 | T222 | G1 vật chứng quanh vở | SFX | land | một chạm bìa vở khép duy nhất, vật chứng còn lại không tiếng | pending — vở cũ trên bàn |
| A61-0 | T222–T226 | toàn cảnh | BGM | withhold | không nhạc đúc kết | không cue |

### SC-62 — Hỏi khán giả (T227–T229)
- **Phân tích:** khán giả thành người phải trả lời; phá tường thứ tư lần cuối bằng tôn trọng, không năn nỉ tương tác. Cấm lặp: không nhạc mời bình luận, không sting câu hỏi.
- **Chiến lược:** withhold chờ đáp — lặng 1s sau T228 như chờ trả lời thật; khoảng trống trên vở khép là chỗ của khán giả.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A62-EST | trước T227 | EST | ambience | lead | 2–3s người kể cạnh bàn, vở trước mặt, yên | pending — room tone nối SC-61 |
| A62-V | T227–T229 | G1→G2 | giọng | land | lặng 1s sau T228 | take 05b pending đo |
| A62-1 | T228–T229 | G2 vở khép | im lặng | answer | nền rút, giữ khoảng trống cho câu trả lời của khán giả | không cue |
| A62-0 | T227–T229 | toàn cảnh | BGM/SFX | withhold | không nhạc, không UI SFX | không cue |

### SC-63 — Tease series (T230–T231)
- **Phân tích:** từ một đời người sang lời hứa tác phẩm văn học Việt tiếp theo, không lấn bi kịch vừa khép. **Script đã bỏ tên kênh** — tiếng cũng không đọc tên kênh. Cấm lặp: không quảng cáo ồn ào.
- **Chiến lược:** supplement mở không gian — phố sáng bình thường, cuốn vở không còn trong khung; BGM ấm mỏng lần đầu được phép như lời hứa, không jingle/logo sting.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A63-EST | trước T230 | EST | ambience | lead | 3s phố Hà Nội sáng, hiệu sách cũ, người qua lại bình thường | pending — phố sáng xa |
| A63-V | T230–T231 | G1 duy nhất | giọng | land | ấm, vừa; T231 chậm chắc | take 05b pending đo |
| A63-1 | T231 | G1 máy lùi | BGM | answer/cross | lớp ấm mỏng vào dưới T231, vắt sang credits, không dâng | pending — brief: tối giản ấm, chưa chọn stock, không jingle |
| A63-0 | T230–T231 | toàn cảnh | SFX | withhold | không sting logo/tên kênh | không cue |

### SC-64 — Credits (T232)
- **Phân tích:** từ cảm xúc về sự thật xuất bản: Vũ Trọng Phụng, đăng dài kỳ 1936, in sách 1939. Cấm lặp: không nhạc kết bi tráng, không đọc thêm credit bằng tiếng ngoài script.
- **Chiến lược:** withhold khép vòng — bìa vở cạnh đèn đã tắt, BGM mỏng SC-63 rút hết sau câu cuối, để lại room tone sáng.
| Cue | T-ID anchor | Panel | Lớp | Quan hệ | Hold | Stock/brief |
|---|---|---|---|---|---|---|
| A64-EST | trước T232 | EST | ambience | lead/cross | 2–3s bìa vở, ánh bình minh, yên | pending — room tone sáng nối SC-63 |
| A64-V | T232 | G1 duy nhất | giọng | land | trung tính, rõ tên và hai mốc năm; nghỉ cuối 0,85s | take 05b pending đo |
| A64-1 | sau T232 | G1 tĩnh | BGM | answer | lớp mỏng A63-1 rút hết, giữ lặng ngắn trước khi hết file | pending — cùng nguồn A63-1 |
| A64-0 | T232 | toàn cảnh | SFX | withhold | không SFX credits | không cue |

## 3. Kiểm tra và bàn giao

- **Phủ cảnh/T-ID:** cue map có 64/64 cảnh độc lập; mỗi cảnh một cue lớp giọng neo trọn dải T-ID của cảnh nên 236/236 câu đều có anchor, gồm T135.1, T135.2 (SC-31), T142.1 (SC-32), T180.1 (SC-44). Câu không có cue SFX/BGM riêng là cố ý không cue minh họa, đã ghi ở hàng `withhold` của cảnh.
- **Cấm minh họa đã áp:** không mưa vì nhắc mưa (SC-15/38/43/52/58, T142.1), không strings buồn vì câu buồn, không pháo/trống chiêng SC-22, không ô tô/còi tàu/tim đập/giọt nước minh họa; SC-07 chỉ im lặng cố ý, không tiếng gợi dục; vùng không đùa SC-20/21/42/45/56 không hài, không BGM.
- **Stock pending:** toàn bộ ambience/BGM/SFX chưa audition/đăng ký nguồn, không bịa `BGM-nn`/`SFX-nn`; brief từng cue là đầu vào chọn/thu stock. BGM score chỉ SC-09, 63, 64; nhạc khiêu vũ/phòng khách SC-25–27, 33, 34 là diegetic trong ambience.
- **Chưa khóa:** gain/LUFS, độ dài thật của hold và establishing (retime theo take đo thật), chọn stock và nghe kiểm 1× trên thiết bị đích (thoại rõ, reveal không lộ, seam có đuôi/chồng/cắt có ý). Chưa gen giọng/ảnh, chưa dựng timeline, chưa push — chờ cổng duyệt tiếp theo.
- **Đồng bộ hình:** không còn nợ đồng bộ SC-34/49/61 (đã sửa ở 06/comic); SC-22 pháo giấy trên hình là counterpoint có chủ đích với tiếng không pháo. Cue neo theo comic 187 grid; 06 chỉ tham chiếu ý đồ.


---

## 3. Ánh xạ kho Stock có sẵn (`Docs/Resources/Audio/`) & 6 SFX mới đề xuất

*(Cập nhật 2026-12-23: tái dùng tối đa `14` file đã có — `0` credit; chỉ đề xuất gen mới đúng `6` motif vật chứng thiếu, chờ duyệt credit trước khi chạy.)*

### 3a. Stock đã có sẵn (`14` file)
| Mã stock | File trong `Docs/Resources/Audio/` | Phủ các cue trong §2 | Ghi chú trộn |
| :--- | :--- | :--- | :--- |
| `BGM-35` | `BGM-35_hanoi-1930-red-lantern-noir.mp3` | Dự phòng `A09-1` nếu muốn tối hơn | Lọc mỏng, cắt đúng cuối cảnh |
| `BGM-36` | `BGM-36_hanoi-1930-school-courtyard.mp3` | `A09-1`, `A63-1`, `A64-1` | Ấm mỏng, không dâng |
| `BGM-37` | `BGM-37_hanoi-1930-au-hoa-parlor-satire.mp3` | `A25-EST`, `A25-1`, `A26-EST`, `A33-2`, `A34-EST` | Low-pass như nhạc vọng sau cửa/rèm |
| `SFX-69` | `SFX-69_hanoi-1930-night-street-clogs.mp3` | `A01-EST`, `A38-EST`, `A42-EST`, `A58-EST` | Phố đêm Hà Nội `1930`, duck dưới thoại |
| `SFX-71` | `SFX-71_sewing-scissors-snip.mp3` | `A05-2`, `A20-2`, `A21-EST`, `A21-1` | `0,8 s` tách đơn (`SC-05`), lặp đều lạnh (`SC-21`) |
| `SFX-72` | `SFX-72_wooden-room-night-crickets.mp3` | `A07-EST` | Rất nhỏ, rút hết trước `T031` |
| `SFX-73` | `SFX-73_schoolyard-distant-whispers.mp3` | `A06-EST`, `A06-1` | Rì rào xa, không rõ chữ |
| `SFX-25` | `SFX-25_room-tone-quiet.mp3` | `A02-EST`, `A14-EST`, `A15-EST`, `A20-EST`, `A32-EST`, `A36-EST`, `A37-EST`, `A44-EST`, `A45-EST`, `A47..49`, `A51..57`, `A59`, `A61..62`, `A64` | Nền phòng tĩnh, giữ lặng thật |
| `SFX-28` | `SFX-28_paper-rustle.mp3` | `A02-1`, `A03-2`, `A13-1`, `A14-1`, `A16-1`, `A17-2`, `A31-3`, `A32-1`, `A43-1`, `A44-1`, `A47-2`, `A52-1`, `A53-2`, `A54-1`, `A57-1`, `A59-1`, `A61-1` | Motif vở/sách/sổ/thư |
| `SFX-29` | `SFX-29_pen-scratch.mp3` | `A30-2`, `A44-3`, `A45-1`, `A48-2`, `A52-2`, `A53-1` | Motif ngòi bút mực/sổ nợ |
| `SFX-32` | `SFX-32_clock-tick-slow.mp3` | `A03-3`, `A04-EST`, `A13-EST`, `A17-EST`, `A19-EST`, `A19-1` | Đồng hồ quả lắc nhà ông phán |
| `SFX-36` | `SFX-36_crowd-far.mp3` | `A09-EST`, `A10-EST`, `A12-2`, `A18-EST`, `A23-EST`, `A27-EST`, `A29-EST`, `A35-EST`, `A41-EST`, `A46-EST`, `A50-EST`, `A60-EST`, `A63-EST` | Phố/tiệc vọng xa sau cửa |
| `SFX-37` | `SFX-37_silk-flutter.mp3` | `A04-1`, `A12-1`, `A19-2`, `A41-3`, `A51-2` | Motif rèm vải/khăn/quạt |
| `SFX-41` | `SFX-41_storeroom-door.mp3` | `A18-2`, `A35-1`, `A36-1`, `A39-1`, `A41-2`, `A42-1` | Cửa gỗ / ngăn kéo |
| `SFX-47` | `SFX-47_footsteps-path.mp3` | `A10-1`, `A11-2`, `A17-1`, `A49-2`, `A50-2`, `A57-2` | Bước chân gạch/hành lang |

### 3b. `6` SFX vật chứng mới (đã gen & đăng ký `2026-12-23`, `48 kHz mono 192k MP3`)
| Mã dự kiến | Thời lượng | Cue phủ | Prompt ElevenLabs (`eleven_text_to_sound_v3`, `wav_48000` → MP3 `48 kHz mono`) |
| :--- | :---: | :--- | :--- |
| `SFX-74` | `1.0 s` | `A01-1` | `Felt fedora hat softly dropping onto vintage tiled floor, single dry muffled thud, close foley, no reverb` |
| `SFX-75` | `3.0 s` | `A08-EST`, `A08-1`, `A11-1`, `A28-1`, `A34-1`, `A46-1` | `Gentle porcelain teacup and wooden chopsticks clinking softly on a ceramic saucer and wood table, quiet room, natural dry foley` |
| `SFX-76` | `2.0 s` | `A26-1`, `A27-1` | `Wooden chair leg scraping slowly once across vintage ceramic floor tiles, crisp realistic foley, no reverb` |
| `SFX-77` | `2.5 s` | `A30-1`, `A37-1`, `A37-2`, `A40-1`, `A48-1` | `Small brass jeweler balance scale and gold ring gently placed and slid once on a wooden counter, quiet dry foley` |
| `SFX-78` | `1.5 s` | `A58-1` | `Single crisp dry wooden door latch sliding shut on an old hardwood door, close perspective, quiet night, no reverb` |
| `SFX-79` | `6.0 s` | `A33-EST`, `A33-1`, `A39-EST` | `Slow bamboo broom sweeping softly across a cold stone kitchen floor, quiet sparse distant water drip, lonely mood` |
