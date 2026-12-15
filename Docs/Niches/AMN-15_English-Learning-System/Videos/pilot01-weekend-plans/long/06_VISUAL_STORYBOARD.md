# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

> [Quy tắc biên tập AMN-15](../../../rules/01_EDITORIAL_RULES.md) · Ở lượt rà QG-6 tiếp theo, đối chiếu setup, phản ứng, payoff và cue âm/giọng ở đúng vị trí trên timeline.

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 30 fps` · `vidkit.timeline` + `vidkit.comic` + `Presentation CLI` (`TPL-01..08`, `PL-01`, `BK-01..06`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-10`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.21` · `UPSTREAM_VERSIONS: 01 v1.1, 04 v1.4, 05 v2.3, 05b v2.3, 06b v2.4, Channel CH-7/CH-8 (D-214), episode-learning.json`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 v2.24 · Full-Episode Director’s Cut và Gemma’s Goodbye. UI Current (A); đã sửa thiết kế, candidate timeline và nghiệm thu hình/tiếng theo trạng thái bên dưới. QG-6 OPEN.
- **Phạm vi:** Toàn Long, S00–S10 và TPL-01..08; ưu tiên chuyển môi trường/thời gian, virtual camera, acoustic perspective và musical bridge. Giữ các cải tiến panel, pacing và học tập v2.14. PL-01/Booklet không áp motion Long máy móc.

> **Revision v2.21 (Owner Directive — Narrative Clarity & Guided Learning Pass, 2026-12-10).** (1) **S04 Micro-story:** Thay cụm S04a–c của baseline cũ (nhảy cóc từ dời hẹn sang sofa trong `~10s` gồm cả `>4s` chuyển đêm–sáng) bằng micro-story `6` beat *A Different Kind of Friday Night* (`15–22s` thử, chưa tính `ENV-TR-04`): *Disappointment → New intention → Operation: Save Friday montage → Comedic reveal (giữ kiểu tóc + đồ ngủ) → Genuine enjoyment → Unexpected happiness*, tạo nền cảm xúc cho *Unexpected changes → Unexpected happiness* phản chiếu `S08`. (2) **Hồi tiếp `S04 → S05`:** Cảnh café là sự tiếp nối tự nhiên của tối thứ Sáu vừa xem; dùng sắc thái cảm xúc phân biệt khi `Gemma` kể lại. (3) **Guided Learning Experience:** Chuyển quy trình chuyển chương từ `6` lên `8` bước; bổ sung `6` lời dẫn *Spoken Chapter Orientation* (`ORI-01..06`, A2–B1, giữ nguyên giọng `Jessica` ElevenLabs hiện hành), không trừ thời lượng hướng dẫn vào đọc/tự nhớ/`7.0s` Your Turn/`22s` Summary. (4) **Versioning:** Thống nhất `2.15 / 2.17 / 2.20` thành `ARTIFACT_VERSION: 2.21`. Thêm `VQ-24` & `VQ-25`; `QG-6` giữ `OPEN` đến khi Owner nghiệm thu.

> **Revision v2.15 (Owner feedback: đổi môi trường vẫn nhảy hình như trình chiếu).** Không sửa bằng cách chỉ tăng duration panel. §5.8 là direction bắt buộc cho ENV-TR-01..10, §6.2e là generation jobs và compositing pickups, §5.5e là acoustic/score bridge, §6.4 là execution contract. Các cue ENV triển khai bên trong TR cũ, không cộng hai transition ở cùng ranh giới. Giữ thoại hiện hành, pickup Leo chờ take, năm CK, BP-14/ZUP-01, character canon, ElevenLabs và Opening D approved. Mọi thử nghiệm opening là A/B riêng. §8.3–8.5 giữ bằng chứng lịch sử do Owner gửi; v2.15 chưa kiểm MP4/timeline/source trực tiếp, chưa render và chưa nghiệm thu. Tên job/asset mới là yêu cầu sản xuất, không phải file đã có.

> **Creative principle:** Make the comic feel alive, even when nothing is moving. Animate the storytelling, not just the pictures. Dynamic means contrast, discovery and rhythmic variation, not constant motion. Chọn trang comic, shot lẻ hoặc master + controlled edit theo mục đích của cut. Lượt thử mỹ thuật mới theo [ZUP-01](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md) và vai trò reference. Master đã duyệt giữ bố cục, ánh sáng và continuity từng cảnh. Prompt và ghi chú render của các revision cũ dưới đây là lịch sử dựng.

---

## 1. Quy ước Comic-first & chống Split-Attention (`BP-20`, `D-207`)

### 1.1. Đơn vị sản xuất

| Đơn vị | Định nghĩa | Ví dụ |
|---|---|---|
| `Generation Output` | Một ảnh nguồn cần tạo bằng ImageGen. | `MF-04` là một trang truyện. |
| `Narrative Frame` | Một hình hoặc panel có nhiệm vụ kể chuyện. | Hai panel trong `MF-04` có thể là hai narrative frame. |
| `Screen State` | Trạng thái thực tế trên timeline: ảnh, crop, split, hold, overlay hoặc tổ hợp các thành phần. | `SS-03C` hiển thị lịch dời hẹn trên split-screen. |
| `Selective Asset` | Thành phần cần điều khiển độc lập, chỉ tạo khi có mục đích cụ thể. | Biển thông báo đóng cửa, lịch, bong bóng thoại. |

**Thứ tự thiết kế:** Đạo diễn cut và ghi đủ artwork, pose và năng lực kỹ thuật theo CH-7 trước khi đối chiếu kho. Dự toán sản xuất sau khi chốt ý đồ.

Timeline 1920×1080 là chuẩn **đầu ra video**, không phải cam kết rằng công cụ tạo ảnh có thể xuất đúng độ phân giải này. Gen ở độ phân giải thực tế cao nhất phù hợp, kiểm tra crop và resample trước khi nhập timeline.

### 1.2. Phương thức tạo hình

| Dạng kể chuyện | Output | Khi sử dụng |
|---|---|---|
| `Khung truyện tĩnh` | `NEUTRAL` — nguyên cảnh kể chuyện, không bake thoại/UI/FX cần timing. | Đối thoại, phản ứng, thiết lập, kết thúc. |
| `Panel tuần tự` | `COMIC_PAGE` — nhiều panel cố định có thứ tự đọc rõ. | Đối lập kỳ vọng/thực tế, montage, khám phá. |
| `Motion comic biểu cảm` | Frame hoặc page + hiệu ứng dựng có chọn lọc. | Cú sốc, khoảng lặng hài, thay đổi tâm trạng. |
| `Chuyển động lớp chọn lọc` | Asset rời khi cần điều khiển độc lập. | Chỉ khi một vật thể, pose hoặc lớp che khuất cần chuyển động thực sự. |

**Quyết định production:** `COMIC_PAGE` là trang truyện có nhiều góc máy; `ACTING_SHEET` là lưới các trạng thái cùng máy quay (không phải trang truyện); `HERO_PLATE` là hình đơn ở kích thước sử dụng lớn; `CONTROLLED_EDIT` là chỉnh cục bộ từ anchor đã duyệt. Một tên PNG trong manifest là output logic, không mặc định một lượt gen. Chọn nhóm cụ thể ở §6.2c, tách panel rồi QC ở đúng kích thước xuất. Không bắt buộc tái sử dụng hoặc gom ảnh nếu làm giảm chất lượng.

Các tên trên mô tả cách kể trên màn hình. Approach A/B/C ở §6.2 mô tả cấu tạo artwork. Chọn cả hai theo nhiệm vụ của cut, không dùng skeletal animation. Không đánh đồng chất lượng với số lượng effect hoặc layer.

### 1.3. Phân biệt hình được gen và hiệu ứng được dựng

- `NEUTRAL`: không gen cứng speech bubble, subtitle, timer, clock, calendar, target phrase, chữ SFX, panel border hoặc effect cần xuất hiện đúng thời điểm.
- `COMIC_PAGE`: cho phép viền panel, bố cục chéo, halftone và màu cảm xúc cố định nếu là một phần của dụng ý nghệ thuật. Không áp lại cùng loại chia ô lên trang đã chia ô. Không bake thoại, UI thời gian, learning target hay timer.
- Chữ thuộc đạo cụ có ảnh hưởng trực tiếp đến việc hiểu chuyện (ví dụ biển gallery đóng cửa) ưu tiên dựng vector đúng phối cảnh. Không phụ thuộc vào chữ AI tự sinh để truyền tải thông tin quan trọng.
- `MasterFrameMotionLayer` chỉ dùng motion/crop của toàn ảnh khi phù hợp; không coi đó là chuyển động giải phẫu, lip-sync hoặc diễn xuất cơ thể thực sự.
- Dùng API và preset hiện có của `vidkit.comic`. Nếu thiếu kỹ thuật cần cho một cut, ghi bằng chứng và phương án thực hiện để giữ được hành động và phản ứng.

### 1.4. Chống Split-Attention

Giữ `LINT-COMIC-SPLIT-ATTENTION`: mọi `ImpactFrameLayer`, `SpeedLinesLayer`, `ComicSfxTextLayer` phải kết thúc trước hoặc nằm ngoài khoảng phát âm các cụm `CK-01..CK-05`.

- `CK-01`: I ended up...
- `CK-02`: It was pretty chill.
- `CK-03`: Something came up.
- `CK-04`: Can we take a rain check?
- `CK-05`: Let's play it by ear.

Hình và âm vẫn có thể bổ trợ nhau: một biểu cảm tĩnh, trạng thái đạo cụ hoặc lịch hẹn đơn giản được giữ trong lúc nghe nếu có tác dụng làm rõ nghĩa. Tránh đồng thời thay bố cục, phát SFX mạnh, hiện nhiều dòng chữ và phát âm cụm mục tiêu. Không cấm mọi chuyển động nhẹ hoặc hình ảnh có ý nghĩa trong lúc thoại.

**Nguồn timing.** Dùng take và timeline Final Pacing để rà thoại S04–S09. Các mốc đo ghi ở §8. Trước khi đổi cut hoặc FX, kiểm lại khoảng phát âm từng cụm học trên take thực tế.

---

### 1.5. Editing grammar — Cinematic Animated Graphic Novel

- Dựng từ sự thay đổi ý định, thông tin, cảm xúc và nhịp nhạc. Không mặc định mỗi câu thoại = một ảnh, hoặc mỗi cảnh = một hard cut/crossfade. Hard cut và khoảng tĩnh vẫn là công cụ chủ đạo khi cần hài, hụt hẫng, đọc mặt hoặc học.
- Chọn một chuyển động chính ở mỗi beat: panel intrusion/expansion/collapse, match on action, graphic match, eyeline reveal, foreground occlusion, rhythmic montage, parallax, ink matte, paper fold/page turn hoặc audio-led cut (J/L-cut). Không xếp nhiều FX chỉ để khoe kỹ thuật. Không generic whoosh trên mọi panel.
- Nhịp chuyển có attack → travel → settle; khung giữ đủ để đọc. Tốc độ khởi điểm: pop/reaction 4–8 frame; panel reveal 8–16 frame; chapter/occlusion 15–30 frame tại 30 fps, thử theo hành động thật. Các mốc không phải giới hạn hoặc quota. Không ép transition lên âm tiết CK.
- Kiểm đầu/giữa/cuối, không kéo méo mặt, crop mất tay, nhân bản nhân vật ngoài ý đồ hoặc lật trục. Giữ chữ trên mặt giấy/đạo cụ đúng phối cảnh. Không skeletal animation, không morph mặt, không mouth-flapping; không zoom lặp thay diễn xuất.
- Thiết kế trước khi xét kho. Tạo lại artwork, mask, matte hoặc source audio nếu chất lượng yêu cầu. Không lấy asset reuse/chi phí làm lý do đơn giản hóa. Mọi capability chưa kiểm chứng ghi rõ GAP, triển khai và test hoặc chọn giải pháp đạt cùng dụng ý.

### 1.6. Cinematic environment grammar — không dựng như slideshow

Phân loại rõ: `PANEL` (đổi bố cục truyện), `SHOT` (đổi điểm nhìn trong một không gian), `ENV` (đổi nơi chốn, thời gian hoặc từ thế giới truyện sang không gian học). Không lấy panel slide làm phương án mặc định cho ENV. ENV có đầu ra là **một chuỗi audiovisual có departure → passage/ellipsis → arrival/settle**, không chỉ là effect giữa hai ảnh. Một graphic match/hard cut có thể điện ảnh nếu staging và điểm nối đã được thiết kế; không bắt buộc thêm đoạn đi lại vào các cảnh đồng thời, gag hay ellipsis.

- Khóa world geography trước khi gen: vị trí cửa, trục nhìn, lối đi, hướng sáng, screen direction, điểm xuất phát/đích và vật che. Vẽ sơ đồ top-down đơn giản cho café và gallery–market. Nếu ref không đủ thì dựng/duyệt layout mới, không tự coi các ảnh gen rời là cùng một mặt bằng.
- Camera có mục tiêu và quỹ đạo: push/pull, lateral track hoặc đổi cỡ cảnh bằng shot chain có chung điểm neo. Digital crop chỉ dùng như reframe, không gọi là camera đi xuyên không gian. Với multiplane, near/mid/far di chuyển theo độ sâu, mask đúng occlusion, clean plate đủ vùng lộ; với cửa/vật che, chỉ đổi plate lúc vùng che đủ kín và giữ cùng hướng vận tốc trước/sau. Không morph kiến trúc, mặt hay tay, không trượt nguyên tấm hình giả walking.
- Khởi điểm thử cho shot 2.5D: trục x near 8–15% W, mid 3–7% W, far 1–3% W cho lateral track; push scale tương đối near 1.10–1.18, mid 1.04–1.08, far 1.01–1.04. Đây là thông số blocking, không phải preset. Cùng sign dịch chuyển theo camera, kiểm đường chân trời và overscan theo thực tế. Không đẩy layer tới mức lộ mép hoặc vỡ phối cảnh; cần shot mới khi đổi góc quá lớn.
- Timing camera có lead-in, travel, settle; ưu tiên nhịp phim và hành động, không speed ramp tùy tiện. Tách hold cuối thoại, phần chuyển động và khoảng nhận diện cảnh mới. Chuyển môi trường có thể dùng một shot dài hoặc montage ngắn, không đặt quota ảnh/giây.
- Sound perspective và nhạc là một phần của staging: J/L-cut, khoảng cách, lọc âm, vật liệu, room tone, musical phrase. Không thay bằng generic whoosh. Giữ speech/CK và learning windows, không skeletal animation.
- §5.8 ưu tiên cao hơn mọi fallback ENV cũ trong §5.2/5.7/6.2d. Fallback chỉ được giữ nếu một phương án cinematic khác đạt cùng dụng ý và được xem A/B; thiếu asset/capability không tự động cho phép trở về static jump.

## 2. Reference Pack & Continuity Lock (`BP-20`)

### 2.1. Reference đầu vào

| Ref / ID | Vai trò | Trạng thái sử dụng |
|---|---|---|
| `chr-01_gemma-dossier.jpg` | Khuôn mặt, tóc, tỷ lệ, fashion DNA của Gemma. | Dùng cùng dossier và outfit đính theo prompt. |
| `chr-02_cap-dossier.jpg` | Khuôn mặt, kính, tỷ lệ, fashion DNA của Cap. | Như trên. |
| `ref-09_corner-cafe-morning-open.jpg` | Canon quán café, vật liệu, màu, ánh sáng. | Kiểm tra góc nhìn. Nếu là ngoại cảnh, chỉ dùng cho nhận diện địa điểm; cần ảnh nội thất đã duyệt để khóa bố cục bàn. |
| `ENV-FRI-GEMMA` | Hành lang/căn hộ Gemma tối thứ Sáu. | Ref nội bộ đề xuất: lấy `MF-01` sau duyệt; sofa cùng căn hộ có thể là góc phòng khác. |
| `ENV-FRI-CAP` | Góc làm việc Cap tối thứ Sáu. | Ref nội bộ đề xuất: lấy `MF-02` sau duyệt. |
| `ENV-SAT-CAFE` | Bàn café, vị trí ngồi, cửa sổ, đạo cụ. | Lấy `MF-05` sau duyệt, dùng lại cho `MF-06`. |
| `ENV-SAT-MARKET` | Không gian, quầy hàng và palette chợ nghệ thuật. | Lấy `MF-08` sau duyệt cho `MF-09`. |

Các ID `ENV-*` là tên logic trong kế hoạch, không khẳng định file đã tồn tại. Đính kèm đúng ảnh canonical theo `.agents/rules/image-generation.md` trước từng lượt gen. Không gửi tất cả dossier một cách máy móc; ưu tiên ảnh nhận diện rõ người cần xuất hiện, model sheet đã được duyệt nếu có, sau đó ref continuity của shot liên quan.

### 2.2. Character canon & costume continuity

| Nhân vật | Canon cố định | Continuity theo thời điểm |
|---|---|---|
| Gemma | 23 tuổi, 164 cm, 7.25 đầu, mặt tim, mắt hạnh nhân, tóc tối có lọn hồng đặc trưng, Y2K Maximalist. | `FRI-OUT`: áo khoác tím, khuyên sao, túi holographic; chốt chi tiết từ MF-01. `FRI-HOME`: đồ ngủ tím, giữ kiểu tóc tiệc cầu kỳ để tạo visual gag. `SAT-OUT`: một bộ Y2K riêng cho thứ Bảy, chốt tại MF-05 và giữ qua MF-06..09. |
| Cap | 26 tuổi, 182 cm, 7.75 đầu, dáng cao thanh, tóc tối chải lệch, kính chữ nhật, Dark Academia. | `FRI-WORK`: áo tweed nâu, áo cổ lọ tối, chốt tại MF-02. `SAT-OUT`: outfit Dark Academia chốt tại MF-05; giữ nguyên qua MF-06..09. |

`SAT-OUT` là thiết kế cần Owner duyệt từ frame đầu của thứ Bảy; không tự coi một outfit mới là canon đã khóa. Không đổi khuôn mặt theo outfit. Chênh lệch 18 cm chỉ đối chiếu ở cùng mặt sàn/cùng độ sâu và tư thế phù hợp; không ép hình đứng và hình ngồi có độ cao pixel chênh đúng 18 cm.

### 2.3. Continuity manifest theo chuỗi

| Chuỗi | Khóa sau khi duyệt frame đầu | Trạng thái được phép thay đổi |
|---|---|---|
| `MF-01 → MF-03A` | Hallway, cửa, nguồn đèn, tóc, outfit, túi Gemma. | Điện thoại xuất hiện, nét mặt chuyển từ háo hức sang hụt hẫng rồi chấp nhận. |
| `MF-02 → MF-03B` | Desk, laptop, outfit, kính Cap, thời điểm chạng vạng. | Tư thế và biểu cảm mệt/áy náy. |
| `MF-01 → MF-04` | Nhận diện Gemma, kiểu tóc cầu kỳ. | Outfit chuyển sang đồ ngủ; thời gian chuyển từ chiều tối khô ráo sang đêm mưa; sofa là không gian khác trong căn hộ. |
| `MF-05 → MF-06` | Vị trí hai người, bàn ghế, hướng cửa sổ, cốc, bánh, outfit thứ Bảy. | Gemma xoay điện thoại mở checklist thứ Bảy về phía Cap. Cùng giao diện, thứ tự mục và vỏ máy qua quán, gallery và chợ. |
| `MF-05/06 → MF-07 → MF-08 → MF-09` | Outfit, tóc, kính, túi và đặc điểm khuôn mặt. | Đi từ café tới gallery rồi chợ; ánh sáng tiến triển hợp lý từ sáng sang trưa/chiều. Art print mua tại chợ xuất hiện dạng cuộn ở đoạn cuối; đạo cụ đã dùng có thể rời khỏi cảnh hợp lý. |
| `MF-10` | Gemma giữ nhận diện canonical. | Bối cảnh tình huống luyện tập mới, độc lập với timeline truyện; không bắt buộc giữ outfit thứ Bảy. |

Mỗi ảnh approved ghi lại ref IDs, tên output, revision, outfit ID, điểm continuity và phần crop có thể dùng. Dùng canonical ref làm nguồn nhận diện; không lấy liên tiếp ảnh mới gen làm chuẩn duy nhất gây drift.

---

## 3. Bản dựng và việc tiếp theo

- **Cả tập.** [Final Pacing Animatic 07:31.57](../owner-review/pacing-pass/pilot01-final-pacing-animatic.mp4) · [Timeline](en/timeline.final-pacing.json) · [Mốc QC](#83-bản-ráp-và-bằng-chứng). Opening D đã chốt, thoại S04–S09 và phần học đã ráp. QG-6 còn mở để kiểm trọn tập trên điện thoại.
- **Cảnh S06.** [MP4 thử trang 5 panel](../owner-review/pacing-pass/pilot01-s06-comic-page.mp4) · [Ảnh nguồn và chỉ đạo ráp](#kết-quả-tách-trang-owner-gửi). Đã có sheet Gemma và hai khung S06d, gồm [khung neo](../assets/images/final-pacing/art-06-02-exhibit-two-shot.png) và [Cap đáp “Deal.” đã duyệt hình](../assets/images/final-pacing/art-06-02-deal-two-shot.png). Kiểm nối hai khung trên timeline của cảnh. Cap ngước mắt lấy từ trang comic cho bản thử.
- **Cảnh S07.** [Trang comic 4 ô](../assets/images/final-pacing/art-07-01-page.png), 1148 × 1370. Đã có [ô bước tới](../assets/images/final-pacing/art-07-01-gallery-arrival.png), [pose khựng bước](../assets/images/final-pacing/VA-292_art-07-01-gallery-halt.png), [Gemma nhìn lại lịch](../assets/images/final-pacing/VA-293_art-07-01-gemma-checks-phone.png) và [Cap đổi hướng nhìn sang phải](../assets/images/final-pacing/VA-295_art-07-01-cap-across-street.png). Ghép chữ biển khi dựng để khán giả đọc trước khi Gemma nhìn lại điện thoại.
- **Cảnh S08a.** [Khung mở chợ từ bên kia đường đã duyệt](../assets/images/final-pacing/VA-296_art-08-01-market-across-street.png). Lấy khung này làm ref cho hướng qua đường, vị trí dãy quầy và ánh sáng.
- **Montage S08.** [Trang 3 ô đã ghép](../assets/images/final-pacing/VA-297_art-08-01-page.png) theo thứ tự cờ và đồ thủ công → [Gemma sáng mắt, mặt dây sao vàng](../assets/images/final-pacing/art-08-01-gemma-eyes-light-up.png) → [Cap tập trung vào quai cốc men xanh, pose đã duyệt](../assets/images/final-pacing/VA-298_art-08-01-cap-notices-pottery.png). Dùng chiếc cốc có quai tròn và họa tiết lá ở đây làm ref cho cảnh thử quai.
- **S08b — Thử quai cốc.** Owner đã duyệt [ô cận tay Cap giữ quai cốc](../assets/images/final-pacing/VA-299_art-08-02-mug-handle-insert.png), [khung đặt cốc](../assets/images/final-pacing/VA-300_art-08-02-mug-set-down.png) và [phản ứng Cap](../assets/images/final-pacing/VA-301_art-08-02-cap-mug-reaction.png). Giữ tỉ lệ ngang cho inset tay và kiểm tra độ nét của nguồn 385 × 191 px ở kích thước dựng. Canh Foley lúc cốc chạm gỗ, giữ câu trêu của Gemma rồi mới chuyển sang phản ứng Cap.
- **S08c — Quầy poster.** Owner đã duyệt [trang hai ô](../assets/images/final-pacing/VA-302_art-08-02-print-page.png) từ Gemma chỉ tấm in đến cận tranh thành phố bên kênh, cùng [khung sau khi mua](../assets/images/final-pacing/VA-303_art-08-02-print-acquired.png) dùng làm mốc nối cuộn giấy nâu sang S09.
- **S09 — Cất điện thoại và trở lại cuộc trò chuyện.** Ba ảnh chờ duyệt gồm [two-shot đi bộ](../owner-review/pacing-pass/VA-304_art-09-01-walking-checklist.png), [sheet cất máy ba ô](../owner-review/pacing-pass/art-09-01-pocket-action-sheet.png) và [two-shot sau khi cất máy](../owner-review/pacing-pass/VA-305_art-09-02-callback-anchor.png). Cuộn poster giữ bên tay trái, điện thoại cất vào túi quần phải. Ô đầu của sheet bắt đầu ngay ở miệng túi, dùng two-shot trước đó để thiết lập động tác. Canh tiếng vải qua ô giữa, giữ ô tay đã buông rồi mới trở về ánh mắt hai người.
- **S09 — Miếng hài cuối và khung kết.** Ba ảnh chờ duyệt gồm [cặp ô Gemma nảy ý đi ăn kem và Cap bắt bẻ](../owner-review/pacing-pass/art-09-02-ice-cream-and-brow.png), [cặp ô Gemma đáp và Cap nhượng bộ](../owner-review/pacing-pass/art-09-02-idea-and-payoff.png) và [khung rộng nhìn từ sau](../owner-review/pacing-pass/VA-306_art-09-02-rear-wide.png). Hai sheet cung cấp bốn trạng thái góc máy chung. Giữ bố cục đúng tỉ lệ khi tách ô, kiểm tra độ rõ của nét mặt ở kích thước sử dụng. Mở ra khung rộng sau câu cuối và giữ đủ lâu cho dư âm trước khi chuyển sang Notebook.
- **Đồng bộ mỹ thuật với BP-14.** [Gemma hạ điện thoại ở cửa](../owner-review/pacing-pass/VA-284_art-04-01-door-phone-down.png), [khung sofa tiếp nối](../owner-review/pacing-pass/VA-285_art-04-01-sofa-bun-match.png) và [Gemma xoay điện thoại ở quán](../owner-review/pacing-pass/VA-286_art-06-01-phone-turn.png) đã được đưa vào [timeline Final Pacing](en/timeline.final-pacing.json) sau lượt duyệt video thử. S04 chuyển từ hụt hẫng sang tận hưởng. S06 nối khung xoay điện thoại với trang comic và checklist đã có.
- **Bản thử có tiếng.** [S04 — match cut, 5,47 giây](../owner-review/pacing-pass/pilot01-s04-match-cut-test.mp4) đặt FP01 sau cú cắt và dẫn mưa vào cùng cảnh sofa. [S06 — checklist và deadpan, 22,43 giây](../owner-review/pacing-pass/pilot01-s06-checklist-timing-test.mp4) dùng FP15–21, ambience quán, khung mở và cận Cap mới cùng inset checklist của bản thử trước.
- **Bản ráp nối cảnh.** [S04 đến đầu S07, bản đối chiếu](../owner-review/pacing-pass/pilot01-s04-s07-integration.mp4) đặt hai đoạn thử trong ngữ cảnh và nối qua khung bước tới gallery. [Bản sửa S04–S05, 34,13 giây](../owner-review/pacing-pass/pilot01-s04-s05-night-to-morning.mp4) dùng timeline Final Pacing đã gọn thoại, có khoảng lặng khi mưa tắt rồi mới mở mặt tiền sáng thứ Bảy. Kiểm hình và tiếng ở 720p30. Leo giữ vị trí ở cửa, [take Archel đã nhận](en/05b_VOICE_PRODUCTION.md#s05a--pickup-leo-ở-cửa-quán).
- **Việc tiếp theo v2.15.** Lấy candidate slow-holds ở §8.5 làm baseline đối chiếu; xác minh file/take/manifest thực tế. Ưu tiên ENV-TR-04/05/06/07/08 theo §5.8, dựng cả chuỗi và âm thanh; giữ các TR/MUS cũ không bị thay thế. Cập nhật Audio Design, asset register, timeline; không coi mô tả v2.15 là render. Opening A/B riêng; QG-6 giữ mở.
- **Nguồn dùng khi dựng.** [Asset register](../asset-register-long-en.md) · [Audio Design](06b_AUDIO_DESIGN.md) · [Voice Production](en/05b_VOICE_PRODUCTION.md) · [Dữ liệu học dùng chung](../episode-learning.json).

## 4. Các phần học và kết tập

- **Episode Opening · TPL-01.** Giữ nhận diện The Corner Stories và thẻ tập. Đặt ở điểm ngắt tự nhiên, tránh chen vào cú ping hoặc nhịp phản ứng.
- **Notebook · TPL-02.** Giữ nền scrapbook và Polaroid. Hiện ngữ cảnh, cụm, nghĩa và ví dụ theo thứ tự. Giữ chữ lớn và đủ vùng để đọc, nghĩa của *rain check* dùng “Can we do this another time?”.
- **Listen Again · TPL-03.** Nghe sạch đủ năm mục trước lượt có transcript. Transcript khớp đúng take trong truyện và nhấn cụm có ích.
- **Comic Recall · TPL-04.** Câu hỏi → thời gian tự nhớ → reveal. Hình gợi ngữ cảnh, tránh lộ đáp án trước cue.
- **Your Turn · TPL-05.** Giữ POV Gemma, giấy co theo label và đáp mẫu. Nhãn và lời đáp nằm một cụm, không gán lời đáp cho Gemma. Giữ hai dòng “I'd love to, but something came up.” / “Can I take a rain check?”.
- **Summary · TPL-06.** Giữ trang tổng kết ổn định, đủ năm cụm và nghĩa, chữ đọc được trên điện thoại.
- **Closure và End Screen · TPL-07/08.** Mở lời chào ấm bằng MF-11. Candidate v2.24 thêm cú bật dậy của Gemma và một lời nhắc Notebook sau cửa sổ học; TPL-08 tiếp nối bằng bìa thật. Giữ khu vực phải cho YouTube End Screen và kiểm vị trí trong Studio khi chuẩn bị phát hành.
- **Booklet và Passive Listening.** Cùng dùng nguồn dữ liệu bài học. Passive Listening giữ cảnh café ổn định, chọn sprite theo vai nghe/nói, đúng eyeline và biểu cảm.

## 5. Director’s Beat Sheet — Motion Comic

### 5.0. General — Định hướng chung

Phần này triển khai [CH-7 · Quy tắc đạo diễn cảnh truyện](../../../Channel/README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện). Khi bổ sung cut truyện, ghi theo đầu mục tại đây, nối cue theo mã cut sang [Audio Design](06b_AUDIO_DESIGN.md) và thử bằng animatic có tiếng trước khi chốt tranh mới. Opening đã duyệt là mốc đối chiếu trên [MP4 và QC](../owner-review/opening-directors-cut/QC.md).

- **Trải nghiệm người xem** — Kể một chuyện nhỏ về hai người học cách xoay xở khi kế hoạch thay đổi. Tối thứ Sáu, Gemma đang háo hức thì hụt hẫng vì lỡ hẹn. Cap áy náy và chủ động đề nghị giờ khác. Sáng thứ Bảy, lúc gallery đóng cửa, cả hai đã sẵn sàng thử một điều ngoài dự tính.
- **Diễn xuất và điểm nhìn** — Chọn khung theo điều nhân vật vừa biết hoặc đang chờ người kia trả lời. Gemma biểu lộ cảm xúc nhanh, Cap điềm hơn và thường phản ứng bằng ánh mắt hoặc giọng. Giữ mắt và đạo cụ trong khung khi chúng giải thích phản ứng. Trong cuộc gọi, hướng nhìn của cả hai về điện thoại đủ để nối hai không gian.
- **Ngôn ngữ comic** — Dùng khung rộng khi cần thiết lập quan hệ hoặc không gian. Cắt gần vào tay, mắt hay vật thể khi chi tiết đó đổi cách người xem hiểu cảnh. Inset dùng khi sự chú ý bị kéo sang một chi tiết mới. Split dùng khi cần đọc hai phản ứng cùng lúc. Giữ khung sau khi bố cục đã làm rõ điều người xem cần thấy.
- **Nhịp và âm thanh** — Lấy thoại thật làm mốc, rồi chừa chỗ để nghe tiếng động, đọc phản ứng và hiểu chuyển cảnh. Bước chân, ping và tiếng gõ dừng giúp kể chuyện ngay cả trước khi nhân vật lên tiếng. Để thoại nổi ở lời xin lỗi, câu dời hẹn và câu đáp. Thử khoảng lặng trên bản ráp có tiếng. Độ dài opening theo nhịp diễn.
- **Mức độ trình bày theo phần** — Trong Story Experience, hình và tiếng phối hợp để dẫn điểm nhìn. Learning Notebook cho người xem đủ thời gian đọc cụm và nghĩa. Passive Listening giữ bố cục ổn định và dùng diễn xuất để phân biệt người nói với người nghe. Xem §5.3 khi ráp ba phần.
- **Ảnh nguồn và cổng duyệt** — Chốt góc máy, diễn xuất và artwork cần thiết trước khi so kho. Kiểm crop và panel trên màn hình điện thoại, nơi nét mắt và chi tiết như máy hoặc biển dễ mất nhất. Opening đã được Owner chốt. Phần `S04–S09` theo CH-7 ở §5.2 là bản thiết kế để đưa vào animatic có tiếng.

[Chỉ đạo chuyển động và audit Vidkit theo shot](../owner-review/opening-directors-cut/motion-direction.md) áp dụng cho bản thử 45.385 s. Mục “Nâng cấp bản sản xuất sau B” ghi các lớp hạt, ánh sáng cục bộ, comic FX, camera và SFX đã đưa vào timeline. Các mốc kể dưới đây giữ làm tài liệu dựng gốc.

### 5.1. Opening Director’s Cut — `S00–S03`

Bản opening đi từ Gemma chuẩn bị cho buổi tối đến khi cô dịu lại và đồng ý hẹn sáng hôm sau. Các mốc trong yêu cầu theo shot là mốc tham chiếu từ brief. Xem [QC bản đã chốt](../owner-review/opening-directors-cut/QC.md), [chỉ đạo và triển khai theo shot](../owner-review/opening-directors-cut/motion-direction.md) và [cue âm thanh](06b_AUDIO_DESIGN.md) để đối chiếu bản xuất thực tế.

#### Gemma’s Friday Evening

Chiều thứ Sáu → thử đồ → phụ kiện → xịt nước hoa → gương → đồng hồ → ping. Mỗi cut bám sự thay đổi của Gemma từ háo hức đến bất ngờ. Giữ viền giấy, nét mực ZUP-01, cùng căn hộ và dấu sao ở má phải giải phẫu. Thoại, nhạc và Foley theo Opening D. [Ảnh tham chiếu bố cục](../owner-review/opening-directors-cut/references/) · [Prompt và ảnh nguồn opening](../owner-review/opening-directors-cut/image-prompts.md)

#### Gemma chuẩn bị · Opening bản D

Các mốc tính từ đầu MP4. Bản D dài 45,42 s, 960×540, 30 fps, mã băm rút gọn `82c7e028a68a`.  [Xem opening bản D](../owner-review/dynamic-motion-comic/preparation/opening-preparation-d.mp4) · [Timeline đã dựng](../owner-review/dynamic-motion-comic/preparation/timeline.json)

##### Thử đồ · 04,50–10,47 s

- **04,50 s.** Khung lớn giữ tay cầm món đồ và mặt đang phân vân của Gemma.
- **06,15 s.** Ô quăng áo chen vào từ phải. Đường viền xiên đi phía trên đầu Gemma. Ở ô còn lại, panel mới chỉ chồng lên vùng áo và nền.
- **07,80 s.** Hai lựa chọn trước thu về trái. Mắt và miệng vẫn đọc được trong cả hai ô. Áo tím chiếm ô lớn bên phải cùng nét vui của Gemma.

##### Phụ kiện · 10,47–16,27 s

- **10,47 s.** Cận kính cho thấy tay và gọng kính. Đáy khung dừng trên mắt để người xem đọc đây là insert đạo cụ.
- **11,77 s.** Ô má sao chen từ phải vào vùng đạo cụ. Giữ mắt, ngôi sao và miệng trong cùng ô.
- **13,17 s.** Son mở ô dưới trái. Má sao giữ ô cao độc lập ở phải.
- **14,37 s.** Má sao chuyển về ô trên phải, dây túi mở bên dưới. Giữ khe giấy giữa hai ô, kể cả lúc ô dây túi đang trượt vào.

##### Nước hoa và gương · 16,27–26,47 s

- **16,27–17,97 s.** Khung xịt đầu dẫn sang hai ô trước và sau lần xịt thứ hai. Ô bất ngờ lớn hơn, giữ mắt, miệng và chai nước hoa trong vùng đọc rõ.
- **17,97–19,27 s.** Giữ hai ô đứng yên qua khoảng im để đọc phản ứng.
- **19,27–22,97 s.** Reset sang cận tiếng cười. Hạ vùng crop để giữ hàm và cằm.
- **22,97–26,47 s.** Mở khung rộng trước gương, dành chỗ cho tay và hình phản chiếu.

##### Đồng hồ, ping và sang Cap · 26,47–36,73 s

- **26,47–29,32 s.** Giữ nguyên khung xem đồng hồ đến cuối câu, với mặt Gemma và cổ tay cùng trong khung.
- **29,32 s.** Giữ Ready bên trái. Ô điện thoại chen qua vùng đạo cụ phía phải, bên ngoài mặt Gemma. Chữ “PING!” hiện ngắn trong ô điện thoại.
- **29,68 s.** Thêm ô mặt dưới phải, chừa khoảng cho mắt và cằm. Thoại “Huh? A text?” vào khoảng 29,82 s. Ô này còn dùng biểu cảm tạm, chờ pose tò mò đúng khoảnh khắc.
- **31,96 s.** Tiếng bàn phím dẫn sang khung Cap và laptop. Cắt sạch trang Gemma, nền giấy chỉ còn ở viền ngoài.

**Cách kiểm khi dựng lại.** Xem panel ở frame bắt đầu, giữa và sau khi vào. Viền và ô chen đi qua nền, vùng áo hoặc đạo cụ. Khung cần đọc diễn xuất giữ trọn vùng mắt đến cằm. Insert dành cho kính hoặc bàn tay crop dứt khoát vào vật thể.

#### Trang truyện phố đến căn hộ v2.20

00:00 mở toàn khung phố, đủ thời gian nhận ra khu phố. 00:01,52 mặt tiền chen vào từ phải và lớn lên trong 0,30 s. Góc phố cũ còn thấy ở trái để hai khung đọc như cùng một địa điểm. 00:03,00 mặt tiền thành khung chính. 00:03,18 cận cửa sổ đèn ấm chèn trên phải và dừng ở đó. 00:04,65 mở ô cận bước chân bên dưới, giữ cửa sổ ở trên. Tiếng bước chân và chữ “tap” nhỏ cùng vào khoảng 00:04,91 khi ô đã mở. 00:06,00 reset sang toàn khung Gemma bước ra. Viền giấy nhất quán qua các trạng thái.

Dùng chuyển động khung để đi từ **địa điểm → căn phòng → hành động → nhân vật**. Giữ thông tin ở ô cũ trong lúc ô mới xuất hiện. Dùng cận cửa sổ trích từ plate mặt tiền để khớp địa lý, hướng sáng và nét vẽ. Nhịp, SFX còn lại và take thoại giữ theo v2.19. [Animatic v2.20](../owner-review/dynamic-motion-comic/preparation/hook-v220-animatic.mp4) · [Timeline](../owner-review/dynamic-motion-comic/preparation/timeline.hook-v220.json).

#### Căn hộ và bước chân v2.19

**Trang mở 00:00–00:07,30.** Phố chiều 00:00–00:03,00 để định vị khu phố. Từ 00:03,00, giữ nguyên mặt tiền và dẫn mắt lên cửa sổ ấm của Gemma. Sau 1,65 s, mở ô cận bước chân ở góc dưới phải, trên phần tường trống dưới cửa sổ. Mép ô đi vào trong 0,25 s; tiếng bước chân khớp lúc ô ổn định khoảng 00:04,90. Giữ ô đến 00:06,00 rồi reset sang Gemma bước ra khỏi phòng tắm, cùng quần tím sao kem và sàn gỗ. Viền giấy giữ vị trí qua các trang. Hình tĩnh đặt đúng lúc gót chạm sàn, với Foley dẫn vào không gian bên trong.

[Plate mặt ngoài căn hộ](../assets/images/opening-hook/VA-753_HOOK-00_apartment-exterior.png) · [Plate bước chân](../assets/images/opening-hook/VA-754_HOOK-00_bathroom-footstep.png) · [Animatic v2.19](../owner-review/dynamic-motion-comic/preparation/hook-v219-animatic.mp4) · [Timeline v2.19](../owner-review/dynamic-motion-comic/preparation/timeline.hook-v219.json).

Các mốc v2.18 phía dưới dùng làm bảng so sánh. V2.19 dời phần sau phòng tắm 3,30 s và giữ khoảng cách giữa các cue. H01 có chỗ từ 00:07,85; H02 từ 00:12,45. Mốc ping 00:28,90. Hai pickup vẫn đang chờ giọng Jessica; các take đã có giữ nguyên.

#### Hook mở đầu v2.18

**Đối chiếu bản full VP-030 và Opening D.** Từ 06,15 đến 16,27 s, các ô áo, kính, má sao, son và dây túi lần lượt vào hoặc đổi kích thước. Mắt phải tìm điểm nhìn mới nhiều lần trong khi “Okay, weekend. Let’s do this.” và “Oh, that’s so me.” chỉ truyền năng lượng. Đến ping khoảng 29,32 s mới có biến cố. Regenerate hình từ lúc vào căn hộ ở 04,0 s đến lúc bàn giao sang Cap. Dùng Opening D để so nét mực, viền và nhịp trước/sau.

**Lệch mỹ thuật ở source 00:04–00:31.** Khi so với BP-14, các cận phụ kiện và nước hoa có mảng sáng phẳng và viền tối đều hơn, nhất là ở da, tóc và tay. Khung gương và xem giờ có bóng và chất liệu khác nhóm cận, nên khi ghép lại nhìn như hai cách render. Đây là lỗi của các plate nguồn và là lý do regenerate cả đoạn. Opening D chỉ cung cấp sơ đồ phòng, trục nhìn và mốc diễn xuất. BP-14 quyết định nét mực, hạt giấy và ánh sáng.

**Câu hỏi của hook:** Gemma đang háo hức đi gặp Cap. Buổi tối có diễn ra như cô tưởng? Nêu cuộc hẹn trong lượt thoại đầu. Cho tính cách hiện ra qua một lựa chọn áo và một miếng hài. Đưa ping lên khoảng 25,6 s để khán giả có thời gian đọc phản ứng. Bảng dưới là mốc thử, khóa lại sau animatic có tiếng.

| Nhịp thử | Điểm nhìn và hành động | Thoại thử và khoảng giữ |
|---|---|---|
| 04,0–08,8 · HOOK-01 | Một khung căn hộ. Gemma bước đến giá đồ, giữ tay trên móc. Gương, cửa sổ và điện thoại được thiết lập cùng một trục. | Pickup H01 “I’m meeting Cap tonight. For once, I’m going to be early.” thay câu “Okay, weekend. Let’s do this.” Giữ mặt sau chữ “early”, nhạc nằm dưới giọng. |
| 08,8–13,6 · HOOK-02 | Cùng góc medium. Gemma cân nhắc áo nhạt, hạ xuống rồi mắt bắt được áo tím. Giữ nét vui sau khi thấy áo. | Pickup H02 “Too much?” rồi để cô cân nhắc. Thử take “Oh, that’s so me.” trên nét mặt mới. Dùng một tiếng vải. |
| 13,6–18,5 · HOOK-03 | Hai lần xịt từ một trục máy. Giữ vị trí mặt và chai, phản ứng lần hai bằng mắt và vai. Kính, sao, son và dây túi đi vào như chi tiết trang phục/bối cảnh. | Hai SFX xịt có cường độ khác nhau. Hạ nhạc sau cú hai, giữ phản ứng khoảng 0,8–1,2 s trước “Okay, that’s enough.” nếu take cũ hợp. |
| 18,5–25,6 · HOOK-04 | Khung gương thấy người và túi. Đổi sang medium có cổ tay và mặt khi cô sắp xem giờ. Giữ rõ cùng một vị trí trong phòng. | Giữ “Five fifty-five! Ready to go—”. Khóa ping theo điểm ngắt thật của take và nhịp người xem đã thấy giờ. |
| 25,6–31,96 · HOOK-05 | Giữ Gemma làm khung chính. Chèn một ô điện thoại vào vùng áo/nền trống. Mắt nhìn sang điện thoại rồi giữ nét tò mò. Reset sạch khi sang Cap. | Một ping ngắt nhạc. Dành khoảng 0,7–1,0 s cho Gemma nhận tin trước “Huh? A text?”. Giữ phản ứng đọc được ít nhất khoảng 1,5 s. Tiếng bàn phím dẫn sang Cap. |

H01 và H02 là hai pickup đề xuất dùng Jessica hiện hành. H01 diễn háo hức, tự trêu nhẹ ở “for once”. H02 ngắn như tự hỏi trong gương. Giao hai file riêng OPEN_GEMMA_H01_meeting-cap.mp3 và OPEN_GEMMA_H02_too-much.mp3 khi thu. Giữ giọng, take cuộc gọi và lời Cap. Thử các take cũ trên nhịp mới trước khi quyết định thu lại. Canh khoảng im từ âm tiết cuối thực tế. Giữ nguyên bản full v2.17 làm mốc xem.

**Brief regenerate.** Giao nguồn vào thư mục Pilot assets/images/opening-hook. Trong test lịch sử, các job dùng [BP-14 rooftop](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) trước tiên và chỉ định đây là chuẩn render. Đính [Gemma Friday outfit](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-out.jpg) và [profile](../../../Channel/characters/gemma/profile.json) cho tỷ lệ, nhận diện, sao ở má phải giải phẫu và phục trang. Nếu cần giữ bố cục phòng, dùng [frame căn hộ](../owner-review/opening-directors-cut/image-prompts.md) để đọc vị trí gương, giá áo, cửa sổ và đạo cụ. Không nạp frame Opening D làm style reference. Bắt đầu bằng HOOK-01 làm master nội thất mới. Khi nó khớp BP-14, đính cả BP-14 và master đó ở HOOK-02–05 để các shot wide, cận và insert có cùng cách vẽ và ánh sáng.

**Khối tiếng Anh cho cả batch.** Chép [Primary Art Direction](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#20-primary-art-direction--vibrant-cinematic-urban-pop), rồi thêm đoạn sau trước chỉ dẫn từng shot.

> BP-14 is the primary rendering reference. Match its organic variation in ink weight, deep charcoal hair and shadow masses, selective cross-hatching and integrated paper grain. Render skin matte with believable warm and cool planes. Give fleece, denim, glass and metal distinct ink and highlight treatment. In Gemma’s apartment, use motivated amber practical light and a cooler window fill with clear shadow direction. Apply the same treatment to establishing shots, hands, accessories and close-ups. Use older opening frames only for object placement and staging. Preserve Gemma’s canonical mature face and proportions. Avoid flat cel shading, uniform dark contours, candy saturation and glossy skin. Keep lettering and interface elements editable.

So plate thô cạnh BP-14 và HOOK-01 ở cùng cỡ xuất và cỡ điện thoại. Kiểm riêng nét mắt và tay, khối tóc, sợi vải, hạt giấy và hướng bóng. So cả mạch wide → cận → về wide; nếu lệch cách render ở một plate, regenerate plate đó trước khi crop, grade hoặc thêm FX.

| File đích | Đoạn tiếng Anh nối sau khối mỹ thuật |
|---|---|
| VA-723_HOOK-01_apartment-intent.png · plate 16:9 | “Use the approved Friday apartment geography. Eye-level medium-wide. Gemma has just reached the clothing rail and rests one hand on a hanger, visibly looking forward to seeing a friend. The mirror, warm lamp, cool window and phone sit in readable positions. Keep her eyes and mouth unobstructed.” |
| VA-724_HOOK-02_outfit-choice.png · matched sheet hai trạng thái | “Keep the same lens, head scale, clothes rail, room and lighting in two medium frames. First Gemma considers a pale outfit. Then she lowers it and notices the purple varsity jacket. Let eyes, shoulders and hands carry the change. Leave clean gutters for crop.” |
| VA-725_HOOK-03_perfume-acting.png · matched sheet ba trạng thái | “Deliver matched medium frames of Gemma preparing to press the atomizer, briefly startled after the second spray, then quietly amused. Match bottle grip, character scale and background. Leave a clear area in front of the nozzle for a separate mist layer. Keep the hands and face legible.” |
| VA-726_HOOK-04_ready-mirror.png và VA-727_HOOK-04_ready-watch.png | “Deliver a full-length mirror plate and a medium shot with both wrist and eyes visible. Lock Friday costume, bag, phone geography and light direction. Show quiet confidence followed by a deliberate glance at the watch. Mirror reflection matches her stance and proportions.” |
| VA-728_HOOK-05_phone-reaction.png và VA-729_HOOK-05_phone-insert.png | “Match the approved ready-watch lens. Two acting states from anticipatory smile to curious attention, with the same phone and hand grip. Reserve negative space beside her shoulder for an insert. For the separate hand-and-phone close-up, supply a blank editable screen without lettering or baked reaction marks.” |

**HOOK-01 · Candidate chờ xem.** [Gemma tới giá áo](../assets/images/opening-hook/VA-723_HOOK-01_apartment-intent.png), 1672 × 941. Built-in ImageGen với BP-14 và Gemma Friday, theo brief trên. Controlled edit giữ bố cục và ánh sáng, đặt sao ở má phải giải phẫu và chuyển tay sang móc áo sáng màu để dành khoảnh khắc chọn áo tím cho HOOK-02. Cần đối chiếu độ ấm trên da với BP-14 trước khi dùng làm master của các plate kế tiếp.

**Bản ráp v2.18 · VP-031.** 45,40 s, 720p30, từ phố đến hết lượt dời hẹn. [Xem animatic có tiếng](../owner-review/dynamic-motion-comic/preparation/hook-v218-animatic.mp4) · [Timeline](../owner-review/dynamic-motion-comic/preparation/timeline.hook-v218.json) · [Project](en/produce/VP-031_hook-v218/project.json). 04,00 s thiết lập Gemma, 08,80–13,60 s cân nhắc/chọn áo, 13,60–19,90 s nước hoa gồm hai cú xịt và khoảng hold 1,50 s, 19,90–25,60 s gương và đồng hồ. Ping ở 25,60 s, có một inset cạnh Gemma. Cô đọc tin từ 27,20 s; Cap vẫn vào khung ở 31,96 s. Mốc gương dời theo độ dài thật của take cười. Art đã ghép để xem nhịp và độ rõ. Hai crop phản ứng điện thoại khoảng 830 × 467, cần so lại ở cỡ đích trước khi khóa bản full.

**Hai pickup dự thảo · Jessica.** H01 04,55–08,05 s, vui và tự trêu nhẹ ở “for once”. H02 09,15–10,50 s, ngắn và nhỏ như tự hỏi mình. Hai cue chỉ xuất hiện dưới dạng phụ đề đánh dấu pending trong bản xem. Toàn bộ lời có tiếng dùng take đã có; giữ nguyên các câu và take cuộc gọi.

**Kiểm hook.** Xem từ 00:00 qua câu đầu Cap ở 1× trên điện thoại. Sau lượt đầu, người xem kể lại được Gemma định gặp ai, điều gì ngắt kế hoạch và cô phản ứng thế nào. Nghe riêng để kiểm động cơ và ping, xem hình riêng để kiểm tay, hướng mắt và panel. Có đủ source candidate HOOK-01–05. Hai take thử đang chờ thu. Đoạn ánh sáng đêm sang sáng v2.17 giữ làm mốc đối chiếu độc lập.



#### Cap dời hẹn và Gemma phản ứng

Hai đầu mục đồng hồ và ping dưới đây lưu ghi chú nhịp gốc cho phần đồng hồ và ping. Khi ráp, `S00B` và `S01` ở trên đảm nhận hai nhịp này, mỗi take chỉ dùng một lần. Tiếp tục từ `S02` đến hết `S03`.

##### `S01a` · `B01` · Gemma sẵn sàng

- **Ý đồ** — Thiết lập điều cô mong chờ
- **Diễn xuất** — Tay nâng cổ tay, vai và nụ cười mở. Giữ năng lượng nhanh nhẹn của Gemma.
- **Hình nguồn** — `MF-01`, khung hoàn chỉnh
- **Bố cục và điểm nhìn** — Khung rộng đủ tay, mặt và túi. Cổ tay dẫn mắt lên mặt.
- **Dựng và hiệu ứng** — Vào thẳng khung đã bố cục, giữ tĩnh lúc đọc giờ.
- **Thoại và điểm đồng bộ** — `T01a` “Five fifty-five! Ready to go—”
- **Âm thanh** — Bước chân `SFX-01` ngắn ở đầu, nhạc ấm `BGM-01` ra trước ping.
- **Khoảng giữ hình hoặc khoảng lặng** — Để chữ “go” dứt hoặc ngắt tự nhiên theo take.
- **Lý do chuyển cảnh** — Âm điện thoại cắt ngang đà của Gemma.

##### `S01b` · ping → Gemma nhìn máy

- **Ý đồ** — Chuyển sự chú ý từ kế hoạch sang tin nhắn
- **Diễn xuất** — `MF-01B` còn cười, dùng cho tò mò lúc vừa nhận tin.
- **Hình nguồn** — `MF-01` → `MF-01B`, thử inset điện thoại
- **Bố cục và điểm nhìn** — Reveal inset ở vùng phải, giữ tay cầm máy **và** mắt Gemma. Khung cũ đứng yên làm nền.
- **Dựng và hiệu ứng** — `comic-panel: inset`; vào trên transient ping. Chốt vị trí trước thoại. Nếu inset làm nhỏ mặt hoặc che cử chỉ, cắt thẳng sang medium `MF-01B`.
- **Thoại và điểm đồng bộ** — `T01b` “Huh? A text?” sau xung ping chính.
- **Âm thanh** — `SFX-02` chỉ một lần, hạ đuôi trước giọng. Nhạc đã rút.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử chừa khoảng nghe **0.2–0.4 s** nếu take cho phép.
- **Lý do chuyển cảnh** — Chuyển từ thứ Gemma nhìn thấy sang nguyên nhân khán giả sắp biết.

##### `S02` · Cap và lỗi laptop

- **Ý đồ** — Cho thấy lỗi công việc trước khi Cap giải thích
- **Diễn xuất** — Vai co, tay lên trán, mắt ở laptop. Cap đang mắc việc, không lạnh nhạt.
- **Hình nguồn** — `MF-02`, hai cỡ khung theo điểm nhìn
- **Bố cục và điểm nhìn** — Crop vừa giữ laptop đỏ và tay đang dở việc. Mở sang khung rộng thấy cả tư thế Cap nếu insert đủ nét.
- **Dựng và hiệu ứng** — Hai panel/cỡ cảnh kế tiếp, không push-in xuyên thoại. Màu đỏ đã có trong hình là điểm nhấn.
- **Thoại và điểm đồng bộ** — Để thấy lỗi trước khi vào “Hey Gemma…” (`T02`, Cap). Giữ laptop trong câu “something came up at work”.
- **Âm thanh** — Gõ phím `SFX-03` dẫn vào shot; rút khi lộ lỗi, trước CK-03.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.3–0.6 s** nhìn lỗi sau nhịp gõ cuối.
- **Lý do chuyển cảnh** — Từ rắc rối công việc sang việc Cap chủ động xin dời hẹn.

##### `S03a` · Cap đề nghị đổi lịch

- **Ý đồ** — Hiểu rằng Cap vẫn muốn gặp Gemma
- **Diễn xuất** — Cap mệt và áy náy; nét dịu đến từ giọng khi đưa ra giờ mới.
- **Hình nguồn** — `MF-03B`, khung hoàn chỉnh
- **Bố cục và điểm nhìn** — Medium vừa đủ mắt, kính và điện thoại.
- **Dựng và hiệu ứng** — Cắt từ laptop sang điện thoại ở khoảng ngắt sau “at work”. Sau đó giữ khung.
- **Thoại và điểm đồng bộ** — Nửa sau `T02` “Can we take a rain check on tonight? Tomorrow at ten?”
- **Âm thanh** — Thoại nổi trên nền phòng rất mỏng. Không thêm chime vào lời đề nghị.
- **Khoảng giữ hình hoặc khoảng lặng** — Để câu hỏi lên giọng rồi rơi trọn trước phản ứng.
- **Lý do chuyển cảnh** — Chuyển quyền chú ý từ người đề nghị sang người vừa nhận tin.

##### `S03b` · Gemma “Oh…” → “works.”

- **Ý đồ** — Cảm được hụt hẫng rồi chấp nhận
- **Diễn xuất** — Mắt Gemma hạ xuống máy; không gán nụ cười ở `MF-01B` cho câu trả lời này. Khung `MF-03A` không có động tác gật, chuyển sắc thái bằng take.
- **Hình nguồn** — `MF-03A` và `MF-03B`, khung riêng hoặc split ở khoảng nghỉ
- **Bố cục và điểm nhìn** — Thử split chéo tĩnh ngắn ở khoảng nghỉ sau “ten?”. Gemma vào ô trái, Cap giữ nhỏ ở phải; giữ mặt và máy ở cả hai. Đưa Gemma lên khung riêng trước “Oh”. Nếu split mất biểu cảm, dùng một cú cắt sang Gemma sớm hơn thoại.
- **Dựng và hiệu ứng** — `comic-panel: diagonal_split` rồi cut; giữ hình qua khoảng ngập ngừng sẵn trong `T03`. Lịch chỉ hiện sau “works” nếu người xem thử vẫn bỏ lỡ mốc hẹn mới.
- **Thoại và điểm đồng bộ** — `T03` Gemma “Oh... okay. Tomorrow at ten works.” Cap nghe, không cắt lại như thể anh đang nói.
- **Âm thanh** — Room tone rất thấp, hoặc giữ trống. Không BGM ở khoảng phản ứng.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.4–0.8 s** trước “Oh” và giữ thêm sau “works” đến khi câu trả lời lắng xuống. Nghe cả khoảng nghỉ trong take để tránh kéo dài hai lần.
- **Lý do chuyển cảnh** — Kết bản thử trong khung Gemma. Khi dựng phần sau, cùng mái tóc dẫn sang cú reveal bộ đồ ngủ.

#### Ghi chú revision thoại cho opening

Bản opening đã duyệt là baseline. Lời tự nói ở `S00` là lựa chọn thử riêng khi Owner mở revision; giữ khoảng lặng của gag nước hoa. Nếu thử lại `S02–S03`, thiết lập một trình tự đọc rõ: Cap nhắn xin gọi → Gemma thấy tin và bấm gọi → nghe âm kết nối hoặc thấy UI cuộc gọi → hai người đáp trực tiếp. Thử để Gemma hỏi “Everything okay?” khi nét cười vừa tắt, Cap nói rõ sự cố (`CK-03`), xin dời hẹn (`CK-04`), rồi chủ động chốt The Corner Café lúc mười giờ. Giữ khoảng ngập ngừng trước câu đáp của Gemma. Đây là hướng cho revision, chờ Owner duyệt trước khi thay bản opening.

### 5.2. Storyboard đạo diễn — phần truyện `S04–S09`

**General.** Lỡ hẹn lần đầu khiến Gemma chủ động tìm niềm vui một mình. Lần hai, Cap nhận ra một lựa chọn khác và Gemma chọn thử cùng anh. Đến cuối, Gemma vẫn nảy ra ý tưởng liên tục, nhưng cô cất checklist và tự chọn đi theo hứng. Giữ nguyên mạch diễn xuất, ánh sáng có nguồn và cue chuyển phần đã chọn. Dàn lại trang theo state dưới từng cut. Thoại Final Pacing đã thu cho các cut bên dưới. [Ghi chú nhịp đọc](#ghi-chú-bàn-đọc-s04s09). [Audio Design hiện hành](06b_AUDIO_DESIGN.md)

- **Gemma.** Tò mò, biểu cảm, hào hứng, biết ứng biến và quan tâm. Nói theo dòng suy nghĩ, tự trêu mình, phản ứng nhanh với Cap. Chừa nhịp khi sự háo hức rơi xuống hoặc nảy trở lại.
- **Cap.** Quan sát trước khi đáp, nói gọn, quan tâm qua hành động và giữ vẻ nghiêm túc khi đùa. Cho anh tự chọn dừng ở quầy gốm. Hai người là bạn trưởng thành, cùng có sáng kiến và biết hưởng ứng nhau. [Gemma và Cap trong Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md)
- **Continuity.** Gemma dùng cùng checklist trên điện thoại từ bàn café đến gallery và lúc rời chợ. Nhận diện qua vỏ máy, màu giao diện và ô triển lãm đứng đầu; không dùng bảng lịch giấy ở các cut mới. Vị trí cuộn poster và tay cầm máy phải ăn khớp trước và sau cú cất.
- **Quy ước bố cục.** Tỷ lệ vùng ghi theo canvas 16:9, từ trái hoặc trên. Giữ viền ngoài theo opening D. Cạnh ô và đường trượt chỉ đi qua nền, áo hoặc đạo cụ. Kiểm mắt, miệng và cằm ở đầu, giữa và cuối reveal. Mốc theo cue là điểm thử, khóa theo take sau khi bàn đọc. [Đường cong âm thanh và cue](#55-musical-score--sound-design--the-corner-stories)
- **Năm cụm học.** Opening tiếp tục mang `CK-03` “something came up” và `CK-04` “take a rain check”. `CK-01` “ended up” và `CK-02` “pretty chill” xuất hiện khi kể tối thứ Sáu. `CK-05` “play it by ear” là lời đề nghị của Cap rồi trở thành callback của Gemma. Giữ tiếng Anh tự nhiên A2–B1.

#### `S04` · `B03` · *A Different Kind of Friday Night* (`6`-Beat Micro-story · `15–22s` thử, chưa tính `ENV-TR-04`)

- **Ý đồ đạo diễn (`v2.21`).** Không nhảy thẳng từ hạ điện thoại sang sofa rồi dùng `match cut` búi tóc thay cho toàn bộ diễn biến nội tâm. `S04` là lần đầu `Gemma` tự chứng minh chủ đề cả tập (*kế hoạch đổ vỡ không đồng nghĩa với buổi tối tồi tệ* — song song với `S08` sáng hôm sau để tới `S09` câu `"Let's play it by ear"` có trọng lượng thực sự). Toàn trường đoạn chạy `~15–22s` cho `6` beat trước khi vào `ENV-TR-04`; không ép nén vào mốc cũ `00:45–00:55`.
- **Beat 01 · `2,5–3,5 s` · Disappointment (`TR-06` mở sau dư âm S03):**
  - *Diễn xuất & khung:* `Gemma` hạ điện thoại cạnh cửa, nhìn xuống bộ đồ `FRI-OUT` vừa mất công chuẩn bị, vai chùng xuống, thở dài.
  - *Thoại pickup (`FP-S04-01` — `Jessica`):* `"Well... there goes my Friday night."`
  - *Âm thanh & ánh sáng:* Room tone + tiếng thở dài, **không nhạc bi lụy (`MUS OFF`)**; ánh chiều dịu.
- **Beat 02 · `3–4 s` · A new idea:**
  - *Diễn xuất & khung:* Gemma ở cạnh cửa, vẫn FRI-OUT. Giữ mặt cô ở khung bên trái. Cô nhìn bếp → inset gói mì cạnh tô sứ hình mèo, rồi nhìn phòng khách → inset TV/sofa và điều khiển. “Actually...” vào khi cô nối được hai ý.
  - *Thoại pickup (`FP-S04-02` — `Jessica`):* `"Actually..."`
  - *Âm thanh & ánh sáng:* Tiếng vải/chuyển bước + `Playful pluck` đơn mở ý tưởng; điểm sáng ấm bắt trên gương mặt.
- **Beat 03 · `4–6 s` · Operation: Save Friday *(không thoại — cozy montage)*:**
  - *Diễn xuất & khung:* Ba ô cận tay theo thứ tự xé gói mì → rót nước vào tô sứ hình mèo → bấm remote. Giấu trang phục. Lược thời gian chờ mì chín bằng đổi trục bếp → phòng khách, để tail nước tách trước remote. Sau cú bấm, giữ cận búi tóc và mắt, cùng vị trí đầu/góc nhìn với sofa ở cut kế.
  - *Âm thanh & ánh sáng:* **Cozy jazz (`MUS-03`) bắt đầu vào nhịp** (nhạc hòa vào montage chứ không chỉ chạy nền nhỏ), đồng bộ Foley xé bao mì, rót nước, chạm tô sứ và bấm remote; đèn bếp ấm.
- **Beat 04 · `2–3s` · The visual joke (`ENV-TR-03 / TR-07`):**
  - *Diễn xuất & khung:* *Cắt trực tiếp từ cận tóc và mắt liền trước sang vị trí đầu khớp trong khung sofa* để thành cú *reveal* hài thực sự: `Gemma` thả người xuống sofa trong đồ ngủ `FRI-HOME` tím họa tiết sao nhưng vẫn giữ nguyên kiểu tóc búi cầu kỳ và ngôi sao bên má phải — bao công sức làm đẹp ban nãy cuối cùng chỉ để ngồi ăn mì. **Giữ hình tĩnh vừa đủ** cho khán giả tự nhận ra miếng hài trước khi chuyển sang thưởng thức.
  - *Âm thanh & ánh sáng:* Tiếng sofa/vải, để nét hài của cú cắt tự rơi; chỉ thử accent nếu thiếu điểm nhấn; ánh đèn phòng (`practical lamp`) ấm áp.
- **Beat 05 · `4–5 s` · Enjoyment:**
  - *Diễn xuất & khung:* Cận tô mì rồi Gemma bật cười thật trước TV. Sau tiếng cười, để một đoạn chỉ nghe nhạc và mưa, rồi giữ riêng trạng thái thả lỏng: tựa sâu vào đệm, vai hạ, đũa nghỉ trên vành tô.
  - *Âm thanh & ánh sáng:* Tiếng húp/chạm đũa bát nhẹ, mưa ngoài kính và tiếng TV mỏng để **lo-fi cozy jazz có không gian thể hiện**; ánh TV phản chiếu trên mặt + hơi mì nhẹ.
- **Beat 06 · `3–4s` · Unexpected happiness → Handoff `ENV-TR-04`:**
  - *Diễn xuất & khung:* Mắt rời TV một nhịp và chỉ còn nụ cười kín nhẹ. FP01 vào ở pose mãn nguyện, như tự nhủ. Giữ cùng tô sứ hình mèo, đũa, sao má phải, búi tóc, đồ ngủ và hướng đèn xuyên cả ba trạng thái.
  - *Thoại giữ nguyên (`FP01` — `Jessica`):* `"You know what? This isn't so bad."`
  - *Âm thanh & ánh sáng:* Mưa + room tone, cozy jazz kết phrase ấm; tương phản ấm trong phòng / xanh lạnh ngoài kính khi camera dần trôi về cửa sổ mưa rồi nối sang `ENV-TR-04` (đêm sang sáng: mưa lùi, tiếng phố, morning motif).

| Beat `S04` | SFX | BGM | Lighting |
|---|---|---|---|
| **01 · Thất vọng** (`2,5–3,5 s`) | Điện thoại hạ, tiếng thở dài | Nhạc rút (`OFF`) | Ánh chiều dịu |
| **02 · Nảy ý tưởng** (`3–4 s`) | Vải, chuyển bước | *Playful pluck* mở ý tưởng | Điểm sáng trên mặt |
| **03 · Làm mì / chuẩn bị** (`4–6 s`) | Bao mì, nước nóng, tô sứ, remote | *Cozy jazz* vào nhịp (dẫn montage) | Đèn bếp ấm |
| **04 · Reveal đồ ngủ** (`2–3s`) | Sofa, vải | Musical accent nhỏ | *Practical lamp* |
| **05 · Ăn mì, xem phim** (`4–5 s`) | Tiếng mì, mưa, TV mỏng | *Lo-fi jazz* thư giãn (có không gian) | *TV bounce*, hơi mì |
| **06 · Tận hưởng** (`3–4s`) | Mưa, room tone | Kết phrase ấm | Warm/cool contrast |
| **→ Sang sáng (`ENV-TR-04`)** | Mưa lùi, tiếng phố | *Morning motif* | *Night-to-dawn* |

#### `S05a` · `B04` · Hẹn lại là hẹn thật
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-04/05: đón sáng thứ Bảy bằng mặt tiền có chiều sâu; sau lời Leo (khi có take), đi qua ngưỡng cửa, che bằng doorframe vật lý rồi reveal nội thất trước bàn Cap. Không nhảy từ wide mặt tiền thẳng vào two-shot chỉ bằng chuông. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-09` / ENV-TR-05 (v2.15).** Sau greeting, threshold bridge có doorframe/occlusion hoặc action bridge qua cửa, interior establish rồi bàn Cap. Chuông đồng bộ ngưỡng cửa; không cut thẳng vì thiếu matte.
- **Trạng thái panel.** Giữ sofa sau câu cuối. Mưa lùi rồi để khoảng phân ngày; chuyển qua TR-08 sang mặt tiền sáng thứ Bảy. Giữ wide để thấy nắng, Gemma vẫy tay và Leo xoay biển OPEN. Chuông cửa dẫn vào khung trong quán theo TR-09.
- **Diễn xuất và góc máy.** Leo nhận ra Gemma rồi chào qua cửa. Gemma đáp bằng cái vẫy tay. Cap ở trong quán, hiện qua kính, nên lời về cà phê đợi đến khi cắt vào trong.
- **Thoại Leo · `FP-LEO01`.** “Morning, Gemma! Cap’s already inside.” Take Archel đã có (file 3,004 s). Cho lời chào bắt đầu sau lúc đọc được mặt tiền; giữ dư âm qua ngưỡng nếu phù hợp, chuông đợi qua phần cuối lời.
- **Artwork.** Wide mặt tiền và two-shot ở bàn cho động tác đưa tách cùng ánh mắt Gemma sáng lên.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh sáng buổi sáng và bụi thưa ở rìa mảng sáng, kéo đến cut vào quán. Nối ambience trước cut; giữ mặt tiền đủ thời gian đọc.

#### `S05b` · `B04` · Cap nhận trách nhiệm
- **Editing & sound cue · `TR-10`.** Cảnh kể khoảnh khắc Gemma nhận ra Cap nhớ thức uống quen. Giữ khung chung ở “Morning!”, cắt theo ánh nhìn xuống hai ly tại ngắt trước “Wait”, rồi cắt cận Gemma lúc ánh mắt trở lại Cap. Cap đáp “Your usual” ngoài khung; cho Gemma một nhịp giữ nụ cười. Ly đã ở trên bàn, dùng room tone nhẹ trong đoạn thoại.
- **Trạng thái panel.** Giữ two-shot sau khi ô tách rút, giảm mật độ để nghe xin lỗi. Chuyển điểm nhìn qua tay Cap thả đĩa và mắt Gemma đón câu hỏi. Cắt sang khung kể của Gemma khi cô bắt đầu kể, không dùng wipe.
- **Diễn xuất và góc máy.** Two-shot qua bàn. Gemma nhận ra Cap đã gọi cà phê cho cô. Cap đáp gọn rồi hạ giọng xin lỗi, giữ tay cạnh đĩa. Gemma đón mắt anh rồi mỉm cười như sắp kể chuyện.
- **Thoại Final Pacing.**

  - **Gemma** — Morning! Wait—you got me coffee?
  - **Cap** — Your usual.
  - **Cap** — Sorry again about last night. So, what did you end up doing?

- **Nhịp hình–âm.** Cho tiếng tách dứt trước lời xin lỗi. Ở nhịp “Sorry again”, dùng reverse Gemma đón tách và gật rất nhẹ ngay trong nhịp thở của Cap. Nếu cần, thử tách FP08 ở khoảng ngắt tự nhiên. Chỉ thu “Hey, don’t worry about it” nếu bản không lời vẫn thiếu sự tiếp nhận.
- **Artwork.** Two-shot diễn xuất riêng cho lời xin lỗi, trục mắt và vị trí tách xác định để nối các cut sau.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh cửa sổ cố định; hơi cà phê chỉ phía trên tách trong nhịp đầu nếu miệng tách rõ. Giữ trục và khung ổn qua câu hỏi.

#### `S05c` · `B04` · Câu trả lời làm Cap bất ngờ — hồi tiếp tự nhiên từ `S04`
- **Editing & sound cue · `TR-11` (`v2.21`).** Giữ reverse đủ ổn ở `CK-01/02`. Cuộc trò chuyện phải mang cảm giác **phản chiếu tự nhiên trải nghiệm tối thứ Sáu mà khán giả vừa chia sẻ cùng Gemma**: chuyển `2` trạng thái biểu cảm rõ rệt khi Gemma kể (hào hứng kể pha ăn mì → dịu xuống chân thật ở *"pretty chill"*, không dùng một nét cười lớn cố định suốt cả đoạn). Có thể chèn `1` hồi ảnh ngắn có chủ đích nếu làm tăng độ hiểu mạch truyện mà không lặp lại toàn bộ montage `S04`. Motif ấm đáp lại sau cụm học. Chi tiết cue và kỹ thuật xem §5.7.
- **Trạng thái panel.** Giữ cận `Gemma` xuyên suốt `CK-01` và `CK-02`; hồi ảnh (nếu dùng) chỉ xuất hiện như một mảnh ký ức gọn ở góc nền giấy, không chiếm spotlight của biểu cảm nhân vật.
- **Diễn xuất và góc máy.** Cận vừa `Gemma` từ vai `Cap`. Trạng thái 1: nét cười tinh nghịch khi kể `"in my pajamas"`; trạng thái 2: hạ vai thư thái và ánh mắt ấm tự nhiên ở `"Honestly, it was pretty chill."` — đối chiếu trực tiếp với `S04 Beat 04–06`.
- **Thoại Final Pacing *(giữ nguyên `CK-01`, `CK-02`)*:**

  - **Gemma** — I ended up eating noodles and watching movies in my pajamas.
  - **Gemma** — Honestly, it was pretty chill.

- **Nhịp hình–âm.** Giữ hình ổn định ở cả hai cụm học, với ambience quán mỏng và một khoảng ngắn trước khi Gemma đổi đề tài.
- **Artwork.** Reverse Gemma với `2` trạng thái diễn xuất phân biệt (`amused telling` vs. `relaxed reflection`); reverse Cap nhướng mày thích thú. Nếu dùng inset hồi ảnh, lấy trực tiếp từ `S04 Beat 04/05` đã có búi tóc cầu kỳ + đồ ngủ.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh sáng và khung ở cụm mục tiêu. Nếu mở hồi ảnh ngắn, đặt trong khoảng ngắt giữa hai câu ở vùng ngoài mặt, không nhấn nhạc.

#### `S05d` · `B04` · Gemma mở kế hoạch
- **Editing & sound cue · `TR-12` (v2.14).** Từ reverse Gemma mở trở lại two-shot theo tay lấy máy; motif checklist bắt đầu bằng pickup nhỏ sau câu chuyển đề tài, không thêm chime thông báo. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Trở lại two-shot khi Gemma đổi đề tài. Điện thoại vào vùng giữa bàn và góc máy tiếp tục qua đầu S06.
- **Diễn xuất và góc máy.** Gemma lấy đà để trình bày kế hoạch. Cap nghe và chuyển mắt sang điện thoại.
- **Thoại Final Pacing.**

  - **Gemma** — And now... I've got a plan for today!

- **Nhịp hình–âm.** Chừa khoảng im sau “pretty chill”. Giọng Gemma bật sáng thành cầu sang S06a, với room tone quán nối qua hai nhịp.
- **Artwork.** Dùng two-shot xoay điện thoại để nối sang S06 và giữ vị trí hai tách đã thiết lập.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ khung ổn định khi Gemma đổi đề tài. Để âm quán nối qua ranh giới beat.

#### `S06a` · `B05` · Gemma trình bày như đã sắp xếp xong
- **Editing & sound cue · `TR-13` (v2.14).** Tách chạm đĩa neo chuyển mắt; chọn insert khi hành động đọc rõ. Ở giờ lẻ, nhạc có nhịp pluck lặp tăng dần, không che đối đáp. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Setup với panel 01. Two-shot toàn trang, Gemma ở trái, Cap ở phải, điện thoại ở vùng giữa thấp hơn hai mặt. Tiếng tách xuống là neo cho Cap dời mắt từ Gemma sang máy. Duy trì khung khi nghe giờ lẻ.
- **Diễn xuất và góc máy.** Two-shot lệch về Gemma. Cô mở checklist trên điện thoại, xoay màn hình về Cap. Cap đặt tách xuống, nhìn lịch rồi hỏi lại khi nghe mốc giờ lẻ.
- **Thoại Final Pacing.**

  - **Gemma** — First, the art exhibit. Then lunch at twelve thirty, the bookshop at one fifteen, and—
  - **Cap** — Wait. One fifteen?
  - **Gemma** — Yep! I checked how long it takes to get there.
  - **Cap** — Of course you did.

- **Nhịp hình–âm.** Đặt tiếng tách xuống giữa các lượt thoại. Giữ đối đáp để người xem nhận ra cô đã thật sự tính đường đi trước khi cắt vào checklist.
- **Artwork.** Pose tay xoay điện thoại qua bàn, thấy tay Cap đặt tách; thiết kế checklist dùng tiếp trong S07 và S09.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh quán ổn định, để mắt đi từ tách đặt xuống đến điện thoại xoay về Cap.

#### `S06b` · `B05` · Lịch dày đến mức thành miếng hài
- **Editing & sound cue · `TR-14` (v2.14).** Two-shot thu trái, phone inset mở phải, UI cuộn có acceleration và settle theo ngón; thêm hàng đúng lời, tick tiết chế theo nhóm chứ không mỗi dòng. Dừng đồng thời UI/nhịp nhạc để chuẩn bị deadpan. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Inset rồi Scroll. Thu panel 01 vào khung trái khoảng 58–60%, giữ cả Gemma và Cap; panel 02 xiên nhẹ ở phải, tránh cả hai mặt. Hiện thêm dòng khi ngón tay cuộn tới tiệm bánh. Đặt tap theo ngón, đẩy nhịp nhẹ. Dừng các dòng rồi reset ngay qua Cap.
- **Diễn xuất và góc máy.** Insert từ phía Cap. Gemma cuộn checklist từ triển lãm, ăn trưa, hiệu sách tới tiệm bánh. Cho thấy còn nhiều mục dưới mép màn hình.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! And there's a little bakery nearby. We can go there at two!

- **Nhịp hình–âm.** Cuộn đúng lúc Gemma thêm tiệm bánh; dừng ngón tay và rút nhạc trước khi chuyển sang mắt Cap.
- **Artwork.** Điện thoại theo phối cảnh bàn, hai hoặc ba vị trí ngón tay khi cuộn; checklist đủ dấu nhận diện để gặp lại ở gallery.
- **Chỉ đạo chuyển động và ánh sáng.** Insert theo điểm nhìn Cap. Hai hoặc ba trạng thái cuộn theo mục; directional lines chỉ thử trên nhịp tay nhanh ngoài thoại mục tiêu, rút trước deadpan.

#### `S06c` · `B05` · Deadpan
- **Editing & sound cue · `TR-15` (v2.14).** Hard reset là punchline hình: dừng checklist → đọc → ngước → hỏi. Không whoosh khi reset. Gemma chen panel sau câu hỏi, nụ cười muộn; giữ cả hai và room tone, không lấp bằng nhạc/stinger ở câu đùa. Nhạc chỉ trở lại sau khi trấn an và CK-05 đã qua. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Deadpan rồi Payoff. Reset trang sang panel 03 Cap nhìn xuống, chuyển sang panel 04 khi anh ngước lên, thử chừa một nhịp im trước câu hỏi. Sau câu, giữ panel 04 ở trái và reveal Gemma ở phải: nhìn xuống máy → giả vờ tìm ô → nói → nụ cười tinh nghịch đến muộn. Cap vẫn đọc được ở ô trái; giữ phản ứng của cả hai trước khi anh nói tiếp. Đây là state sequence, không phải bắt buộc đổi hình ở mọi lượt thoại.
- **Diễn xuất và góc máy.** Cận ngang mắt Cap. Anh đọc checklist rồi ngước lên, mặt vẫn nghiêm túc. Cắt sang Gemma giả vờ tìm chỗ thêm mục, rồi trả về mặt Cap để anh bắt được trò đùa.
- **Thoại Final Pacing.**

  - **Cap** — When do we breathe?
  - **Gemma** — Wait. I can fit that in.
  - **Cap** — Gemma.
  - **Gemma** — What?
  - **Cap** — We don't have to plan every minute. Let's play it by ear.

- **Nhịp hình–âm.** Cho một nhịp im trước “When do we breathe?”. Khi Gemma đáp “I can fit that in”, ngón tay giả vờ tìm ô trống rồi dừng. Giữ mặt Cap để khán giả kịp nhận ra Gemma hiểu câu đùa và cố tình hùa theo. Cho nụ cười tinh nghịch của cô tới muộn một nhịp. Giữ room tone và khung ổn ở `CK-05`.
- **Artwork.** Anchor cận Cap đủ nét full-frame, matched states nhìn xuống/ngước lên/giữ phản ứng/dịu lại; reverse Gemma tìm ô/đáp/nụ cười muộn/ngước lên. Thêm insert mắt hoặc tay nếu crop không đọc được. Xem mapping §6.2d.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop từ insert sang cận. Giữ máy và ánh sáng đứng yên, room tone thấp; cú chuyển mắt là chuyển động duy nhất trước tiếng Cap.

#### `S06d` · `B05` · Gemma vẫn muốn đi xem triển lãm
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-06: sau Deal và reaction, mục Art Exhibit → bước chân/kiến trúc phố → biển tên trung tính → arrival. Chừa travel montage có nhịp nhạc; không lộ CLOSED; không chỉ match checklist rồi nhảy tới cửa. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-16` / ENV-TR-06 (v2.15).** Sau Deal, montage Art Exhibit → bước chân → phố → biển tên trung tính → arrival; score travel phrase và street J-cut; không CLOSED sớm.
- **Trạng thái panel.** Trả sang two-shot mở, giữ ngón Gemma chạm mục đầu và gật nhẹ của Cap ở cùng khung. Không để overlay rơi lên “Deal”. Nối theo TR-16 sau câu chốt, dùng match hình mục triển lãm/biển tên nếu đạt.
- **Diễn xuất và góc máy.** Gemma cười nhượng bộ và chạm lại ô triển lãm ở đầu checklist. Cap gật nhẹ và đồng ý một điểm đến; Gemma hài lòng.
- **Thoại Final Pacing.**

  - **Gemma** — Okay, okay. But the art exhibit first?
  - **Cap** — Deal.

- **Nhịp hình–âm.** Giữ phản ứng theo lượt, để “Deal” rơi rồi dùng TR-16 sang cảnh cô dẫn đường tới gallery.
- **Artwork.** Two-shot cùng trục bàn, Gemma chạm mục đầu và Cap gật nhẹ. Một anchor chung và một trạng thái kết thúc nếu động tác cần thay pose; không thay toàn cảnh bằng hai singles chỉ vì có hai lượt thoại.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ổn định đọc vẻ nhượng bộ. Giữ điểm neo lịch và biển tên qua travel montage ENV-TR-06; không thêm âm báo giành điểm rơi.

#### `S07a` · `B06` · Đà đi dừng trước cửa
- **Editing & sound cue · `TR-17` (v2.14).** Wide bước tới, nhạc mang đà ngắn, dừng theo chân khựng; hard cut/inset biển chỉ sau khi Gemma thấy, không reveal sớm. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Wide gọn hai người đi về cửa, chợ ngoài vùng nhìn. Bước chân dừng khi Gemma khựng; để khoảng trống phía cửa làm chỗ cho ô biển ở state sau, không pre-reveal.
- **Diễn xuất và góc máy.** Wide ba phần tư từ vỉa hè. Gemma đi nhanh trước Cap, vừa đắc ý vì đến đúng giờ thì dừng nửa bước. Giữ bên kia đường ngoài khung kể chuyện cho đến reveal.
- **Thoại Final Pacing.**

  - **Gemma** — Here we are! See? Right on time.

- **Nhịp hình–âm.** “Right on time” rơi ngay trước bước chân ngừng. Cắt sang biển theo ánh mắt Gemma.
- **Artwork.** Wide chung nhất quán, pose đến/dừng, sơ đồ vị trí cửa và chợ dùng xuyên `S07–S08`.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop theo bước Gemma. Lá thưa chỉ thử ở mép đường, nguồn sáng phố cố định. Cắt vào biển khi bước dừng.

#### `S07b` · `B06` · Người xem hiểu trước lời thoại
- **Editing & sound cue · `TR-18` (v2.14).** Panel biển đóng mở sắc gọn, phản ứng Gemma thu nhỏ không gian; âm nhạc treo hợp âm rồi rút, không dramatic boom hay fail buzzer. Giữ chữ đủ đọc và phone continuity. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Giữ bố cục cửa làm nền. Inset biển ở trên trái ngay khi bước chân dừng; thêm ô Gemma dưới phải khi cô cúi vào máy. Hai ô không giao vùng mắt và chữ. Giữ cạnh nhau qua “my whole list”, để màu trang dịu xuống tự nhiên.
- **Diễn xuất và góc máy.** Insert theo điểm nhìn Gemma thấy biển “CLOSED FOR MAINTENANCE” trên cửa. Cắt nhanh về cận Gemma rơi ánh mắt từ biển xuống điện thoại mở lịch; trán nhíu, vai xệ.
- **Thoại Final Pacing.**

  - **Gemma** — Wait... it's closed? Seriously?
  - **Cap** — Looks like it.
  - **Gemma** — But I checked yesterday! Ugh... my whole list.

- **Nhịp hình–âm.** Cho đọc biển trước phản ứng của Gemma. Cap đáp ngắn. Cô nhìn điện thoại qua “I checked yesterday”, rồi giữ một nhịp ở cuối “my whole list.” Nhạc để ngoài nhịp hụt hẫng.
- **Artwork.** Insert biển rõ, cận Gemma hụt hẫng với điện thoại và trục mắt đi xuống. Chữ biển là lớp phối cảnh có kiểm soát.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ biển sáng rõ và để mặt Gemma lộ hụt hẫng. Nếu thử gloom lines, dùng ở lề trong khoảng im sau khi thấy biển, rút trước khi chuyển eyeline.

#### `S07c` · `B06` · Cap nhìn sang một khả năng khác
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-07A: Cap nghe tiếng chợ xa, đổi mắt; thiết lập trục across street trước reveal, không cho thấy chợ trước điểm phát hiện. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-19` (v2.14).** Tiếng chợ xa vào trước hình, Cap đổi hướng mắt. Ô mới mở ở hướng nhìn, không để chợ hiện trước điểm phát hiện đã chọn. Giữ Gemma nghe ở rìa nếu cần. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Thu ô biển, mở Cap ở phía phải bằng cú cắt theo mắt. Giữ phần Gemma vừa đủ trong rìa trái để thấy anh quan tâm. Ambience chợ vào nhẹ lúc Cap liếc qua đường. Reset khi điểm nhìn rời hai người.
- **Diễn xuất và góc máy.** Medium Cap từ cạnh Gemma. Anh nhìn cô trước, nghe cô dứt, rồi mắt dịch qua bên kia đường. Vẻ tò mò tăng lên trước khi giọng tươi lại.
- **Thoại Final Pacing.**

  - **Cap** — Hey. Look across the street.
  - **Gemma** — What?

- **Nhịp hình–âm.** Giữ Cap nghe sau câu cuối của Gemma. Một chút ambience chợ kéo mắt anh sang phố. Giữ âm đó đủ mỏng để lời gọi kéo được Gemma và người xem cùng nhìn.
- **Artwork.** Hai pose nghe và phát hiện của Cap, cùng mốc đầu và hướng nhìn ăn với khung rộng phố.
- **Chỉ đạo chuyển động và ánh sáng.** Khung Cap giữ ổn để đọc mắt từ Gemma sang phố. Chi tiết tiếng chợ bắt đầu khi mắt đổi hướng và mở cùng cut sau.

#### `S08a` · `B06` · Reveal chợ theo eyeline
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-07A/B: giữ ô reveal 3 s theo bản holds (từ lúc mở), wide qua đường cho đối đáp. Chỉ sau “Okay, let’s go!” mới dựng approach/crossing ellipsis và entry qua mép sạp, tới wide bên trong. Không đồng nhất nhìn thấy chợ với đã đến chợ. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-20` / ENV-TR-07A (v2.15).** Giữ ô chợ 3 s từ lúc mở sau “What?”, mở wide qua đường trước thoại nhận ra chợ; distant ambience. Sau đồng ý, ENV-TR-07B mới đưa họ qua đường vào chợ.
- **Trạng thái panel.** Từ gallery chật, trầm mở inset chợ 3 s rồi wide qua vai nhìn qua đường theo ENV-TR-07A. Giữ đối đáp ở phía gallery; sau “Okay, let’s go!” thực hiện ENV-TR-07B approach/entry/arrival, giữ interior wide trước montage.
- **Diễn xuất và góc máy.** Reverse wide qua vai từ phía gallery. Mép vai/cửa ở tiền cảnh, vỉa hè và đường ở giữa, chợ sáng hơn ở phía đối diện, mảng poster đọc được từ xa.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! Is that an art market?
  - **Cap** — Want to take a look?
  - **Gemma** — ...It's not on the list.
  - **Cap** — I noticed.
  - **Gemma** — Okay, let's go!

- **Nhịp hình–âm.** Cắt sang trục qua đường sau “What?”. Sau khi mắt đọc được chợ, để lời mời, câu nhắc checklist và câu đáp deadpan mở đường cho Gemma bật cười. Giữ tiếng chợ thấp dưới thoại.
- **Artwork.** Góc nhìn qua đường riêng, các lớp tiền/trung/hậu cảnh chỉ tách nếu thử chuyển điểm nhìn cần parallax.
- **Chỉ đạo chuyển động và ánh sáng.** Reveal theo eyeline qua đường. Ánh xuyên lá ở vùng sạp xa; chuyển động cờ hoặc lá giới hạn ở hậu cảnh nếu nguồn hình cho phép. Mở nền chợ trong cú cắt.

#### `S08b` · `B06` · Bước vào chợ và đổi vai
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-07B: montage cờ/đồ/mắt/quai chỉ bắt đầu sau arrival; dùng cờ, ánh sáng và near ambience để xác nhận đã vào chợ. Không cắt thẳng từ across-street sang cận cốc. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-21` / ENV-TR-07B (v2.15).** Sau quyết định, approach/entry/interior wide theo §5.8 trước montage cờ/đồ/mắt/quai. Near ambience và discovery phrase mở tại arrival; gốm sync.
- **Trạng thái panel.** Mở bằng montage không thoại: wide dưới cờ vải, insert sản phẩm, mắt Gemma sáng lên, rồi Cap bị quầy gốm kéo mắt. Đặt Cap ở nửa trái, quai cốc ở ô dưới phải đúng tiếng chạm gốm; giữ mắt hai người khỏi mép inset. Sau đối đáp về quai, hướng mắt Gemma dẫn sang poster.
- **Diễn xuất và góc máy.** Medium giữa sạp. Cap tự dừng ở quầy gốm, cầm cốc và thử vòng tay qua quai như đang đánh giá rất nghiêm túc. Gemma trêu anh rồi chuyển mắt sang quầy poster.
- **Thoại Final Pacing.**

  - **Gemma** — Another coffee mug? How many do you have now?
  - **Cap** — Six.
  - **Gemma** — Exactly.
  - **Cap** — This one has a better handle.
  - **Gemma** — Incredible. Life-changing.
  - **Cap** — I thought so.

- **Nhịp hình–âm.** Cho hai người một nhịp khám phá khi vào chợ. Tiếng gốm đặt đúng xung tay nâng hoặc đặt cốc, tránh phủ câu về quai. Giữ cận quai thêm một nhịp để vẻ nghiêm túc của Cap thực hiện miếng hài.
- **Artwork.** Medium Cap chọn cốc, insert ngón tay và quai, reverse Gemma hưởng ứng rồi đổi eyeline sang poster.
- **Chỉ đạo chuyển động và ánh sáng.** Panel cận tay Cap và panel Gemma chỉ tranh vào theo động tác; cờ/rìa sạp chuyển động nhẹ giữa các nhịp. Dừng đổi panel khi tới câu Gemma.

#### `S08c` · `B06` · Từ tình cờ thấy đến muốn mang về
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-08: giữ đoạn mua và CK-01; sau “Not a bad morning”, tạo điểm xuất phát ở lối ra, xác định cuộn poster và hướng bước trước khi track qua vật tiền cảnh. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-22` (v2.14).** Theo mắt Gemma, thay inset quai bằng poster, có thể dùng tờ giấy cạnh khung làm reveal. Sau lựa chọn mua, match giấy/print → cuộn đã mua; nhạc mở ấm, giữ hình tại CK-01. Không tạo cảm giác mua trước khi quyết định. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Thay inset quai bằng ô poster bên phải sau lời gọi. Sau nhịp cô quyết định mua, reset sang two-shot rời sạp với cùng bản in. Giữ khung yên qua “ended up” và để nụ cười Cap kết lượt.
- **Diễn xuất và góc máy.** Theo eyeline Gemma tới poster. Cap nhận ra màu poster hợp phòng cô; cô quyết định mua. Sau một cut lược thời gian, two-shot cho thấy cô đã cầm bản in đi ra.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! Cap, look at those posters!
  - **Cap** — That colorful one?
  - **Gemma** — Yes! It would look amazing in my room.
  - **Cap** — It definitely matches your room.
  - **Gemma** — Right?! I'm getting it.
  - **Gemma** — We ended up finding something even better.
  - **Cap** — Not a bad morning.

- **Nhịp hình–âm.** Cho khán giả xem poster sau nhịp khám phá chợ. Giữ hai người và bản in khi Gemma đổi ý về buổi sáng. Ổn định hình ở “ended up”; cho âm chợ trở lại ở khoảng nghỉ thay vì cắt dồn dưới thoại.
- **Artwork.** Insert poster, hai người trước quầy và sau khi mua. Giữ cùng poster và trạng thái bao gói/cuộn khi ra phố.
- **Chỉ đạo chuyển động và ánh sáng.** Insert poster trả về two-shot trước cụm mục tiêu. Ánh nắng có hướng cố định, chuyển động lùi về nền; nán ở nét mặt Cap.

#### `S09a` · `B07` · Câu hỏi gọi lại checklist
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-08: camera track qua cột/vải tại lối ra, đổi plate khi vật che kín; mở vỉa hè cùng hướng chuyển động, chợ lùi âm trước khi Cap hỏi. Không dùng giấy phủ tùy tiện như preset wipe. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-23` / ENV-TR-08 (v2.15).** Track qua lối ra, foreground occlusion hoặc action bridge có threshold, arrival sidewalk cùng hướng. Market L-cut xa dần, MAIN bridge; không static jump.
- **Trạng thái panel.** Two-shot rộng vừa lúc đi, giữ cuộn poster và cùng hướng bước. Sau câu hỏi về schedule, mở inset điện thoại phía dưới ở vùng tay; giữ cả hai mặt trong khung trên.
- **Diễn xuất và góc máy.** Two-shot dọc vỉa hè rời sạp. Gemma giữ cuộn poster ở một tay, tay kia còn điện thoại. Cap liếc sang với nét nửa đùa.
- **Thoại Final Pacing.**

  - **Cap** — So... what's next on the schedule?
  - **Gemma** — Let's see...

- **Nhịp hình–âm.** Giữ nhịp hai người bước. Cap liếc sang khi hỏi; Gemma mở máy như thể sẽ đọc mốc tiếp theo rồi khung chuyển xuống tay.
- **Artwork.** Khung đi phố có cuộn poster, điện thoại, mắt Cap hướng Gemma và khoảng bước tự nhiên.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ hai người trong một hướng bước và dùng ambience loãng dần. Ánh chiều ấm, chỉ cần chuyển điểm nhìn vào tay sau câu hỏi.

#### `S09b` · `B07` · Gemma tự cất lịch
- **Editing & sound cue · `TR-24` (v2.14).** Giữ cận thao tác đủ 3 giây. Điện thoại ở miệng túi 0,86 s, đi qua miệng túi 1,20 s, tay buông 0,94 s. Trả lại two-shot rồi mới nghe “forget the schedule”.
- **Trạng thái panel.** Nới inset tới bàn tay và miệng túi để đọc máy đi từ tay vào túi. Giữ cuộn poster ở tay kia làm mốc. Khép inset theo tiếng vải rồi mới nghe Gemma bỏ lịch, để hai mặt lấy lại trọng tâm.
- **Diễn xuất và góc máy.** Insert từ khuỷu tới túi. Gemma liếc lịch, khóa màn hình và cất điện thoại. Poster vẫn nằm ở tay kia. Hai trạng thái phải thấy rõ điện thoại đi từ tay vào túi.
- **Thoại Final Pacing.**

  - **Gemma** — Actually... forget the schedule.

- **Nhịp hình–âm.** Giữ một nhịp nhận ra đây là checklist cũ, nghe tiếng vải khi máy vào túi. Để hành động dứt rồi mới nói câu bỏ lịch.
- **Artwork.** Pose điện thoại còn trong tay và pose qua miệng túi, lớp che tay/túi nếu chuyển tiếp cần thấy vật đi vào.
- **Chỉ đạo chuyển động và ánh sáng.** Khung giữ tĩnh để nhận ra máy vào túi; tiếng vải tại điểm chạm. Chỉ lớp prop/che túi chuyển nếu compositing đọc rõ.

#### `S09c` · `B07` · Gemma nói lại câu của Cap
- **Editing & sound cue · `TR-25` (v2.14).** Giữ two-shot ở CK-05; nhịp hài cuối có thể dùng panel reaction nhỏ rồi trả về shared frame, không biến thành ping-pong từng câu. Motif chính quay lại sau điểm rơi và khoảng cười. Chi tiết cue, thời lượng thử và kỹ thuật xem §5.7.
- **Trạng thái panel.** Giữ một khung ngang mắt và cùng trục. Đổi pose theo bốn nhịp: Gemma đề nghị ăn kem → Cap nhướng mày → Gemma cười tinh nghịch → Cap cười nhẹ. Dùng cut theo pose, giữ ổn góc máy, hình bóng và nền.
- **Diễn xuất và góc máy.** Two-shot ngang mắt. Gemma nhìn Cap với tay đã rời túi. Cap hơi nhướng mày, rồi cười khi nghe cô nhắc lại câu của anh. Hai người đi tiếp vài bước trước khi Gemma nảy ý tưởng ăn kem.
- **Thoại Final Pacing.**

  - **Cap** — Really?
  - **Gemma** — Yeah! Let's play it by ear.
  - **Cap** — Now we're talking.
  - **Gemma** — But can we get ice cream?
  - **Cap** — That's not a plan?
  - **Gemma** — It's an idea!
  - **Cap** — Fair enough.

- **Nhịp hình–âm.** Giữ khung ở `CK-05`, để một nhịp hưởng ứng sau “Now we're talking.” Đoạn ăn kem là nhịp hài nhỏ; để tiếng cười và âm phố kết lượt trước wide.
- **Artwork.** Cặp two-shot dùng cùng góc và nền: Gemma đề nghị rồi nhếch cười; Cap nhướng mày rồi mỉm cười. Giữ tay cô đã rời túi và cùng cuộn poster.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ hai-shot ổn định qua callback. Để mặt Cap và đuôi tiếng cười thực hiện nhịp phản ứng, tránh text/FX chồng lên cụm.

#### `S09d` · `B07` · Kết câu chuyện rồi mới mở sổ
- **Environment direction · v2.15 (ưu tiên).** ENV-TR-09: rear-wide kết truyện đủ dư âm (TR-26), rồi chỉ một lần chuyển từ ảnh wide thành Polaroid vật lý trong Notebook (TR-27), settle trước lời học. Không lặp lại transition ở cả hai cue. Chi tiết shot/camera/audio/asset tại §5.8.
- **Editing & sound cue · `TR-26` (v2.15).** Reset rear-wide, giữ dư âm 2,5–3,5 s thử. Chỉ sau kết truyện mới ENV-TR-09/TR-27 chuyển Polaroid; không làm hai lần.
- **Trạng thái panel.** Xóa bố cục gần, mở wide từ sau lưng, để đường phía trước thoáng. Sau tiếng cười mới đưa motif trở lại. Giữ wide đến tiếng mở sổ để Story và Notebook có ranh giới rõ.
- **Diễn xuất và góc máy.** Wide từ sau lưng hai người đi tiếp, khoảng phố phía trước rộng. Họ cùng hướng đi, Gemma vẫn ôm cuộn poster.
- **Nhịp hình–âm.** Cắt sau “Fair enough” và sau khi tiếng cười dịu. Giữ một nhịp phố và motif trở lại rồi mới mở Notebook. Giữ wide khoảng 2,5–3,5 s sau thoại làm điểm thử; đo riêng dư âm tiếng cười, tiếng mở sổ và thời gian trang ổn định. Không lấy mốc 0,7–1,0 s cũ làm giới hạn.
- **Artwork.** Wide kết có silhouette, continuity trang phục và cuộn poster, giữ chiều đi.
- **Chỉ đạo chuyển động và ánh sáng.** Wide kéo ra nhẹ về cuối hoặc cắt sang wide tĩnh; bụi ở mép nắng nếu đủ kín đáo. Giữ dư âm rồi mới mở trang sổ.

#### Ghi chú bàn đọc S04–S09

Đọc nguyên opening D trước khi vào các lượt thoại đề xuất dưới từng cut. Kịch bản sản xuất và take đang có theo [05_SCRIPT.md](en/05_SCRIPT.md).

- **S05.** Leo chào ở cửa sau nhịp mở sáng thứ Bảy. “Your usual” đặt trong quán, đi với tách cà phê. Để một nhịp trước lời xin lỗi rồi sang hai câu của Gemma mang cụm học.
- **S06.** Thử Gemma cố tình hưởng ứng. Cho Cap một nhịp trước câu hỏi và giữ mặt sau “I can fit that in”. Hai câu cần khoảng thở riêng.
- **S08.** Cốc gốm tạo mục tiêu nhỏ của Cap. Hành động xem quai nên đọc xong trước “Life-changing”. Thử giữ nụ cười trước khi lấy poster làm điểm nhìn mới.
- **S09.** Để thao tác cất máy xong trước “forget the schedule”. Câu đùa về kem là lượt đối đáp cuối, sau đó để wide và motif giữ dư âm.
- **Năm cụm.** Giữ hai cụm dời hẹn trong opening; “ended up” và “pretty chill” ở café; “play it by ear” đi từ đề nghị của Cap tới callback của Gemma. Không thêm mục học mới.

Bản ráp bằng giọng mới nằm ở [Final Pacing Pass](#8-bản-dựng-final-pacing-và-qc). Listen Again và Comic Recall trên Long đã nối sang đoạn thoại mới tương ứng. Passive Listening và Booklet còn chờ đợt đồng bộ sản phẩm.

### 5.3. Nhịp riêng của từng phần

- **Story Experience (`S01–S09`)** đổi bố cục khi đổi điểm nhìn, phát hiện hay tâm trạng. Mỗi lần nhìn sang ô mới có tác nhân trong hình, thoại hoặc tiếng động.
- **Learning Notebook (`TPL-02`)** giữ trang scrapbook ổn định. Cho người xem đọc cụm và nghĩa trước khi bổ sung ngữ cảnh hoặc ghi chú. Khi kiểm timeline, dành thời gian đọc theo độ dài thẻ và câu mẫu thực tế.
- **Passive Listening (`PL-01`)** giữ bố cục café ổn định. Sprite theo người nói, người nghe và eye-line. Chia câu theo audio, làm nổi cụm khi giúp hiểu nghĩa. Giữ mặt người nghe đủ sáng để đọc phản ứng.
- **Your Turn (`S10 / TPL-05`)** lấy mốc câu hỏi dứt → 7.0 s để tự đáp → hiện đáp mẫu hai dòng đồng thời với voice. Đo khoảng tự nói từ âm cuối câu hỏi, rồi kiểm riêng khoảng giữ chữ.

---

### 5.4. Cue chuyển phần toàn tập — chapter choreography

Tám chức năng gồm hoàn tất, dư âm, chuyển cảnh, nhận diện, hướng dẫn, chuẩn bị, hoạt động và đối chiếu. Gộp các chức năng tương thích theo cảnh. Giữ khoảng nghỉ cảm xúc cần thiết. Pass nghe sạch sang đọc theo chỉ dùng một lời nhắc ngắn trong cùng nhận diện Listen Again, rồi mới hiện chữ. Thời gian học tính từ cue học tương ứng.

Dùng cùng chất liệu scrapbook, tên chương và một dòng nhiệm vụ cạnh một cụm hình minh họa. Chữ và đồ họa tách lớp trong Vidkit. Khi lời dẫn chạy, chỉ mở nhẹ thành phần theo ý câu. Bỏ hộp thoại đen và thanh tám bước của blocking. Giọng Learning Guide dùng Jessica hiện hành, ấm, đều và có khoảng ngắt theo cụm. Giọng Gemma bộc phát theo cảm xúc; sang POV sau khi hướng dẫn đã dứt.

| Cue | Khung mở riêng và copy | Đồ họa và điểm bàn giao |
|---|---|---|
| TR-27 · ORI-01 | 02 · EXPLORE · **The Corner Notebook** · Five phrases from today's story. | Polaroid kết truyện và năm tab trống. Dứt lời mới vào CK đầu; giữ mốc 2,80 s chuẩn bị của trang học. |
| TR-29 · ORI-02 | 03 · LISTEN · **Listen Again** · First listen. Then read along. | Headphone và hai tab. Sau “screen” mở Pass 1 sạch, tắt nhạc khi nghe. |
| TR-30 · ORI-03 | **Listen Again · Read Along** | Giữ cùng trang, đổi tab sau lời nhắc. Audio và transcript Pass 2 vào theo cue; không thêm khoảng chờ cố định. |
| TR-31 · ORI-04 | 04 · REMEMBER · **Comic Recall** · Can you remember the phrases? | Thẻ dấu hỏi chưa có câu thật. Hết lời dẫn mới mở câu đầu; giữ 4,6–6,0 s từ âm cuối câu hỏi, 2,1–2,8 s đọc đáp án. |
| TR-33 · ORI-05 | 05 · SPEAK · **Your Turn** · Join the conversation. | Hai bóng thoại trên giấy. Hết giọng dẫn mới mở POV Gemma và câu hỏi. Giữ đủ 7,0 s tự đáp. |
| TR-34 · ORI-06 | **Your Takeaways** · năm cụm | TPL-06-reading, Jessica hướng người học đọc lại. Giữ 22 s sau lời dẫn. CTA nằm sau vùng học, trong Gemma’s Goodbye và TPL-08. |

TR-28 giữ nhịp chuyển giữa năm mục Notebook. TR-32 giữ câu hỏi → tự nhớ → đáp án → đối chiếu. TR-35 đóng sổ về cảnh chào ở café. [Tám câu và cấu hình giọng](en/05b_VOICE_PRODUCTION.md#5-pickup-bổ-sung-cho-v221).

### 5.5. Musical score & sound design — The Corner Stories

**Đích âm thanh:** animated urban sitcom ấm, tinh nghịch, có nhịp hài và cá tính. Âm nhạc kể chuyện, không chỉ chạy nền và duck. Thiết kế đối lập có đà → hụt hẫng → ấm → checklist dồn → deadpan trống → gallery hụt → chợ mở → thư thái → học tập. Các source chưa được audition/đối chiếu license trong bản sửa này; mã MUS/FX là cue logic, không khẳng định file tồn tại. Đối chiếu và đồng bộ `06b_AUDIO_DESIGN.md` trước khi build; không sửa voice block.

#### 5.5a. Musical identity và score palette

| Motif | Nhạc cụ / tính cách | Biến thể |
|---|---|---|
| MAIN — The Corner | Guitar/keys ấm, brushed drums, bass nhẹ, melodic cell ngắn dễ nhớ | Arrival, discovery, ending reprise, Notebook sparse. |
| GEM — Gemma | Plucked synth hoặc guitar, light percussion, offbeat playful | Preparation, planning, discovery, không biến thành nhạc trẻ con. |
| CAP — Cap | Muted piano, pizzicato bass, brushed tick tiết chế | Sự quan tâm và dry humor; không bật motif ở mỗi câu Cap. |
| NB — Notebook | Cùng melodic cell MAIN, sparse keys/pluck, ít bass và nhịp | Chapter tag, đọc, tổng kết, farewell. |

Ưu tiên 3–5 source theme/variation tương thích về key/tempo/chất liệu, hoặc stems nếu nguồn hỗ trợ; số lượng không phải quota. Audition track thực, nghe điểm kết phrase, loop, pickup, cadence; không cắt nhạc giữa câu nhạc trừ chủ ý music dropout. Không lấy nhạc có vocal cạnh tranh thoại. Không bắt buộc mua/gen riêng từng cue, nhưng phải thay source khi không đạt thẩm mỹ.

#### 5.5b. BGM score sheet — full episode

BPM chỉ là điểm bắt đầu khi chọn nhạc, không retime voice để khớp beat. `OFF` nghĩa music off, ambience giữ nếu đúng không gian. Mỗi dòng cần map source thực tế, license, in/out và bar/beat sau audition trong audio design; chưa map thì OPEN.

| Cue | Phạm vi | Style / năng lượng | Entry → development → exit | Source status |
|---|---|---|---|---|
| MUS-01 | S00–S01 chuẩn bị | GEM, indie-pop 108–120 BPM | City pickup → montage theo nhịp → perfume gag break → hero mirror → ping cắt nhạc. | Opening D giữ source đã duyệt; A/B mới nếu được duyệt. |
| MUS-02 | S02–S04 Beat 01–02 | OFF → single playful pluck 65–80 BPM | Ping ngắt → room tone/laptop → call sạch + Beat 01 không nhạc bi lụy; Beat 02 mở 1 nốt playful pluck đúng *"Actually..."*. | D baseline + pluck pickup. |
| MUS-03 | S04 Beat 03–06 | Cozy jazz / lo-fi jazz 72–88 BPM | Vào nhịp cùng montage Beat 03, accent nhỏ tại Beat 04 pajama reveal, thư giãn rộng ở Beat 05, kết phrase ấm tại Beat 06 trước `ENV-TR-04`. | OPEN audition (track có không gian nổi rõ trong montage). |
| MUS-04 | S05a–c | MAIN café acoustic 90–105 | Motif mới trên sáng thứ Bảy; chuông/Leo rõ, hạ nhịp ở xin lỗi, nhẹ dưới hồi tưởng CK; nếu vocal khó nghe thì mute. | OPEN audition. |
| MUS-05 | S05d–S06b | GEM playful plucks 105–120 | Pickup sau “plan for today”; tăng mật độ theo giờ lẻ/bakery, rhythmic ticks là accent chọn lọc, stop cùng scroll. | OPEN source/stem hoặc edit. |
| MUS-06 | S06c | OFF | Dropout rõ ở D01/D02; room tone duy trì qua câu hỏi, đáp và aftermath. Không nhạc nhắc cười; bảo vệ CK-05. | Silence/room tone, không cần track. |
| MUS-07 | S06d–S07b | MAIN pickup → suspension | Sau trấn an/CK-05 và Deal, bước chân dẫn qua match; nhạc đà ngắn, dừng khi chân khựng; hòa âm treo nhẹ hoặc OFF ở CLOSED. | OPEN audition. |
| MUS-08 | S07c–S08a | Discovery, warm acoustic 100–118 | Âm chợ xa trước, sau đó motif mở từ thưa tới rộng tại reveal; giảm dưới lời mời, giữ nhịp cho “I noticed”. | OPEN audition. |
| MUS-09 | S08b–c | Discovery/GEM-CAP playful | Montage cắt vào beat có ý nghĩa, giảm percussion ở gag quai; phrase mở ấm tại poster/đã mua, không đè CK-01. | OPEN audition/stems. |
| MUS-10 | S09a–d | MAIN reprise 85–100 | Chợ lùi, phố mở; nhạc để khoảng hở ở cất máy/CK-05, trở lại sau ice-cream payoff; cadence wide kết. | OPEN, thử motif opening phù hợp. |
| MUS-11 | Story→Notebook (`ORI-01`), TPL-02 | NB sparse 65–80 | Tag khi Polaroid đặt xuống, lót siêu mỏng hoặc rút êm dưới `ORI-01` để giọng `Jessica` ấm rõ; giảm lớp rhythm khi đọc. | OPEN audition. |
| MUS-12 | `ORI-02/03`, TPL-03 clean + transcript | OFF dưới audio nghe | Tag ngắn khi vào chương, lùi hẳn trước `ORI-02`, **OFF tuyệt đối** dưới cả hai lượt nghe truyện và `ORI-03`. | Không nhạc trong lúc nghe mẫu. |
| MUS-13 | `ORI-04`, TPL-04 Recall | NB short challenge tag | Tag vui trước `ORI-04` → OFF hoàn toàn khi tự nhớ (không countdown căng thẳng), release mềm sau reveal. | OPEN tag; không nhạc trong response. |
| MUS-14 | `ORI-05`, TPL-05 Your Turn | OFF / café room tone | Room tone café nhẹ qua `ORI-05`, im tuyệt đối cho **trọn `7.0s`** tự đáp sau câu hỏi Gemma. | Không cần score trong task. |
| MUS-15 | `ORI-06`, TPL-06 Summary | NB warm resolution | Motif thưa rất nhẹ sau `ORI-06` khi trang Summary ổn định trọn `22s` để chữ đọc đủ, cadence khi đóng sổ. | OPEN audition. |
| MUS-16 | TPL-07/08 | MAIN farewell 80–95 | Reprise ấm sau lời chào hoặc bed rất nhẹ; end screen kết phrase tự nhiên, không loop gãy. | OPEN audition. |

#### 5.5c. Five-layer sound design

| Bus logic | Nhiệm vụ | Quy tắc |
|---|---|---|
| AMB | Room tone, mưa, quán, phố, chợ | Có perspective xa/gần và L/J-cut theo không gian. Không bật/tắt mọi cut; tránh đột ngột mất nền khi chỉ đổi panel. |
| FOL | Gốm, kính, vải, giấy, bước chân, chuông | Sync đúng contact/frame; prompt Foley sạch §6.2c vẫn giữ nguyên, không bake nhạc/accents. |
| COM | Expressive comic accent | Swish vải/ink, bright tick, small pluck, pop có chất liệu; chỉ dùng khi thông tin/miếng hài cần. |
| TRN | Transition texture | Paper sweep, soft reverse texture, occlusion sweep; ưu tiên J/L-cut và âm nguồn thật, không whoosh mặc định. |
| MUS | Score/stinger | Musical phrase, dropout, anticipation, reprise. Stinger là âm nhạc riêng hoặc accent đã có, không lặp ding. |

**Voice là bus ưu tiên riêng.** CK và sample listening nghe rõ trên loa điện thoại. Dùng automation gain theo phrase và duck mượt khi cần, không chỉnh giọng/voice block, không brickwall từng câu. Các thông số dưới đây là starting points để audition, không chuẩn cứng: BGM dưới voice khoảng 12–20 dB theo RMS tương đương đoạn nói; bed ambience thấp hơn nữa nếu có masking; thử duck attack 80–150 ms/release 250–500 ms; kiểm cả mono. Đo loudness toàn video và true peak (tham khảo -14 đến -16 LUFS-I, <= -1 dBTP), không ép normalize gây mất tương phản. Peak không thay thế nghe. Không thêm SFX mạnh khi đang phát CK, câu hỏi, đáp mẫu hoặc thời gian tự nói. Không silent kỹ thuật nếu cần room tone tự nhiên.

#### 5.5d. SFX pickup manifest — nguồn cần audition/thu/gen

| Cue logic | Source dự kiến (chưa xác nhận có) | Điểm sync / xử lý |
|---|---|---|
| FX-14-WARDROBE | `comic-wardrobe-swish` / light fabric | S00 áo quăng/đổi lựa chọn; Opening D A/B riêng, không thay baseline. |
| FX-14-SPARK | `comic-soft-sparkle` | Reveal kính/áo hoặc poster, chọn một vài điểm có ý nghĩa; không dùng trên CK. |
| FX-14-COZY | `music-cozy-pluck` | Sau match búi tóc, thử thay bằng score note nếu phù hợp, không laugh track. |
| FX-14-DOOR | door chime + room perspective | Leo nói xong, cửa mở → ambience trong quán; đối chiếu nguồn cũ trước khi thu mới. |
| FX-14-PLAN | `comic-checklist-tick` | Nhấn 1:15/bakery theo row settle; không giả tiếng UI thật nếu UI không phát âm. |
| FX-14-STOP | score cut + actual room tone | S06 scroll stop; không thêm thud nếu làm mất dry joke. |
| FX-14-STREET | existing street / `foley-s07a-sidewalk-stop.mp3` | J-cut sau Deal; heel stop đúng pose. Tách bước đi và dừng nếu timing không khớp. |
| FX-14-MARKET | distant/near market ambience | Xa khi Cap liếc, mở stereo/clarity khi reveal; không recognizable speech. |
| FX-14-PAPER | `foley-poster-wrap` | Chuyển print → cuộn đã mua, tiếng giấy thực; có thể dẫn sang phố. |
| FX-14-POCKET | `foley-s09b-phone-pocket.mp3` | Vải và seam đúng lúc máy vào túi; kết trước callback. |
| FX-14-POLAROID | `transition-photo-paper-settle` | Ảnh vào trang sau story hold, chạm nhẹ/tape. |
| FX-14-PAGE | `transition-paper-turn` | Chapter turn và Recall reveal; variation khác nhau, không mỗi thẻ cùng âm. |
| FX-14-HEADPHONE | `transition-headphone-settle` | Notebook→Listen Again, dứt trước clean listening. |
| FX-14-TAG | MAIN/NB short musical tag | Chapter identity; không thắng/thua giả, không phát trong response. |

Giữ toàn bộ Foley vật lý ở §6.2c (bát, TV tùy nhu cầu, tách, điện thoại, bước chân, gốm, túi, mở sổ); thêm các source độc lập khi thử nghe chứng minh cần. Mỗi cue record filename, source URI/license, in/out, sync frame, gain, fade, bus và take/version. Không đánh dấu source đã có chỉ vì tên logic đã ghi.

#### 5.5e. Acoustic perspective & musical bridges — ENV v2.15

§5.5a–d giữ score palette và cue logic; bảng này điều khiển âm qua ranh giới môi trường. Tách riêng AMB outgoing/incoming, Foley contact và MUS bridge. Thử automation gain/EQ/pan hoặc pre-mix WAV nếu Vidkit không hỗ trợ; xác minh tool trước khi gán. Không coi thông số là kết quả audition. Không sửa voice block hoặc đưa lời người lạ nhận diện được vào nền.

| ENV / MUS | Acoustic perspective | Musical bridge / cue |
|---|---|---|
| 01 / MUS-01 (A/B) | Street xa: giảm high band và level khi qua mặt tiền, crossfade room 0,5–0,8 s. | GEM phrase pickup, không restart loop khi vào phòng. |
| 02 / MUS-02 (A/B) | Ping cắt nhạc; keyboard J-cut 0,2–0,4 s; room Gemma lùi khi panel Cap mở. | OFF/call sạch; không accent trên CK. |
| 03 / MUS-03 | Mưa có nguồn kính, TV xa, bát/vải gần. | Cozy pluck sau reveal nếu tăng gag; motif vào sau nhịp nhận ra. |
| 04 / MUS-03→04 | Rain gần rồi rút trước time match, morning street riêng. | Kết câu nhạc đêm, khoảng phân ngày, MAIN pickup trên kính sáng/mặt tiền. |
| 05 / MUS-04 | Street giảm clarity, chuông tại threshold, café từ xa→gần; thử fade 0,6–1,0 s. | Cùng phrase đi qua cửa; tránh nhạc fade-out/in vô cớ. |
| 06 / MUS-07 | Café tail 0,2–0,4 s, street J-cut, bước chân contact. | 1–2 musical bars hoặc phrase edit phù hợp tempo; nhấn bước/arrival, dừng khi chân khựng ở TR-17. |
| 07A / MUS-08 | Market distant: thử low-pass 2–4 kHz, level thấp hơn near 6–12 dB theo source; vẫn nghe phố trước. | Anticipation sparse, nhường thoại. |
| 07B / MUS-08→09 | Distant→near fade 0,8–1,5 s theo approach; tăng clarity, độ rộng vừa phải; cờ/gốm đúng vị trí. | Discovery mở phrase/stem tại entry wide, không đạt peak trước “Okay, let's go!”. |
| 08 / MUS-10 | Near market L-cut 0,5–1,0 s, giảm clarity thành distant; phố/bước chân tiếp quản. | MAIN reprise dẫn ra ngoài, giữ room cho schedule gag. |
| 09 / MUS-11 | Phố lùi sau story hold, photo/paper settle đúng contact. | MAIN cadence → NB variation cùng melodic cell, không bắt buộc crossfade hai track khác key. |
| 10 / MUS-15→16 | Paper close dứt, café room tone trước lời chào. | NB kết phrase → MAIN farewell, giữ CTA sau voice. |

Thử low-pass và gain trên ambience chứ không lọc voice. Kiểm mono/phone; stereo width chỉ là hỗ trợ, không dùng hiệu ứng phase gây triệt tiêu. Các cue mới phải map source thật, onset/offset, bar/beat, license, gain/fade/EQ automation và sync frame. Audition bản có voice, bản mute score và full mix; không lấy số LUFS baseline làm bằng chứng creative PASS. Nhạc ở travel/arrival có thể nổi rõ khi không thoại, hạ lại trước speech; không lấp intentional silence.

### 5.6. Nhịp và khoảng thở toàn tập

Mốc đo dùng bản Final Pacing ở §8. Kiểm lại khoảng thở khi thay pose hoặc cue. [Quy tắc nhịp AMN-15](../../../Channel/README.md#nhịp-và-khoảng-thở-trong-toàn-tập) · [Timeline Final Pacing](en/timeline.final-pacing.json)

- **Story Experience.** Giữ opening D. Sau cuộc gọi giữ dư âm trước khi sang kính đêm. Ở café, thử nhịp mắt và tách giữa các lượt. Giữ Cap trước deadpan, nán lâu hơn ở reveal chợ để khán giả nhìn xong rồi mới nghe câu mới. Wide kết giữ khoảng 2,5 s sau thoại trước khi mở Notebook. Với thoại mới, bàn đọc dấu ngắt ý và phản ứng theo cut, khởi đầu 0,2–0,6 s trong câu và 0,4–1,2 s giữa các lượt nếu hợp diễn xuất.
- **The Corner Notebook.** Mỗi thẻ hiện ngữ cảnh trước. Cụm vào cùng voice, giữ thêm khoảng 1 s, rồi mới lộ nghĩa khoảng 2,8–3,2 s. Ví dụ kế tiếp hiện 4–4,6 s, sau đó thu ví dụ để người học đọc lại cụm và nghĩa 2,8–3,1 s. Các state giữ cùng trang giấy và ảnh ngữ cảnh. Đầu chương có 2,80 s từ khi trang ổn định đến lượt đọc đầu.
- **Listen Again.** Chime, khung nghe đã vào rồi mới phát câu đầu. Giữ toàn bộ lượt sạch trước lượt có transcript. Thử 1,95–2,26 s từ hết file phát đến file kế, cộng/trừ phần im đã có khi kiểm bằng tai. Khoảng đổi lượt hơn 3 s, có bố cục phân biệt. Giữ ổn khung và chữ, không dùng zoom theo từng câu. Passive Listening dùng khoảng theo nguồn tập, giữ bố cục nghe ổn định.
- **Comic Recall.** Đầu chương ổn định khoảng 2,48 s trước prompt đầu. Phân thời gian tự nhớ 4,6 / 5,4 / 6,0 / 4,5 / 6,0 s theo câu. Giữ đáp án để đối chiếu thêm 2,1–2,8 s sau take, rồi mới chuyển câu kế.
- **Your Turn.** Giữ POV và tình huống khoảng 2,4 s trước câu hỏi. Chừa 7 s để tự nói tính theo âm lời, sau đó hiện đáp mẫu và giữ 3,45 s sau take để đọc hoặc tự nói lại.
- **Summary → Closure → End Screen.** Tổng kết giữ 22 s, năm cụm và nghĩa trên cùng trang. CTA xuất hiện ở End Screen, sau khi đã có lời chào và nhịp kết của câu chuyện. Kiểm đọc Summary và CTA trên điện thoại trước khi khóa.
- **Khoảng giữa các chương.** Gộp chức năng theo §5.4. Trang mở đứng riêng trước bài đầu; lượt nghe thứ hai chỉ dùng lời nhắc và chuyển tab.

### 5.7. Full-Episode Transition Cue Sheet — execution contract v2.15

Mỗi dòng là direction thực thi, không phải timecode đã đo hoặc preset đã có. `E-out` = ease-out để settle; `E-io` = ease-in-out; `CUT` = 0 frame transition, có thể có hold trước/sau. Durations ở 30 fps, tính từ action/sound/voice anchor thực tế. `A/B` = chỉ candidate opening, không chạm bản D. §5.4 quyết định chapter states; §5.5 quyết định score. Với tất cả ranh giới, giữ hình/âm cũ đủ để hoàn tất ý, rồi chuyển và settle trước hoạt động kế. Không lấy thời lượng từ khoảng học. Một hiệu ứng chưa có phải test capability hoặc compositing clip frame-deterministic; không biến thành cut tĩnh vô điều kiện chỉ vì thiếu preset.

| ID / ranh giới | Screen states → transition | Motion, thời lượng thử | Sync sound / settle | Source / phương án thực thi |
|---|---|---|---|---|
| TR-01 S00 street → apartment (A/B) | ENV-TR-01: street → facade/window → interior | Multiplane + threshold bridge, 3–4 s thử | City → room, GEM pickup | §5.8/6.2e; A/B only. |
| TR-02 S00 thử đồ → phụ kiện (A/B) | Áo reject → panel lựa chọn → kính/tay | Intrusion 6–12f E-out, rhythmic cuts | Vải + nhịp MUS-01; không chime mọi ô | Opening D giữ; A/B chỉ nếu thêm variation rõ. |
| TR-03 S00 perfume → mirror (A/B) | Spritz → reaction hold → mirror pose | CUT hoặc panel expansion 8–14f | Gag break, nhạc quay lại sau tiếng cười | Giữ dư âm gag D, không thêm mouth animation. |
| TR-04 S01 ready → ping → S02 (A/B) | ENV-TR-02: watch → phone inset → cross-space Cap panel | Ping intrusion 6–10f; không gian Cap reveal/expand, 1–2 s thử | Ping cắt score, keyboard J-cut | §5.8; D baseline giữ nguyên. |
| TR-05 S02 → S03 (A/B) | Laptop detail → call split → Gemma | Eyeline/action cut, collapse 8–12f nếu split | Keyboard rút, voice L-cut, room tone | Bảo toàn D; không tự thay thoại/UI call. |
| TR-06 | S03 → S04 Beat 01–03 | Gemma nhận hẹn → hạ điện thoại (`Beat 01`) → nảy ý (`Beat 02`) → prep montage (`Beat 03`) | Collapse 8–14f sau S03; cut theo nhịp hành động/nhạc cozy jazz `~8–13s` tổng | Đuôi lời dứt, room tone + sigh (`FP-S04-01`), pluck tại `Actually...` (`FP-S04-02`), Foley mì/nước/vải | S04 micro-story Beats 01–03; không bật mưa trước khi vào phòng ngủ/sofa. |
| TR-07 | S04 Beat 03 → 04 → 06 | ENV-TR-03: cuối montage (`Beat 03`) → match cut búi tóc sofa (`Beat 04`) → ăn mì (`Beat 05`) → tĩnh thưởng thức (`Beat 06`) | Graphic match CUT ở búi tóc tại **Beat 04**, giữ gag `2–3s` + Beat 05–06 `6–8s` | Musical accent nhỏ sau gag reveal, TV/mưa/lo-fi jazz có không gian, `"You know what? This isn't so bad."` | Đặt match cut vào **cuối montage chuẩn bị** làm payoff thật, không dùng để nhảy cóc. |
| TR-08 S04 Beat 06 → S05a | ENV-TR-04: sofa → kính đêm → bình minh → phố ướt → mặt tiền café | 3–5 s shot chain có camera lead/arrival | Mưa lùi, phân ngày, morning sound + motif | §5.8/6.2e; gen matched inserts nếu thiếu. |
| TR-09 S05a → b | ENV-TR-05: Leo/cửa → threshold → interior establish → bàn | 2–3 s spatial threshold crossing | Chuông đúng ngưỡng cửa, street→café perspective | §5.8/6.2e; không chuông + static jump. |
| TR-10 S05b coffee → apology | Two-shot → góc theo mắt Gemma xuống tách → reverse gần Gemma | Cut trong khoảng ngắt trước “Wait”, giữ Gemma qua câu đáp của Cap | Thoại gốc và room tone nhẹ. Cap offscreen ở “Your usual” | Hai plate POV / reaction; cắt khỏi layout proof PROOF-COFFEE trong candidate. |
| TR-11 S05b → c | Cap hỏi → Gemma reverse | Eyeline CUT, pose vui→dịu | Lời đáp tự nhiên, CK-01/02 stable | Reverse art-05-01; không bắt buộc flashback. |
| TR-12 S05c → d | Gemma reverse → mở two-shot tay lấy máy | 10–16f expansion hoặc CUT theo tay | Sau “pretty chill”, pickup MUS-05 sau câu chuyển | Phone-turn anchor, giữ hai tách. |
| TR-13 S05d → S06a | Two-shot → phone presentation | Match on action CUT, insert tách nếu cần 8–10f | Tách contact, note nhịp giờ lẻ | ART-06-01; không cắt lặp vì đổi mã beat. |
| TR-14 S06a → b | Setup thu trái → phone inset phải → rows scroll | 10–16f E-out; UI travel 8–18f theo ngón | Tick nhóm hàng, score tăng mật độ rồi stop | Page + phone-action-sheet; screen quadrilateral và matte tay. |
| TR-15 S06b → c | Scroll stop → Cap reads → looks up → Gemma split | CUT reset; reveal 8–12f E-out sau câu hỏi | MUS-06 OFF; hold 0,8–1,2s thử trước câu; 1–2s aftermath theo take | Cap hero/acting sheet, Gemma sheet, không morph. |
| TR-16 S06d → S07a | ENV-TR-06: Deal → row → travel montage → tên gallery → arrival | 2,5–4 s; cuts theo action/phrase | Street J-cut, footsteps, musical bridge | §5.8/6.2e; tên trung tính, không CLOSED. |
| TR-17 S07a → b | Arrival → halt → sign | CUT theo chân dừng; sign inset 6–12f | Heel check, score stop/suspension | ART-07-01, chữ biển layer riêng; đủ đọc. |
| TR-18 S07b reaction | Sign + Gemma → cô kiểm lịch | Inset shift/collapse 8–12f, settle | Room tone/phố; OFF hoặc sparse note, không fail buzzer | Gemma phone plate; giữ vỏ máy/pose. |
| TR-19 S07b → c | ENV-TR-07A: Gemma hụt → Cap nghe → eye-line | Eyeline CUT, giữ phát hiện trước reveal | Market xa J-cut | Cap considers/across-street; §5.8. |
| TR-20 S07c → S08a | ENV-TR-07A: Cap → inset chợ → wide across-street | Giữ inset tổng 3 s sau What? như candidate holds, mở wide trước thoại | Âm chợ xa, MUS-08 anticipation | §5.8; đây là phát hiện, chưa đi qua đường. |
| TR-21 S08a → b | ENV-TR-07B: sau đồng ý → approach/crossing → market entry → interior wide → montage | 3–5 s approach/arrival thử, montage tiếp theo | Âm chợ từ xa đến gần, discovery phrase mở đầy đủ | §5.8/6.2e; không across-street → mug trực tiếp. |
| TR-22 S08b → c | Quai → Gemma eyeline → poster → print acquired | Inset replacement 8–14f, graphic match giấy CUT | Gốm tail, giấy, discovery accent; CK-01 stable | art-08-02 print page/hero; match cùng bản in. |
| TR-23 S08c → S09a | ENV-TR-08: rời quầy → exit threshold → occluder → phố | 1,5–3 s tracking/occlusion | Market L-cut, street steps, MAIN bridge | §5.8/6.2e; không static jump. |
| TR-24 S09a → b → c | Walking → phone inset → pocket action → shared | 3,00 s chia 0,86 / 1,20 / 0,94 s; giữ khung qua lúc buông tay | Cloth sync nếu có take; two-shot ổn định trước lời bỏ lịch | ART-09-01 sheet, ba pose giữ cùng một miệng túi. |
| TR-25 S09c gag | Shared CK-05 → reaction → shared payoff | Pose CUT hoặc 8–12f reaction panel sau CK | Khoảng trống ở punchline; motif quay lại sau laugh | ART-09-02, giữ cuộn giấy và hướng đi. |
| TR-26 S09c → d | Two-shot → rear wide | Hard reset CUT hoặc pullback nhẹ có layer thật | Phố và MAIN cadence; 2,5–3,5s thử sau thoại | Rear wide, giữ dư âm độc lập chapter transition. |
| TR-27 Story → Notebook | Polaroid, năm tab trống → ORI-01 → CK đầu | Paper reveal trên nền sổ | ORI-01 trước CK đầu | Năm tab trống; xem §5.4. |
| TR-28 | Notebook item boundary | Current card → next card | Paper slide/turn 10–18f E-out | Paper rất nhẹ/không âm; sau cửa sổ đọc | TPL-02, chữ vector; không làm nhỏ font. |
| TR-29 Notebook → Listen Again | Trang headphone → ORI-02 → nghe sạch | Mở trang headphone | ORI-02 → nghe sạch | Giữ bài đầu ngoài trang mở. |
| TR-30 Clean → Read Along | ORI-03 trong bố cục Listen Again → Read Along | Đổi tab trong cùng trang | ORI-03 → audio và transcript | Nhịp theo take; xem §5.4. |
| TR-31 Listen Again → Recall | Trang dấu hỏi → ORI-04 → câu hỏi | Thẻ dấu hỏi | ORI-04 trước câu hỏi | Giữ đầy đủ cửa sổ tự nhớ. |
| TR-32 | Recall item reveal/next | Question hold → answer → next card | 6–10f peel tại cue, 10–16f turn giữa mục | Không tick countdown; giữ đáp án sau voice | TPL-04, không lấy transition từ response. |
| TR-33 Recall → Your Turn | Trang Your Turn → ORI-05 → Gemma POV | Hai bóng thoại rồi mở POV | ORI-05 dứt trước câu hỏi Gemma | Đủ 7,0 s tự đáp. |
| TR-34 Your Turn → Summary | Summary sạch CTA → ORI-06 → đủ 22 s đọc | Ổn định trang đọc TPL-06-reading | ORI-06 rồi đủ 22 s | CTA mở sau khi hết cửa sổ đọc, ở TPL-07/08. |
| TR-35 Summary → Closure | ENV-TR-10: page → book cover → café wide/closure | 1,5–2,5 s physical paper-to-world | Paper + MAIN reprise; voice sau settle | §5.8/6.2e; không trừ thời gian đọc Summary. |
| TR-36 Closure → End Screen | Farewell → booklet + native zone | Booklet entry 10–16f, kết tĩnh | Musical cadence tự nhiên; giữ 12s thử | TPL-08, kiểm native zone Studio. |

**Cue implementation fields:** mỗi TR ghi actual `start_frame`, `end_frame`, outgoing/incoming source + crop, z-order/matte, curve, sound cue ID, voice/CK guard, settle start/end, output preview và trạng thái. Mốc trong §8 là baseline; không copy timestamp cũ vào revision khi voice/cut thay. Kiểm transition đầu/giữa/cuối và không có flash đen/gutter hở, lớp sai hoặc méo ảnh. Với J/L-cut ghi riêng audio in/out, không trộn hai thoại đối kháng. Với chuyển ngày phải đọc được thời gian/không gian mới. Với chuyển chương, đếm cửa sổ học sau settle.

### 5.8. Cinematic Environment Transition Director's Beat Sheet — v2.15 (normative)

**Đây là sequence direction, không phải danh sách effect.** Các mốc sau tính tương đối từ lúc beat cũ đã hoàn tất, tại 30 fps. Hold diễn xuất, thời gian đọc và tự nói đứng ngoài các cửa sổ chuyển cảnh này. Dùng timeline thực tế để khóa frame; không ép tổng runtime. Mỗi sequence có shot chain, điểm nối và sound bridge độc lập. Chỉ ENV-TR-01/02 là opening candidate A/B; ENV-TR-03 bảo vệ gag match cut; ưu tiên 04/05/06/07/08. Các cửa sổ là điểm bắt đầu để dựng, không phải quota hoặc kết quả đo.

| ENV ID | TR liên kết | Mục tiêu điện ảnh | Cửa sổ thử | Job |
|---|---|---|---|---|
| ENV-TR-01 | TR-01 | Đi từ khu phố đến đúng căn hộ | 3–4 s | ENV01 |
| ENV-TR-02 | TR-04/05 | Hai địa điểm cùng thời gian; liên kết bằng tin nhắn | 1–2 s sau ping/thoại tò mò | ENV02 |
| ENV-TR-03 | TR-06/07 | Ellipsis hài từ đồ đi chơi sang đồ ngủ | 1–2 s nhận ra gag | ENV03 |
| ENV-TR-04 | TR-08 | Cảm nhận hết đêm và bắt đầu sáng thứ Bảy | 3–5 s | ENV04 |
| ENV-TR-05 | TR-09 | Cảm giác đi qua cửa vào quán | 2–3 s | ENV05 |
| ENV-TR-06 | TR-16 | Rời bàn, đi phố, đến gallery | 2,5–4 s | ENV06 |
| ENV-TR-07A/B | TR-19–21 | Phát hiện từ xa → quyết định → thực sự đến chợ | A: giữ 3 s inset như bản holds; B: 3–5 s sau đồng ý | ENV07 |
| ENV-TR-08 | TR-23 | Rời không gian chợ ra vỉa hè | 1,5–3 s | ENV08 |
| ENV-TR-09 | TR-26/27 | Truyện thành ký ức trong sổ | 2–3 s sau wide hold | ENV09 |
| ENV-TR-10 | TR-35 | Sổ đóng, quay lại thế giới café | 1,5–2,5 s sau Summary | ENV10 |

#### ENV-TR-01 · Street → apartment (Opening A/B)

- **Departure (0–1,1 s):** street wide, chiều thứ Sáu; camera track/push tới mặt tiền tòa nhà. Gần: cột/cành cây; giữa: mặt tiền; xa: skyline. Giữ hướng dịch chuyển và đường chân trời. Không zoom một ảnh phố tùy ý để giả bay xuyên nhà.
- **Passage (1,1–2,5 s):** match vào một ô cửa sổ có hình học và ánh sáng khớp nội thất; cận khung cửa chiếm khung, dùng che khuất ở cột/khung cửa để đổi shot nếu địa hình không cho camera liên tục. Không giả camera xuyên kính nếu phản xạ/hình học không hỗ trợ.
- **Arrival (2,5–3,5 s):** mở không gian phòng và reveal Gemma chuẩn bị theo shot D. City L-cut giảm sáng âm và độ gần; room tone vào trước khi montage bắt đầu. Nhạc GEM pickup nối đúng downbeat. Giữ approved D riêng, không thay baseline trước khi Owner duyệt.

#### ENV-TR-02 · Gemma → Cap (Opening A/B)

- Kết “Huh? A text?” theo take. Giữ Gemma và phone inset, ping đã cắt BGM; keyboard J-cut khoảng 0,2–0,4 s trước hình Cap. Panel Cap mở ở vùng phải, ánh sáng lạnh hơn có nguồn từ màn hình; Gemma thu về trái, rồi panel Cap mở rộng chiếm canvas trong 0,5–0,8 s. Giữ mặt khỏi đường viền.
- Laptop error là điểm nhìn đến, settle rồi vào lời Cap. Hai không gian khác nhau cùng tồn tại; không tạo montage đi đường giả. TR-05 vẫn giữ call/split continuity và CK-03/04. Không thay thoại hoặc UI call đã duyệt; giữ A/B.

#### ENV-TR-03 · *Operation: Save Friday* & Payoff búi tóc (`S04 Beat 01–04`, `v2.21`)

- **Từ hạ điện thoại → nảy ý → montage chuẩn bị (`Beats 01–03`):** Gemma hạ điện thoại (`FP-S04-01`), nhìn bộ đồ đi chơi rồi nhìn bếp rồi TV/sofa qua hai inset (`FP-S04-02` *"Actually..."*). Chuyển sang *Operation: Save Friday* (`3–5s`, không thoại): xé gói mì, rót nước vào tô sứ, bấm remote trong cận tay giấu trang phục với cozy jazz + Foley đồng bộ. **Không nhảy cóc trực tiếp từ cửa sang sofa.**
- **Graphic match payoff ở cuối montage (`Beat 04`):** Đặt cú `match cut` giữ nguyên kiểu tóc búi cầu kỳ (và ngôi sao má phải) vào **cuối montage chuẩn bị** — cắt cứng sang `Gemma` trong bộ đồ ngủ tím họa tiết sao trên sofa để biến công sức làm đẹp ban nãy thành một cú *reveal* hài hước đúng nghĩa (`2–3s` giữ hình), rồi mới vào `Beat 05–06` ăn mì/cười/tận hưởng trước `ENV-TR-04`. Không dissolve/morph mặt.

#### ENV-TR-04 · Friday night → Saturday morning (PRIORITY)

**Chuỗi canonical VP-030.** Sau Beat 06 và dư âm, kính mưa 1,45 s → bình minh trên mái phố 1,30 s → phố ướt 1,50 s. Mặt tiền café giữ riêng. [Clip VP-030](../owner-review/cinematic-lighting/pilot01-dawn-transition-1080p.mp4).

**Triển khai ENV-TR-04 · 4,25 s.** Sau khi Gemma dứt câu và giữ sofa, timeline đi qua **kính mưa 1,45 s → mặt trời trên mái phố 1,30 s → wide phố ướt 1,50 s**. Mặt tiền café giữ 2,81 s riêng để khán giả biết đã đến đâu. Lúc cắt khỏi kính, mưa đã rút; ambience buổi sáng mở từ wide phố, “Morning!” giữ đúng khoảng sau khi cắt vào bàn. Thời lượng phía sau Opening D tăng 3,15 s, thoại từ café về sau dời theo hình. Các tệp, lời và thứ tự take giữ nguyên.

Ánh sáng chuyển động ở ba bề mặt. Trên kính, giọt kéo xuống và phản chiếu đèn trôi nhẹ phía sau. Trên mái phố, vùng sáng tăng theo hướng mặt trời rồi ổn định. Trên đường ướt, đốm phản chiếu chạy dọc mặt đường trong lúc camera mở. Bốn lớp RGBA do production tạo từ hình học có alpha, dùng Vidkit group/screen với khóa position/opacity. Nguồn kính VA-307 và artwork ngày VA-328/329 đủ cho bố cục này; sợi mưa, quầng mặt trời và các vùng phản chiếu là những lớp mới VA-719–722. [Timeline full](en/timeline.dawn-cut.json) · [Project VP-030](en/produce/VP-030_dawn-cut/project.json)



**Bản xem v2.17.** Full MP4 1080p30 dài 7:31,75, giữ Opening D và 90 voice cue. Đoạn chuyển nằm từ 0:51,12 đến 0:55,37. Clip review đi từ câu cuối trên sofa qua mặt tiền tới lời chào đầu café. 72 caption cue tiếng Anh ở track riêng. [Clip chuyển đêm/sáng](../owner-review/cinematic-lighting/pilot01-dawn-transition-1080p.mp4)


#### ENV-TR-05 · Café exterior → interior (PRIORITY)

**Hero transition: threshold crossing.** Chốt sơ đồ sidewalk → cửa Leo → lối trong → bàn Cap; cửa mở hướng nào, window light từ đâu; giữ mặt Leo khi chào. Không dịch ảnh two-shot nguyên khối để giả camera.

| Relative time thử | Shot / camera | Sound / score |
|---|---|---|
| 0–0,6 s | Sau greeting, wide/medium ngoài cửa: Gemma vào hướng đã khóa, camera track/push tới khung cửa. | Bước chân, cửa có tiếng tay/cửa nếu thấy hành động. |
| 0,6–1,3 s | Threshold plate: cạnh cửa/cột ở near plane lướt qua; interior thấy qua aperture. Che kín khung ở điểm đổi plate, giữ sign vận tốc camera. | Chuông đúng khi cửa mở/qua ngưỡng; street giảm clarity. |
| 1,3–2,2 s | Khung cửa rời canvas, interior establishing nhìn từ lối vào, hướng ánh sáng khớp exterior. Reveal bàn Cap trong depth. | Café room bed mở từ xa đến gần, decay chuông tự nhiên. |
| 2,2–2,8 s | Match eyeline/động tác hoặc cut có continuity vào café two-shot; settle trước “Morning!”. | MAIN acoustic nối phrase; tách chỉ khi chạm thật. |

**Compositing:** foreground door jamb/matte + clean threshold + interior plate overscan; near chuyển nhiều nhất, far ít nhất; che plate swap đủ kín, không flash đen/gutter, không lặp Gemma/Leo. Nếu không thể giữ phối cảnh liên tục, dựng 3-shot action bridge (tay mở cửa → interior nhìn từ cửa → bàn) thay vì giả wipe. Bắt buộc có passage và arrival; không chấp nhận chuông + static jump.

#### ENV-TR-06 · Café → gallery (PRIORITY)

**Hero transition: travel ellipsis bằng nhịp nhạc.** Sau “Deal” và hold phản ứng, dùng đoạn ngắn không thoại để đưa khán giả từ kế hoạch đến địa điểm thật.

| Relative time thử | Shot / camera | Sound / score |
|---|---|---|
| 0–0,5 s | Phone insert, Art Exhibit row ở điểm neo; ngón đã settle. | Cup/café tail, MAIN travel pickup. |
| 0,5–1,3 s | Low-angle hai đôi giày bước trên sidewalk (SAT-OUT), 2–3 pose đúng hướng; cut on step, không trượt bàn chân. | Street J-cut, bước đúng contact; nhạc nhịp nhẹ. |
| 1,3–2,2 s | Lateral track qua kiến trúc/vật tiền cảnh, silhouette hoặc reflected pedestrians nếu có staging hợp. | Cùng phrase, ambience phố liên tục. |
| 2,2–2,8 s | Biển tên gallery trung tính, graphic match màu/shape hoặc vị trí với row. Không lộ CLOSED. | Musical phrase dẫn vào arrival. |
| 2,8–3,5 s | Arrival wide đúng trục cửa và hướng Gemma dẫn; settle trước “Here we are!”. | Nhạc giữ đà cho TR-17, dừng theo chân khựng; không dừng sớm spoil gag. |

Không cần mô tả cả hành trình; 2–3 insert có động cơ + arrival là đủ nếu đọc rõ. Nếu graphic match gượng, giữ phone → bước → phố → arrival; không bỏ luôn travel bridge. Cùng outfit, giày, hướng bước, ánh sáng tiến hợp lý. CLOSED chỉ hiện ở TR-17/18.

#### ENV-TR-07A/B · Gallery → art market (PRIORITY, signature reveal)

**Tách hai sự kiện:** A = nhìn thấy bên kia đường; B = quyết định và di chuyển đến đó. Không rút 3 s hold Owner vừa yêu cầu thành tốc độ effect; không cho nhân vật đã ở chợ trong lời mời.

**A · Discovery.** Cap nghe âm chợ xa, eyes shift, “Hey. Look across the street.” → “What?” → mở inset market dưới vùng mặt Cap (~0,7–0,86 s tùy bản thử), tổng 3 s kể từ onset. Giữ source đúng trục từ cửa gallery: foreground vai/cửa, roadway ở giữa, chợ phía đối diện. Mở rộng ra OTS wide, không stretch inset; giữ dialogue “Oh! Is that an art market?” / “Want to take a look?” / “...It's not on the list.” / “I noticed.” / “Okay, let's go!” trong trạng thái **chưa đi qua đường**, có reaction theo take. Âm chợ vẫn là distant perspective; nhạc anticipation không đạt đỉnh trước quyết định.

**B · Approach & arrival (sau “Okay, let's go!” và phản ứng).**

| Relative time thử | Shot / camera | Sound / score |
|---|---|---|
| 0–0,7 s | Hai người chuyển hướng khỏi cửa; cut trên bước đầu hoặc shoulder turn nếu pose hợp. | Bước chân, MUS-08 pickup. |
| 0,7–1,7 s | Crossing ellipsis bằng low-angle sidewalk/đường, hoặc wide qua vai có điểm sang đường an toàn và screen direction rõ; không cần mô phỏng walk cycle. | Street ambience giữa hai điểm, chợ rõ dần. |
| 1,7–2,8 s | Approach từ lối vào chợ: canopy/cờ và cạnh sạp gần máy, near/mid/far track/push, giữ trục và layout nhất quán với wide xa. | Distant→near market crossfade theo distance, mở nhạc discovery. |
| 2,8–3,8 s | Entry qua mép sạp/cột che một phần khung, reveal interior wide đầy màu, nhận ra đã đến; giữ một nhịp nhìn trước montage. | Âm chợ gần, cloth flutter cục bộ, MAIN/discovery đạt phrase peak. |

Sau arrival mới dựng TR-21 montage flags/crafts → Gemma → Cap pottery. Không zoom wide bên kia đường tới mức biến thành interior giả; cần plate entry/interior riêng. Nếu continuity camera không đạt, 3-shot approach ellipsis rõ hướng và entry wide vẫn được, không dùng inset lâu rồi nhảy sang cốc. Đừng làm âm market near ngay khi Cap còn đứng bên gallery; không đưa phương tiện qua nhân vật hoặc tạo hướng đi nguy hiểm chỉ để làm wipe.

#### ENV-TR-08 · Market → street (PRIORITY)

- **Departure 0–0,6 s:** sau poster-acquired và câu chốt S08c, wide/medium rời quầy, cuộn giấy bên tay trái Gemma, phone bên phải nếu đã thiết lập; xác định lối ra và hướng bước theo layout. Không đảo screen direction tùy tiện.
- **Passage 0,6–1,5 s:** camera lateral track theo hướng hai người, cột hoặc vải treo sát máy qua foreground; mask che đủ vùng đổi cảnh, đổi plate phía sau khi full occlusion, giữ cùng sign vận tốc. Không dùng poster roll nhỏ để che toàn màn hình nếu phối cảnh vô lý. Nếu không có vật che đủ, dựng exit threshold → sidewalk bằng action match và sound bridge, không cắt từ quầy gốm thẳng ra phố.
- **Arrival 1,5–2,5 s:** reveal sidewalk, market ở phía sau/rìa đúng geography, đi cùng hướng với poster roll. Near crowd lùi thành distant, bước chân và phố tiếp quản; MAIN reprise bắt đầu phrase, giữ trước câu hỏi của Cap. TR-24 cất máy vẫn giữ 3,00 s như bản holds, không rút để bù transition.

#### ENV-TR-09 · Story → Notebook (TR-27, không nhân đôi TR-26)

- Giữ wide kết và tiếng cười đã lắng theo TR-26 (2,5–3,5 s thử riêng). Sau khi truyện kết, 0–0,7 s: crop/reframe toàn wide thành ảnh in có viền Polaroid, không làm mất silhouette; nền phố chuyển thành giấy ở vùng ngoài ảnh, không dissolve nhân vật.
- 0,7–1,7 s: ảnh đi vào trang scrapbook theo quỹ đạo ngắn, có shadow tiếp xúc đúng layer; tape/page settle 1,7–2,5 s. Paper Foley đúng contact, MAIN cadence chuyển NB variation. Ảnh là lớp rời; chữ vector hiện theo logic TPL-02, không bake.
- Giữ cửa sổ 2,80 s của trang học sau khi ORI-01 dứt và trang học ổn định; trang mở dùng năm tab trống. Không biến thành inset template mới trượt toàn trang; phải thấy liên kết cùng bức ảnh story. Không làm ảnh kết trở thành CTA sớm.

#### ENV-TR-10 · Summary → café closure (TR-35)

- Sau đủ 22 s Summary **đã ổn định**, 0–0,8 s: nhìn trang hoàn chỉnh rồi cover/page fold theo trục gáy, dùng vật liệu giấy đúng brand. Không xoay chữ hoặc warp text đang đọc.
- 0,8–1,6 s: cover/cream paper matte che điểm đổi plate; nối vào bàn café hoặc motif vật lý của café đã duyệt, match màu/ánh sáng và chiều chuyển. 1,6–2,2 s: reveal closure shot, settle trước giọng chào. Paper tail → café room tone, MAIN reprise; không thêm CTA vào lúc học. TPL-08 vẫn giữ 12 s và native zone riêng.

**Director's review:** mỗi ENV phải xem với ít nhất 2 s hình/âm trước và sau (hoặc đủ toàn lượt thoại liền kề); không đánh giá chỉ effect lẻ. Nếu ENV-TR-04/05/06/07/08 vẫn giống slideshow ở playback 1x, reject và sửa staging/source/camera thay vì kéo duration. Các hard cut purposeful như match tóc, deadpan, eye-line không bị cấm.

## 6. Đối chiếu artwork và năng lực dựng

### 6.1. Kiểm điểm nhìn và khả năng đọc

Ở phần truyện, kiểm khán giả hiểu hành động và phản ứng trước khi lời thoại giải thích. Ở phần học, kiểm đúng người nói và đúng take, câu hỏi chưa lộ đáp án, và đủ thời gian đọc hoặc tự nói. Ở phần kết, kiểm bìa booklet cùng khoảng trống của YouTube End Screen trên đúng bản xuất.

### 6.2. Quyết định artwork sau khi đạo diễn

`A` dùng artwork hoàn chỉnh; `B` dùng artwork hoàn chỉnh với overlay theo cue; `C` tách các thành phần phải điều khiển độc lập. Các mã cut ở §5.2 định nghĩa bộ hình và pose phải có. Kết luận dưới đây đối chiếu hình hiện có theo từng nhiệm vụ kể chuyện. Đây là yêu cầu artwork, chưa phải file được sản xuất hoặc xác nhận.

- **S04 · A/B (`v2.21` — 6-beat micro-story).** `MF-04/04B`, `VA-284`, `VA-285`, `art-04-02-gemma-laugh`, `art-04-02-gemma-relaxes` phục vụ cho Beat 01, Beat 04, Beat 05 và Beat 06. **Nguồn candidate đã có cho Beat 02–03.** VA-755–759 bổ sung ánh mắt nảy ý, POV bếp và sofa, chuỗi xé gói mì/rót nước/bấm remote và nhịp nối bằng búi tóc để khớp đúng chuỗi *Thất vọng → Ý tưởng → Chuẩn bị → Reveal búi tóc → Tận hưởng*.
- **S05 · A, C nếu có inset hồi tưởng.** `MF-05A` đáp ứng nhiệm vụ mặt tiền; kiểm hướng bước khi ráp. `MF-05` giữ trục bàn và vật dụng dùng làm ref. Giữ two-shot Cap xin lỗi, reverse Gemma chuyển sắc thái cảm xúc rõ từ lúc kể chuyện vui sang dịu lắng ở *pretty chill* (tạo hồi tiếp liền mạch từ `S04`), và reverse Cap nhẹ nhõm. Cần tay Cap đẩy tách và tay Gemma với điện thoại cho cầu sang S06.
- **S06 · Trang comic + overlay B.** Trang Owner đã giao đủ setup, điện thoại, Cap nhìn xuống, Cap ngước mắt và Gemma payoff. Ghép checklist trong Vidkit. Cận Cap cần bản đủ nét cho master. Các pose sau payoff theo §5.2.
- **S07 · A/B.** `MF-07` cho vị trí và vật liệu mặt tiền. Với thiết kế mới, cần wide tới/dừng, insert biển, Gemma chuyển mắt xuống điện thoại và Cap chuyển từ nghe sang nhìn chợ. Chữ biển dựng B để đúng chính tả và đọc được.
- **S08 · A, C nếu parallax qua đường được chọn.** `MF-08A/B` có tư thế chỉ poster và kép chia sẻ niềm vui, giữ nếu khớp eyeline/print với shot liền kề. Đặt mới reverse qua đường, Cap thử cốc gốm, insert quai cốc và reverse Gemma hưởng ứng, insert poster nếu kích thước nguồn hiện tại không đọc được. Khi thay khung print, giữ cùng thiết kế và bao bì từ quầy sang phố.
- **S09 · A, C nếu dùng che khuất động.** `MF-09` dùng làm ref đường phố và trang phục. Đặt mới two-shot với điện thoại và cuộn poster, hai trạng thái tay/túi, two-shot sau khi cất máy và wide kết từ sau. Tách lớp tay, điện thoại và miệng túi khi cảnh thử cần chuyển động xuyên lớp che.

### 6.2a. Source còn thiếu · gen hoặc thu sau

- **S04 · Artwork candidate Beat 02–04.** Dùng [VA-755](../assets/images/s04-v223/VA-755_art-04-01-door-idea.png) sau VA-284, sau đó mở hai inset theo ánh mắt [bếp · VA-756](../assets/images/s04-v223/VA-756_art-04-01-idea-kitchen.png) và [sofa · VA-757](../assets/images/s04-v223/VA-757_art-04-01-idea-tv.png). [Trang ba ô VA-758](../assets/images/s04-v223/VA-758_art-04-01b-save-friday-page.png) giữ tay áo đi chơi qua xé mì, rót nước và remote. Sau [cận búi tóc VA-759](../assets/images/s04-v223/VA-759_art-04-01-bun-anchor.png), cắt sang VA-285 đã có để mở đồ ngủ. Dùng VA-758 làm trang reveal, không kéo từng ô lên toàn màn hình. Bộ hình dùng BP-14. [Trình tự hình để review](../owner-review/s04-v223/S04-sequence-review.jpg).
- **Voice và Foley (`v2.21`).** Ngoài bộ take `FP01..60` đã thu, đã nhận `FP-S04-01`, `FP-S04-02` và `ORI-01..05`. ORI-06 có take ứng viên Archel; hồ sơ hiện dùng Jessica cho ORI-01–05. [Kho take v2.23](en/05b_VOICE_PRODUCTION.md#6-kiểm-kho-thoại-v223). Cần Foley sạch cho tiếng xé bao mì, rót nước nóng, chạm bát sứ, vải/sofa và remote. [Danh mục theo cue](#55-musical-score--sound-design--the-corner-stories)
- **S06a–d · Artwork.** Trang 5 panel đã nhận và dựng thử. Ba nguồn chờ duyệt gồm [cận Cap ngước mắt](../owner-review/pacing-pass/VA-287_art-06-02-cap-looks-up.png) (nguồn 1672 × 941 px, kiểm độ nét khi dựng 1080p), [sheet bốn trạng thái của Cap](../owner-review/pacing-pass/art-06-02-cap-acting-sheet.png) và [sheet ba trạng thái cuộn checklist](../owner-review/pacing-pass/art-06-01-phone-action-sheet.png). Giữ checklist trên lớp riêng để khớp nhịp tay. Trước khi dựng, đối footage thử và các ảnh hiện có với beat ở §6.2c–d, kiểm registration giữa cận và sheet, rồi chốt những insert còn cần.
- **S07a–c · Artwork.** Hai trạng thái bước/dừng, insert biển đóng cùng góc cửa, Gemma hụt hẫng nhìn điện thoại, Cap nghe rồi nhìn sang phố. Biển cần để lớp chữ riêng nếu bảng gốc không rõ.
- **S08a–c · Artwork.** Reveal qua đường, Cap ở quầy gốm, cận tay và quai, reverse Gemma trêu, insert poster và hai trạng thái trước/sau khi mua. `MF-08A/B` là ref bố cục và bản in.
- **S09a–d · Artwork.** Cặp pose tay + điện thoại trước/sau khi cất, miệng túi và lớp che nếu cần; two-shot có cuộn bản in, wide lưng hai người. `MF-09` là nguồn tham chiếu quần áo và phố.
- **Opening nếu Owner mở revision.** Mặt màn hình/khoảnh khắc chuyển từ tin nhắn sang cuộc gọi, pose Gemma hơi bất ngờ. Giữ opening D làm mốc; chờ duyệt revision trước khi thay.
- **Voice và Foley.** Đã tạo take cho các lượt mới S04–S09 bằng Jessica và Mark. [Danh mục take](en/05b_VOICE_PRODUCTION.md#4-final-pacing--take-mới-s04s09-và-phần-học). Cần audition stock cho tiếng đặt tách, tap/scroll, tiếp xúc quai gốm, bát mì, bước ngoài phố và mở sổ; cue nào không có take đúng thì gen/thu sau. [Danh mục theo cue](#55-musical-score--sound-design--the-corner-stories)

Khi đặt tranh, lấy nguyên art profile ZUP-01, approved master, canon/diễn xuất của đúng cut và continuity từ các khung liền kề. Wireframe Owner đính kèm là mẫu bố cục. [Prompt Kit và nguồn chuẩn](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md)

### 6.2b. Nhận và kiểm artwork

Dùng master ZUP-01 và ảnh canon làm ref. Khi nhận hình, kiểm giải phẫu tay, hướng sáng, phối cảnh, eyeline, trang phục và kích thước crop. Giao trang nguồn cùng các ô chính nếu có. Các overlay cần thay nội dung theo thoại hoặc thời gian phải còn chỉnh được. Đăng ký nguồn và quyền sử dụng trong asset register trước khi nhập bản sản xuất.

### 6.2c. Prompt sản xuất · Artwork và Foley Final Pacing

- **Cách gen ảnh.** Gán master cảnh, material benchmark khi cần, dossier và outfit đúng vai trò theo Prompt Kit. Với trang comic, giao một file trang nguồn có các ô dễ crop. Với shot lẻ hoặc controlled edit, chọn một filename nếu mỗi lượt chỉ trả một ảnh. Dùng ảnh vừa chốt làm ref cho pose nối tiếp. Giao vào `assets/images/final-pacing/` tính từ thư mục Pilot 01.
- **Thứ tự giao.** ART-06-PAGE đã nhận (bản thử 1182 × 1330). Dùng làm reference, không bắt buộc gen lại. Ưu tiên anchor Cap ngước mắt đủ nét, sau đó các matched sheets, action inserts và two-shot kết S06; tiếp tục S04, S05, S07–S08 và S09 theo manifest. Khi một lượt gen chỉ nhận một ảnh, chạy đúng một nhóm OUTPUT JOB hoặc một edit, không gửi danh sách tất cả nhóm để công cụ tự ghép. Giữ phần PRIMARY ART DIRECTION và character canon tương ứng trong mỗi lượt.
- **Tên nguồn và output.** Mỗi prompt có OUTPUT JOBS cụ thể. Tên sheet/page mới là file nguồn; tên plate cũ giữ nguyên làm interface với timeline. Mọi output bổ sung đều là đề xuất chưa gen. Ghi source, crop box pixel, kích thước thật và kích thước tối đa trên canvas vào asset register; không ghi kích thước mong muốn như kích thước đã nhận.
- **Âm thanh.** Prompt bên dưới dành cho ElevenLabs Sound Effects. Một file cho mỗi thao tác. Các duration là độ dài nguồn để thử, canh điểm sync sau khi nhận hình. Opening D, voice Final Pacing và các bed mưa, quán, chợ đã có.

#### Prompt ART-06-PAGE · Trang 5 panel S06

- **File nguồn.** `assets/images/final-pacing/art-06-page-overplanned-saturday.png`. Đây là trang artwork dùng để tách ô. Bố cục video thay đổi theo state sau khi tách.
- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06 · master cảnh](../assets/images/MF-06_cafe-overplanned.jpg) · [MF-05 · trục bàn](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg)
- **Wireframe Owner · ref bố cục video.** [Setup](../owner-review/pacing-pass/s06-comic-page-references/01-setup.png) · [Inset](../owner-review/pacing-pass/s06-comic-page-references/02-inset.png) · [Scroll](../owner-review/pacing-pass/s06-comic-page-references/03-scroll.png) · [Deadpan](../owner-review/pacing-pass/s06-comic-page-references/04-deadpan.png) · [Payoff](../owner-review/pacing-pass/s06-comic-page-references/05-payoff.png). Dùng ref này cho thứ tự reveal và thứ bậc khung. Dùng BP-14 cho nét vẽ và cách dựng gương mặt. Dùng MF-06 cho ánh sáng và không gian café.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — THE OVERPLANNED SATURDAY
Create one coherent five-panel comic page in Gemma and Cap's morning café. Gemma eagerly shows how carefully she planned the day. The growing checklist gets absurd. Cap takes one silent beat before looking up, then Gemma earnestly pretends to schedule time to breathe. Use continuity of the table, two cups, window, hand positions, clothes, motivated morning light and the very same matte muted-plum phone case. Gemma is screen-left and Cap screen-right in the establishing two-shot. Preserve their reciprocal eye-lines in singles. Keep Cap's near-frontal close-up and tiny eye movement readable in isolation. Match panel 03 and panel 04 camera, head scale, shoulders and background so the eye-line is the main change.

OUTPUT — ONE COMIC SOURCE PAGE
Deliver one landscape or portrait RGB PNG at the highest useful native resolution, targeting about 4096 × 4608 if available. Use three rows. One broad panel 01 in the top row. panel 02 and panel 03 separate in the middle row. panel 04 broad enough for full-frame use and panel 05 narrower beside it in the bottom row. Give panel 01 and panel 04 an inner 16:9-safe crop with eyes, mouths and hands intact. Design panel 05 to crop into the right side of a two-panel payoff. Show all four corners of the smartphone screen in panel 02 and keep the thumb clear of the center. Use thin dark ink contours and even pale gutters. Leave a clean picture area inside every panel. Keep all action, hair and hands within their own cells, with extra room near edges for crop. Do not merge cells or repeat panels. Use no printed panel numbers, dialogue, title, embedded checklist, fake icons, watermarks or third-party logos. Phone screens are editorial surfaces with no baked interface. The attached wireframes guide staging and sequence. BP-14 controls ink, material rendering and printed texture.

panel 01 — SETUP. Eye-level café medium two-shot. Gemma proudly rotates the phone toward Cap with an eager smile, phone low between both clearly visible faces. Cap puts his own cup on its saucer with a small controlled gesture and drops his gaze to the phone. Keep enough calm context around them for the two-shot to fill the first video state and later be placed on the left.

panel 02 — ESCALATION. From Cap's side of the table, an insert on the same phone, with Gemma's thumb just at a side edge and the full screen free. Use the neutral screen as a plane for a checklist that the editor will lengthen later. The phone reads at small size and no screen glare hides the editing surface.

panel 03 — ANTICIPATION. Near-frontal medium close-up of Cap from the established table axis. Cap examines the phone below frame, eyes down behind the rectangular glasses, mouth relaxed and closed. The dry beat is small. Match panel 04 closely.

panel 04 — DEADPAN. Same framing, lens, shoulders and light as panel 03. Cap raises his eyes and chin just enough to look toward Gemma, mouth at rest before the question. Quiet, plain, kind; no comic grimace. Leave a safe area around hair, glasses, eyes and chin for both a wide single and a split crop.

panel 05 — PAYOFF. Matching café reverse on Gemma. She looks down at the same phone, thumb hovering as if she is sincerely looking for a slot for breathing. Preserve the small knowing smile, clear eyes and the whole lower hand gesture for “Wait. I can fit that in.” Leave clean space around her face and keep the phone in the lower half for the reveal.
```

##### Tách panel và ráp theo cue

- **Nhập source.** Giữ PNG gốc. Đánh dấu hộp crop pixel sau gutter rồi xuất `art-06-page-p01-setup.png`, `art-06-page-p02-phone.png`, `art-06-page-p03-cap-down.png`, `art-06-page-p04-cap-up.png` và `art-06-page-p05-gemma-payoff.png`. Crop xác định bằng Pillow hoặc công cụ ảnh sẵn có, rồi khai từng ảnh đã tách trong Vidkit. Kiểm pixel thực ở kích thước sử dụng lớn nhất, ưu tiên panel 01/panel 04 với crop full-frame 1920 × 1080. Nếu crop mềm hoặc mất mặt/tay thì đặt lại panel với nhiều diện tích hơn hoặc dùng prompt shot lẻ tương ứng.
- **Setup · S06a.** panel 01 phủ khung. Nghe tiếng tách khi Cap dời mắt. Gemma, Cap và máy cùng đọc được.
- **Inset · chuyển sang S06b.** Đặt panel 01 bên trái và reveal panel 02 hơi xiên ở phải bằng `comic-panel` kiểu `inset`. Dùng viền sáng của trang video và đặt cạnh insert ngoài hai mặt. Checklist mở bằng triển lãm, 12:30 Lunch và 1:15 Bookshop.
- **Scroll · FP19.** Giữ panel 01/panel 02. Dời nội dung trong mặt kính, mở thêm 2:00 Bakery và các dòng phía dưới theo câu Gemma. Tiếng chạm nhỏ bám ngón tay, dùng cùng crop điện thoại. Chỉ cần edit ngón nếu cần thấy chuyển động tay thực sự.
- **Deadpan · trước FP20.** Dừng dòng, rút nhạc, reset sang panel 03, chuyển đúng trục sang panel 04 khi Cap ngước nhìn. Giữ room tone và khoảng đọc mắt trước “When do we breathe?”. Nếu miệng cần một state rõ, dùng controlled edit trên panel 04.
- **Payoff · FP21.** Giữ panel 04 bên trái, reveal panel 05 bên phải theo “Wait. I can fit that in.” Giữ phản ứng Cap sau câu. Nhịp trấn an và “Deal” vẫn đi theo §5.2, thêm pose theo ART-06-02 khi cần.

##### Kết quả tách trang Owner gửi

- **Source đã nhận.** [Trang 5 panel](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) kích thước 1182 × 1330. Sau khi bỏ gutter và viền in, các ô lần lượt là Setup 1144 × 446, Phone 524 × 370, Cap nhìn xuống 601 × 370, Cap ngước lên 595 × 431 và Gemma payoff 528 × 431 pixel.
- **Bản dựng thử.** [MP4 S06 · 22,43 s](../owner-review/pacing-pass/pilot01-s06-comic-page.mp4) · [Timeline](en/timeline.s06-comic-page.json). Shot setup chiếm đầu cảnh. Lịch mở lúc 00:06.24, thêm dòng lúc 00:15.63, reset sang Cap lúc 00:17.21 và chuyển sang payoff lúc 00:19.74. Dùng thoại FP15–FP21 và nền quán. Đây là đoạn thử từ setup đến câu đáp của Gemma.
- **Cận Cap.** Dùng [panel 04](../assets/images/final-pacing/art-06-page-p04-cap-up.png) cho bản thử. Khi soát master 1080p, kiểm lại độ nét của crop 595 × 431 ở khung lớn và quyết định có cần tạo bản riêng.
- **Sheet Gemma đã nhận.** [Ảnh gốc 1672 × 941](../assets/images/final-pacing/art-06-02-gemma-acting-sheet.png). Dùng [ô dưới trái](../assets/images/final-pacing/art-06-02-gemma-sheet-search.png) cho nhịp giả vờ cân lịch và thử [ô dưới phải](../assets/images/final-pacing/art-06-02-gemma-sheet-smile.png) sau câu đáp. Dùng panel payoff từ trang gốc khi cô nói “Wait. I can fit that in.”. Các ô đổi vị trí tay rõ rệt, nên kiểm bằng cut và reaction hold. Ô cười lớn dành cho nhịp hào hứng.
- **Khung neo S06d đã nhận.** [D1 · Gemma chỉ vào điện thoại](../assets/images/final-pacing/art-06-02-exhibit-two-shot.png), RGB 1672 × 941. Cả hai ở đúng bàn café, eyeline đọc được, màn hình trống và hai tách vẫn hiện. Dùng ảnh này làm ảnh neo cho edit D2 để giữ trục máy, đạo cụ và hướng sáng. Kiểm độ nét ở kích thước phát hành sau khi ráp.

#### Prompt ART-06-02 · S06c–d · Deadpan và câu đáp của Gemma

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) (master cảnh) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính kèm [trang ART-06-PAGE](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) và [panel Cap ngước mắt](../assets/images/final-pacing/art-06-page-p04-cap-up.png). Khóa trục bàn và vỏ máy bằng `VA-286_art-06-01-phone-turn.png` khi đã chốt.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — CHARACTER-DRIVEN LIMITED ANIMATION
The joke is a shared game: Cap asks a dry question; Gemma understands and deliberately plays along, then the smile gives her away. Cap waits, then gently reassures her. Do not make him condescending or her genuinely confused. This pickup covers S06c–d only: scrolling has just stopped. Keep the established café axis, Gemma screen-left and Cap screen-right in the shared shot. In matched states keep camera, glasses, head scale, shoulders, phone, cups and background fixed except for purposeful acting. Use subtle eyes and brow for Cap, more expressive shoulder and hand energy for Gemma. The editor will hold the quiet beat, reveal the reaction panel, then return to a shared two-shot; do not bake timing, lettering or effects into the source.

OUTPUT JOBS — SPECIFIC PRODUCTION GROUPS
A1 — HERO_PLATE: art-06-02-cap-looks-up.png. Generate a borderless 16:9 close-up using the received panel 04 as acting reference, not as a low-resolution texture to enlarge. This is the full-frame deadpan anchor. Leave room for a left-side split crop.
A2 — ACTING_SHEET: art-06-02-cap-acting-sheet.png. 2 columns x 2 rows, equal cells in reading order: cap-reads, cap-breathe, cap-hold, cap-reassures. Attach A1 as the locked anchor. Extract the four filenames below. For any full-frame state that fails crop/registration, make a dedicated controlled edit from A1 rather than stretching or morphing. The question may be voiced over A1 itself; a speaking-mouth variant is optional, not a lip-sync requirement.
B — ACTING_SHEET: art-06-02-gemma-acting-sheet.png. 2 columns x 2 rows: gemma-search, gemma-fit-it-in, gemma-delayed-smile, gemma-exhibit-first. Use panel 05 as the reverse-angle anchor. All four cells retain complete hands/phone and match the eye-line; clear space for split. Extract four named states. Replace any weak cell individually.
C — COMIC_PAGE: art-06-02-detail-page.png. Two separate cells, cap-eyes-detail and gemma-search-thumb. These are optional pickups only if existing ART-06-PAGE or ART-06-01 cannot supply a legible and correctly timed insert; not obligatory screen cuts.
D1 — HERO_PLATE: art-06-02-exhibit-two-shot.png. Set this shot entirely inside the same morning café shown in the two-shot reference. Both characters remain seated at the same table; the next destination exists only as a future item on Gemma's phone. Use the café setup panel as the primary composition reference. Deliver D1 by itself on the first run.
D2 — CONTROLLED_EDIT: art-06-02-deal-two-shot.png. Use the approved D1 as the locked anchor for Cap's small nod and Gemma's delayed smile. The cap-deal single is a conditional pickup for an alternate cut.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-06-02-cap-reads.png
Cap medium close-up near eye level. Chin neutral, eyes lowered behind his rectangular glasses toward Gemma's phone. Mouth relaxed closed. Keep the unobtrusive café window and seat as stable spatial anchors.

VA-287_art-06-02-cap-looks-up.png
Match cap-reads exactly for camera and shoulders. Cap has lifted just his eye-line toward Gemma and slightly raised his chin. A still, open-eyed, straight-faced read for the silent beat before the question. Mouth closed. No eye roll.

art-06-02-cap-breathe.png
Match cap-looks-up with a small, natural speaking-mouth change for “When do we breathe?”. Keep his quiet eye contact, shoulders and rectangular glasses fixed. Do not telegraph the joke.

art-06-02-gemma-fit-it-in.png
Reverse medium close-up for “Wait. I can fit that in.” Gemma leans a fraction toward the phone, eyes down as if finding a free slot, thumb hovering over the blank screen, mouth in the middle of the line. Playfully sincere, with the hint of a smile arriving late. Keep the whole face present and the phone down in the lower third.

art-06-02-cap-hold.png
Match cap-looks-up. Cap's eyes hold on Gemma after her answer, mouth closed, one brow shifts a fraction. Leave the joke the room it needs. This frame is also the silent lead into his gentle “Gemma.”

art-06-02-cap-reassures.png
Same Cap close-up. Jaw eases, gaze stays on Gemma. Restrained conversational mouth as he says “We don't have to plan every minute” and then “Let's play it by ear.” No winner's smile and no lecturing finger gesture.

art-06-02-gemma-exhibit-first.png
Match Gemma reverse. She looks back up at Cap with a small reluctant smile and a slightly raised eyebrow. One thumb approaches the first slot at the top of the same phone. Her shoulders loosen before she asks whether the art exhibit can still come first.

art-06-02-cap-deal.png
Same eye-level Cap setup. A tiny nod just beginning, softening around the eyes and a small conversational mouth for “Deal.” Keep the close-up useful on the right side of a split.

ADDITIONAL DERIVED PLATES
art-06-02-gemma-search.png
Same reverse as fit-it-in, eyes down, thumb suspended above the screen as if searching for a gap. Mouth closed; she is consciously playing along.

art-06-02-gemma-delayed-smile.png
Same reverse, thumb settles, eyes lift slightly and a restrained mischievous smile arrives after the line. No large jump in posture or hair.

art-06-02-cap-eyes-detail.png
Extreme close-up of Cap's eyes through the same glasses, pupils lowered toward the screen, quiet brows. Keep lens reflections consistent; use only if a crop of A1/A2 is inadequate.

art-06-02-gemma-search-thumb.png
Close insert of the same phone and hovering thumb just before the pretend search ends. Match existing screen plane and case.

art-06-02-exhibit-two-shot.png
Match the café setup two-shot: Gemma seated on the left, Cap seated on the right, eye-level framing, morning window light, the same wooden café table and both ceramic cups on their saucers in view. Gemma holds the muted-plum smartphone low over the table, touches the first slot on its blank editable screen, then looks at Cap with a small hopeful smile. Cap looks back, quietly listening. Eyes, hands, both cups and phone remain legible. The subjects are deciding where to go later. No museum interior, display cases, artifacts, sculptures, pedestals, gallery walls or pointing at a physical exhibit.

art-06-02-deal-two-shot.png
Match exhibit-two-shot exactly for camera, lighting and table. Cap gives a tiny nod and Gemma settles into a pleased smile. The phone remains visible and both hands are physically plausible.
```

#### Prompt ART-06-01 · S06a–b · Điện thoại và checklist

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) (master cảnh) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính kèm [trang ART-06-PAGE](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) và [panel điện thoại](../assets/images/final-pacing/art-06-page-p02-phone.png). Dùng `VA-286_art-06-01-phone-turn.png` làm ref vỏ máy cho các insert và S07/S09.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — SETUP AND ESCALATION
Gemma proudly presents her plan; Cap sets his coffee down and tracks the expanding checklist. Gemma screen-left, Cap screen-right. The plan is on the same muted plum smartphone used in S07 and S09. Keep all four screen corners trackable, no baked UI or glare across the usable plane. Capture distinct ready/action/settled poses, not repeated talking portraits. The edit will reveal the phone insert, scroll rows and stop movement before the deadpan.

OUTPUT JOBS — SETUP AND ACTION
A — HERO_PLATE: VA-286_art-06-01-phone-turn.png, matched to panel 01, full-width two-shot. Retain a safe left-side crop with both faces and the phone; generate fresh if the received setup crop lacks resolution or clear action.
B — ACTING_SHEET: art-06-01-phone-action-sheet.png, 3 equal cells in one row, same table-level phone angle: checklist-top (thumb ready), checklist-scroll (thumb travelling), checklist-stop (thumb settled). Use panel 02 as framing anchor. If the crop fails screen geometry or detail, generate checklist-top alone then controlled-edit the two later states with the exact phone corners. The phone UI scrolls independently in editing.
C — COMIC_PAGE: art-06-01-cup-action-page.png, 2 cells: cup-before-contact and cup-contact. Only omit a pickup if the approved setup or existing insert visibly communicates the same action. Preserve Cap's cup and hand orientation.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
VA-286_art-06-01-phone-turn.png
Eye-level medium two-shot. Gemma proudly rotates the phone toward Cap to show her careful schedule, screen low over the shared tabletop. Cap quietly sets his own cup down, then looks toward the screen. Keep her other hand clear and the two cups in their established positions.

art-06-01-checklist-top.png
Table-level three-quarter insert from Cap's side of the table. Gemma holds the same phone in her supporting hand. Show all four screen corners, the case and a waiting thumb to one side. Establish this angle for checklist-top and checklist-scroll.

art-06-01-checklist-scroll.png
Match checklist-top in framing, angle and grip. Move only the free thumb upward along the edge of the glass and a small natural wrist response. Leave the central screen clear for editorial rows and keep the same material reflections and table.

ADDITIONAL DERIVED PLATES
art-06-01-checklist-stop.png
Same phone, grip and table as checklist-scroll; thumb has stopped at the edge, screen remains clean.

art-06-01-cup-before-contact.png
Low tabletop detail: Cap's fingers support the cup a little above its own saucer, not Gemma's cup.

art-06-01-cup-contact.png
Matched detail: cup base meets saucer, fingers still touching handle, no spill. Preserve all props.
```

#### Prompt ART-04-01 · S04a–b · Cú match cut tối thứ Sáu

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) (master cảnh) · [MF-01](../assets/images/MF-01_gemma-ready.jpg) · [MF-04](../assets/images/MF-04_gemma-pajamas-rain.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma FRI-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-out.jpg) · [Gemma FRI-HOME](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-home.jpg).

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Gemma wears the approved FRI-OUT outfit at the door and the FRI-HOME pajamas on the sofa. Remove going-out gear after the cut. Match the same elaborate bun, head position and face across the two plates.

SCENE DIRECTION
Treat the elaborate black-and-raspberry bun as the match point, with the hair silhouette, eye line and head center at the same coordinates and scale in the two 16:9 plates. The change in place, costume and mood reads on the cut. Keep the apartment's established décor, motivated lamps and window direction consistent. Preserve the right cheek star if that side of the face is visible on either side of the cut.

OUTPUT JOBS — SIX-BEAT S04
A — VA-284_art-04-01-door-phone-down.png: Gemma lowers the phone, shoulders sag, she looks down at her Friday going-out outfit.
B — art-04-01-door-idea.png: same standing position and lens, two matched eyelines toward the lit kitchen and toward the TV/sofa. Draw separate art-04-01-idea-kitchen.png (instant noodle packet next to the cat-motif ceramic bowl) and art-04-01-idea-tv.png (TV, sofa and remote). Keep appliance and furniture geography continuous.
C — art-04-01b-save-friday-page.png: exactly three clean detail cells: tearing the packet, pouring water into the same ceramic cat bowl, pressing the TV remote. Only hands and props, no visible pajamas or change of costume.
D — art-04-01-bun-anchor.png: a tight view of the adult eyes, right cheek star and elaborate Friday bun directly after the remote insert. Match the head angle and position of the next panel. Crop above the collar.
E — VA-285_art-04-01-sofa-bun-match.png: first full reveal of Gemma in star-print FRI-HOME with the same going-out bun and cheek star. Keep the same cat-motif ceramic bowl and chopsticks, warm lamp and cool TV fill.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
VA-284_art-04-01-door-phone-down.png
Medium-wide oblique interior near the doorway. Gemma still wears her Friday going-out outfit. The call is over and the hand holding the phone has dropped, shoulders softly sag. She looks down at her going-out clothes. The idea starts in the next beat. Keep the wet-window motif out of the focal area until the next beat.

VA-285_art-04-01-sofa-bun-match.png
Medium-wide from the TV side. Place Gemma's head, tilt and bun precisely on the immediate match point from art-04-01-bun-anchor.png. She now wears her Friday home clothes and holds warm instant noodles on the sofa. Eyes pick up the screen with a small, surprised smile. Keep her elaborate hair from the going-out scene and leave the lower-left region free for inserts.

ADDITIONAL DERIVED PLATE
art-04-01-door-idea.png
Match door-phone-down; Gemma looks toward the kitchen first, then shifts toward the TV and sofa in a matched state. Shoulders lift slightly, phone stays lowered. No sudden change in makeup, hair or room.
```

#### Prompt ART-04-02 · S04 Beats 04–06 · Mưa, mì và thư thái

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) (master cảnh) · [MF-04](../assets/images/MF-04_gemma-pajamas-rain.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma FRI-HOME](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-home.jpg).
- **Reference nối cảnh.** Đính `VA-285_art-04-01-sofa-bun-match.png` để nối vị trí đầu, bát và sofa.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Gemma wears the approved FRI-HOME pajamas. Keep the earlier elaborate bun for the visual gag and use the sofa reference for the accessories still visible.

SCENE DIRECTION
Follow the approved Friday night sofa art for couch, bowl, window and lighting. Warm lamp light from the room and restrained cool TV bounce can coexist on fabrics and skin. Keep the source bowl and its motif consistent. Reserve any lit window or steam as local details, crossing neither Gemma's eyes nor mouth.

OUTPUT JOBS — DETAIL PAGE AND ACTING
A — COMIC_PAGE: art-04-02-page.png, two cells: window-rain and bowl-settle. Keep window and bowl inserts large and unobstructed.
B — HERO_PLATE: art-04-02-gemma-laugh.png at intended full-screen crop.
C — CONTROLLED EDIT: art-04-02-gemma-relaxes.png from B, locked camera and shoulders settling. D — CONTROLLED EDIT: art-04-02-gemma-content.png, a quiet small smile for FP01 on the same lens. For independent steam or TV bounce, keep the base art clean enough to mask; do not duplicate baked steam with a moving overlay.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-04-02-window-rain.png
Tight detail insert of the same apartment window at night, cool city beyond with amber reflections. Small drops and a few narrow wet trails confined to the outside face of the glass. Match the sofa master window divisions, viewing axis and exposure. No person in this insert.

art-04-02-bowl-settle.png
Low detail of pajama cuffs, hands and the established ceramic noodle bowl as it comes to rest on Gemma's lap or supported cushion, with one gentle steam curl. The bowl has real weight. Keep its entire rim and the support visible, with no character face in the shot.

art-04-02-gemma-laugh.png
TV-side medium close-up. Gemma suppresses a little laugh, eyes beginning to close and corners of the mouth lifting, shoulders still slightly up after a quiet chuckle. Her face is clear. Set a fixed camera for gemma-laugh and gemma-relaxes.

art-04-02-gemma-relaxes.png
Match gemma-laugh lens, eye level, sofa, bun and bowl. Shoulders drop into the cushion and chopsticks rest on the bowl. No line in this state.

art-04-02-gemma-content.png
Same lens, cushions, cat-motif ceramic bowl and chopsticks. Her eyes move off the TV for a beat; a small closed-mouth smile signals private satisfaction. FP01 lands here. Keep warm practical and cool TV fill consistent across laugh, relaxation and realization.
```

#### Prompt ART-05-01 · S05a–d · Tách cà phê, xin lỗi và phản ứng

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) (master cảnh) · [MF-05A](../assets/images/MF-05A_cafe-exterior-open.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Maintain the morning café from the attached master, with Gemma on the left and Cap on the right in the established shared setup, reciprocal screen direction in reverses and both cups in trackable positions. Cap expresses care through the cup he remembers, then apologizes plainly. Gemma's bright reaction softens into an easy account of last night.

OUTPUT JOBS — COFFEE HANDOFF AND CONVERSATION
A — COMIC_PAGE: art-05-01-page.png, 3 cells in reading order: cup-two-shot (large), cup-slide-insert (detail), cap-apology (reverse). Crop QC the two-shot at its largest use; replace separately if needed.
B — ACTING_SHEET: art-05-01-gemma-acting-sheet.png, 3 equal cells: gemma-brightens, gemma-story-amused, gemma-cozy-story. Lock reverse camera and cup. Choose a dedicated plate if the reverse needs full-screen sharpness.
C — CONTROLLED_EDIT: art-05-01-cap-relief-phone-bridge.png, match cap-apology anchor. D — CONTROLLED_EDIT: art-05-01-cup-arrived.png, match cup-slide-insert to establish contact and release. E — CONTROLLED_EDIT: art-05-01-cap-amused.png, match cap-apology with a subtle amused smile for the hair/noodles gag. Use listener reactions when they carry the scene, not one image per spoken line.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-05-01-cup-two-shot.png
Medium two-shot at their table. Cap slides Gemma's usual cup toward her with one economical motion, leaving his own cup in place. She notices the cup and lifts her eyes to him, surprised and pleased. Both faces and the sliding hand read distinctly.

art-05-01-cup-slide-insert.png
Matched low tabletop insert, Cap's hand at the saucer, cup moving into Gemma's reach, her fingertips just arriving in the near edge. Same cup, table grain, light angle and screen direction as cup-two-shot. Keep the move short and the cups upright.

art-05-01-cap-apology.png
Eye-level reverse on Cap. He meets Gemma's eye line with a sincere, small, concerned expression. One hand releases the saucer and settles. Quiet mouth for the apology, then a gentle questioning brow. Keep his posture compact and her out-of-focus shoulder at the edge only.

art-05-01-gemma-brightens.png
Reverse on Gemma, eyes lively from “You remembered!” and mouth opening in a short, unguarded laugh. She can lean slightly forward. Match lens and background to gemma-cozy-story.

art-05-01-gemma-cozy-story.png
Locked reverse on Gemma from gemma-brightens. Her shoulders ease and her smile becomes softer as she recalls noodles, movies and pajamas. Let her glance back at Cap for “Honestly, it was pretty chill.” Keep cup and hands consistent.

art-05-01-cap-relief-phone-bridge.png
Match Cap's reverse. Brow and shoulders release, a mild closed-mouth smile forms. Near the end of the shot Gemma's nearer hand reaches into the lower edge for her plum phone. Keep the hand below his chin and preserve both cup positions.

ADDITIONAL DERIVED PLATES
art-05-01-gemma-story-amused.png
Same Gemma reverse, playful self-mockery and one small open hand gesture when she remembers the fancy hair and instant noodles.

art-05-01-cup-arrived.png
Match cup-slide-insert, saucer now at its destination, Cap releases his hand as Gemma's fingertips arrive. No cup jump or duplicated fingers.

art-05-01-cap-amused.png
Same Cap reverse, a subtle smile prompted by the contrast of fancy hair and instant noodles. No exaggerated grin.
```

#### Prompt ART-07-01 · S07a–c · Gallery đóng cửa, Cap nhìn sang chợ

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-07](../assets/images/MF-07_closed-gallery.jpg) (master cảnh) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `VA-286_art-06-01-phone-turn.png` để giữ vỏ máy.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Establish the shaded gallery wall, glass double door, doorway threshold and curb consistently. Gemma walks slightly ahead and Cap is half a step behind. They arrive from the same direction and stop facing the same door. Choose one visible crossing direction toward the sunlit opposite sidewalk and preserve it in the S08 reverse. Reserve the market until that reveal. Keep Gemma's plum phone from S06.

OUTPUT JOBS — ARRIVAL AND CHANGE OF ATTENTION
A — COMIC_PAGE: art-07-01-page.png, 4 cells: gallery-arrival (large wide), blank-sign-insert, gemma-reads-sign, cap-considers. Keep the market hidden. B — CONTROLLED_EDIT: gallery-halt from approved arrival crop or dedicated wide anchor; keep the feet and stopped weight shift. C — CONTROLLED_EDIT: cap-across-street from cap-considers. D — CONTROLLED_EDIT: VA-293_art-07-01-gemma-checks-phone.png from gemma-reads-sign, now eyes down, phone raised. Allow the sign, reaction and phone check to accumulate before clearing the page.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-07-01-gallery-arrival.png
Street-level wide tracking-side composition, Gemma stepping ahead with light purpose and Cap following calmly. Door and sidewalk geometry are clearly introduced. Neither character has registered the closure.

VA-292_art-07-01-gallery-halt.png
Matched wide, same view. Gemma abruptly checks her step at the sign, weight still slightly forward. Cap stops naturally behind her. Keep the sign body in the same location and the eye-lines unambiguous.

art-07-01-blank-sign-insert.png
Gemma's close point of view of the door plaque, with blank matte dark-red sign face, visible mounting and readable perspective. Leave the face clean for the editor to add CLOSED FOR MAINTENANCE. Match door mullions and reflections from gallery-halt.

VA-294_art-07-01-gemma-reads-sign.png
Eye-level close-up, focus on Gemma's eyes still on the sign, with her plum phone low in frame. Brows knit, shoulders fall and her breath gathers before “my whole list.” Keep the expression disappointed rather than furious. The same screen can be tracked.

art-07-01-cap-considers.png
Cap reverse with the door behind him. Holds Gemma's eye-line with mild sympathy, mouth closed, before he catches movement across the road.

VA-295_art-07-01-cap-across-street.png
Same reverse as cap-considers. Only head and eyes turn toward the crossing direction fixed in gallery-arrival. Small curious lift at “Hey.”, hand low if he gestures. Keep both his eyes and the future direction of the cut clear.

ADDITIONAL DERIVED PLATE
VA-293_art-07-01-gemma-checks-phone.png
Match Gemma's reverse. Now the eyes have moved down to the same plum phone, shoulders softened in disappointment. Keep enough screen surface for the editable checklist.
```

#### Prompt ART-08-01 · S08a–b · Chợ mở ra và montage khám phá

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) (master cảnh) · [MF-07](../assets/images/MF-07_closed-gallery.jpg) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `VA-292_art-07-01-gallery-halt.png` và `VA-295_art-07-01-cap-across-street.png` để giữ hướng nhìn và vị trí qua đường.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
This reveal is the visual climax after the compressed shaded gallery. Open from shade into depth, wider air and controlled warm light. Keep street alignment, time of day and costume from S07. Position stalls and foreground occluders consistently. Use background adults at low contrast with no readable signage or commercial marks. Treat wind in flags as scene detail rather than making the figures move.

OUTPUT JOBS — VISUAL CLIMAX AND DISCOVERY
A — HERO_PLATE: VA-296_art-08-01-market-across-street.png, wide 16:9. B — HERO_PLATE: art-08-01-market-interior-wide.png, matching street orientation. Preserve uncluttered foreground and readable spatial depth.
C — COMIC_PAGE: VA-297_art-08-01-page.png, 3 cells: flags-and-crafts, gemma-eyes-light-up, cap-notices-pottery. Let the wide reveal breathe before the montage; the editor reveals details in the order of discovery.
D — CONDITIONAL SELECTIVE ASSET: art-08-01-flag-clean.png and art-08-01-flag-layer.png (RGBA for the layer) from approved flags-and-crafts; same coordinates, wind direction and light. Use only if independent flag movement is required and visible; if so, provide clean occluded background and inspect motion boundaries. Do not generate a random moving crowd.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
VA-296_art-08-01-market-across-street.png
Over-the-shoulder wide from the gallery-side curb across the street. Lead the eye along a clear crossing toward the sunny art market, flags and layered stalls. Gemma and Cap's near shoulders frame the view quietly. Full-width reveal plate with the market as the single focus.

art-08-01-market-interior-wide.png
Wide view from inside the same market under the flags with both friends newly entering together. Keep a pottery stall in the direction that will catch Cap's eye. Layer cloth, ceramics, forward walkway and distant stalls using plausible sun direction.

art-08-01-flags-and-crafts.png
Close environmental cutaway with one cloth pennant lifted by a light breeze over handmade goods. Preserve the market fabric palette, reflected sunlight and location. Complete artwork. For motion, request a clean plate and flag-only overlay only if the point of movement needs independent control.

art-08-01-gemma-eyes-light-up.png
Short medium close-up. Gemma's eyes open and brighten at a discovery across the aisle, lips part warmly before she remembers the checklist. Keep her eye-line connected to the market, not the camera.

VA-298_art-08-01-cap-notices-pottery.png
Medium reverse as Cap's eyes turn toward the nearby pottery stall. Slight shift of shoulders, attention on a small glazed mug with a distinctive handle. The amused Gemma can be a quiet foreground edge. Motivate the next cut with his eye-line.
```

#### Prompt ART-08-02 · S08b–c · Quai cốc và bản in

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-08-01-market-interior-wide.png` để giữ layout sạp.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Carry the market map, directional light and clothes from the reveal. Cap cares about how the ceramic handle feels. Gemma's teasing is affectionate and understated. Use the original approved print from MF-08B as the prop authority. If only part is visible, continue its design with original abstract art and preserve the exact design on all later plates. The wrapped poster becomes the same roll carried through S09.

OUTPUT JOBS — TWO SMALL DISCOVERIES
A — COMIC_PAGE: art-08-02-pottery-page.png, 3 cells: cap-tests-mug, mug-handle-insert, gemma-life-changing. Keep the handle large enough to read. B — CONTROLLED_EDIT: VA-300_art-08-02-mug-set-down.png from handle insert, contact on wood and grip released. C — COMIC_PAGE: VA-302_art-08-02-print-page.png, 2 cells: gemma-points-print, print-insert. D — HERO_PLATE: VA-303_art-08-02-print-acquired.png, stable two-shot for the retrospective line. E — CONTROLLED_EDIT: VA-301_art-08-02-cap-mug-reaction.png from cap-tests-mug, small satisfied look for “I thought so.” Preserve the mug and print identities. Do not squeeze all six narrative shots into a tiny single page.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-08-02-cap-tests-mug.png
Medium at the pottery stall. Cap examines a plain handmade glazed mug, testing the handle with genuinely focused, economical fingers. Keep his glasses and the object in a clear diagonal of attention.

VA-299_art-08-02-mug-handle-insert.png
Owner-approved hand-and-handle detail. Use this production asset for the insert. Preserve the approved grip and hovering mug, keep the source aspect ratio, and check inset readability in the render.

art-08-02-gemma-life-changing.png
Gemma reverse watching Cap and the mug with a dry but affectionate little smile, mouth on “Incredible. Life-changing.” Eyeline on Cap, not the viewer. Leave lower outer edge clear for an insert.

art-08-02-gemma-points-print.png
Medium of Gemma turning from Cap toward the poster stall, pointing low enough to keep her face clear. Her eyes arrive first and Cap follows her gaze. Approved print is readable as a graphical object among quieter alternatives.

art-08-02-print-insert.png
Straight enough detail of the exact original selected artwork, clipped to the market rack without signage or logos. Leave the same colors and visual motif intact for the packaged copy.

VA-303_art-08-02-print-acquired.png
Matched two-shot after purchase. Gemma holds the same print in a simple protective roll or sleeve consistent with MF-08B and the next scene. She looks genuinely pleased; Cap shares the satisfaction with a contained smile. Preserve a stable picture through her retrospective line.

ADDITIONAL DERIVED PLATES
VA-300_art-08-02-mug-set-down.png
Same mug and table angle, base in contact with wood, fingers releasing the handle; no duplicated mug or intersection.

VA-301_art-08-02-cap-mug-reaction.png
Same medium on Cap, quietly pleased with his practical assessment, mouth at rest and mug still in established position.
```

#### Prompt ART-09-01 · S09a–b · Cất điện thoại

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-09](../assets/images/MF-09_street-callback.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-06-01-checklist-top.png` và `VA-303_art-08-02-print-acquired.png` để khóa điện thoại và cuộn poster.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Carry the same print from ART-08-02 and phone from ART-06-01. For new plates lock the roll in Gemma's left hand and the phone in her right throughout this beat, unless the first approved production plate already establishes the opposite. The phone goes into the same-side legitimate pocket. Preserve the same sleeve, same coat folds and same phone orientation between inserts. No phone or hand passes through fabric.

OUTPUT JOBS — PHONE POCKET ACTION
A — HERO_PLATE: VA-304_art-09-01-walking-checklist.png, full-frame two-shot. B — ACTING_SHEET: art-09-01-pocket-action-sheet.png, 3 equal cells, identical camera and body geometry: phone-lit, phone-crosses-pocket, hand-releases. Do not generate three unrelated pocket locations. If alignment or crop quality fails, generate phone-lit as a single anchor then use two controlled edits. C — CONDITIONAL SELECTIVE ASSET: aligned lossless pocket-front matte only if continuous occlusion needs it. Use pose cuts when they communicate the contact clearly; do not simulate a phone passing through fabric.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
VA-304_art-09-01-walking-checklist.png
Eye-level moving two-shot on the quieter edge of the market. Gemma holds her poster roll at the hip and still has the phone in her other hand, listening to Cap's small teasing question. Cap looks toward her, with an easy shared walking rhythm.

art-09-01-phone-lit.png
Tight three-quarter body insert between elbow and pocket. Gemma glances down out of frame, holds the same phone just above the opening, screen a clean dark-neutral plate with a soft lit edge. Same roll partly visible at opposite edge.

art-09-01-phone-crosses-pocket.png
Lock the insert camera from phone-lit. Display turns off, fingers change grip realistically and phone is partially occluded by the near pocket edge. Keep mouth of the pocket visible, graphics and hand legible.

art-09-01-hand-releases.png
Lock the insert camera again. Phone is now inside the pocket, hand releases and naturally drops, poster still in the other hand. Frame empty enough to hold the choice for a moment. Only if needed for an edit, provide an aligned lossless pocket-front matte.
```

#### Prompt ART-09-02 · S09c–d · Callback, kem và wide kết

- **Ảnh đính kèm.** [BP-14 · mẫu chất liệu của lượt dựng này](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-09](../assets/images/MF-09_street-callback.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `VA-304_art-09-01-walking-checklist.png`, `art-09-01-hand-releases.png` và `VA-303_art-08-02-print-acquired.png`.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

In this historical render prompt, BP-14 (ref-08_rooftop-want-some-company.jpg) is the material benchmark for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
After ART-09-01 the phone stays in the pocket. Gemma still carries the same poster roll. Follow the market-to-street orientation, depth and warm directional daylight. Hold one fixed walking two-shot composition for the facial performance states. Cap's humor comes from the smallest meaningful difference. Keep both people visually connected and never frame either as flirting.

OUTPUT JOBS — ENDING PERFORMANCE
A — HERO_PLATE: VA-305_art-09-02-callback-anchor.png, shared two-shot after phone is pocketed, both friends relaxed. Hold the CK-05 callback without disruptive animation.
B — ACTING_SHEET: art-09-02-ending-acting-sheet.png, 2 x 2 equal cells in reading order: gemma-ice-cream, cap-raises-brow, gemma-an-idea, cap-fair-enough. Attach A as locked anchor. Keep a consistent phase of the walking pose and use selective changes in gaze, free hand and shoulders, not an unintended walk-cycle jump. If displayed full-screen and resolution/registration fails, use matched single controlled edits from A.
C — HERO_PLATE: VA-306_art-09-02-rear-wide.png, full-frame 16:9, quiet space ahead; protect the final afterglow.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-09-02-gemma-ice-cream.png
Matched walking two-shot. Gemma is newly content with going without a plan, then looks across at Cap with sudden bright curiosity as ice cream occurs to her. Cap stays relaxed and attentive.

art-09-02-cap-raises-brow.png
Identical composition and same position in the walk cycle for this acting state. Cap turns eyes to Gemma and lifts one eyebrow a touch on “That's not a plan?” Keep it dry and kind.

art-09-02-gemma-an-idea.png
Same two-shot, Gemma counters with a quick mischievous smile and a small open gesture from the free hand, all while keeping the roll stable. Cap listens, mouth closed.

art-09-02-cap-fair-enough.png
Same two-shot. Cap lets a small knowing smile escape on the last line. Gemma is already satisfied with the distinction. Faces remain visible long enough for the joke to land.

VA-306_art-09-02-rear-wide.png
Wider, rear three-quarter view from the shaded edge of the street, both friends walking away together at an unforced pace. Keep poster roll and matching clothes readable at distance, free air ahead of them and warm streetscape in depth. Leave it visually quiet for the story afterglow and transition to the notebook.

ADDITIONAL DERIVED PLATE
VA-305_art-09-02-callback-anchor.png
Eye-level two-shot, phone already pocketed, Gemma holds the poster roll and looks at Cap with an easy relieved smile. Cap's attention is warm and steady. No ice-cream gesture yet.
```

#### Prompt Foley · ElevenLabs Sound Effects

Đặt vào `assets/audio/sfx/` theo tên file bên dưới. Chỉ tạo TV nếu cảnh sofa cần thêm nguồn âm sau khi nghe thử. Tiếng mở sổ thay cho tiếng vải tạm ở cue chuyển Notebook nếu take mới khớp. Cue điện thoại trong S06 là thao tác tay trên kính. Ping của opening dùng nguồn đã có.

##### S04b · Đặt bát mì

- **File.** `foley-s04b-bowl-settle.mp3`
- **Duration gợi ý.** 1.5 s.

```text
Close, quiet Foley of a small ceramic bowl of instant noodles gently set down on soft fabric with only one muffled ceramic body sound, brief cloth compression, and tiny broth movement. No slurp, spoon, hard table clack, voices, music, room bed or rain.
```

##### S04c · TV xa nếu cần âm cho khoảng sofa

- **File.** `foley-s04c-tv-murmur.mp3`
- **Duration gợi ý.** 8 s.

```text
Very low diffuse sound from a small television speaker across a cozy apartment room, off-axis and softened by distance. Indistinct gentle rises and falls with no recognizable speech, show, music, ads, laugh track or foreground movement. Low dynamic range, clean fade-friendly edges, no separate room bed.
```

##### S05a · Tách trượt tới Gemma

- **File.** `foley-s05a-coffee-slide.mp3`
- **Duration gợi ý.** 1.8 s.

```text
Quiet close-recorded ceramic cup already resting on a saucer. One short slide of the saucer across a smooth sealed wood table and a soft stop, with one barely audible cup vibration. No spoon, coins, hard clinks, cafe chatter, music or reverberant tail.
```

##### S06a · Cap đặt tách xuống

- **File.** `foley-s06a-cup-set-down.mp3`
- **Duration gợi ý.** 1.3 s.

```text
One controlled, close ceramic coffee cup set down onto an existing ceramic saucer on a wooden café table. Small warm round contact, one short natural decay, no rattle, no coffee slosh. Dry isolated Foley without music, café crowd, speech or comic accent.
```

##### S06b · Chạm và cuộn trên màn hình

- **File.** `foley-s06b-phone-touch.mp3`
- **Duration gợi ý.** 2.1 s.

```text
Very quiet close microphone Foley of a dry human thumb touching smartphone glass once, then one barely audible upward slide after a tiny pause. Physical surface sound only, with clean tails. No interface chime, keyboard click, digital swoosh, bass, voices, room bed or music.
```

##### S07a–b · Hai người tới rồi dừng trước gallery

- **File.** `foley-s07a-sidewalk-stop.mp3`
- **Duration gợi ý.** 3.5 s.

```text
Ground-level dry Foley of two adults approaching on smooth concrete pavement. One lighter shoe half a stride ahead of the second. Two or three staggered natural strides, one slight heel check immediately before both stop. No gravel, dirt, puddles, footsteps after the stop, city bed, music or speech.
```

##### S08b · Cap thử quai và đặt cốc gốm

- **File.** `foley-s08b-mug-inspect.mp3`
- **Duration gợi ý.** 2.8 s.

```text
Dry fingertips find the handle of one empty handmade glazed ceramic mug, lift it softly off a wooden market counter, then set it down once after a small natural pause. Close tactile contact, light scrape at lift, short round ceramic-on-wood contact on return. No bell ring, metallic impact, extra cups, market crowd, music or voices.
```

##### S09b · Điện thoại trượt vào túi

- **File.** `foley-s09b-phone-pocket.mp3`
- **Duration gợi ý.** 1.7 s.

```text
Quiet isolated Foley of a small phone in a matte case sliding once into a soft-lined denim pocket. Soft cloth drag, faint contact at the seam and a tiny muffled settling sound just as fingers release. No zipper, snap, metallic clack, electrical tone, cloth whip, music or voices.
```

##### S09d → Notebook · Tiếng mở sổ

- **File.** `foley-notebook-open.mp3`
- **Duration gợi ý.** 2.1 s.

```text
Close tactile opening of one small thick softcover scrapbook on a table. A matte cardstock cover folds open, several textured pages rise together, then settle with one light flutter. Warm and clear enough to cue a change of chapter. No office paper shuffle, book slam, pen, library ambience, music or voices.
```

#### Prompt bổ sung — expressive SFX và transition texture (v2.14)

Gen/thu riêng từng âm, không bake thành sequence hoặc trộn với voice/BGM. Source length chỉ gợi ý; cắt theo cue thực tế. Các prompt dưới đây là pickup nếu audition kho chưa đạt; giữ Foley sạch phía trên. Musical accents lấy từ score/stem hoặc source có license và hợp key, không bắt buộc SFX generator tạo nhạc.

| File dự kiến | Duration | Prompt (English) |
|---|---|---|
| `comic-wardrobe-swish.mp3` | 0.45–0.8 s | A quick playful sweep of soft cotton and denim through air, tactile brushed attack and short dry tail, no metallic slash, no voice or music. |
| `comic-soft-sparkle.mp3` | 0.35–0.7 s | One restrained bright glassy glint with a warm soft attack and short airy decay, sophisticated editorial comic accent, no cartoon bells or long shimmer, no voice. |
| `comic-checklist-tick.mp3` | 0.12–0.3 s | A tiny dry tactile wooden-paper tick, crisp but gentle, no notification melody, no repeated pattern, no voice or bed. |
| `transition-paper-turn.mp3` | 0.6–1.1 s | One thick textured scrapbook page lifting and sweeping over, soft paper friction, brief landing, no office shuffle, no exaggerated whoosh, no music. |
| `transition-photo-paper-settle.mp3` | 0.6–1.0 s | One matte instant photograph sliding onto textured paper and settling with a gentle tap, tiny tape press at the end, dry and intimate, no music. |
| `transition-headphone-settle.mp3` | 0.6–1.0 s | Soft padded over-ear headphones placed on a wooden desk, muffled cushion contact and tiny fabric movement, no electronic chime or voice. |
| `foley-poster-wrap.mp3` | 0.8–1.6 s | A single thick art print rolling into kraft paper, gentle dry paper flex and soft settling, no tearing, no plastic crackle, no crowd. |
| `transition-soft-ink-sweep.mp3` | 0.35–0.7 s | A brief soft dry brush and textured paper sweep, restrained graphic transition sound with natural short tail, no huge cinematic riser, no voice. |
| `amb-market-distant.mp3` | 8–12 s | Outdoor weekend craft market heard across a street, diffuse indistinct human murmur and distant cloth flutter, no intelligible speech, music or sharp foreground sounds, seamless edges. |
| `amb-market-near.mp3` | 8–12 s | Warm outdoor craft market at stall distance, diffuse indistinct visitors and soft fabric movement, no intelligible speech, music or isolated foreground impacts, seamless edges. |

**Score audition brief (không phải track đã chọn):** original or licensed instrumental; contemporary urban indie/jazz-pop, warm keys and acoustic plucks, brushed percussion, short recognizable main melodic cell, playful planning variation with removable percussion, sparse learning variation, warm closing cadence. No sung words, no distracting lead solo under dialogue, no sentimental corporate ukulele loop. Request stems or alternate versions if possible; record actual music source/license and verify compatibility before editing. Do not alter ElevenLabs voice settings.

#### Transition artwork / compositing pickups — legacy v2.14 (xem §6.2e cho staging ENV hiện hành)

Chỉ tạo sau khi staging đã chốt, không dựa vào số lượng ảnh hay cost. Nếu source hiện có không đạt ý đồ, gen lại. Dùng BP-14/master/canon đầy đủ theo prompt kit, giữ nguồn chữ riêng.

| Job logic | Output đề xuất | Brief / validation |
|---|---|---|
| TX-08 | `tr-08-night-window.png`, `tr-08-morning-cafe-window.png` | Hai hero/insert cùng graphic axis và mullion shape ở screen coordinates; địa điểm khác nhau, một đêm mưa, một sáng café; không giả cùng căn phòng. |
| TX-09 | `tr-09-door-foreground.png` + clean interior/exterior nếu cần | Cửa/cột tiền cảnh đúng perspective và hướng, alpha/matte riêng, không che Leo trong lời. |
| TX-16 | `tr-16-gallery-name-insert.png` | Biển tên gallery trung tính không CLOSED; editable graphic match cùng vị trí, màu/shape row Art Exhibit. Closure sign là source riêng ở S07b. |
| TX-20 | `tr-20-market-foreground-matte.png` | OTS/gallery edge tách lớp nếu cần reveal/parallax, không làm biến dạng approved wide market. |
| TX-23 | `tr-23-market-exit-foreground.png` | Cột/quầy/giấy gần máy đúng trục, silhouette đủ che khung nếu wipe; clean background nếu cần. |
| TX-27 | Polaroid frame, tape, paper cover/page, clean rear wide | Dùng brand stationery đúng canon hoặc tạo mới; ảnh cuối story là lớp ảnh riêng, mask không cắt silhouette; không bake text. |
| TX-29–36 | Book cover/page matte, headphone, Recall paper cover, POV frame | Tách layer để thực hiện chapter motion, giữ UI/text editable và đáp án kín. Không yêu cầu gen lại nhân vật khi không có diễn xuất mới. |

### 6.2d. Screen-state & performance mapping — production revision v2.15

**Đây là cue thiết kế, chưa phải timeline đã chạy.** Dùng onset/offset từ take Final Pacing thật; không thay lời thoại, không retime toàn bộ audio. `HOLD` là giữ trạng thái hình; room tone/ambience vẫn có thể tiếp tục. Khoảng nghỉ tính từ âm cuối thực, không cộng trùng khoảng im trong take. `PAGE`/`SHEET` là cách tạo nguồn, không ép video hiện nguyên trang. Các plate đã nhận/duyệt được ghi ở §3 và §6.2a; mọi pickup còn lại chưa xác nhận. Dùng source thật, không đánh đồng yêu cầu với tồn kho. Cue TR ở §5.7 điều khiển các ranh giới; ENV-TR ở §5.8/6.2e là direction ưu tiên cho đổi môi trường; MUS/FX ở §5.5/5.5e điều khiển âm thanh.

| Cut | Screen states theo thứ tự (nguồn trong §6.2c) | Motion / audio / khoảng thở |
|---|---|---|
| S04 (Beats 01–04) | door-phone-down (`FP-S04-01`) → kitchen-idea (`FP-S04-02`) → `3`-panel Save Friday montage (bao mì / nước nóng / remote, cozy jazz) → ENV-TR-03 bun match → sofa-pajama reveal hold | Beat 01 room tone + sigh (`MUS OFF`) → Beat 02 pluck → Beat 03 cozy jazz + Foley đồng bộ (`3–5s`) → Beat 04 cắt cứng búi tóc vào đồ ngủ, giữ gag `2–3s`. |
| S04 (Beats 05–06) | bowl/TV close-up → gemma-laugh → gemma-relaxes (`FP01`) → rainy window drift → ENV-TR-04 night-to-dawn | Lo-fi jazz có không gian (`3–4s`), ánh TV + hơi mì → `"You know what? This isn't so bad."` kết phrase ấm → trôi về kính mưa rồi mới sang `ENV-TR-04`. |
| S05a | ENV-TR-04 morning glass → cafe exterior/Leo → ENV-TR-05 threshold → interior establishing → table | Voice Leo dùng Archel (đã nhận, chờ ghép); door/room acoustic bridge, không chuông + static jump. |
| S05b–d | cup-two-shot → Gemma coffee POV → Gemma reaction → cap-apology → gemma-story-amused → gemma-cozy-story → phone-turn two-shot | TR-10–12; giữ nhịp nghe “Your usual” trên mặt Gemma. CK-01/02 ổn định; hồi tưởng chỉ khi thực sự giúp hiểu. |
| S06a–b | phone-turn → cup-before-contact/contact (nếu cần) → phone inset: checklist-top → checklist-scroll → checklist-stop | Two-shot thu về trái ~58–60%; inset phải không che mặt; UI cuộn theo ngón, Foley kính nhỏ; nhạc rút khi ngón dừng. |
| S06c | cap-reads → cap-eyes-detail (nếu có giá trị) → cap-looks-up full → HOLD → Gemma search/fit-it-in split → cap-hold + gemma-delayed-smile → cap-reassures | Reset từ checklist. Miếng hài có anticipation và aftermath riêng; xem beat sheet ngay dưới. Không mouth-flapping. |
| S06d | exhibit-two-shot → deal-two-shot → HOLD → ENV-TR-06 phone/steps/street/name → gallery-arrival | Deal dứt, travel bridge theo score; không CLOSED sớm. |
| S07a–b | gallery-arrival → gallery-halt → sign inset → gemma-reads-sign → gemma-checks-phone | Bước chân dừng, cho đọc biển trước phản ứng; giữ nhịp sau “my whole list”. Không reveal chợ sớm. |
| S07c–S08a | cap-considers → cap-across-street → ENV-TR-07A inset 3 s / across-street wide → dialogue quyết định | Market distant, không đưa nhân vật vào chợ trước khi đồng ý. |
| S08b | ENV-TR-07B turn/step → crossing → market entry → interior wide → flags-and-crafts → gemma-eyes-light-up → cap-notices-pottery → mug states | Approach 3–5 s thử, near ambience/score mở tại entry; montage sau arrival; gốm sync. |
| S08c | gemma-points-print → print-insert → print-acquired → ENV-TR-08 departure | Giữ CK-01, poster continuity; chờ câu chốt rồi rời quầy. |
| S09a–b | ENV-TR-08 exit occlusion → sidewalk arrival → walking-checklist → phone-lit → phone-crosses-pocket → hand-releases | Market→street acoustic bridge; giữ pocket insert 3 s, đúng contact và lời bỏ lịch. |
| S09c–d | callback-anchor → ending acting states → rear-wide / HOLD → ENV-TR-09 Polaroid/page | CK-05 ổn, dư âm trước chapter; TR-27 duy nhất, học sau settle. |

#### S06c · Beat sheet ưu tiên để dựng thử

Thời lượng dưới đây là cửa sổ thử cho miếng hài, không phải timecode đã đo. Tách phần tiếp sau (“Gemma.” / “What?” / lời trấn an / Deal) khỏi miếng hài này. Nếu thoại thật đã có pause, đo rồi chỉ bù phần thiếu; ưu tiên diễn xuất tự nhiên hơn khớp con số.

| Beat | Hình / bố cục | Cue & nhịp thử |
|---|---|---|
| D01 | Checklist kết thúc, Cap nhìn xuống | Dừng scroll, nhạc rút; khoảng 0,4 s nếu cần. |
| D02 | Reset Cap; mắt nâng từ reads sang looks-up | Chuyển pose bằng cut hoặc insert; không crossfade làm méo mặt; thử 0,3–0,5 s. |
| D03 | Full-frame Cap ngước mắt, mặt bình thản | Hold khoảng 0,8–1,2 s trước câu hỏi; chỉ ambience. |
| D04 | Giữ Cap, có thể dùng cap-breathe nếu tự nhiên | “When do we breathe?” theo take thực, không giả lip-sync. |
| D05 | Gemma search reveal bên phải, Cap giữ bên trái | Thumb hover và mắt xuống; khoảng 0,5–0,9 s trước câu nếu take cho phép. |
| D06 | Gemma fit-it-in, Cap vẫn hiện | “Wait. I can fit that in.”; giữ panel ổn, không thêm chữ gag. |
| D07 | Cap hold + Gemma delayed smile | Hold khoảng 1–2 s để khán giả hiểu cô cố tình đùa; không bắt buộc cắt sang cả hai pose nếu biểu cảm đã đọc được. |
| D08 | Cap gọi “Gemma.” → Gemma “What?” → Cap reassures | Cho đối đáp có phản ứng; khi tới CK-05 giữ bố cục yên, thử 0,5–0,8 s giữa hai câu Cap và 0,8–1,2 s để Gemma tiếp nhận, căn theo audio thật. |
| D09 | Two-shot mở, Gemma chạm mục đầu, Cap gật | Câu chốt S06d, giữ một nhịp rồi mới TR-16 sang gallery. |

#### Kiểm hình động trước khi gen tiếp

- **Registration:** so overlay các matched states ở cùng crop; mắt/kính, đường nền, vai và prop không nhảy ngoài chủ ý. Không dùng morph tự động giữa hai hình lệch giải phẫu. Nếu sheet lệch, chỉnh từ anchor hoặc gen plate riêng.
- **Panel choreography:** kiểm đầu/giữa/cuối reveal, viền không đi qua vùng mắt–miệng, không stretch; kiểm crop thực của cả source page 1182 × 1330 và output mới. Full-frame 1080p không được nghiệm thu chỉ từ preview 540p.
- **Environmental:** rain chỉ ở mặt kính; steam từ miệng bát/tách; TV bounce theo hướng màn hình; flags trong gió với che khuất đúng; bụi chỉ trong vùng ánh sáng. Chọn mask/overlay theo yêu cầu từng cảnh. Không coi effect mô tả trong prompt là đã render.
- **Sound & pacing:** Foleys theo contact thật, không dùng click/chime thay thế chuyển động tay. Kiểm audio-only trước, sau đó cả hình/tiếng. Đo cửa sổ xử lý học tập và ranh giới chương theo §8.2, không đổi 07:31.57 thành target cứng. Giữ opening D làm baseline và learning targets; thực thi revision transition/audio theo §5.5/§5.7. Không thu lại hoặc đổi ElevenLabs voice block nếu không có quyết định của Owner.
- **Execution:** xuất các nhóm source đã chỉ định, tách file, QC crop và đăng ký nguồn, cập nhật timeline theo cue thật, render S06 hoàn chỉnh rồi S04–S09 và toàn tập. Kiểm capability Vidkit hiện hành trước khi dùng; nếu gap thì triển khai/test theo quy trình repo, không chỉ ghi audit. Không giảm chất lượng vì asset count/reuse. QG-6 tiếp tục mở.

### 6.2e. Cinematic Environment Transition Kit — generation jobs v2.15

#### ENV04-SUN và ENV04-WIDE · Plate bổ sung sau review

Hai nguồn candidate 16:9 được tạo bằng ImageGen. Ref theo thứ tự là [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg), [phố mở tập](../assets/images/opening/S00_friday-street.png) và [mặt tiền café](../assets/images/MF-05A_cafe-exterior-open.jpg). Ghép phần chung với đúng phần shot bên dưới để chạy lại.

```text
Single original high-resolution landscape 16:9 motion-comic production plate for Pilot 01. Attached images in order: BP-14 is the binding authority for ZUP-01 tactile ink-and-print rendering, not subject, scene or time; Friday Street is the neighborhood geography and recurring architecture reference, not its sunset lighting; Corner Café exterior is the café's recognizable architecture and direction of Saturday morning light. Premium contemporary urban graphic novel film still. Organic variable ink contours, deep charcoal shapes, delicate cross-hatching and stipple, integrated printed paper grain, ink rendering faithful to each material. Muted slate blue and cool lavender shadows with restrained pale honey sunlight, natural contrast, no orange sunset cast. No lettering, dialogue balloons, border, effects lettering, generic anime, glossy CGI, excessive bloom or flare. One composition, no collaged panels.
```

- **ENV04-SUN** · [VA-328_env04-sunrise.png](../assets/images/final-pacing/transitions/VA-328_env04-sunrise.png).

```text
ENV04-SUN, sunrise insert. View from just above the brick roofline in the same neighborhood, aiming in the same direction down the street. A clearly visible small sun disk rising just above the gap between familiar rooftop silhouettes with quiet blue morning sky and thin pearl-peach clouds. Frame wide enough for rooftop geography, cool shaded roofs and sunlit edges. Frame the sun around the left third, with room for a restrained vertical tilt. No people, no dramatic landmarks. Keep the sun separate from bright café signage or street lamps.
```

- **ENV04-WIDE** · [VA-329_env04-neighborhood-wide.png](../assets/images/final-pacing/transitions/VA-329_env04-neighborhood-wide.png).

```text
ENV04-WIDE, dawn neighborhood establishing shot after the sunrise insert. Very wide elevated sidewalk or low rooftop viewpoint showing a whole block, sidewalks on both sides, brick rowhouses, receding skyline, trees and intersection. The Corner Café identifiable from its dark green timber, broad windows, flowers and tree/stoop adjacency on a middle-distance right-side facade, occupy at most a quarter of the screen. Pale sunlight from upper left consistent with previous sunrise, long low shadows, damp sidewalk from the previous night's rain. Near tree leaves subtly frame an edge, midground entire block, distant skyline. Tiny background pedestrians only if natural. No Gemma, Leo or Cap in this wide. Leave 10% framing room for subtle camera travel, preserve neighborhood look. Do not crop in until only storefront fills the frame.
```

#### ENV05-B và ENV05-C · Qua cửa và định vị bàn Cap

Hai plate candidate 16:9 tạo bằng ImageGen. Thứ tự ref là [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg), [mặt tiền](../assets/images/MF-05A_cafe-exterior-open.jpg), [góc bàn café](../assets/images/MF-05_cafe-reunion.jpg) và [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg). Khi chạy lại, ghép phần chung với đúng phần shot.

```text
Generate one original landscape 16:9 high-resolution graphic-novel production plate. Reference 1 BP-14 is mandatory ZUP-01 Cinematic Tactile Ink & Print art authority only. Reference 2 MF-05A is the exact exterior doorway, dark teal painted millwork, warm wood glass-panel door and brass hardware. Reference 3 MF-05 is canon for café interior and table. Reference 4 is Cap's Saturday appearance. Organic variable ink, matte material-specific print grain and selective cross-hatch, natural warm/cool light from the same Saturday morning windows, deeply structured shadows; sophisticated urban adult graphic novel, no flat cartoon, CGI, anime stylization or bloom. Geography: entrance is at the right-hand end of the street frontage; as camera turns LEFT toward the window-side tables, front street windows run along SCREEN LEFT and café depth and service counter recede toward SCREEN RIGHT. Round dark wooden two-person table nearest the front window with Cap on far seat and empty Gemma chair nearer camera. Cap adult, lean, dark chestnut tousled waves, black rectangular glasses, brown herringbone coat and dark ribbed turtleneck, restrained and self-possessed, absorbed in his book while waiting. No Gemma or Leo within the frame, no extra Cap or foreground faces, no captions, border or overlaid lettering. Shoot as one clean plate with overscan.
```

- **ENV05-B** · [VA-330_env05-threshold.png](../assets/images/final-pacing/transitions/VA-330_env05-threshold.png).

```text
ENV05-B. Camera just outside and crossing through the open door at eye level, already beginning its turn left, not looking back outside. Warm dark-wood vertical near jamb or clearly open wooden door occupies the right quarter of the frame, straight continuous from top to bottom, clearly separable along its left silhouette for occlusion, with realistic brass hardware proportion and perspective. Beyond the aperture: partly reveal left front windows, walking aisle, counter to right and Cap small at his table in left midground. Open passage lets light hit the floor. Quiet foreground, no hand and no figure blocking the threshold. Show the continuous floor across sill.
```

- **ENV05-C** · [VA-331_env05-interior-establish.png](../assets/images/final-pacing/transitions/VA-331_env05-interior-establish.png).

```text
ENV05-C. Wide eye-level establishing view from just beyond the same threshold after the left turn. Foreground is café floor and sliver of edge at far right, no heavy frame in front. Show the actual route from entry to the window table across the shot. Cap is midground left of center with plain dark book, two ceramic drinks on saucers, small flower vase, empty near chair. Preserve recognizable dark teal window wood and brick, warm lights and counter at rear right. Cap must be small enough that this reads as a room and table reveal, but posture and glasses still recognizable. No other seated person at Cap's table and no cutaway portrait.
```

#### ENV06-A, B và D · Đường tới gallery

Ba nguồn candidate tạo bằng ImageGen. Thứ tự ref là [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg), [khu phố sáng](../assets/images/final-pacing/transitions/VA-329_env04-neighborhood-wide.png), [gallery arrival gốc](../assets/images/final-pacing/art-07-01-gallery-arrival.png) và [mặt tiền café](../assets/images/MF-05A_cafe-exterior-open.jpg). Ghép prompt chung với phần shot.

```text
One original high-resolution 16:9 production image for Pilot 01, same established Saturday morning. Attached first image BP-14 is binding art direction only. Second is neighborhood geography and light, third is exact Saturday wardrobe, silhouettes, gallery layout and screen direction, fourth is departure café adjacency. ZUP-01 cinematic tactile ink and print, organic varied ink contours, matte printed paper grain, selective hatching and restrained editorial color, realistic adult anatomy, believable weight, warm directional sunlight and cool shade. No overlaid lettering, comic bubbles or borders, no artificial motion blur, no new character identity.
```

- **ENV06-A** · [Bước chân](../assets/images/final-pacing/transitions/VA-332_env06-walking-shoes.png).

```text
ENV06-A. Film insert at shin height looking side-on, two friends walking left to right along the damp stone sidewalk from the café toward the gallery. Crop at shin or knee, no faces or upper torsos. Gemma leads toward screen right in her approved pink canvas platforms with off-white thick sole and dark blue wide-legged jeans with stitched pink and gold flame/star motifs. Cap one pace behind on the left, clean dark leather boots and brown trouser hems, with restrained natural stride. Clearly readable grounded contact: one leading shoe heel touches pavement and weight-bearing feet are fully plausible, no tangles, no extra feet. Let the sidewalk joints and low light draw to the right. Keep enough room in the center of the frame for a 4:3 panel crop.
```

- **ENV06-B** · [Đoạn phố](../assets/images/final-pacing/transitions/VA-333_env06-street-passage.png).

```text
ENV06-B. A distinct corridor of the SAME neighborhood between café and gallery, broad street-side profile tracking composition. Wet brick sidewalk and low trees, dappled shadows, understated shopfronts and soft city depth. Put a near tree trunk at far left as a foreground depth cue. You can see light and walking direction toward screen right but neither destination sign nor gallery doors yet. Environment-focused, any background people tiny, no identifiable lead characters; this plate will share a comic page with the footwear insert. Keep layered near trees, midground sidewalk and distant facades. No legible signage.
```

- **ENV06-D** · [Gallery arrival sạch biển](../assets/images/final-pacing/transitions/VA-334_env06-gallery-arrival.png).

```text
ENV06-D controlled continuity edit. Treat the third image (existing Gallery arrival) as the image to edit. Preserve the exact gallery facade, position and dimensions of doors, camera tilt and framing, stone pavement, two adult characters, their proportions, footsteps and eye lines, same clothes, same shadows, every other part unchanged. Surgical edit solely on the glass doors: remove the visible chain/padlock and the dangling red sign, reconstruct matching glass reflection, blue wood and unobstructed brass handles. Preserve any existing neutral transom ornamentation without adding legible signage. This is the moment just BEFORE they look at the doors; no sign or lock may give away that the gallery is closed. The next shot uses the canonical closed-door detail, so do not redesign the entrance or add a new door.
```

#### ENV07–08 · Qua đường, vào chợ và ra phố

Các nguồn mới dùng [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) làm chuẩn mỹ thuật. Các mốc đi qua [gallery](../assets/images/final-pacing/transitions/VA-334_env06-gallery-arrival.png), [nhìn từ bên kia đường](../assets/images/final-pacing/VA-296_art-08-01-market-across-street.png), [trong chợ](../assets/images/MF-08A_market-discovery.jpg), [đã mua tranh](../assets/images/final-pacing/VA-303_art-08-02-print-acquired.png) và [two-shot đi bộ](../owner-review/pacing-pass/VA-304_art-09-01-walking-checklist.png) giữ địa lý, canon và đạo cụ.

```text
Single 16:9 high-resolution production plate, AMN-15 Pilot 01. First reference BP-14 is the binding visual authority for ZUP-01 Cinematic Tactile Ink & Print. Organic contours of varied weight, selective cross-hatch, charcoal ink masses, tactile paper grain, believable fabric/anatomy, subtle skin and no airbrush, light that respects time, no harsh bloom, glossy CGI, fake text, speech bubbles or borders. Preserve Saturday warm sun and slate/dirty mauve shadows. Gemma adult slim build and natural long-legged stature, dark voluminous magenta-streaked high half-up hair, pink glasses on head, purple varsity with star patches, pink butterfly shirt, marked blue wide jeans, pink chunky sneakers and iridescent bag. Cap adult taller lean, dark swept chestnut hair and rectangular black glasses, brown herringbone coat over black ribbed turtleneck, brown trousers and dark boots. Calm dry manner; Gemma alert playful confidence. Keep established relative height, outfits, cross-body straps, hands and sightlines.
```

- **ENV07-C** · [Băng qua đường](../assets/images/final-pacing/transitions/VA-335_env07-crossing-ellipsis.png). Ref theo thứ tự BP-14, chợ nhìn từ xa, trong chợ, gallery.

```text
ENV07-C crossing. Second image is exact gallery-side sightline and target market geography; third exact market wardrobe and fourth starting gallery architecture. After agreement, show both adults in unhurried natural stride from gallery-side lower left toward the opposite curb and mustard canopy at mid-right, viewed from behind at wide 3/4 height. Road spans foreground/middle and stalls stay distinctly beyond the curb. Preserve tree left, mustard first stall and wine-purple canopy to right, colored bunting from ref. No held hands; no rolled poster and no purchased goods yet. Keep safe walk path, no moving vehicles. One still action with readable grounded step and clean spatial depth.
```

- **ENV07-E** · [Toàn cảnh từ ngay trong lối vào](../assets/images/final-pacing/transitions/VA-336_env07-market-interior-wide.png). Ref theo thứ tự BP-14, chợ nhìn từ xa, trong chợ. Cạnh sạp tiền cảnh và wide chung một shot.

```text
ENV07-E arrival. Second image is exact distant entry and canopy map, third is approved close-up from later inside this market. Camera just INSIDE the same entry, wide, frame edges have edge of mustard canopy and near wooden stall post, open aisle and triangular flags ahead, pottery at left and illustrated prints right in their established placement. Show both adults from behind or rear 3/4, medium-small within the wide, with Gemma leading and taking in the place, Cap scanning calmly. Their bodies go forward into the alley away from camera, no pointing yet and no poster roll. The road is behind the camera. Center the open market aisle over artwork montage for later. Enough left and right overscan for a subtle pan.
```

- **ENV08-A** · [Rời sạp](../assets/images/final-pacing/transitions/VA-337_env08-market-departure.png). Ref theo thứ tự BP-14, đã mua tranh, two-shot đi bộ, chợ nhìn từ xa.

```text
ENV08-A departure. Second reference is the last framed print purchase, third is their sidewalk-arrival still, fourth is market layout. Track laterally LEFT to RIGHT as the pair walks out between the same stalls toward the lit sidewalk visible ahead to the right. Wide-medium so exact geography and threshold clear. Gemma carries the single kraft-wrapped art print firmly in her LEFT hand and plum phone in her right hand held low, both match sidewalk anchor. Cap puts hands near coat pockets, no new shopping bag. Thick nearby dark timber stall post or hanging plain market awning edge at RIGHT along forward path, with coherent material spanning top to bottom to work as separate near-plane mask, but leave both faces unobscured. Neutral looks as walk; no posing or dialogue.
```

- **ENV08-C** · [Ra vỉa hè](../assets/images/final-pacing/transitions/VA-338_env08-sidewalk-arrival.png). Ref theo thứ tự BP-14, two-shot đi bộ, đã mua tranh, [khu phố buổi sáng](../assets/images/final-pacing/transitions/VA-329_env04-neighborhood-wide.png).

```text
ENV08-C exterior arrival, a single 16:9 original production still for AMN-15 Pilot 01. BP-14 is mandatory style reference for cinematic tactile ink and print, preserve varied strokes, grain, matte subtly textured skin, directional warm sunlight and slate shadow. References of the walking couple and their print purchase establish exact costumes, prop and physical appearance, not camera position. Both now unmistakably OUTSIDE on a broad neighborhood sidewalk, walking toward screen-right in a light three-quarter side view. Market awnings and flags visible only behind and over their left shoulder near far-left entry, beyond a dark timber stall post at far left; foreground and right half clearly feature ordinary city sidewalk, curb, bricks and autumn storefronts. Gemma tall adult natural slender proportions, dark magenta-streaked hair, purple varsity, pink butterfly shirt, blue star jeans and iridescent bag, has the single kraft-wrapped poster roll in LEFT hand and her plum phone in RIGHT held low. Cap taller lean adult dark chestnut hair, black rectangular glasses, brown herringbone coat and black turtleneck, walks beside her, restrained faint amusement. Natural gait. Clear faces, no lettering, no new merchandise or accessories, no narration text. Use fourth ref of the street for city architecture and light. Intentional foreground/mid/background separation.
```

#### TR-10 · Góc nhìn xuống tách và phản ứng Gemma

Hai plate ImageGen, ref theo thứ tự [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg), [two-shot café](../assets/images/MF-05_cafe-reunion.jpg) và [wide nội thất](../assets/images/final-pacing/transitions/VA-331_env05-interior-establish.png). Dùng câu mở chung và phần mô tả shot tương ứng.

```text
Create ONE cinematic motion-comic production plate in landscape 16:9 for AMN-15 Pilot 01. First reference BP-14 is the mandatory ZUP-01 Cinematic Tactile Ink & Print authority only, never reuse its people or rooftop. Second reference MF-05 is the exact café table, adult actors, pastries, décor, seat positions, and wardrobe continuity. Third is approved interior spatial/light continuity. Saturday late-morning warm directional window light with cool structured shadows. Matte inked skin and materials, organic charcoal contours and ink-weight variation, selective cross-hatching/stipple, tactile printed texture, restrained amber/burgundy/muted blue. No generic anime, glossy plastic skin or bloom. No lettering, border, speech balloons, overlay or exaggerated motion.
```

- **Góc nhìn xuống tách** · [ENV05 coffee POV](../assets/images/final-pacing/transitions/VA-340_env05-coffee-pov.png).

```text
SHOT S05-COFFEE-POV. The first time the viewer sees the principle clue, framed as Gemma's eye-line down to the round café table from her LEFT seat, angled slightly diagonally above the table, close but not overhead. Her near-side warm speckled ceramic latte with restrained steam and small foam pattern is the focus, distinct from Cap's farther cup across the same table. Retain exact MF-05 flower vase/croissant and tart as peripheral pieces in their existing locations, gently softer but inked, no duplicates. At upper right, very partial brown herringbone cuff by Cap's far cup only if naturally visible; no hand touching or setting anything down. Show credible oval rims, contact shadows and a clear axis from Gemma's side. Make the cup a sign of thoughtfulness, not a product-style hero or a plate of food. Nostalgic, realistic asymmetric staging.
```

- **Gemma nhận ra cử chỉ của Cap** · [ENV05 coffee reaction](../assets/images/final-pacing/transitions/VA-341_env05-gemma-coffee-reaction.png).

```text
SHOT S05-COFFEE-REACTION. Eye-level medium close-up reverse seen from Cap's side of the same table, Gemma chest-up on left/center, look slightly right toward off-screen Cap with one brief downward glance implied by a softened gaze that has only just returned. Head slightly tilted, quiet crooked pleased smile, eyes open, a beat of recognition that she is cared for; self-aware Gemma, no broad laugh, no surprised O-mouth or overacting. She is an adult with warm canonical skin, no freckles, natural mature individualized face, dark wavy magenta strands and high half-up hair, pink sunglasses above forehead, signature pink cheek star as seated in MF-05, purple star varsity and pink butterfly shirt, gold earrings and beaded star necklace. Near edge of her single ceramic cup or Cap's out-of-focus herringbone shoulder may anchor either bottom/right margin, but never obscure Gemma's face. Background faithful to MF-05, quiet café and warm window light. Leave enough open frame for a held reaction to off-screen 'Your usual', no lip flap.
```

**Bộ asset mới, bắt buộc theo staging §5.8, không phải một lượt gen tất cả.** Trong lượt ENV lịch sử, dùng BP-14 và phần PRIMARY ART DIRECTION từ §6.2c, thêm đúng canonical location/character/outfit refs. Chốt sơ đồ địa lý và camera blocking trước. Mỗi dòng dưới là source output logic; chạy từng filename riêng nếu công cụ trả một ảnh. Các source đã approved dùng làm anchor, không phải lý do ép reuse. Các jobs chưa xác nhận đã có; ghi actual source, native dimensions, crop, alpha/matte, layer registration, approval trong asset register. Khi cần matte/clean plate, tách bằng công cụ ảnh và kiểm pixel, không giả định ImageGen cung cấp alpha chính xác. Không bắt buộc gen mọi layer nếu một shot chain được duyệt đạt cùng chất lượng.

- **ENV08-C2** · [Tay buông sau khi cất máy](../assets/images/final-pacing/transitions/VA-339_env08-sidewalk-phone-away.png). Controlled edit dùng [shot ngay trước đó](../assets/images/final-pacing/transitions/VA-338_env08-sidewalk-arrival.png) và [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg).

```text
Precise image edit on first reference, ENV08-C2. The first image is the exact finished plate to edit. Keep original camera, composition, people, profile silhouettes, stance, faces, light, shadows, print grain, sidewalk and all placement unchanged. Last reference BP-14 is the mandatory ZUP-01 visual treatment authority. Edit ONLY Gemma's right hand at her hip (left on screen, beside her iridescent bag) to remove the small plum smartphone and render anatomically natural relaxed empty fingers with a lightly swinging empty hand. Phone is now in her jeans pocket, not held. Keep wrapped art print exactly in her left arm and all other props as they were. No changed costume, no new object and no new signage. Match the first image as closely as possible on everything outside that right hand. 16:9 single still.
```

**Common prompt suffix (English, append to each selected job):**

```text
Create one production source only, for the selected output filename. Use the attached BP-14 as the mandatory ZUP-01 Cinematic Tactile Ink & Print visual authority, the approved adjacent scene plates as spatial and lighting authorities, and the canonical character and costume references for identity. Natural adult anatomy, organic ink lines, matte printed grain, motivated lighting, no generic anime, no glossy CGI. Design a cinematic environment bridge, not a slideshow illustration. Match the established geography, horizon, architectural proportions, screen direction and light sources; do not invent a new location or reverse the layout without approval. Preserve depth and identifiable foreground, middle ground and background. Deliver a borderless high-resolution image with overscan sufficient for the specified camera crop, targeting 16:9 final framing; keep focal objects and faces clear. No lettering, UI, SFX, fake motion blur, arrows, captions or watermarks. Leave editable signs blank when specified. For clean plates remove only the specified foreground objects or characters and reconstruct the hidden background consistently. For isolated foreground elements, preserve exactly the anchor perspective, shape, ink and illumination; provide usable separation on transparent or clean keyable background as requested by compositor. Do not bake a moving object into the clean plate. No skeletal animation, no facial morph. Deliver only the selected job.
```

| Job / source name (under `assets/images/final-pacing/transitions/`) | Reference and exact generation brief (English) | Use / separation |
|---|---|---|
| ENV01-A `env01-building-facade.png` | Use approved S00 street. A closer view of the same building with one warm window leading to Gemma's established apartment. Maintain street perspective and golden Friday light. | A/B only; near street object, mid facade, far skyline. |
| ENV01-B `env01-window-threshold.png` | Match the selected facade window at closer scale, then plan a physically plausible view toward the approved room. Keep jambs near camera and do not invent visible impossible geometry. | A/B; separate window jamb/matte and clean room where needed. |
| ENV02 `env02-cap-workspace-anchor.png` | Match approved Cap workspace, laptop and evening light; allow a right-side comic crop with clear face and error screen, then full-screen expansion. | Conditional A/B pickup if D anchor cannot support crop; no change to voice/UI. |
| ENV03 `env03-sofa-match-pickup.png` | Use approved doorway and sofa pairs; match bun, eye location and scale while changing outfit and setting. Preserve Friday night environment. | Only if match quality fails; existing approved gag protected. |
| ENV04-A `tr-08-night-window.png` | Same apartment window from approved sofa master. Close on mullion near 60% canvas width, rainy night, warm street reflections, droplets confined to glass. Design no ambiguous room change. | Matched anchor; separate rain/reflection mask, clean glass as needed. |
| ENV04-B `tr-08-morning-cafe-window.png` | Attach A and approved café exterior. Match screen-space mullion and highlight position/scale but show unmistakably Saturday morning café glass and exterior materials. No night or rain. | Match cut anchor, not same apartment. |
| ENV04-C `env04-cafe-morning-reveal.png` | Match B and MF-05A in one coherent exterior wide, with recognisable café door and Leo/Gemma staging from approved scene. Morning light and camera path consistent. | Arrival with near foliage/jamb/mid facade/far street if reveal needs depth. |
| ENV05-A `env05-door-approach.png` | Attach approved café exterior and interior master plus doorway blocking. After greeting, view from sidewalk moving toward open door, Gemma's direction established, Leo remains near doorway. Interior visible only where plausible. | Departure plate; preserve approved greeting take. |
| ENV05-B `VA-330_env05-threshold.png` | Same door viewed from near the jamb at the moment of entering, substantial near foreground frame, interior visible through aperture, perspective continuous with A and C. No duplicated character. | Threshold bridge; enough overscan. |
| ENV05-C `VA-331_env05-interior-establish.png` | From just inside the same door, look towards the approved table; same window side and materials. Cap already inside, seated at established table. Show entrance-to-table geography. | Arrival before existing two-shot; no new dialogue. |
| ENV05-D `tr-09-door-foreground.png` | Isolate the near door jamb/frame from approved B with exact perspective, material and lighting; broad enough for natural occlusion when close to camera. | Alpha/matte + `env05-threshold-clean.png` if required. |
| ENV06-A `VA-332_env06-walking-shoes.png` | Attach Saturday outfit references. Low-angle sidewalk detail of Gemma and Cap walking in the locked direction, two pairs of shoes with grounded contact; no faces needed. | Travel insert. Optional 2–3 matched foot-contact states; no fake foot sliding. |
| ENV06-B `VA-333_env06-street-passage.png` | A short lateral travel composition along the same neighborhood, architecture and light progression plausible between café and gallery, foreground pole/tree near camera, street depth. If characters included, preserve screen direction and silhouette. | Near/mid/far layers or shot cuts; clean background when needed. |
| ENV06-C `tr-16-gallery-name-insert.png` | Match Art Exhibit row screen-space placement/shape to a blank neutral gallery name panel in MF-07 exterior. Keep CLOSED sign entirely out of view. | Separate editable name overlay; no early reveal. |
| ENV06-D `VA-334_env06-gallery-arrival.png` | Match approved gallery and walking direction, Gemma leads Cap toward the door, neutral name legible as editor layer. Do not reveal CLOSED or market yet. | Arrival anchor; replace only if existing gallery-arrival insufficient. |
| ENV07-A `env07-across-street-ots.png` | Attach approved across-street and MF-07. At gallery side, foreground shoulder/jamb, road midground and market far side. Same layout and eyeline as Cap. | Discovery wide; `tr-20-market-foreground-matte.png` only if needed. |
| ENV07-B `env07-turn-and-step.png` | After agreeing to visit, both turn toward the established crossing direction away from gallery, natural first-step pose, same clothes. | Departure after dialogue. |
| ENV07-C `VA-335_env07-crossing-ellipsis.png` | A safe, plausible crossing/sidewalk travel composition along the locked geography; use low-angle steps or over-shoulder movement toward market, no dramatic traffic or new plot. | Passage insert; maintain screen direction. |
| ENV07-D `env07-market-entry.png` | From near the market entrance looking into the same stalls as the approved far wide. Canopy edge and close stall post at foreground, midground crafts, far stalls. Warm daylight and accurate arrival direction. | Approach parallax/threshold; separate canopy/post with clean plate if needed. |
| ENV07-E `VA-336_env07-market-interior-wide.png` | Inside that entry, open a coherent colorful wide beneath cloth flags, with the pottery and poster stalls oriented consistently. Gemma and Cap have just arrived, if present. Do not jump to mug close-up. | Arrival before existing montage. |
| ENV08-A `VA-337_env08-market-departure.png` | Match print-acquired pose and market layout. Two friends moving toward the established exit; Gemma keeps wrapped poster in left hand, phone continuity per S09. Foreground stall edge in camera track direction. | Departure / near occluder setup. |
| ENV08-B `tr-23-market-exit-foreground.png` | Isolate a broad nearby stall post or hanging cloth from A; exact scale/perspective; enough natural coverage at closest point for plate swap. | Alpha/matte, `env08-exit-clean.png` if required. |
| ENV08-C `VA-338_env08-sidewalk-arrival.png` | Reveal the same pair on sidewalk in same direction and outfit, roll unchanged, market receding behind or at edge. Natural light and horizon consistent. | Arrival; match walking-checklist anchor. |
| ENV09 `env09-notebook-transition-assets.png` | Brand scrapbook: blank matte Polaroid frame, tape, page and cover, separated, no text. The story rear-wide itself stays a separate image. Use approved ZUP stationery. | Extract layers, actual alpha where needed; do not flatten story image into sheet. |
| ENV10 `env10-book-close-anchor.png` | Match Notebook physical cover and café closure master. Plain page/cover at hinge with ample crop room; warm paper material and geometry for closure transition, no learning text baked. | Cover matte + approved café shot as distinct source. |

**Asset acceptance:** test highest-use 1080p crop; check near/mid/far motion at 0/25/50/75/100%, hidden background reconstruction, edge halos, safe margins, consistent scale and focal target. Separate sources into `master`, `clean`, `foreground`, `matte`, `depth`, `insert` roles. Store registration reference and exact crop boxes; render intermediate frames before approving gen packages. Never upscale a weak crop and call it new detail. Existing TX-08/09/16/20/23/27/29–36 in §6.2c are legacy job names; the ENV jobs here extend/replace their staging, not parallel duplicates. Use same filenames where identity is preserved, version modified sources explicitly.

#### Environment audio pickups — English SFX briefs

Create only missing or insufficient sources, not combined effects. All dry sources without voice/music unless ambient bed; actual duration/loop and license recorded. Reuse approved physical Foley if it fits the newly staged action, not to save cost.

| Proposed source | Duration trial | Prompt / use |
|---|---|---|
| `env04-rain-window-close.wav` | 6–10 s | Soft close rain pattering and individual droplets sliding on apartment window glass at night, diffuse distant city beyond glass, no thunder or speech; fade-friendly. |
| `env04-morning-street.wav` | 8–12 s | Quiet sunlit neighborhood street on a Saturday morning, soft distant tires and occasional unobtrusive bird, no intelligible speech, no music; distinct from night rain. |
| `env05-door-open.wav` | 0,8–1,6 s | One natural wooden café door opening, hinge and subtle latch contact, isolated, no crowd, no chime baked; add actual door chime separately at threshold. |
| `env05-cafe-near.wav` | 8–12 s | Cozy café interior, diffuse nonverbal murmur, subtle cup activity far from microphone, warm enclosed acoustic, no distinguishable speech or music. |
| `env06-street-walk.wav` | 2–4 s | Two distinct adult shoe types walking in staggered natural rhythm on dry sidewalk, isolated steps, no crowd or music; trim individual contacts to pose cuts. |
| `env07-market-distant.wav` | 8–12 s | Craft market heard from opposite sidewalk, diffuse indistinct visitors, subtle cloth, no clear speech or music; spatially distant. |
| `env07-market-near.wav` | 8–12 s | Same outdoor market from entry/stall distance, clearer texture and cloth movement, still no intelligible speech or music. |
| `env07-canopy-flutter.wav` | 1–3 s | Short cloth canopy or fabric bunting rustle in light breeze, isolated and soft, no wind roar. |
| `env08-cloth-pass.wav` | 0,5–1,2 s | Close cloth brushing softly in a market breeze as camera passes a stall edge, natural material sound, no stylized whoosh or speech; use only when visible material supports it. |

MUS bridges use actual auditioned instrumental sources/stems under §5.5e; SFX generator is not the assumed music source. No invented tracks/licenses.

### 6.3. Khả năng dựng và cách kiểm

- **Có sẵn.** Hard cut, hold và cặp pose dựng trực tiếp cho match cut `S04b`, deadpan `S06c`, mắt Cap `S07c`. Inset/polygon và chuyển split được triển khai trong [comic_factories.py](../../../../../../tools/vidkit/vidkit/project/impl/comic_factories.py). Dùng cho panel hồi tưởng hoặc chi tiết khi test cho thấy điểm nhìn rõ. Cue thoại, ambience và SFX bám mã cut trong [audio design](06b_AUDIO_DESIGN.md).
- **Gap có điều kiện · S09b.** Nếu animatic cần thấy điện thoại đi mượt dưới tay và qua miệng túi trong một cut, [MaskedLayer](../../../../../../tools/vidkit/vidkit/scene/impl/masked_layer.py) dùng ảnh mask hoặc hộp tĩnh; [intent_wiring](../../../../../../tools/vidkit/vidkit/project/impl/intent_wiring.py) dựng mask từ cấu hình hộp/subject. Chưa thấy hook mask theo pose tay trong đường này. Thử hai hoặc ba pose vẽ rõ tay/điện thoại/miệng túi trước. Nếu cú cất vẫn khó đọc hoặc mất nhịp, dùng compositing clip alpha với lớp miệng túi ở trên hoặc đặc tả mask theo từng trạng thái: pose, matte, cue, trật tự lớp; kiểm đầu–giữa–cuối ở 16:9 và điện thoại. Tiêu chí là người xem thấy điện thoại thực sự vào túi trước callback “Let's play it by ear”.
- **Animatic.** Dùng take Final Pacing đã được báo cáo tại §8.3, ráp §5.2 và §6.2d bằng artwork và thoại tương ứng, ghi điểm người xem nhận ra chuyện gì vừa đổi. Xem nối `S06c–S08b` để kiểm nhịp deadpan, biển và trục đường; xem `S09a–d` để bảo đảm lựa chọn của Gemma đọc được bằng hình. Chốt timing theo kết quả xem, sau đó kiểm crop, eyeline, continuity và split-attention trên bản xuất có tiếng.

---

### 6.4. Cinematic Environment, Dynamic Editing & Sound Implementation Pass — v2.15

1. Freeze source snapshot v2.14 mới nhất, Opening D, Final Pacing và candidate slow-holds (§8.5); xác minh actual filenames/hash/take/manifest trước khi dùng. Pickup Leo đã nhận take Archel; đối chiếu âm đầu/cuối khi ghép. Giữ toàn bộ thoại và voice block. Tách rõ `APPROVED_BASELINE`, `REPORTED_CANDIDATE`, `PLANNED_V215`, `BUILT`, `REVIEWED`, `OWNER_ACCEPTED`; không ghi PASS từ kế hoạch.
2. Block geometry trước khi gen: vẽ floor plan café (cửa/Leo/bàn/window), street gallery–market (cửa/road/crossing/entry), market exit. Chốt screen direction, camera axis, near/mid/far, cut/occlusion anchor và ánh sáng. Dựng wireframe động theo §5.8 bằng actual aspect/crop, không chỉ contact sheet. Chọn shot chain phù hợp; không bắt buộc mọi ENV dùng parallax.
3. Lập generation manifest §6.2e, lấy approved source làm ref, tạo clean plates/mattes/intermediate shots khi cần. Cấp đủ nguồn lực cho ý đồ, không tiết kiệm bằng việc hạ chất lượng. Kiểm native resolution, registration, hidden area, crop và edge. Tách layer thực tế; ghi filename, source/approval, z/depth order và transform. Không yêu cầu gen mọi source vô điều kiện nếu source đã đạt.
4. Audit Vidkit hiện hành theo repo: xác minh API timeline/compositing, alpha/masks, animated transform, clip overlap, audio gain/fade/EQ. Các ID ENV/TR/MUS/FX là logic, không phải API. Nếu thiếu camera/matte/audio capability, implement/test theo quy trình repo hoặc precomposited deterministic 1920×1080@30 clip và WAV bridge nhập timeline qua interface hỗ trợ. Kiểm alpha/order, fps, duration, sync và render reproducibility. Không thay thiếu capability bằng static cut, không sửa skeletal/voice block.
5. **Priority build:** ENV-TR-04/05/06/07A+B/08 trước, sau đó ENV-TR-09/10 và các chapter/SHOT/PANEL cue còn thiếu. Opening 01/02 chỉ A/B riêng; ENV03 giữ gag. Mỗi clip gồm cả outgoing, passage, arrival + ít nhất 2 s context hai phía (hoặc đủ lượt thoại). Render A baseline/B candidate cùng thoại/mức nghe. A/B ở playback 1x có tiếng, thêm silent visual pass để kiểm geometry và audio-only để kiểm perspective. Frame inspection chỉ hỗ trợ, không thay review motion. Reject slideshow ngay cả nếu duration, decode và lint đạt.
6. Audition score MUS-01..16, đặc biệt musical bridges §5.5e; tạo source thật, license, phrase/bar, gain/fade/EQ, contact sync, silence, CK guard. Điều khiển distant/near riêng, không giả sound bridge bằng một whoosh; render grouped dialogue/music/SFX/AMB stems nếu capability cho phép. Đo LUFS/true peak/mono, nghe trên loa điện thoại; số đo không thay creative review.
7. Ghép toàn Long và đồng bộ storyboard, `06b_AUDIO_DESIGN.md`, asset register, actual timeline, cue manifest. Giữ inset chợ 3 s, pocket 3 s, learning windows sau settle, Opening D approved; không ép runtime 07:31.57 hoặc 07:21.24. Xuất MP4 review full 1080p30, A/B priority reel, riêng continuous ENV clips, audio-only/stems, QC report timecode và hash. Chỉ chốt sau Owner xem nghe thực tế; nếu chưa đạt VQ-21, QG-6 OPEN.

**Environment cue record (mỗi ENV):** `env_id | linked_tr | story_anchor | outgoing source/crop | passage shots | incoming source/crop | world layout/axis | frame range | camera path/keyframes/easing | near/mid/far transforms | occlusion/plate swap frame | AMB distance/EQ/fade | Foley | MUS source/bar/in/out | dialogue/CK guard | settle | actual render/hash | A/B verdict | owner acceptance`. Không đánh dấu complete nếu chỉ có shot list hoặc clip slideshow. Với ENV-TR-07 tách A discovery và B approach, record riêng timing và dialogue boundaries.

---

### 6.2f. Cinematic Lighting & Compositing — VQ-22

Mỗi không gian khóa hướng nguồn, vùng nhận sáng và điểm giữ nét trước khi lên prompt. Dùng [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) để đối chiếu da lì, khối mực đậm, hạt giấy và chất liệu. Ánh động phải giải thích được từ nguồn. Bảo vệ vùng mặt, panel, thoại, checklist và bài tập. Dành những nhịp tĩnh cho phản ứng, đối thoại và đọc chữ.

[Opening D](../owner-review/dynamic-motion-comic/preparation/README.md) đã có bụi ở phố, ánh gương, đèn phòng tắm, vignette/đỏ laptop và hai không gian gọi điện. Timeline 044F sau opening chỉ có hai overlay bụi. [Timeline Opening D ON](../owner-review/dynamic-motion-comic/preparation/timeline.lighting-pass.json) và [timeline 044F ON](en/timeline.lighting-pass.json) bổ sung track cinematic-lighting-pass bên dưới các panel. Giữ nguyên artwork, camera, dàn trang, voice và cue âm thanh baseline. Giữ vị trí của các clip v2.15 chưa tích hợp theo §6.2e.

| Cảnh | Nguồn, hướng, màu và khối | Diễn biến, vùng nhận và điểm nét | Lớp Vidkit |
|---|---|---|---|
| S00 · phố chiều | Nắng qua tán lá từ phải; trời hồng lạnh hơn và nền phố hổ phách. Bóng nhà tách chiều sâu dãy phố. | Lộ dư sáng ở nền đường theo cú tiến, điểm nét trên trục phố. Bụi nguồn D. | CITY adjustment và street-edge screen. |
| S01 · chuẩn bị | Practical hành lang ấm làm key, fill tím-xanh từ phía cửa kính. Viền ấm trên tóc và tay bên thuận đèn. | Hơi giữ ở phía cửa phòng tắm. Giữ mắt và đạo cụ rõ ở những panel reaction. | BATH dùng desk-lamp và night-window-side; FIT1/GLASSES/SPRAY/LAUGH chỉnh grade nhẹ. |
| S02 · gương, đồng hồ, ping | Đèn phòng ấm giữ key, cửa đêm làm fill; mép gương và tóc nhận sáng. Màn hình điện thoại là practical. | Tập trung ánh hắt theo từng đối tượng. Điện thoại ở panel riêng, giữ vùng mặt và điểm đọc đồng hồ. | HERO/V01 dùng mirror-rim screen; V02 dùng nguồn sáng sẵn trong panel D. |
| S03 · Cap và cuộc gọi | Đèn bàn trái ấm làm key, cửa kính lạnh làm fill/rim, laptop thấp hắt đỏ lên bàn và tay. Gemma giữ practical phòng riêng. | Nhấc đỏ một lần theo lỗi máy rồi dịu. Cap và vùng chính của màn hình còn nét. Split giữ độ tương phản hai nơi. | V03 desk-lamp và laptop-spill độc lập; V04 grade nhẹ dưới bố cục cuộc gọi; V05 night-window-side. |
| S04 · tối thứ Sáu | Đèn sau sofa làm practical ấm và rim, cửa mưa trái làm fill xanh, TV thấp bên trái chiếu lên phía hướng TV. | Một thay đổi độ sáng TV, hạ về khoảng thư giãn, không đổi theo thoại. Mắt, tô mì và vải còn nét. | S04a grade và night-window-side; S04b/c thêm tv-receiver screen có khóa độ đục. |
| S05 · café | Nắng từ cửa kính trên phải xuống trái, fill từ tường, practical đèn chụp và đèn bàn; viền tóc ấm, gầm bàn giữ bóng. | Nắng mặt tiền giảm dần khi tới cửa. Hồi sáng trong quán và bụi chỉ giữa luồng; cận bàn lấy nét ở tách. | S05a morning-glass; S05b cafe-window-beam mềm theo depth, cafe-table-bounce và group bụi có mask. Cận/các two-shot dùng matte tĩnh. |
| S06 · checklist | Duy trì hướng cửa của S05. Cap nhận viền cửa và fill mềm từ tường, bóng mặt đối diện giữ như master. | Deadpan giữ nét mắt, trang checklist đứng yên, màu giấy và nội dung đọc ổn định. | cap-window-edge trên cận Cap, two-shot dùng matte S05. Các trang checklist và payoff giữ lighting trong artwork. |
| S07 · gallery | Nắng xiên, tường đá nhận ấm, hốc cửa mát. Biển CLOSED vẫn rõ. | Giữ bóng trong nhịp hụt hẫng và hướng nhìn của Cap. Inset chợ giữ đúng ranh panel. | gallery-wall-shade multiply và gallery-sun-edge screen; lớp TR20 ở trên ánh nền. |
| S08 · chợ | Nắng xuyên lá và mép sạp. Bóng lá mát hơn nắng, mép gốm nhận ánh hắt bàn. | Sáng hé lên khi tới chợ và lắng. Bóng chuyển nhẹ dưới đất, cận gốm giữ nét quai. | market-gate screen và market-ground-dapple multiply có khóa vị trí; ceramic-bounce ở cận. |
| S09 · đi bên nhau | Cùng hướng nắng chợ. Rim trên vùng tóc và sáng cuối trục phố, màu ấm dịu dần. | Giữ đủ 3 s cho động tác cất máy, ánh nằm dưới inset. Wide cuối có bóng lá tách lớp gần/xa. | street-farewell screen và market-ground-dapple trên wide. |
| S10 · chào tại café | Nguồn cửa và đèn quán như S05. Practical cuối ngoài vùng chữ. | Ánh tĩnh dưới lời chào và end screen, giữ da và lettering. | V20 dùng matte cửa/bàn. V21_END dùng closing-practicals. |

**Bổ sung vào Environment Transition Kit §6.2e.** ENV-TR-04 đi từ đèn ấm sofa sang phản chiếu kính mưa, match vị trí sáng trên kính buổi sáng rồi ra mặt tiền. Hai plate kính trong baseline 044F dài 0,56 s và 0,54 s. VP-030 dùng kính mưa, mặt trời và wide phố trong 4,25 s. ENV-TR-05 hạ độ chói mặt tiền rồi hồi sáng vùng bàn Cap, với khóa opacity ở S05a/b. ENV-TR-06 giữ hướng sáng khi đi ra phố rồi hạ vào bóng cửa gallery. ENV-TR-07 giữ tương phản từ gallery tới chợ qua inset 3 s và ánh nắng mở ở wide. ENV-TR-08 giữ hướng nắng trong wide đi bộ và để vật cản tiền cảnh che nguồn ở staging v2.15. TR27 hạ ánh wide khi vào Notebook. TR29/30/31/33 giữ giấy/caption ổn định; phạm vi lên ánh chỉ ở story plate có vùng sạch. TR34 khóa độ sáng vùng câu hỏi và đáp án. TR35 dẫn từ giấy về đèn quán. TR36 giữ đèn tĩnh ngoài end copy. Trong Notebook, Listen Again, Recall, Your Turn và Summary, tương phản học liệu được ưu tiên bằng giữ sáng tĩnh.

**Bổ sung vào prompt §6.2c.** Mỗi pickup đính BP-14 cùng master đúng shot và dùng nguyên khối Primary Art Direction. Giao clean base, matte vùng nhận sáng và lớp che cùng canvas và overscan. Danh sách source còn thiếu cho các thao tác cần đúng hình bề mặt khi tích hợp v2.15.

| Pickup | Đoạn thêm vào prompt tiếng Anh |
|---|---|
| LGT-ENV04-window-night / window-day | “Align both locked window viewpoints on the same mullion silhouette. Deliver separate transparent glass reflection and rain-streak plates at native size. Keep the frame, curtains and sofa outside the glass matte. Match BP-14 ink blacks and paper grain.” |
| LGT-S04-TV-receivers | “From the locked sofa plate, deliver separate receiver mattes for the screen-facing cheek/hair, fleece and sofa upholstery. Keep the approved expression and warm lamp rim. Supply an independent foreground and clean room base for a focus pull.” |
| LGT-ENV05-doorway / receivers | “Match the approved café facade and Cap’s table. Separate the foreground jamb and sun receivers on floor and table. Preserve the cast direction across the threshold, protect faces and keep text editable.” |
| LGT-ENV07/08-foliage | “Match the locked crossing, arrival and departure plates. Deliver canopy shadows on a transparent receiving-plane matte, matte pottery highlights with visible glaze texture, and the stall edge or pillar on clean alpha with background bleed.” |

**Audit Vidkit theo đường thực thi.** VK-115 ở [intent_wiring.py](../../../../../../tools/vidkit/vidkit/project/impl/intent_wiring.py) bọc box/subject feather và screen/multiply qua MaskedLayer. VK-129 ở [AdjustmentLayer](../../../../../../tools/vidkit/vidkit/scene/impl/adjustment_layer.py) xử lý brightness/contrast/saturation/blur/tint trên composite phía dưới. VK-132 ở [light_effects.py](../../../../../../tools/vidkit/vidkit/fx/impl/light_effects.py) áp glow/vignette/sweep lên raster phía dưới; D giữ cách dùng cũ, pass mới dùng nguồn hắt cục bộ. VK-133 ở [particle_field.py](../../../../../../tools/vidkit/vidkit/fx/impl/particle_field.py) sinh bụi có seed và giới hạn region; group S05b có mask cắt phần ngoài beam. VK-138 ở [depth_layer.py](../../../../../../tools/vidkit/vidkit/fx/impl/depth_layer.py) blur alpha có trọng số trên lớp riêng; dùng để đặt kính và beam ngoài mặt phẳng nét. VK-142 ở [group_layer.py](../../../../../../tools/vidkit/vidkit/scene/impl/group_layer.py) tách RGBA trước khi hòa trộn. Khóa opacity/chuyển động nằm trong group, blend ở group ngoài. Điều chỉnh cục bộ dùng matte vì adjust trực tiếp không nhận mask/keyframes. Compositing hiện có đủ cho các cue này. Bóng lá theo silhouette, phản chiếu biến dạng theo mưa và rack-focus thực giữa các vật thể còn phụ thuộc vào các pickup tách lớp ở trên.



**Review VQ-22 · 2026-12-10.** 16 cặp scene render từ Vidkit ở 1920×1080, 30 fps. Mỗi đoạn chạy OFF rồi ON theo thứ tự trong nhóm. OFF giữ các hiệu ứng baseline, ON bật thêm track lighting. Kiểm các frame gốc của laptop, sofa, café, chợ và end screen cùng những mốc trong đoạn chuyển động. Sửa lỗi matte bị đổ nền bởi micro-push bằng transparent: true. Kiểm tra cấu trúc JSON xác nhận mọi track cũ giống baseline, và hash PCM của 16 cặp trùng nhau. Reel giữ track phụ đề tiếng Anh có thể bật, codec AVC/AAC. Linters đã pass; video-check VP-028 đạt. VP-029 kế thừa cảnh báo tên file trên register Opening D cũ; các matte mới có hàng nguồn riêng. Các lỗi đó dành cho khâu chuẩn hóa nguồn trước bản delivery. Đây là QC của vòng A/B v2.16. Vòng v2.17 được dựng riêng tại VP-030; Owner duyệt chuyển động và chất lượng nghệ thuật ở 1× trước khi đóng QG-6.

- [Opening D · phố, gương, laptop](../owner-review/cinematic-lighting/opening-d-off-on.mp4)
- [Tối thứ Sáu, kính mưa sang sáng, café và deadpan](../owner-review/cinematic-lighting/night-to-cafe-off-on.mp4)
- [Gallery, chợ, cất máy và mở Notebook](../owner-review/cinematic-lighting/gallery-market-chapters-off-on-1.mp4)
- [Café chào và end screen](../owner-review/cinematic-lighting/gallery-market-chapters-off-on-2.mp4)



## 7. QG-6 — Review & Acceptance Checklist

| ID | Tiêu chí kiểm tra | Bằng chứng cần có |
|---|---|---|
| `VQ-01` | Khớp chuỗi beat và thoại trong 04/05. Nhịp bản thử lấy theo diễn xuất và âm thanh thực tế. | So khớp trực tiếp upstream và lời thoại thực tế. |
| `VQ-02` | Narrative readability: có kỳ vọng, cú vỡ kèo, trải nghiệm tối thứ Sáu, kế hoạch thứ hai thất bại, khám phá và callback. | Storyboard/cut thử xem được kể cả khi chưa có FX. |
| `VQ-03` | Character canon: khuôn mặt, tóc, màu da, tỷ lệ, tuổi biểu kiến, kính và fashion DNA. | Ref canonical + ảnh gen được duyệt; so trực quan cùng điều kiện phối cảnh. |
| `VQ-04` | Continuity: đúng outfit từng ngày, bố cục bàn café, laptop, cốc, điện thoại, túi và art print. | Bảng continuity và các ảnh theo chuỗi. |
| `VQ-05` | Intent clarity: rain check là dời hẹn, không phụ thuộc mưa; end up là kết quả ngoài dự tính; pretty chill có trải nghiệm thư giãn; play it by ear có lựa chọn linh hoạt. | Hình và audio theo CK thực tế, không giải thích bằng tiếng Việt. |
| `VQ-06` | Panel & crop readability: ảnh/page dùng được ở bố cục cuối, không mất chi tiết chủ chốt. | Preview timeline/crop ở độ phân giải đích. |
| `VQ-07` | Text ownership: không bake learning text, timer, lịch hoặc SFX cần timing; biển đúng chính tả. | Source image + overlay preview. |
| `VQ-08` | Split-attention: không chồng FX mạnh lên CK-01..05. | Timestamp audio thật + timeline FX/lint hoặc kiểm thủ công nếu lint chưa triển khai. |
| `VQ-09` | Performance & comedy: phân biệt Gemma và Cap chỉ qua cách nói, mỗi lượt phản hồi lời hoặc hành động trước, deadpan có khoảng thở. Cả hai có lựa chọn riêng khi khám phá chợ. | Table read toàn Story Experience rồi kiểm rough cut có thoại và SFX. Giữ đủ năm CK, kiểm khoảng nghỉ và cầu thoại. |
| `VQ-10` | Transfer: POV rõ, 7s phản hồi sau câu hỏi, đáp án xuất hiện sau; không thêm giọng thứ ba trái scope. | Audio/timeline thử, review 05. |
| `VQ-11` | Production feasibility: artwork và cách dựng thực hiện đủ diễn xuất theo CH-7, không skeletal. | Đối chiếu từng cut với artwork và animatic có tiếng; dự toán để bố trí nguồn lực. |
| `VQ-12` | Kỹ thuật & license: component/preset tồn tại hoặc có fallback đã duyệt; VA-04 CC0 được xác minh. | Repo/API check, source/license record theo quy trình hiện hành. |
| `VQ-13` | Voice Performance & Speech Pacing. Cụm ý, trọng âm, khoảng ngập ngừng và nhịp đối đáp nghe tự nhiên. | Audio-only trên toàn tập với opening D đối chiếu và thoại mới S04–S09. Ghi timecode và take. |
| `VQ-14` | Cognitive Processing & Breathing Room. Có thời gian đọc, nhớ hoặc tự đáp theo từng hoạt động. | Đo riêng cửa sổ hiển thị, thoại, ngắt trong take, khoảng sau lời và thời gian thực hiện. Xem thử trên điện thoại. |
| `VQ-15` | Chapter Transition & Reorientation. Hoạt động cũ hoàn tất, phần mới nhận diện và ổn định trước lời dẫn. | Kiểm đủ sáu mốc của từng điểm chuyển theo §8.2 trên MP4. |
| `VQ-16` | Full Episode Viewing Experience. Story, phần học và kết tập có nhịp riêng, dễ theo dõi khi xem liền. | Ba lượt QC theo §8.2 và xác nhận nghe xem của Owner. |
| `VQ-17` | Dynamic editing: chuyển cảnh có động cơ, variation và settle; không slideshow/hiệu ứng lặp máy móc, không phá trục. | Transition manifest TR-01..36, A/B clips trọng điểm, đầu/giữa/cuối transition ở 1080p; Owner xem liên tục. |
| `VQ-18` | Musical storytelling: nhận diện theme, biến thể, điểm vào/ra theo phrase, dropout có chủ đích, không stock bed đơn điệu. | Score manifest MUS-01..16 với source/license và audio-only/full mix, audit cue theo timecode. |
| `VQ-19` | SFX/ambience: contact chính xác, perspective, accents chọn lọc, sound bridge; không lặp whoosh/ding hoặc che thoại. | SFX manifest, stems hoặc grouped buses, sync test, mono/phone audition. |
| `VQ-20` | Entertainment & learning balance: truyện đủ hấp dẫn không cần mục tiêu học; chương có identity, khoảng học không bị transition chiếm. | Xem full MP4, kiểm cửa sổ CK/Recall/Your Turn/Summary, phản hồi Owner có timecode; technical PASS không thay creative PASS. |

| `VQ-21` | Cinematic Spatial & Temporal Continuity: departure/passage/arrival có động cơ; world geography, camera depth, transition continuity, âm thanh xa/gần và musical bridge; không slideshow, không giảm learning windows. | Continuous A/B MP4 cho ENV-TR-04/05/06/07A+B/08 và review các ENV còn lại; normal playback 1x có âm, silent visual pass, audio-only; frame checks cho matte/occlusion; actual timeline/manifest/hash; Owner chấp nhận từng cue. |
| VQ-22 | Cinematic Lighting & Compositing. Nguồn có động cơ, key/fill/rim theo không gian, spill và bóng đúng vùng nhận, chiều sâu thuyết phục, chuyển môi trường rõ và chữ còn đọc được. | OFF/ON 1080p30 cùng artwork, camera và âm thanh. Xem 1×, kiểm tra mặt và các lớp che khuất tại kích thước đầu ra. Owner duyệt chất lượng hình thực tế cho S00–S10 và chuyển chương. |
| `VQ-23` | Hook dễ hiểu và có câu hỏi truyện. Người xem nhận ra mục tiêu, biến cố và phản ứng ngay lần đầu; phản ứng, tay và đạo cụ có thời gian đọc. | Xem 1× từ 0:00 qua câu đầu của Cap trên điện thoại. Kiểm thoại, hình riêng và xem có tiếng. Đối chiếu source theo BP-14 trước compositing và take theo cut. |
| `VQ-24` | **Narrative Causality & Emotional Progression (`v2.21`).** Người xem lần đầu phải hiểu vì sao `Gemma` đổi kế hoạch, cô chủ động làm gì và vì sao tâm trạng chuyển từ thất vọng sang tận hưởng buổi tối (tạo nền cho `S08/S09`). | Render và xem liên tục `S03–S05` ở tốc độ `1×` có audio; kiểm đủ `6` beat `S04` (`15–22s` thử) và hồi tiếp `S04 → S05` trên màn hình thực tế. |
| `VQ-25` | **Guided Learning & Chapter Orientation (`v2.21`).** Người học lần đầu hiểu rõ mục đích từng chương và hành động mong đợi trước khi hoạt động bắt đầu; không trừ thời gian hướng dẫn vào học/tự nói/`Summary`. | Render và xem liên tục cả `6` ranh giới chương học ở tốc độ `1×` có audio; kiểm `ORI-01..06` kết thúc trước khi câu hỏi/`7.0s` POV/`22s` Summary bắt đầu. |

**Trạng thái QG-6.** OPEN. VQ-24 và VQ-25 chờ artwork, tám take thật và preview sạch qua S03–S05 cùng sáu ranh giới chương để Owner xem 1× trên điện thoại. Blocking v2.21 là mốc đối chiếu.

## 8. Bản dựng Final Pacing và QC

Opening D là chuẩn cho phần mở. Thời lượng S04–S09 theo diễn xuất, khoảng phản ứng và hành động trong khung. Bản v2.15 thêm thời gian passage/arrival/settle theo §5.8 nếu cần, không trừ vào hoạt động học hoặc 3 s holds đã yêu cầu. Mọi thử nghiệm opening chỉ xuất candidate A/B.

### 8.1. Bàn đọc và thu thoại

- **Opening D.** Đối chiếu đường diễn từ háo hức qua ping đến khi Gemma nhận hẹn mới. Giữ take đạt. Chỉ thu lại nếu nhịp trong câu hoặc diễn xuất lệch ý đồ.
- **S04–S05.** Gemma tự thấy buổi tối hóa ra dễ chịu, rồi kể lại cho Cap như một phát hiện. Cho Cap hạ giọng ở lời xin lỗi và đợi Gemma tiếp nhận trước câu hỏi. Giữ trọng âm tự nhiên ở *ended up* và *pretty chill*.
- **S06.** Cap đợi xem Gemma có thực sự định thêm mục nghỉ rồi mới nói. Giữ một nhịp giữa “We don't have to plan every minute.” và “Let's play it by ear.” để ánh mắt nối hai ý. Gemma để “Okay, okay” lắng xuống trước “But the art exhibit first?”. Thử 0,5–0,8 s giữa hai câu Cap và 0,8–1,2 s để Gemma tiếp nhận. Chốt theo take và phản ứng trong khung.
- **S07–S09.** Hụt hẫng ở cửa gallery có một nhịp im. Đưa mắt sang chợ trước khi lời mời vào. Để Gemma khóa và cất điện thoại trước khi nói quyết định. Giữ nhịp Cap đáp đùa, nụ cười Gemma và wide đi tiếp rồi mới mở sổ.
- **Lời dẫn học.** Notebook chia theo ngữ cảnh, cụm, nghĩa và ví dụ. Listen Again và Recall dùng đúng bản thoại truyện tương ứng. Giữ câu hỏi POV và mẫu đáp theo năm mục đã duyệt. Nghe từng take dẫn, thu lại câu dính cụm ý hoặc nuốt cuối. Kiểm nghe lại trước khi quyết định dùng clip làm mẫu học.

### 8.2. Đo theo âm thanh và video thật

- **Mỗi mục học.** Ghi lúc chữ ổn định và biến mất, onset và offset lời, các khoảng ngắt trong take và thời gian sau lời. Đếm riêng cửa sổ đọc, nhớ hoặc tự trả lời. Nếu một phần thời gian hiển thị trùng giọng hoặc chuyển động gây chú ý, ghi rõ đoạn trùng.
- **Mỗi điểm chuyển chương.** Ghi sáu mốc hoàn tất → dư âm → chuyển → nhận diện → ổn định → hoạt động mới. Ở Story → Notebook, thử nụ cười rồi wide đi tiếp, tiếng mở sổ và trang ổn định rồi mới vào giọng dẫn.
- **Ba lượt QC.** Nghe audio-only để kiểm nhóm ý, trọng âm, ngập ngừng và khoảng đáp. Xem cả hình và tiếng để kiểm điểm cắt, diễn xuất và lắng xuống. Xem trên điện thoại và thực sự đọc, nghe, nhớ, tự trả lời. Ghi timecode, vấn đề và kết quả kiểm lại trên cùng bản MP4.


- **Environment-specific QC (v2.15).** Xem continuous outgoing→passage→arrival 1x, chấm riêng: (1) rời cảnh cũ, (2) nhận diện thời gian/địa lý mới, (3) chuyển động camera hoặc ellipsis có động cơ, (4) reveal/arrival, (5) acoustic perspective và score, (6) không cảm giác slideshow, (7) không phá thoại/học. Ghi cue/timecode/issue/severity/repair/re-render. Không lấy 2 fps flipbook thay playback. Với priority ENV, bất kỳ lỗi static jump, axis đảo, lộ matte, thoại bị che, reveal sớm hoặc giảm learning window đều phải sửa trước Owner acceptance. Hard cut purposeful (gag, eyeline, ellipsis) vẫn PASS nếu cả sequence đạt.


### 8.3. Bản ráp và bằng chứng

**Baseline v2.12, giữ nguyên để đối chiếu.** Kết quả candidate v2.14 nằm ở §8.5, tách khỏi các số baseline dưới đây. Các số dưới đây là số báo cáo của tài liệu gốc, không phải kết quả của revision mới.

- [MP4 · Final Pacing Animatic](../owner-review/pacing-pass/pilot01-final-pacing-animatic.mp4) · [Timeline](en/timeline.final-pacing.json) · [Take và nguồn](en/05b_VOICE_PRODUCTION.md#4-final-pacing--take-mới-s04s09-và-phần-học). MP4 dài 07:31.57, 960×540, 30 fps, SHA-256 bắt đầu bằng `0b5dab40788a`. Opening D kết ở 00:45.40. Phần truyện kết ở 03:23.43 trước khi mở sổ.
- **Đối chiếu thoại S04–S09.** Đã kiểm nội dung từng take bằng nhận dạng lời và waveform. 01:46.10 vào “When do we breathe?”. Khoảng ngắt giữa hai câu của Cap ở 01:52.28 là khoảng 0,58 s theo ngưỡng −42 dB. Gemma bắt đầu đáp khoảng 01:56.56. Ở gallery, take “Right on time” đã cắt lại để giữ đủ đuôi trước khi Gemma thấy biển. Lượt nghe đánh giá ngữ điệu và độ tự nhiên vẫn mở.
- **Chuyển chương.** 03:20.26–03:23.43 giữ wide kết rồi sang Notebook. Trang có 2,80 s để ổn định trước dòng đầu. S06 đã có clip thử riêng với panel Gemma cho lượt “Wait. I can fit that in.” Cần ghép vào bản tập sau khi chốt crop và các pose bổ sung. Các nguồn còn cần nằm ở §6.2a.
- **Notebook.** Thẻ đầu hiện cụm lúc 03:26.23 cùng cue đọc, hiện nghĩa lúc 03:28.74, ví dụ lúc 03:31.74 và trở lại cụm cùng nghĩa lúc 03:36.04. Cửa sổ dành cho nghĩa, ví dụ và đọc lại lần lượt 3,00 s, 4,30 s và 2,80 s. Thẻ *ended up* có 4,35 s cho state cụm và thoại trước khi chuyển nghĩa.
- **Listen Again và Recall.** Lượt nghe sạch bắt đầu 04:39.34, lượt có chữ lúc 05:00.97. Recall bắt đầu 05:21.84. Khoảng từ âm cuối câu hỏi đến reveal ước lượng từ mốc nhận dạng lời là 4,70 / 5,30 / 6,04 / 4,97 / 6,10 s theo thứ tự. Câu hỏi tối thứ Sáu đi vào khoảng 06:02.56.
- **Your Turn và phần kết.** POV hiện lúc 06:29.32. Có khoảng 7,15 s tính từ âm cuối câu hỏi đến đầu mẫu đáp. Reveal lúc 06:41.45, giữ thêm 3,45 s sau file mẫu. Summary hiện 22 s từ 06:49.02, trước lời chào 07:11.02 và End Screen 07:19.57.
- **Trạng thái QC.** Đã rà chữ và bố cục ở các khung phát hành mẫu, đối chiếu cue và kiểm giải mã hình/tiếng. Cần nghe trọn tập, xem liền và thử hoạt động học trên điện thoại với Owner. Artwork còn thiếu theo §6.2a. QG-6 baseline còn mở VQ-13…16; revision bổ sung VQ-17…20 chưa nghiệm thu.

### 8.4. Cửa sổ học theo từng mục

Mốc tính theo giây. Với Notebook, đọc tuần tự thời gian cả thẻ, file thoại, rồi ba cửa sổ nghĩa / ví dụ / đọc lại sau thoại. Với Listen Again, ghi thời gian ngoài file thoại riêng cho lượt nghe sạch và lượt có chữ. Đoạn ổn định đầu chương nằm trong số của mục đầu. Đây là cửa sổ khả dụng để thử trên điện thoại.

- **Something came up.** Notebook 15,41 s, thoại 1,51 s, đọc 3,00 / 4,30 / 2,80 s. Listen Again ngoài thoại 3,85 / 3,10 s.
- **Can we take a rain check?** Notebook 15,07 s, thoại 1,72 s, đọc 3,10 / 4,40 / 3,00 s. Listen Again ngoài thoại 2,12 / 2,12 s.
- **Ended up.** Notebook 16,80 s, thoại 3,35 s, đọc 3,20 / 4,30 / 3,10 s. Listen Again ngoài thoại 2,26 / 2,26 s.
- **It was pretty chill.** Notebook 13,64 s, thoại 1,19 s, đọc 2,80 / 4,00 / 2,80 s. Listen Again ngoài thoại 1,96 / 1,96 s.
- **Let’s play it by ear.** Notebook 14,99 s, thoại 1,44 s, đọc 3,00 / 4,60 / 3,10 s. Listen Again ngoài thoại 2,22 / 2,22 s.


### 8.5. Candidate v2.14 · Dynamic editing và sound QC

- **Bản xem.** [MP4 toàn tập 7:21,24](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-full-review.mp4) · [Reel A/B 16 điểm, 2:03](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-ab-reel.mp4) · [Timeline candidate](en/timeline.dynamic-editing.v2.14.json) · [Cue manifest](../owner-review/pacing-pass/dynamic-editing-v2.14/cue-manifest.json). A dùng timeline Final Pacing trước revision, B dùng candidate mới. Opening D được lấy từ MP4 đã duyệt để ghép bản xem.
- **Điểm dựng đã thử.** Match kính đêm và sáng, chuông cửa dẫn vào quán, dừng nhạc trước câu deadpan, mở ô chợ bên dưới mặt Cap rồi cắt rộng, dùng pose cut cho tay cất máy, giữ khung lưng trước khi chuyển Notebook. Các chuyển chương dùng inset toàn trang vào khung, với thời gian ổn định đo từ lúc trang đã vào đủ.
- **Kiểm kỹ thuật (2026-12-10).** Vidkit dựng candidate 720p30 và xuất frame 1080p ở điểm nối đã chọn. Kiểm giải mã hình/tiếng của MP4 và phụ đề Anh. Mix MP4 đo −16,0 LUFS-I và −1,9 dBTP. Notebook còn 2,80 s sau settle, Recall 2,48 s, Your Turn 2,40 s trước câu hỏi, Summary 22 s sau settle và End Screen 12 s ổn định. Cửa sổ tự đáp và take mẫu Your Turn giữ theo Final Pacing.
- **Còn mở.** Take Leo, các biến thể motif riêng, Foley tay/vải/giấy/gốm khớp contact, một số matte và động tác Polaroid/đóng sổ. Manifest ghi từng cue đã dựng, biến thể tạm và các điểm chưa đủ nguồn. Cần xem nghe liền một lượt, thử loa điện thoại và kiểm native End Screen trong Studio trước Human Gate.

#### Review nhịp chuyển · 2 khung mỗi giây

- **Bản so.** [Flipbook phần truyện](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-2fps-story.jpg) · [Flipbook chuyển chương](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-2fps-chapters.jpg) · [Clip A/B có tiếng](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-slow-ab.mp4). Mỗi dòng lấy mẫu cách 0,5 s quanh mốc bắt đầu chuyển. A là candidate v2.14 trước góp ý, B là bản làm chậm.
- **Bản B.** [Toàn tập 30 fps](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-slow-full-review.mp4) · [Timeline](en/timeline.dynamic-editing.v2.14-slow.json) · [Kiểm thời lượng](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/review-timing.json). Tăng thời gian vào ô checklist từ 0,18 lên 0,59 s, ô chợ từ 0,48 lên 0,71 s và chuyển chương lên 0,80–1,10 s. Giữ các cú cắt theo hành động và nhịp im trước deadpan. Các khoảng học được đo lại từ lúc khung đã ổn định và giữ bằng bản A.
- **Hai ô giữ 3 giây sau review.** [Hé lộ chợ](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-market-hold.mp4) · [Gemma cất điện thoại](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-pocket-hold.mp4) · [Lấy mẫu 2 khung/giây](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-holds-2fps.jpg) · [Bản toàn tập cập nhật](../owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-holds-full-review.mp4) · [Timeline](en/timeline.dynamic-editing.v2.14-slow-holds.json). Lời nhận ra chợ và lời bỏ lịch đi sau ô chèn. Giữ các khoảng học đã đo ở bản B.

Ghi theo từng cue `TR-ID | baseline time | candidate time | source/crop/matte | actual duration/settle | audio cue/source | CK overlap | issue | decision | render/hash`. Với score `MUS-ID | source/license | phrase/bar | in/out | gain/duck | mute/return | audition decision`. Với SFX `FX/Foley ID | source/license | sync frame | bus/gain/fade | issue`. Test full mix, audio-only, phone/mono; kiểm xem không lời học có vẫn thú vị, đoạn nào đều đều, chỗ nào quá tải, rồi thử lại cùng đoạn. Không đánh dấu PASS nếu chỉ kiểm decode hoặc không nghe bản mix.

**Changelog v2.14:** sửa trực tiếp từ snapshot Owner gửi `Pasted text(20261209-152332).txt`; cập nhật §1.5, §3, §5.2–5.7, §6.2c–d, §6.4, §7–8. Giữ nguyên các khối prompt mỹ thuật/character gốc, toàn bộ dòng thoại hiện hành, source/crop/approval do bản trước báo cáo và các số baseline. Bổ sung 36 cue transition, 16 cue BGM, five-layer SFX và pickup manifest; sửa mapping S05 theo thoại rút gọn và Leo. Chưa truy cập repo, Audio Design file riêng, MP4/timeline hoặc audio source thực tế để audition/verify; các mã mới và timing là yêu cầu thiết kế, không phải kết quả build.


### 8.6. v2.15 — Environment transition implementation status

| Cue | Status hiện tại | Evidence cần trước duyệt |
|---|---|---|
| ENV-TR-01/02 | PLANNED A/B, D approved baseline | Candidate riêng, không ghi đè D. |
| ENV-TR-03 | Baseline match cut được tài liệu trước báo cáo, giữ gag | Kiểm nối trên bản full; chỉ pickup nếu cần. |
| ENV-TR-04 | D có hai plate mới và clip có tiếng | So D với C trên điện thoại. Kiểm mặt trời, thời gian đọc cả khu phố và chuyển sang mặt tiền. C là mốc thử trụ kính. |
| ENV-TR-05 | C thử grid hai ô và dời lời Gemma | So B/C có tiếng ở 1×. Kiểm đủ thời gian định vị bàn Cap trước câu “Morning!”. Leo chờ take. |
| ENV-TR-06 | Có A/B và ba plate mới | Kiểm grid đi phố, khoảng nhìn trước lời Gemma và điểm xuất hiện đầu tiên của biển/khóa. So A/B rồi cân nhắc thêm match checklist → tên gallery. |
| ENV-TR-07A/B | Có A/B, dùng mốc inset 3,00 s và có đoạn đi qua đường | Kiểm lời đồng ý trước khi bước, giữ hướng qua đường và âm mở gần sau khi sang. |
| ENV-TR-08 | Có A/B/C với lối ra, cột tiền cảnh và vỉa hè | C giữ vỉa hè xuyên qua callback. Kiểm lúc cột che điểm đổi hình, tay giữ cuộn poster và inset 3,00 s. |
| ENV-TR-09/10 | Có A/B cho Polaroid và đóng sổ | So khi xem liền đoạn, giữ cửa sổ đọc và khoảng nghỉ trước thoại. |

**Clip A/B ENV-TR-04.** [A v2.14, 11,10 s](../owner-review/pacing-pass/environment-v2.15/ENV04-A-v214-context.mp4) · [B thử nhịp v2.15, 14,05 s](../owner-review/pacing-pass/environment-v2.15/ENV04-B-v215-timing-review.mp4). A trích bản slow-holds từ 00:47,50 đến 00:58,60. B giữ thoại trước/sau và thay chỗ nối kính tại 00:51,14–00:52,24 bằng 4,00 s gồm sofa hướng kính 0,90 s → kính mưa 0,90 s → kính sáng 0,80 s → mở mặt tiền 1,40 s. Mưa lùi trước match cut, ambience sáng chỉ vào ở kính sáng. Clip dùng dịch điểm nhìn và đổi cỡ cảnh trên plate hiện có, ghép bằng FFmpeg để thử nhịp. Đã kiểm decode, 720p30, track tiếng và frame theo từng nhịp. Chưa có plate tách chiều sâu, chưa thay timeline production, chưa có duyệt Owner. Hai điểm cần sửa khi sản xuất là kích thước/điểm neo mullion ở cut và Gemma xuất hiện sớm ở mép crop sáng.

**Clip C sau feedback chuyển cảnh còn nhảy.** [C · nối đêm–sáng qua trụ kính, 13,92 s](../owner-review/pacing-pass/environment-v2.15/ENV04-C-v215-window-occlusion.mp4). Từ giây 3,63 của clip, hướng camera từ sofa về kính trong cùng plate. Trong khoảng 0,74 s, trụ kính cận máy quét theo hướng camera và che đường đổi hình. Phía sau trụ là mặt tiền café, mở dần từ chi tiết kính đến wide bằng cùng một plate. C giữ thoại đầu/cuối từ bản mốc và làm lại cầu mưa–phố. Đã kiểm frame liên tiếp quanh mép che và decode 720p30 có tiếng. C là thử compositing từ tranh hiện có, chiều sâu hiện giới hạn ở lớp trụ tiền cảnh. Quyết định có cần gen lại kính hay không sau khi xem C ở tốc độ thật.

**Clip D · Thêm bình minh và toàn khu phố.** [Clip có tiếng, 15,19 s](../owner-review/pacing-pass/environment-v2.15/ENV04-D-v215-sunrise-neighborhood-cafe.mp4). Từ khoảng 0:04,9 là mặt trời trên mái nhà, tiếp đó là toàn khu phố từ 0:06,5 và mặt tiền café từ 0:08,8. Hai plate mới được kiểm trực quan theo BP-14, có mặt trời hiện rõ và quán còn nằm ở trung cảnh trong toàn phố. Đã kiểm frame theo nhịp, decode 720p30 và stream tiếng. Clip đang ở trạng thái candidate để xem ở tốc độ thật. Timeline full chưa tích hợp.

**Thứ tự chuẩn bị nguồn hình.** Dùng mốc v2.14 và [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) cho từng lượt. Gắn master trước và sau chuyển để giữ đúng bối cảnh, thời điểm, hướng đi và canon.

1. **ENV04-SUN/WIDE** · Đã gen và ráp D. Cận kính sáng ENV04-B là một lựa chọn dựng nếu cần kiểm thêm phương án match kính sau khi so D.
2. **ENV05-B/C** · Đã gen và ráp candidate. Dời chuông và chỉnh ranh giới cảnh theo take Leo khi nhận được.
3. **ENV07-B/C/D/E** · Khóa trục từ gallery tới chợ; dựng quay bước sau lời đồng ý, qua đường, qua mép sạp và wide tới nơi. Chọn nguồn wide hiện có nếu nối được layout với entry và trước khi nhân vật bắt đầu khám phá đồ.
4. **ENV06-A/B/D** · Đã gen và ráp grid cùng arrival sạch. Biển tên trung tính ENV06-C là phương án thử tiếp nếu cần graphic match. **ENV08-A/B** · Quầy đến lối ra và cột/vải che theo camera; đối chiếu pose cuộn poster và hướng với hai người đã ở vỉa hè.

**Tích hợp.** Vidkit 044E đã bàn giao. VP-027 dựng candidate từ v2.14 slow-holds với TR-20/TR-24 dùng panel-local, năm lần mở Recall và TR-10 dùng góc theo mắt Gemma. Những đoạn chuyển môi trường v2.15 còn lại có reel riêng để duyệt theo §5.8 và §6.4. [QC và video 044F](../owner-review/epic044f/QC.md).

**ENV-TR-05 · A/B từ ngoài vào quán.** [A v2.14, 7,37 s](../owner-review/pacing-pass/environment-v2.15/ENV05-A-v214-door-cut.mp4) · [B v2.15, 9,82 s](../owner-review/pacing-pass/environment-v2.15/ENV05-B-v215-threshold-to-cap.mp4). B dùng mặt tiền làm điểm xuất phát, tách dải vân cửa từ plate ngưỡng để che chỗ đổi hình, mở góc rộng thấy bàn Cap rồi sang two-shot. Cầu mới dài 2,90 s. Góc cửa bắt đầu lướt ở khoảng 0:03,0, nội thất rộng có từ khoảng 0:04,1, two-shot trở lại khoảng 0:05,3. Giữ thoại Gemma/Cap từ mốc, chưa có take Leo. Kiểm frame trước/trong/sau mép che và giải mã 720p30 có tiếng. Bản review vẫn dùng nhịp lược khi chuyển từ Cap đọc sách sang lúc Gemma đã ngồi. Timeline full chưa tích hợp.

**ENV-TR-05 · C giữ trang và dời “Morning!”.** [Clip C, 11,82 s](../owner-review/pacing-pass/environment-v2.15/ENV05-C-v215-grid-morning-hold.mp4). Sau khoảng 2,40 s, giữ mặt tiền bên trái và mở ô cửa bên phải trong 0,50 s. Hai ô đứng yên đến 4,70 s. Chuông tại khoảng 3,60 s khi grid đã ổn định. Sau đó mở một góc rộng trong quán, chỉ có room tone trong 2,60 s để thấy Cap và bàn. Cắt vào two-shot ở khoảng 7,30 s, “Morning!” bắt đầu khoảng 7,45 s. Kiểm frame quanh mở grid, góc rộng và điểm cắt vào thoại. Giữ take Gemma hiện có, chưa có take Leo.

**ENV-TR-06 · Café → gallery.** [A v2.14](../owner-review/pacing-pass/environment-v2.15/ENV06-A-v214-cafe-gallery.mp4) · [B v2.15, 13,52 s](../owner-review/pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4). Giữ “Deal.” từ bản mốc. Sau khoảng 1,93 s, giữ trang hai ô 2,70 s với phố ở trên và khung chân ở dưới. Từ khoảng 4,63 s, giữ arrival sạch trong lúc người xem định vị, rồi nghe “Here we are!” khoảng 6,90 s. Cap và Gemma có cùng hướng bước như nguồn. Chỉ về ảnh có biển/khóa khi họ thực sự khựng lại, khoảng 9,6 s. B không dùng insert checklist/biển tên, dùng nền phố và nhạc nối hiện có, chưa có Foley giày khớp vỉa hè. Đã đọc các trạng thái frame và giải mã clip có tiếng. Timeline full chưa tích hợp.

**ENV-TR-07 · Nhìn thấy chợ và đi vào chợ.** [A v2.14](../owner-review/pacing-pass/environment-v2.15/ENV07-A-v214.mp4) · [B v2.15](../owner-review/pacing-pass/environment-v2.15/ENV07-B-v215-crossing-and-entry.mp4). Cả đoạn phát hiện, inset 3,00 s và lời đồng ý đến từ nguồn v2.14. Sau “Okay, let’s go!”, thêm 4,30 s cho hai người bước qua đường rồi giữ wide dưới tán bạt, trước montage. Nền chợ mở từ xa sang gần trong phần di chuyển.

**ENV-TR-08 · Rời chợ ra vỉa hè.** [A v2.14](../owner-review/pacing-pass/environment-v2.15/ENV08-A-v214.mp4) · [B v2.15](../owner-review/pacing-pass/environment-v2.15/ENV08-B-v215-market-exit-sidewalk.mp4). Sau câu chốt ở sạp, thêm 2,60 s cho hướng đi, cột che điểm nối và wide phố. Câu hỏi lịch đi trên vỉa hè. Giữ các trạng thái cất điện thoại 0,86 / 1,20 / 0,94 s và bố trí inset bên phải để thấy cả hai mặt.

**ENV-TR-08 · C giữ continuity.** [Clip C](../owner-review/pacing-pass/environment-v2.15/ENV08-C-v215-market-exit-sidewalk.mp4). Dùng plate vỉa hè đến hết câu “Actually... forget the schedule” và phản ứng “Really?”. Đổi sang tay không ở pha tay buông, giữ poster tay trái. Tránh lộ mâu thuẫn điện thoại còn trên wide sau khi ra khỏi inset. Giữ đường tiếng gốc ở đoạn đối đáp.

**ENV-TR-09 · Từ truyện sang Notebook.** [A v2.14](../owner-review/pacing-pass/environment-v2.15/ENV09-A-v214.mp4) · [B v2.15](../owner-review/pacing-pass/environment-v2.15/ENV09-B-v215-story-polaroid-notebook.mp4). Khung lưng cuối truyện thành ảnh Polaroid trên trang, có bóng và tape, rồi mới mở trang Note 01 hiện hành. Cầu dài 2,70 s, giữ thời gian đã đứng yên của trang học và take theo bản mốc.

**ENV-TR-10 · Từ Summary về café.** [A v2.14](../owner-review/pacing-pass/environment-v2.15/ENV10-A-v214.mp4) · [B v2.15](../owner-review/pacing-pass/environment-v2.15/ENV10-B-v215-close-book-return-cafe.mp4). Sau cửa sổ Summary của bản mốc, gập bìa quanh gáy và trở về café trong 2,20 s. Dùng bìa booklet thật và khung café hiện hành. Thoại vào sau khi khung ổn định.

**ENV-TR-05 · E đi theo mắt Gemma khi vào bàn.** [Clip E](../owner-review/pacing-pass/environment-v2.15/ENV05-E-v215-coffee-eyeline-and-reaction.mp4). Giữ nhịp qua cửa của C đến 0:07,30. Sau “Morning!”, cắt xuống hai tách khoảng 0:08,20. Trở lại cận Gemma khoảng 0:09,73, giữ qua “Your usual” ngoài khung và khoảng 0,6 s sau đáp. Dùng hai take gốc và room tone nhẹ trong đoạn ở bàn. Các tách nằm yên và Cap đáp trên hình Gemma. C còn ô lặp mặt bàn để đối chiếu.

**Reel review ENV-TR-04–10.** [Xem các candidate theo chương, đã thay ENV-TR-05 bằng E](../owner-review/pacing-pass/environment-v2.15/pilot01-v215-environment-review-reel-r3.mp4). Đây là các trích đoạn nối để duyệt, gồm cả ngữ cảnh quanh cue. Kiểm frame và giải mã video/âm thanh đã chạy. Còn xem nghe liền ở tốc độ thật trên điện thoại, take Leo và tích hợp vào timeline sản xuất. Opening D vẫn là mốc.

**Kiểm đúng phiên bản TR-10.** [Clip riêng từ “Morning!”, 5,17 s](../owner-review/pacing-pass/environment-v2.15/TR10-coffee-eyeline-cut.mp4) · [So frame C, E và reel R3](../owner-review/pacing-pass/environment-v2.15/TR10-check-old-vs-new.jpg). Đoạn thay trong E bắt đầu từ 0:07,30; trong R3 từ khoảng 0:22,50. Reel tên cũ và timeline v2.14 vẫn chứa ô proof cũ.

**Changelog v2.15:** nguồn trực tiếp `Pasted text(20261209-181623).txt` (snapshot v2.14 có candidate/slow/holds). Bổ sung §1.6, §5.5e, §5.8, §6.2e, VQ-21 và §8.6; sửa trực tiếp các beat môi trường, TR mapping, execution contract và trạng thái. Giữ nguyên dialogue lines, toàn bộ fenced prompt gốc, năm CK, learning windows, Opening D, 3 s holds chợ/cất máy và report §8.5. Các lựa chọn camera và timing mới là đề xuất đạo diễn theo feedback Owner; không đổi canon, không thêm thoại hoặc plot mới.

### Rà độ rõ mạch truyện · v2.20 / v2.17 · 2026-12-10

Phạm vi gồm opening v2.20 (48,70 s) và thân truyện v2.17 từ 00:45,40 đến mở Notebook khoảng 03:17, cộng lời chào cuối. Các mốc thân truyện dưới đây theo MP4 v2.17 chưa ghép opening mới. Rà khung render mỗi giây, cận các điểm đọc vật chứng và đối chiếu timecode thoại. Đánh giá này tập trung vào hiểu truyện, hướng nhìn, chuyển địa điểm và diễn xuất. Tiếng thoại thực tế và điện thoại là lượt duyệt riêng.

| Mức | Mốc và bằng chứng | Sửa ở đâu |
|---|---|---|
| P1 | **S07 · 01:54–01:59.** Vừa hỏi “it’s closed?” thì wide có biển đỏ trống và inset TR17 chỉ còn dây xích cùng mép bảng. Plate VA-142 cắt mất mặt biển ở chính nguồn. | Lấy phần trọn biển đỏ từ wide hoặc dựng một plate từ cùng cửa và thêm chữ CLOSED chỉnh được. Reveal mặt biển trước thoại một nhịp; giữ biển tên gallery và chưa spoil CLOSED ở montage. |
| P1 | **S04→S05 · 00:55–01:00.** Mặt tiền có Leo và Cap sau cửa kính, rồi cắt vào bàn trong khoảng dưới 1 s trước POV tách. Khán giả phải tự nối việc Gemma đã bước vào và ngồi xuống. | Dùng VA-330/331 cho chặng qua cửa và định vị bàn, giữ POV tách + reaction đúng ánh mắt. Leo chưa có take; nếu giữ cảnh chào, đồng bộ đúng lượt. |
| P1 | **S06→S07 · 01:49–01:54.** “Deal” còn ở bàn, kế tiếp đã đi tới cửa gallery. | Dùng VA-332/333/334 theo thứ tự bước chân → phố → arrival; giữ đoạn CLOSED riêng. |
| P1 | **S07→S08 · 02:07–02:22.** Inset reveal và wide bị lặp cùng hướng qua đường, gần 10 s OTS khi hai người quyết định, sau đó đã ở quầy. | Giữ 3 s reveal. Chèn nhịp phản ứng trong OTS hoặc cắt về mặt trước “Okay, let’s go!”. Sau câu đó dùng VA-335/336 cho crossing/arrival; nối tiếng chợ xa sang gần. |
| P1 | **S03 · opening v2.20 00:40–00:48,70.** Cùng nét cười nhìn máy ở split và full Gemma trong lúc Cap đổi hẹn, trong khi S04a mới cho thấy cô hụt hẫng. | Controlled edit một source nhận tin: nét cười dịu, mắt rời màn hình ngắn, vai hạ trước “Oh…”, sau đó đưa lại nét ấm khi chấp nhận. Giữ ngữ cảnh hai không gian của split. |
| P2 | **S05 · 01:07–01:13.** Cùng nét cười lớn giữ qua cả đoạn kể mì và “pretty chill”. **S06 · 01:16–01:33.** Danh sách đã được đọc vài giây trước khi inset xuất hiện và giữ nhiều dòng cũ qua phản ứng Cap. | S05 có thể dùng hai trạng thái matched edit của medium, Gemma kể bình thường rồi cười nhỏ, nếu thử cắt qua phản ứng Cap chưa đủ. Ảnh Mood Quartet có sẵn đặt điện thoại trong tay, hợp S06 hơn hồi tưởng S05. S06 chỉnh timing/reveal theo từng dòng, dùng pose đã có và giữ deadpan. |
| P2 | **S08 · 02:34–02:50.** Trang poster chỉ tay giữ trên 12 s tới “I’m getting it”, rồi cắt sang Gemma đã mang poster đi. **S09 · 02:50–03:13.** Hai lớp ở động tác cất máy nhắc cùng cuộn tranh và cùng vùng thân; cuối cuộc thoại hầu như vẫn cùng góc trong chợ. | Ưu tiên một close insert tay nhận đúng poster để kết nhịp mua nếu muốn làm rõ hành động. Dùng VA-337–339 cho lối ra → vỉa hè và continuity một cuộn tranh, giữ đủ 3 s cất máy. Kết ở wide. |
| ĐÃ HỦY (`→ v2.21`) | ~~**S04 · 00:45–00:55.**~~ *Kết luận rà cũ ("Giữ S04 vì đã có đồ ngủ, TV, tô mì, kính mưa") bị Owner bác bỏ ngày 2026-12-10:* thiếu nhân quả tâm lý (*Thất vọng → ??? → Thư giãn*), thời lượng thực tế cho biến đổi cảm xúc quá ngắn (`>4s` bị chiếm bởi chuyển đêm–sáng). | **Đã viết lại hoàn chỉnh thành micro-story `6` beat ở §5.2 (`v2.21`)** (`15–22s` thử, chưa tính `ENV-TR-04`). |

**Thứ tự:** sửa biển CLOSED và ghép các cầu nối có sẵn trước. Sau đó kiểm nhu cầu gen thật sự của Gemma lúc nhận tin, nhịp kể ở café và tay nhận poster. So cut ở tốc độ 1× trước khi khóa artwork bổ sung. Không có render mới trong lượt rà này.

### Revision v2.21 · Narrative Clarity & Guided Learning Pass · 2026-12-10

- **Phản hồi & chỉ đạo của Owner (2026-12-10):** Phát hiện hai lỗ hổng cốt lõi về *Storytelling Direction* (`S04` thiếu nguyên nhân–kết quả và nhịp chuyển cảm xúc) và *Learner Orientation* (thiếu lời dẫn đồng hành tại tất cả `6` ranh giới chương học). Đồng thời chốt chuẩn quản lý phiên bản thống nhất `v2.21` thay thế tình trạng lệch `2.15 / 2.17 / 2.20`.
- **Đã cập nhật đồng bộ toàn bộ hồ sơ Pilot 01:** `01 v1.1`, `04 v1.4`, `05 v2.3`, `05b v2.3`, `06 v2.21`, `06b v2.4`. Giữ nguyên `episode-learning.json` (`0` mục học mới, `0` thay đổi `PL-01` và `Booklet`), giữ nguyên `Opening D` baseline và cấu hình giọng `Jessica` / `Mark`.
- **Hạng mục cần Owner chốt & cấp nguồn (`QG-6 OPEN`):**
  1. **Voice pickups.** Đã nhận hai file S04, ORI-01–05, Recall T18 mới và Leo/Archel. ORI-06 có take ứng viên Archel; hồ sơ hiện dùng Jessica cho ORI-01–05. [Bảng đối chiếu](en/05b_VOICE_PRODUCTION.md#6-kiểm-kho-thoại-v223).
  2. **Artwork cho S04 Beats 02–04:** VA-755–759 đã có để review theo §6.2c.
  3. **Bản dựng blocking để review (`S03–S05` & `6` ranh giới chương):** Xem ở `owner-review/v221-narrative-clarity/` theo `VQ-24` & `VQ-25` trước khi ghép bản chính thức.


### Revision v2.22 · S04 và Chapter Opening

Dùng [timeline VP-030](en/timeline.dawn-cut.json) làm nền dựng duy nhất cho lần tích hợp. Opening D là baseline duyệt, v2.20 là candidate mở riêng; các clip ENV/lighting và blocking v2.21 là nguồn đối chiếu. Giữ các cue VQ-21/VQ-22 còn mở trong lần dựng, BP-14/ZUP-01, năm CK và take cũ.

**Đối chiếu nguồn Listen Again và Summary.** Năm cặp cue hai lượt trong VP-030 trỏ cùng file R01, R02, FP09, R04, R05. Dòng transcript trên năm plate Pass 2 khớp text timeline. Câu CK-01 là “I ended up eating noodles and watching movies in my pajamas.” ở FP09; file trong plates_render/final-pacing, còn “watching a whole show” thuộc plate T06 cũ. Giữ nhãn “ended up + -ing”, câu ví dụ/giải nghĩa ở vùng riêng. Track Summary dùng TPL-06-reading đã kiểm hình, năm cụm và nghĩa, CTA chỉ ở End Screen. Kiểm nghe với take thật vẫn mở.

### v2.23 · UI Refinement & Brand Preservation · TPL-01–08

Cột **A — Current** là chuẩn sản xuất cho cả tám màn. Giữ ZUP-01 Tactile Ink & Print, BP-14, ảnh điện ảnh, vật liệu scrapbook, Gemma Y2K Maximalist và Cap Dark Academia. Với clip/tập sau, mở lại cảnh tham chiếu đã duyệt cho đúng chức năng trước khi thiết kế. Giữ lớp giấy, họa tiết và vật thể có chủ đích. Giảm tải bằng thứ tự đọc và thời điểm mở từng vùng. B là phương án đã dừng sau phản hồi Owner. Dùng [so sánh 360 px](../owner-review/ui-refinement-v223/mobile-360.jpg), [412 px](../owner-review/ui-refinement-v223/mobile-412.jpg) và các clip 1080p trong manifest để duyệt A tinh chỉnh.

| Template | Phát hiện trên Current | Thiết kế, nhịp và âm thanh v2.23 |
|---|---|---|
| TPL-01 · Episode Opening | Tên tập nằm dưới, dễ lẫn với tag Notebook. | Giữ masthead *The Corner Stories*, hai nhân vật và tranh nguyên khung; đưa Episode 01 và Weekend Plans vào khoảng giấy giữa. Dòng cấp độ ở giấy dưới. Đây là plate title mẫu; Opening D tiếp tục theo binding hiện hành. |
| TPL-02 · Notebook | Cap Polaroid, hai cuốn lịch, ví dụ và sticker tách cùng cạnh tranh với cụm. “Work Emergency Popped Up” thêm một cách nói ngoài bài. | Cụm là vùng mạnh nhất, rồi nghĩa, Polaroid dẫn ngữ cảnh, lịch Original plan/What happened, ví dụ mở cuối. Giữ toàn bộ scrapbook, chuyển chữ ghi chú sang trái để tách sticker, dùng “Go out” và “A work problem”. Tờ mở xuất hiện một lần, tiếng giấy nhỏ, nội dung vào theo take. Các Note còn lại dùng cùng trật tự. |
| TPL-03 · Listen Again | Nhãn lượt nhỏ, Pass 2 ép cả câu trên một dòng kèm nghĩa. | Hai lượt giữ artwork. Lượt 1 chỉ có nhãn và audio gốc. Lượt 2 kéo cao dải giấy xé, giữ nguyên FP09, ngắt sau “eating noodles”, dùng Kalam và nhấn “ended up” rose; nghĩa ở Notebook. Nhạc nghỉ suốt hai lượt. Áp quy tắc hai dòng cho cả năm mục. |
| TPL-04 · Comic Recall | Câu hỏi dài và từ “miss it” dễ dẫn tới đáp án chung chung. | Giữ Cap và laptop toàn khung. Tách câu hỏi “Why did Cap cancel his plans?”, giữ Recall, mở đáp án với nhấn “came up”. Gợi ý “Something ___ ___ at work.” là biến thể tùy bài, có thể mở giữa hold, tắt cho R01 trong clip này. Giữ 4,6–6,0 s sau âm cuối; giữ đáp án 2,1–2,8 s đọc sau reveal. Pilot đang có T18 wording cũ và R01 “Something came up.”. Đã nhận pickup Jessica T18-v223 khớp câu mới; bind khi tích hợp. |
| TPL-05 · Your Turn | Cùng nụ cười mở miệng trong ba trạng thái khiến câu mẫu dễ bị hiểu là Gemma đang nói. | Giữ POV và câu hỏi T16. Match edit trên vùng miệng dùng BP-14 cho Gemma đang lắng nghe. Giữ yên **7,0 s** sau lời hỏi, nhãn “Your turn” và lời mời nói, rồi hiện “Example reply” với đầy đủ T17 giọng Cap. Khung và mắt giữ ổn định; tờ đáp mở một lần, im hoàn toàn trong lượt tự đáp. |
| TPL-06 · Summary | Polaroid và ảnh lớn làm năm mục nhỏ. | Giữ ảnh kỷ niệm, caro, lá và sticker. Thu gọn vùng ảnh để cột đọc chiếm phần lớn bề ngang (~65% tính cả lề cột); Fraunces cho “5 Things to Remember”, Kalam cho cụm, Nunito Sans cho nghĩa. Dùng xuống dòng khi cần. Giữ 22 s sau lời ORI-06. CTA ở TPL-07/08 sau cửa sổ học. |
| TPL-07 · Closure | Master MF-11 là cảnh chào nhìn người xem, kho có plate bàn trống dễ chọn nhầm. | Giữ MF-11 và bố cục A làm đầu closure. Sau nhịp chào ấm, mở matched acting frames cho Gemma’s Goodbye; xem chỉ đạo v2.24. |
| TPL-08 · End Screen | CTA và tên sổ còn nhỏ trên điện thoại. | Giữ toàn quán café và hai ghế trống. Phóng bìa BK-01 và “Your free Corner Notebook” trong nửa trái, giữ dòng “Link in description.”. Phần phải chừa cho video native; kiểm vị trí thực trong Studio khi ráp. Nhạc đóng câu ở cuối hold. |

**Chapter Openings.** ORI-01 mở scrapbook Current với Polaroid kết truyện; ORI-02 và ORI-03 cùng dùng thẻ giấy xé/headphone với chức năng Listen/Read Along. ORI-04 mở thẻ Remember, ORI-05 mở thẻ Speak trước khi sang POV, ORI-06 dùng trang Summary hiện hành và dành đủ thời gian đọc sau lời dẫn. Dùng ảnh hoặc vật liệu A nhận ra được, bảo vệ thời gian ở §5.4 và VQ-25. Trang định hướng được duyệt trên clip riêng trước khi ghép với take ORI; không đưa trạng thái review, nhãn A/B hoặc ô end screen giả vào video.

**Tài sản và nghiệm thu.** [Manifest v2.23](../owner-review/ui-refinement-v223/ui-asset-manifest.json) chứa nền, lớp chữ riêng, controlled edit của TPL-05, plate và MP4 A ↔ A tinh chỉnh. QG-6 OPEN. Chờ duyệt hướng mỹ thuật trước khi thay binding VP-030; kiểm tiếp năm Note/Listen/Recall, xác nhận giọng ORI-06, bind T18-v223 và kiểm vùng native Studio. Các clip giữ giọng đang có và thời lượng so theo cặp, dùng ORI không thoại ở bước duyệt hình.


### v2.24 · Director’s Cut toàn tập

#### Kiểm review theo cảnh

Nguồn timeline tích hợp là VP-030 từ S04 đến End. Opening D là bản approved; hook H01/H02 và cuộc gọi mạch lạc hơn được thử riêng. [Candidate v2.24](en/timeline.candidate-v224.json) dùng những thay đổi đã có đủ file. Trạng thái **Đã có bản thử** bên dưới chỉ chỉ đến nguồn được dẫn; nghiệm thu QG-6 vẫn cần một bản đầy đủ ở tốc độ 1×. Năm cụm học và UI A Current giữ nguyên.

| Phạm vi | Quyết định | Thay đổi có thể kiểm | Phần còn mở |
|---|---|---|---|
| S00–S01 | KEEP · REFINE | Dùng H01 nêu mục tiêu gặp Cap trước khi mở montage, H02 làm nhịp phân vân. Giữ gag hai lần xịt và khoảng chờ phản ứng; bớt ô phụ kiện trùng nhiệm vụ. | Hai take Jessica của hook mới; xem riêng trước khi thay Opening D. |
| S02–S03 | ADD · REFINE | Ping → đọc “Can we talk?” → thấy bấm gọi và chỉ dấu Connected hoặc nghe một tiếng nối nhẹ → Cap ở bàn, bàn phím dừng trước khi thoại. Gemma tò mò → lo → hụt hẫng → chấp nhận; đổi mặt theo mốc giọng, phòng Gemma ấm và bàn Cap lạnh giữ nguồn thực. | Dựng một cue kết nối ngắn và kiểm hai mặt trong split. “Everything okay?” là pickup tùy chọn nếu hình và âm chưa đủ. |
| S04 | KEEP · ADD | Sáu beat thử 2,5–3,5 / 3–4 / 4–6 / 2–3 / 4–5 / 3–4 s, tổng khoảng 19–25,5 s, chưa tính chuyển sáng. Inset theo mắt. VA-758 mở tuần tự; lược thời gian mì chín bằng chuyển hoạt động bếp sang remote, khớp búi tóc trước reveal. Beat 05 có nhịp yên để nghe mưa và jazz trước FP01. | Đã có VA-755–759, Foley VA-760–762, nhạc VA-763 và hai take. Kiểm tay/remote, thời điểm xịt hơi TV, S04 Beat 05–06 và nhịp lược thời gian ở cut nguyên kích cỡ. VP-032 dành 4,75 s cho beat đầu vì take đầy đủ dài 4,44 s; thử bỏ phần lặp ở đầu trước khi rút hình. |
| Đêm → sáng | KEEP · REFINE | Giữ kính mưa 1,45 s → sáng 1,30 s → phố ướt 1,50 s; mặt tiền tách riêng. Nhãn `Saturday · 10:00 AM` chỉ chèn nếu buổi xem thử vẫn nhầm cuộc hẹn. | Kiểm Leo nghe trọn trước khi chuông bật; room tone đổi theo cửa. |
| S05 | REFINE · REMOVE | Gemma đón tách, bắt mắt Cap và gật ở câu xin lỗi. Giữ FP09 “ended up…” và “pretty chill”; bỏ toàn đoạn hồi tưởng nếu chỉ lặp điều khán giả vừa xem. | So FP08 liền take và version tách ở nhịp thở; ưu tiên phiên bản hình tự kể. |
| S06 | REFINE · REMOVE | Mở inset đầu lịch; từng hàng đi cùng lời đọc, scroll dừng khi Cap ngước mắt. Dùng một khoảng dừng có cả nhìn lên và nhạc tắt. Giữ “When do we breathe?” / “Wait. I can fit that in.”. So A với B bỏ “Gemma.” / “What?” bằng take có sẵn. | Timeline mốc đã mở inset từ FP16 nhưng đổi cả state muộn ở FP19 +2,294 s; cần reveal theo từng hàng và chọn A/B khi nghe. |
| S07 | REFINE | “Right on time!” → bước khựng + nhạc mất đà → biển CLOSED đọc trọn (dòng FOR MAINTENANCE chỉ thêm khi có bản chữ phù hợp) → Gemma mới phản ứng. Cap nhìn cô, rồi âm chợ xa kéo mắt anh sang bên kia đường. | Kiểm plate chữ ở cỡ điện thoại, không lộ biển trong montage đi tới. |
| S08 | KEEP · REFINE · ADD | OTS xác lập chợ ở bên kia, reaction Gemma tại “It’s not on the list” và cận Cap tại “I noticed”. Sau “Okay, let’s go!” mới qua đường. Wide chợ → cờ/vật liệu → gốm/poster → phản ứng. Giữ miếng quai cốc. Thử bỏ câu Cap lặp ý ở quầy poster trước khi tạo pickup “Very you.”; cần thấy tay nhận đúng cuộn poster. | VA-303 hiện là pose Gemma đã cầm bản in; đã kiểm ảnh, cần tạo insert tay nhận cuộn poster trước khi dùng như hành động bàn giao. Cần một câu nhạc rộng tại entry, rồi lùi ở miếng hài. |
| S09 | KEEP · REFINE | Giữ tổng 3 s cho việc Gemma tự cất máy trước “Let’s play it by ear”; timing các pose theo động tác. Giữ đùa kem “It’s an idea!” và wide kết. Đèn vẫn là cuối buổi sáng/gần trưa, bóng hợp cùng mặt phẳng, có thể ấm từ bề mặt phản xạ. | FP58 “That’s not a plan?” giữ nếu take tự nhiên; “Isn’t that a plan?” là phương án bàn đọc, chưa thay voice. Kiểm các plate màu vàng rõ trước khi grade hoặc gen lại. |
| Notebook · Listen | KEEP · REFINE | A Current, chính tả và vết mực theo BP-53/54. Notebook ưu tiên cụm→nghĩa→cách dùng. Đề xuất hai lời rất ngắn cho rain check và play it by ear nếu kho guide chưa có. Pass 1 kiểm cả nhãn và mặt giấy để không lộ target. Pass 2 giữ đúng nguyên văn, tối đa hai dòng, dùng màu rose cho target và bỏ nghĩa. | Audit cả năm note và hai lượt nghe. ORI-02/03 tiếng Anh, nhạc off khi nghe; đặt ORI-03 trên cùng UI đổi tab. |
| Recall · Your Turn | KEEP · REFINE | Câu hỏi T18-v223 có take. Dùng gợi ý R01 khi cần, hiện giữa cửa sổ tự nhớ, giữ 4,6–6 s từ âm cuối và 2,1–2,8 s đọc đáp án. Gemma chuyển pose lắng nghe suốt 7 s, nhãn Example reply đi cùng Mark. Can I/Can we được dùng trong hai tình huống khác nhau. | Đo khoảng theo file thật, làm rõ chữ nghe–nhìn và tắt ding/countdown trong nhiệm vụ. |
| Summary · Closure | KEEP · ADD | 22 s đọc trọn sau ORI-06, CTA nằm ngoài trang đọc. Đóng sổ về bàn café và hai người nhìn máy để tách khỏi thời gian câu chuyện. Thêm Gemma’s Goodbye bên dưới. | ORI-06 Jessica nếu muốn cùng giọng guide; đã có ứng viên Archel. Đo bản liền mạch đến End Screen. |
| Pacing · ánh sáng · âm | REFINE | Chồng tail thoại, một phản ứng và J/L-cut ambience khi cùng chức năng; không cộng từng hold nếu trong take đã có, không mượn thời gian tự học. Ánh chiều giữ ấm lúc mong đợi, mất nhạc lúc hụt hẫng, vàng đèn/xanh TV ở sofa, nắng mở lúc khám phá, matte và shadow bám vật liệu. | Xem riêng nhận thức, giải trí, continuity, sound và usability ở 1×. Các layer hiện có đủ để thử; chưa cần đổi engine hay thêm gate. |

#### Gemma’s Goodbye · S10 / TPL-07 → TPL-08

**Ý đồ.** Sau 22 s Summary, nhìn thẳng khán giả ở khung café để đánh dấu màn chào riêng ngoài thời gian truyện. Chuyển sang **sân khấu hai sprite đứng**. Gemma trái và Cap phải có neo riêng, face-safe và cùng mặt phẳng ánh sáng. Nền café sạch và tĩnh; sách, biểu cảm, câu thoại và motion là các lớp riêng.

| Beat · thời gian preview | Gemma · bên trái | Cap · bên phải | Chữ thoại, motion và âm |
|---|---|---|---|
| OUT-01 · 0,0–1,94 s | Mắt mở to, tay chạm ngực, hạ nhẹ lấy đà → hai tay bật vui → lún khi chạm đất. | Nhìn Gemma, giữ tách thấp, môi nghỉ. | “Oh! Before you go!” Cú bật chạy trên Y của sprite và đổi pose; tiếng áo/vải theo bật và hạ. |
| OUT-02 · 1,94–6,46 s | Nhìn người xem, miệng nói tự nhiên, hai tay giữ Notebook. | Tiếp tục nghe, mắt hướng trái. | Mở riêng bìa BK-01 ở giữa, giữ mặt cả hai. Chữ nhắc free Notebook và pinned comment đi với nhịp đưa sổ; paper rustle vào cùng bìa. |
| OUT-03 · 6,46–8,24 s | Khép miệng, liếc Cap và nhếch cười thật nhẹ. | Mở khẩu hình nhỏ, hơi nhướng mày, vẫn giữ tách ngang eo. | “She made it herself.”. Nhạc lùi để Cap giữ vẻ tỉnh bơ. |
| OUT-04 · 8,24–10,88 s | Nét nói hào hứng → pose tự hào, mỉm cười rồi chuyển nhịp chào. | Ánh mắt về Gemma, cười kín một chút. | “And it’s really cute. Just saying!” Gemma mượn chính đoạn nhạc ngắn, không tăng cường FX vào mặt. |
| OUT-05 · 10,88–14,80 s | Nháy mắt, mở tay vẫy, nhìn trực diện. | Đợi Gemma chào xong mới nâng tách. | “See you in the next story!” / “See you.”. Giữ một nhịp nhìn nhau/người xem rồi sang TPL-08 12 s. |

**Nguồn đang dùng.** [Bộ biểu cảm ghép trong bố cục hai bên](../owner-review/signature-outro/outro-expression-states.jpg) dùng VA-800 nền sạch, VA-801–803 là ba sheet nguồn, VA-804–813 là các sprite PNG alpha; VA-815 là bìa thật riêng, VA-814 là End Screen café Current đổi đích nút. Giữ [BP-14](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg), [MF-11](../assets/images/MF-11_cafe-until-next-time.jpg) và [BK-01](../owner-review/epic042e/booklet/bk-01_episode-cover.png). Nền, Gemma, Cap và đạo cụ có track riêng trong [timeline VP-033](en/timeline.outro-sprite-v224.json). Cử động trò chuyện theo đổi pose và lượt người nói. Không skeletal animation hoặc lật miệng tự động.

**Đích CTA.** Lời Gemma nói “The link’s in the pinned comment!” đúng ý Owner; kiểm link đó đã được đặt trước khi dùng take ở bản đăng. TPL-08 dùng cùng đích nếu có. Tách CTA khỏi 22 s đọc, kết hình với thẻ YouTube native. [Thoại và prompt pickup](en/05b_VOICE_PRODUCTION.md#7-pickup-v224--gemmas-goodbye) · [Chỉ đạo Foley và nhạc](06b_AUDIO_DESIGN.md#v224--gemmas-goodbye-và-điểm-rơi-âm-thanh)


#### Hai lượt xem truyện · VP-034 đến VP-036

**Bản duyệt v2.26.** [MP4 480p10 có bảy chapter](../owner-review/comic-story-replay/pilot01-v226-two-viewings.mp4). Cả hai lượt dùng [master truyện VA-840](../owner-review/comic-story-replay/pilot01-v226-story-master.mp4). Khôi phục mặt tiền → cửa sổ → bước chân của Hook v2.20 và grid phố/bước chân → cửa gallery sạch của ENV06-B. Biển CLOSED chỉ thấy sau khi đến cửa. Lượt đầu dùng [74 cue bubble Kalam Bold](en/timeline.story-comic-v226.json). Lượt hai mở bằng Jessica ở 06:48,6, bắt đầu truyện ở 06:58,1 và tắt track bubble. Giữ nguyên các take và bài học của bản v2.25. [Mốc ráp và nguồn](../owner-review/comic-story-replay/pilot01-v226-edit-map.json).

**Bản xem toàn tập v2.25.** [MP4 480p10 có chapter](../owner-review/comic-story-replay/pilot01-v225-two-viewings.mp4) dùng VA-837 làm master và [track FX `comic-bubble`](en/timeline.story-comic-v225.json) với 74 cue cho lượt đầu. Bubble Gemma, Cap và Leo dùng Kalam Bold theo vai trò `display` của pack AMN-15, cùng giới hạn cỡ 0,038 chiều cao khung như mẫu VP-034. FX tiếp tục tự fit theo lòng giấy và giữ highlight đến khi bubble rời khung. Story Replay phát cùng master S00–S09, tắt bubble và hỗ trợ chữ. Hai lượt Listen Again được bỏ. Phần Your Turn, Summary và outro có thoại lấy từ bản v2.24. [Sơ đồ mốc dựng](../owner-review/comic-story-replay/pilot01-v225-edit-map.json). Thẻ “Story Replay / This time, just listen.” mở ở 06:42,9, dùng take Jessica VA-839 và nhạc mở có sẵn. Lượt xem lại bắt đầu ở 06:52,4.

**Mẫu duyệt.** Café 12 giây sử dụng artwork MF-05, cùng máy quay và cùng ba take FP08, FP09, FP12 ở hai bản. [Comic Experience](../owner-review/comic-story-replay/pilot01-cafe-comic.mp4) dùng hai dáng bong bóng giấy và lập thời điểm cho *end up*, *ended up* và *pretty chill*. [Cinematic Experience](../owner-review/comic-story-replay/pilot01-cafe-cinematic.mp4) tắt track bubble. [Hai khung cùng thời điểm](../owner-review/comic-story-replay/bubble-on-off.jpg). FX tự đo nét chữ theo phông render, chọn cỡ và giữ lề theo lòng giấy. Kiểm riêng năm bubble và frame pop ở [bản soi chữ](../owner-review/comic-story-replay/bubble-auto-fit-review.jpg).

**Cấu trúc tập đề xuất.** Story Experience → The Corner Notebook → Comic Recall → Your Turn → Story Replay → Your Takeaways → Gemma’s Signature Outro. Story Replay dùng toàn bộ phần truyện từ cùng master hình, camera, ánh sáng và mix. Story Replay thay Listen Again hai lượt trong phương án này. Tạo chapter timestamp từ bản ráp thực để khán giả chọn xem. So retention ở đầu replay và lúc khán giả tới Takeaways sau khi có dữ liệu.

**Chỉ đạo thoại truyện tranh.** Gemma dùng dáng hữu cơ hoặc oval đuôi trái, Cap dùng dáng gọn và pop nhẹ. Dành burst VA-836 cho cú bất ngờ thật sự. Chia câu theo cụm nghe, bố trí bubble trong khoảng trống theo từng shot, kiểm mặt, tay và đạo cụ. Dùng tiếng Anh nguyên văn. Chọn `target_phrase` và `target_span` riêng cho cụm học, để phần còn lại màu mực. Kiểm bản không bubble với phụ đề mặc định tắt. Hai timeline mẫu cùng artwork, camera và audio, chỉ timeline Comic có track `comic-speech`. [Comic timeline](en/timeline.cafe-replay-comic.json) · [Cinematic timeline](en/timeline.cafe-replay-cinematic.json).

**Lời dẫn trước replay.** Jessica nói ấm áp, vui vẻ. “Ready to watch the story again? This time, there are no speech bubbles. Just relax, listen, and see how much you understand!” Nhạc hiệu trở lại ở cuối lời dẫn. Bản duyệt v2.25 có take Jessica VA-839 trên thẻ chuyển chương.

#### Bản xem Gemma’s Goodbye (VP-033)

**Bản có thoại ngày 2026-12-12.** [Outro 1080p30](../owner-review/signature-outro/pilot01-gemma-cap-outro-with-voice.mp4) dài 29,2 s, gồm 17,2 s diễn xuất và 12 s End Screen. Dùng sáu take Owner cấp, ánh xạ ở [timeline có giọng](en/timeline.outro-lineup-voice-v224.json). Gemma lấy đà và bật theo câu mở, insert bìa vào cùng lời giới thiệu, Cap đáp và nâng tách theo hai take Mark. [Bản xem toàn tập](../owner-review/directors-cut-v224/pilot01-v224-continuous-outro-voice.mp4) nối outro sau “Let's play it by ear” ở 08:05,4, có phụ đề tiếng Anh chọn được, dài 08:34,6 ở 854×480, 10 fps. QG-6 chờ Owner duyệt.

**Phương án nét vẽ theo lineup.** Dùng [lineup do Owner chốt](../../../Channel/characters/gemma/ref_plates/gemma_owner_style_lineup.png) cho nét viền, tỷ lệ đầu–vai và mảng bóng của Gemma. Dùng [sheet gương mặt](../../../Channel/characters/gemma/ref_plates/gemma_owner_face_anchor.png) để khóa nhận diện và biểu cảm. BP-14 hỗ trợ chất mực in, màu tím mận, hồng, denim và ánh vàng của café bám cảnh hiện hành. Nét mặt trưởng thành được giữ qua sáu pose, kể cả sực nhớ, bật nhảy và vẫy tay. [Sáu khung](../owner-review/signature-outro/outro-gemma-lineup-poses.jpg) · [Clip review](../owner-review/signature-outro/pilot01-gemma-cap-outro-lineup.mp4) · [Timeline riêng](en/timeline.outro-lineup-v224.json). Bìa Notebook chính thức hiện ở insert giữa khung khi Gemma giới thiệu.

[Clip outro 1080p30](../owner-review/signature-outro/pilot01-gemma-cap-outro.mp4) dài 26,8 s, gồm 14,8 s diễn xuất và 12 s End Screen. Đã kiểm các khung xuất của cú bật lên, lộ bìa, Cap đáp, Gemma tự hào và lời chào. VA-801/803 dùng hai sheet Owner để giữ đúng nhận diện Gemma là cô gái châu Á. Bản xem dùng thoại hiện chữ, nhạc, Foley và tiếng cười T25 hiện có. Đây là bản blocking trước khi có sáu take OUT.

#### Bằng chứng bản xem v2.24

[MP4 xem liền mạch](../owner-review/directors-cut-v224/pilot01-v224-continuous-preview.mp4) ghép Opening D với VP-032; bản xem nhịp 854×480, 10 fps, 500,44 s, tiếng và phụ đề tiếng Anh chọn được. Phần S04 đến End là candidate đã render bằng Vidkit. `video-check` complete, `video-timeline` 326 clip và 0 issue, `video-build --lint-only` pass. Đã kiểm frame S04, biển CLOSED, phản ứng chợ, pose lắng nghe và Summary. VP-032 đo tách 4,80 s từ hết asset T18 tới R01, 7,20 s từ hết T16 tới T17 và 22,00 s Summary. S04 + chuyển sáng giữ 24,51 s + 4,25 s trước mặt tiền. Các thông số dựa trên timeline/candidate, chưa là đánh giá xem hết ở kích cỡ cuối.

Candidate giữ những chỗ còn nguồn: hướng kết nối cuộc gọi nằm ở bản hook, finale vẫn dùng MF-11 và take chào mốc, ORI-06 Archel chưa bind. Note 01, một cặp Listen, Recall 01, Your Turn và Summary đã đổi theo các plate Current refinement. Hoàn thiện S06 reveal theo hàng, insert bàn giao poster, score và Foley còn mở, hai hook pickup và pose/thoại outro trước bản duyệt chính. Không dùng preview 10 fps để kết luận về motion mượt hoặc chữ ở 1080p.

### v2.27 — Làm rõ nhịp truyện và đạo diễn speech bubble

[Bản dựng 11:49](../owner-review/comic-story-replay/pilot01-v227-two-viewings.mp4) và [đối chiếu 16 điểm sửa](../owner-review/comic-story-replay/review-v227/REVIEW.md). Hai lượt dùng master VA-841. Giữ khung bước chân căn hộ và gallery, thêm cửa café ở 01:20,8 và cảnh qua phố vào chợ ở 02:47,2. Inset Cap kết nối cuộc gọi đi trước thoại. Giữ hai câu đùa ngắn của Cap và Gemma trong cùng split. TPL-02 giữ ví dụ đến hết phần đọc lại, TPL-08 vào thẳng sau cú vẫy chào. Các take thoại đã dựng tiếp tục được dùng.

**Quy tắc lettering.** Mỗi cue ghi người nói và loại phát thoại trong [bảng delivery](../owner-review/comic-story-replay/pilot01-v227-comic-delivery.json). Đối thoại trực tiếp có đuôi của đúng người. Lời tự nói thành tiếng dùng oval nét đứt với pop nhẹ. Suy nghĩ dùng cloud có chấm dẫn khi kịch bản thực sự có độc thoại nội tâm. Panel cuộc gọi đi theo thiết bị hoặc đầu dây nhìn thấy. Lời ngoài hình dùng giấy không đuôi và tên ngắn ở phía của người nói. Thẻ tin nhắn thuộc màn hình thiết bị. Kiểm mặt, tóc, tay, đạo cụ và chữ trong cảnh ở frame vào, lúc nhấn cụm học và tại mọi lần đổi góc. Dùng Kalam Bold, chia mệnh đề hoặc nới vùng chữ trước khi chấp nhận cỡ fit thấp. Track native `comic-bubble` chỉ chạy ở Comic Experience, Story Replay chỉ giữ hình và tiếng của master.

### v2.28 — S04 thử diễn xuất ở sofa

Cận búi tóc chỉ đọc rõ ba frame trong v2.27 trước khi sang wide giữ gần bảy giây. Bản thử dùng 0,8 s nhận diện tóc, 1,4 s để nhận ra đồ ngủ và tô mì, sau đó tách ba trạng thái cười, thả lỏng và mãn nguyện. VA-842 và VA-843 được chỉnh từ cùng trục TV trái, đèn ấm phải. Giữ take Jessica và dùng cùng nhịp hình cho hai lượt. [Bản trước/sau 18 giây và nguồn](../owner-review/s04-v228/README.md).

Đã tích hợp S04 vào [bản toàn tập v2.28](../owner-review/comic-story-replay/pilot01-v228-two-viewings.mp4). Các mốc thay hình lần lượt là 00:58–01:16 và 08:01,1–08:19,1. Cả hai cùng dùng mix tiếng v2.27.

### v2.30 — Quy tắc chuyển động cho khung giữ

Mỗi khung giữ có chuyển động máy nhẹ khi chưa có nhịp thị giác sẵn. Nếu shot có ý đồ, chọn hướng, điểm đến và mức di chuyển theo nhịp diễn, vật chứng, hướng nhìn hoặc cấu trúc panel. Thí dụ S04 mở khung khi lộ đồ ngủ, tiến vào lúc cười, lùi khi nhân vật tựa xuống rồi ổn định trước khi sang cửa kính. Với màn học, chuyển động nằm trong hình minh họa hoặc phía sau vùng đọc. Không rút learning window. Tắt lớp camera bổ sung trong các phần đã có camera, chuyển cảnh hoặc reveal rõ để giữ đúng nhịp. Cả hai lượt dùng chung camera và mix. [Bản full và reel đối chiếu](../owner-review/camera-v230/README.md).

### v2.31 — Nhịp Gemma tự duyệt đồ trước gương

Mở rộng để nhận trục gương, cắt vào hình phản chiếu khi cô chỉ tay, nhấn ngôi sao nhỏ rồi cắt thẳng tới cổ tay. Cú cắt chuyển từ tự tán thưởng sang xác nhận mình đã sẵn sàng. [Hai lượt và so sánh](../owner-review/mirror-v231/README.md).

### v2.32 — Hai ví dụ thật cho mỗi Note

Giữ giấy và chữ hiện tại, đi từ câu trong truyện sang hai tình huống, cho xem nguyên nhân hoặc lựa chọn trước câu thoại rồi chốt cách dùng. [Blocking có nhịp và brief ảnh](../owner-review/notebook-v232/README.md). Mỗi ví dụ là một cảnh minh họa riêng, có vùng dành cho chữ và đạo cụ không bị che. Thay đúng chapter sau khi nhận đủ take và artwork.

**Animation Notebook.** Cho ảnh truyện mở trong khung giấy, tình huống đi từ kế hoạch qua mũi tên đến phần thay đổi, câu thoại xuất hiện theo nhịp của người nói. Giữ vị trí chữ trong khoảng đọc. Phần chốt nhắc lại hai ngữ cảnh theo nhịp nét gạch và thẻ. [Bản thử có chuyển động](../owner-review/notebook-v232/notebook-v232-motion.mp4).

## Bản dựng v2.37 · Bảng kiểm 30 khung theo bảy chương

[Mốc chương](04_STORY_ARCHITECTURE.md) là mốc của MP4 đang review. [Trang review](../owner-review/qg7-v237/review.html) và [contact sheet](../owner-review/qg7-v237/contact-sheet-v237.jpg) đối chiếu thiết kế với hình đã dựng. Mã S01–S30 trong bảng dưới là mã **khung lấy mẫu của trang review**, không thay ID shot lịch sử. Cảnh Python thay ở 00:35,800–00:37,900 và 08:50,400–08:52,500, đối chiếu [recipe v2.36](../owner-review/cap-code-v236/README.md).

| Khung | Mốc lấy mẫu | Chương | Hình |
| :--- | :--- | :--- | :--- |
| S01 | 00:00,0 | Comic Experience | [opening street](../owner-review/qg7-v237/frames/S01_000_opening-street.jpg) |
| S02 | 00:07,0 | Comic Experience | [outfit](../owner-review/qg7-v237/frames/S02_007_outfit.jpg) |
| S03 | 00:12,0 | Comic Experience | [accessories](../owner-review/qg7-v237/frames/S03_012_accessories.jpg) |
| S04 | 00:17,0 | Comic Experience | [perfume](../owner-review/qg7-v237/frames/S04_017_perfume.jpg) |
| S05 | 00:29,0 | Comic Experience | [ping](../owner-review/qg7-v237/frames/S05_029_ping.jpg) |
| S06 | 00:35,0 | Comic Experience | [cap python](../owner-review/qg7-v237/frames/S06_035_cap-python.jpg) |
| S07 | 00:41,0 | Comic Experience | [cap call](../owner-review/qg7-v237/frames/S07_041_cap-call.jpg) |
| S08 | 00:46,0 | Comic Experience | [s04 door](../owner-review/qg7-v237/frames/S08_046_s04-door.jpg) |
| S09 | 00:55,0 | Comic Experience | [s04 ramen](../owner-review/qg7-v237/frames/S09_055_s04-ramen.jpg) |
| S10 | 01:04,0 | Comic Experience | [s04 laugh](../owner-review/qg7-v237/frames/S10_064_s04-laugh.jpg) |
| S11 | 01:11,0 | Comic Experience | [dawn](../owner-review/qg7-v237/frames/S11_071_dawn.jpg) |
| S12 | 01:18,0 | Comic Experience | [cafe leo](../owner-review/qg7-v237/frames/S12_078_cafe-leo.jpg) |
| S13 | 01:26,0 | Comic Experience | [cafe usual](../owner-review/qg7-v237/frames/S13_086_cafe-usual.jpg) |
| S14 | 01:29,0 | Comic Experience | [cafe endup](../owner-review/qg7-v237/frames/S14_089_cafe-endup.jpg) |
| S15 | 01:50,0 | Comic Experience | [checklist](../owner-review/qg7-v237/frames/S15_110_checklist.jpg) |
| S16 | 02:22,0 | Comic Experience | [gallery closed](../owner-review/qg7-v237/frames/S16_142_gallery-closed.jpg) |
| S17 | 02:45,0 | Comic Experience | [market](../owner-review/qg7-v237/frames/S17_165_market.jpg) |
| S18 | 03:30,0 | Comic Experience | [callback](../owner-review/qg7-v237/frames/S18_210_callback.jpg) |
| S19 | 03:50,0 | The Corner Notebook | [notebook open](../owner-review/qg7-v237/frames/S19_230_notebook-open.jpg) |
| S20 | 04:50,0 | The Corner Notebook | [notebook n3](../owner-review/qg7-v237/frames/S20_290_notebook-n3.jpg) |
| S21 | 06:25,0 | Comic Recall | [recall q](../owner-review/qg7-v237/frames/S21_385_recall-q.jpg) |
| S22 | 06:33,0 | Comic Recall | [recall a](../owner-review/qg7-v237/frames/S22_393_recall-a.jpg) |
| S23 | 07:45,0 | Your Turn | [your turn](../owner-review/qg7-v237/frames/S23_465_your-turn.jpg) |
| S24 | 08:10,0 | Story Replay | [replay open](../owner-review/qg7-v237/frames/S24_490_replay-open.jpg) |
| S25 | 08:50,0 | Story Replay | [replay python](../owner-review/qg7-v237/frames/S25_530_replay-python.jpg) |
| S26 | 09:42,0 | Story Replay | [replay cap](../owner-review/qg7-v237/frames/S26_582_replay-cap.jpg) |
| S27 | 12:05,0 | Your Takeaways | [takeaways](../owner-review/qg7-v237/frames/S27_725_takeaways.jpg) |
| S28 | 12:36,0 | Gemma's Signature Outro | [outro booklet](../owner-review/qg7-v237/frames/S28_756_outro-booklet.jpg) |
| S29 | 12:46,0 | Gemma's Signature Outro | [outro seeyou](../owner-review/qg7-v237/frames/S29_766_outro-seeyou.jpg) |
| S30 | 12:51,0 | Gemma's Signature Outro | [endscreen](../owner-review/qg7-v237/frames/S30_771_endscreen.jpg) |

`craft_signals.py` cần bảng shot theo schema riêng để đo một cửa sổ đầy đủ. Bảng trên là chỉ mục cho kiểm tra thủ công, không diễn giải 30 ảnh đại diện thành toàn bộ shot của v2.37. Hạng mục `TPL-06` chạm mép trên tại S27 vẫn là việc sửa hình ở bản phát hành.

## Khung trích thoại Notebook v2.40

Ô trích [Note 01](../owner-review/qg7-audio-revision/v240-note01.jpg) hiện đủ câu Cap ở nơi làm việc và [Note 02](../owner-review/qg7-audio-revision/v240-note02.jpg) hiện đủ câu dời hẹn tối. Chỉ tô cụm cần học. Bản artwork, vị trí ảnh, font Kalam và fade giấy giữ theo Notebook v2.33. Ghi chú v2.37 về tựa Summary chạm mép đã được tái kiểm và không tái hiện ở các khung trích. [Báo cáo](07_REVIEW_REPORT.md).

### Nối café v2.41

Ở 01:22,800 và 09:37,400, giữ nhịp từ không gian café sang khung hai người bên bàn. Bỏ hai frame mặt tiền vô tình xen vào giữa. Nhà và bước chân ở opening vẫn có hành động thiết lập riêng. [Khung trước–sau](../owner-review/qg7-audio-revision/v241-cafe-two-frame-comparison.jpg).

## Bảng shot rà dựng v2.41

Đối chiếu toàn timeline theo cụm hình trên MP4 và cue nguồn. Các lớp reveal, đổi chữ và những chuyển động trong cùng plate có thể nằm trong một hàng. Thời gian story theo frame trích; Recall/Your Turn theo cue VP-032 canh vào chapter thực tế, pha có chuyển hình được đối chiếu với contact sheet. Không suy diễn thành EDL đầy đủ từng lớp.

| Shot | Beat | Mốc | Cỡ khung | Hình | Dụng ý | Chuyển động | Nguồn hình | Diễn xuất / chế độ | Nối |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S001** | B01 | 00:00.000 - 00:03.000 | WS | Phố và chiều thứ Sáu | Thiết lập địa điểm và giờ hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening v2.35 / Hook v2.20 | Hoàng hôn ấm, trời hồng · Comic | Theo cut hoặc chuyển panel |
| **S002** | B01 | 00:03.000 - 00:06.000 | WS | Mặt ngoài căn hộ, inset chân bước | Thiết lập địa điểm và giờ hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening v2.35 / Hook v2.20 | Hoàng hôn ấm, trời hồng · Comic | Theo cut hoặc chuyển panel |
| **S003** | B01 | 00:06.000 - 00:07.533 | MS | Gemma ra khỏi phòng tắm | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S004** | B01 | 00:07.533 - 00:09.167 | MS | Đắn đo trước hai bộ đồ | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S005** | B01 | 00:09.167 - 00:10.833 | Panel split | Nhìn outfit và phản ứng đáp lại | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S006** | B01 | 00:10.833 - 00:13.500 | Panel split | Gemma chọn áo khoác | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S007** | B01 | 00:13.500 - 00:14.800 | CU | Đặt kính lên đầu | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S008** | B01 | 00:14.800 - 00:16.200 | Panel split | Kính hồng và sticker má | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S009** | B01 | 00:16.200 - 00:17.400 | Panel split | Thêm vòng cổ, ngắm sticker | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S010** | B01 | 00:17.400 - 00:19.300 | Panel split | Chuỗi phụ kiện, túi và áo | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S011** | B01 | 00:19.300 - 00:20.167 | MS | Xịt nước hoa | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S012** | B01 | 00:20.167 - 00:22.300 | Panel split | Hai góc mùi hương | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S013** | B01 | 00:22.300 - 00:25.967 | MS | Gemma tự cười trước khi thôi xịt | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S014** | B01 | 00:25.967 - 00:27.000 | MS | Phản chiếu trong gương | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S015** | B01 | 00:27.000 - 00:28.700 | MS | Finger guns với hình phản chiếu | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S016** | B01 | 00:28.700 - 00:32.300 | MS | Kiểm giờ trên cổ tay | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S017** | B02 | 00:32.300 - 00:34.500 | Panel split | Thông báo xen cận tay và phản ứng | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S018** | B02 | 00:34.500 - 00:35.800 | Panel split | Màn hình báo cuộc gọi Cap | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Phòng hồng mận, hoàng hôn qua kính · Comic | Theo cut hoặc chuyển panel |
| **S019** | B02 | 00:35.800 - 00:37.900 | CU | Cap cạnh lỗi Python trên laptop | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-040 / khung Python v2.36 | Log màn hình và ánh hai không gian · Comic | Theo cut hoặc chuyển panel |
| **S020** | B02 | 00:37.900 - 00:42.900 | Panel split | Hai đầu cuộc gọi dời hẹn | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Log màn hình và ánh hai không gian · Comic | Theo cut hoặc chuyển panel |
| **S021** | B02 | 00:42.900 - 00:48.400 | MS | Gemma hạ điện thoại | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-040 / khung Python v2.36 | Trong nhà ấm, nền mất năng lượng · Comic | Theo cut hoặc chuyển panel |
| **S022** | B03 | 00:48.400 - 01:02.100 | Panel split | Gemma từ hụt hẫng sang nhìn bếp và TV | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Panel animation / đổi khung | VP-032 S04 / pose v2.28 | Trong nhà ấm, nền mất năng lượng · Comic | Theo cut hoặc chuyển panel |
| **S023** | B03 | 01:02.100 - 01:02.967 | CU | Cận tóc và góc mưa | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Comic | Theo cut hoặc chuyển panel |
| **S024** | B03 | 01:02.967 - 01:04.300 | MS | Reveal đồ ngủ và tô mì | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Comic | Theo cut hoặc chuyển panel |
| **S025** | B03 | 01:04.300 - 01:06.400 | MS | Gemma bật cười với TV | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Comic | Theo cut hoặc chuyển panel |
| **S026** | B03 | 01:06.400 - 01:09.800 | MS | Nét cười dịu, thả lỏng trên sofa | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Comic | Theo cut hoặc chuyển panel |
| **S027** | B03 | 01:09.800 - 01:17.200 | WS | Mưa cửa sổ, cầu nối qua sáng | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Giữ hình có mưa/bridge | VP-032 S04 / pose v2.28 | Navy mưa chuyển sang sáng · Comic | Theo cut hoặc chuyển panel |
| **S028** | B04 | 01:17.200 - 01:20.800 | WS | Leo chào trước Corner Café | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S029** | B04 | 01:20.800 - 01:21.867 | Panel split | Ngoại thất quán đến tay mở cửa | Thiết lập quán, đồ uống và đối thoại tối qua | Panel animation / đổi khung | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S030** | B04 | 01:21.867 - 01:22.867 | WS | Vào trong quán, giữ hướng nhìn bàn | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S031** | B04 | 01:22.867 - 01:25.367 | CU | Tách cà phê ở bàn | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S032** | B04 | 01:25.367 - 01:27.900 | MS | Gemma nhìn Cap và tách quen | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S033** | B04 | 01:27.900 - 01:31.900 | MS | Hai người ở bàn, Cap hỏi lại chuyện tối | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S034** | B04 | 01:31.900 - 01:38.300 | CU | Gemma kể tối qua | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S035** | B05 | 01:38.300 - 01:47.500 | MS | Gemma mở lịch trình cho Cap | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S036** | B05 | 01:47.500 - 01:58.400 | Panel split | Checklist dày và hai người ở bàn | Tăng nhịp với checklist và chừa điểm rơi Cap | Panel animation / đổi khung | VP-032 cảnh café | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S037** | B05 | 01:58.400 - 02:01.000 | CU | Cap ngắt nhịp bằng câu hỏi deadpan | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S038** | B05 | 02:01.000 - 02:05.400 | Panel split | Phản ứng Cap và Gemma khi cân lại lịch | Tăng nhịp với checklist và chừa điểm rơi Cap | Panel animation / đổi khung | VP-032 cảnh café | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S039** | B05 | 02:05.400 - 02:14.100 | MS | Hai người đồng ý bỏ kế hoạch cứng | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Comic | Theo cut hoặc chuyển panel |
| **S040** | B06 | 02:14.100 - 02:16.800 | Panel split | Phố mở rộng và bước chân hướng gallery | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Panel animation / đổi khung | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S041** | B06 | 02:16.800 - 02:20.800 | WS | Hai người đến cửa triển lãm | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S042** | B06 | 02:20.800 - 02:21.733 | WS | Biển CLOSED lộ bên cửa | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S043** | B06 | 02:21.733 - 02:41.433 | Shot group | Nhận ra triển lãm đóng và phát hiện chợ đối diện | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S044** | B06 | 02:41.433 - 02:44.000 | CU | Gemma nhìn lịch thay vì nhìn chợ | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S045** | B06 | 02:44.000 - 02:45.667 | CU | Cap đáp khô | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S046** | B07 | 02:45.667 - 02:47.200 | WS | Điểm nhìn mở tới chợ và đồng ý đi | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng phố, đá gallery và bảng đỏ · Comic | Theo cut hoặc chuyển panel |
| **S047** | B07 | 02:47.200 - 02:49.133 | WS | Bước vào lối chợ | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S048** | B07 | 02:49.133 - 02:50.600 | WS | Rộng hơn khi đi giữa gian hàng | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S049** | B07 | 02:50.600 - 02:52.100 | Panel split | Toàn chợ và hai phản ứng | Khám phá chợ và trả payoff đổi kế hoạch | Panel animation / đổi khung | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S050** | B07 | 02:52.100 - 03:00.100 | CU | Cap với cốc gốm | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S051** | B07 | 03:00.100 - 03:02.800 | CU | Gemma đáp về chiếc cốc | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S052** | B07 | 03:02.800 - 03:16.300 | MS | Hai người chọn poster | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S053** | B07 | 03:16.300 - 03:20.900 | MS | Đi qua hàng với món tìm được | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S054** | B07 | 03:20.900 - 03:36.500 | MS | Hai người nói chuyện sau khi bỏ lịch | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S055** | B07 | 03:36.500 - 03:43.400 | MS | Hai người qua chợ, đề nghị ăn kem | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S056** | B07 | 03:43.400 - 03:46.500 | WS | Hai người đi xa dần | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Comic | Theo cut hoặc chuyển panel |
| **S057** | B08 | 03:46.500 - 03:54.500 | Page | Mở The Corner Notebook | Giới thiệu mục đích học | Chuyển chương | VP-032 / Notebook | Giấy kem, accent theo Note | Page reveal |
| **S058** | B08 | 03:54.500 - 03:59.000 | Page | Note 1 · Something came up · Trích từ truyện | Liên hệ câu gốc | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S059** | B08 | 03:59.000 - 04:07.700 | Page | Note 1 · Something came up · Ví dụ 1 | Thử trong ngữ cảnh mới | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S060** | B08 | 04:07.700 - 04:16.600 | Page | Note 1 · Something came up · Ví dụ 2 | Củng cố qua tình huống thứ hai | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S061** | B08 | 04:16.600 - 04:23.900 | Page | Note 1 · Something came up · Chốt cách dùng | Đúc kết cách dùng | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S062** | B08 | 04:23.900 - 04:28.400 | Page | Note 2 · Rain check · Trích từ truyện | Liên hệ câu gốc | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S063** | B08 | 04:28.400 - 04:37.100 | Page | Note 2 · Rain check · Ví dụ 1 | Thử trong ngữ cảnh mới | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S064** | B08 | 04:37.100 - 04:46.000 | Page | Note 2 · Rain check · Ví dụ 2 | Củng cố qua tình huống thứ hai | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S065** | B08 | 04:46.000 - 04:53.300 | Page | Note 2 · Rain check · Chốt cách dùng | Đúc kết cách dùng | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S066** | B08 | 04:53.300 - 04:57.800 | Page | Note 3 · Ended up · Trích từ truyện | Liên hệ câu gốc | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S067** | B08 | 04:57.800 - 05:06.500 | Page | Note 3 · Ended up · Ví dụ 1 | Thử trong ngữ cảnh mới | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S068** | B08 | 05:06.500 - 05:15.400 | Page | Note 3 · Ended up · Ví dụ 2 | Củng cố qua tình huống thứ hai | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S069** | B08 | 05:15.400 - 05:22.700 | Page | Note 3 · Ended up · Chốt cách dùng | Đúc kết cách dùng | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S070** | B08 | 05:22.700 - 05:27.200 | Page | Note 4 · Pretty chill · Trích từ truyện | Liên hệ câu gốc | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S071** | B08 | 05:27.200 - 05:35.900 | Page | Note 4 · Pretty chill · Ví dụ 1 | Thử trong ngữ cảnh mới | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S072** | B08 | 05:35.900 - 05:44.800 | Page | Note 4 · Pretty chill · Ví dụ 2 | Củng cố qua tình huống thứ hai | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S073** | B08 | 05:44.800 - 05:52.100 | Page | Note 4 · Pretty chill · Chốt cách dùng | Đúc kết cách dùng | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S074** | B08 | 05:52.100 - 05:56.600 | Page | Note 5 · Play it by ear · Trích từ truyện | Liên hệ câu gốc | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S075** | B08 | 05:56.600 - 06:05.300 | Page | Note 5 · Play it by ear · Ví dụ 1 | Thử trong ngữ cảnh mới | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S076** | B08 | 06:05.300 - 06:14.200 | Page | Note 5 · Play it by ear · Ví dụ 2 | Củng cố qua tình huống thứ hai | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S077** | B08 | 06:14.200 - 06:21.500 | Page | Note 5 · Play it by ear · Chốt cách dùng | Đúc kết cách dùng | Giấy trượt hoặc mờ dần; ảnh chuyển nhẹ khi có ảnh | Notebook v2.33 / trích Note 01–02 v2.40 | Giấy kem, accent theo Note | Giấy vào theo cue; accent nội bộ không tính là cú cắt |
| **S078** | B08 | 06:21.500 - 06:29.600 | Page | Mở Comic Recall | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 TR31-entry | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S079** | B08 | 06:29.600 - 06:34.733 | Page | Recall 1 · câu hỏi | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC1_Q | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S080** | B08 | 06:34.733 - 06:39.333 | Page | Recall 1 · chờ nhớ | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC1_H | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S081** | B08 | 06:39.333 - 06:42.933 | Page | Recall 1 · đáp án | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC1_A | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S082** | B08 | 06:42.933 - 06:46.100 | Page | Recall 2 · câu hỏi | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC2_Q | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S083** | B08 | 06:46.100 - 06:50.867 | Page | Recall 2 · chờ nhớ | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC2_H | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S084** | B08 | 06:50.867 - 06:55.000 | Page | Recall 2 · đáp án | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC2_A | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S085** | B08 | 06:55.000 - 06:57.133 | Page | Recall 3 · câu hỏi | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC3_Q | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S086** | B08 | 06:57.133 - 07:02.667 | Page | Recall 3 · chờ nhớ | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC3_H | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S087** | B08 | 07:02.667 - 07:08.833 | Page | Recall 3 · đáp án | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC3_A | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S088** | B08 | 07:08.833 - 07:13.633 | Page | Recall 4 · câu hỏi | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC4_Q | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S089** | B08 | 07:13.633 - 07:18.233 | Page | Recall 4 · chờ nhớ | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC4_H | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S090** | B08 | 07:18.233 - 07:21.500 | Page | Recall 4 · đáp án | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC4_A | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S091** | B08 | 07:21.500 - 07:26.400 | Page | Recall 5 · câu hỏi | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC5_Q | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S092** | B08 | 07:26.400 - 07:31.833 | Page | Recall 5 · chờ nhớ | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC5_H | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S093** | B08 | 07:31.833 - 07:35.800 | Page | Recall 5 · đáp án | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V_RC5_A | Photo truyện và phiếu giấy kem | Biến thể card theo cue |
| **S094** | B08 | 07:35.800 - 07:44.967 | Page | Mở Your Turn | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 TR33-entry | Café POV ấm, chữ đậm trên giấy | Biến thể card theo cue |
| **S095** | B08 | 07:44.967 - 07:50.467 | POV | Gemma hỏi người xem | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V19_Q | Café POV ấm, chữ đậm trên giấy | Biến thể card theo cue |
| **S096** | B08 | 07:50.467 - 07:57.467 | POV | Người xem tự đáp | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V19_H | Café POV ấm, chữ đậm trên giấy | Biến thể card theo cue |
| **S097** | B08 | 07:57.467 - 08:05.100 | POV | Đáp mẫu | Phân biệt hướng dẫn, khoảng tự làm và phản hồi | Cue hình theo VP-032; giữ đọc ở H | VP-032 V19_R | Café POV ấm, chữ đậm trên giấy | Biến thể card theo cue |
| **S098** | B08 | 08:05.100 - 08:14.600 | Page | Lời mời xem lần hai | Hướng dẫn nghe tự nhiên | Giữ plate | REPLAY-01 / Story Replay | Ảnh sofa tối trên giấy | Theme đi vào Replay |
| **S099** | B01 | 08:14.600 - 08:17.600 | WS | Phố và chiều thứ Sáu | Thiết lập địa điểm và giờ hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening v2.35 / Hook v2.20 | Hoàng hôn ấm, trời hồng · Replay | Theo cut hoặc chuyển panel |
| **S100** | B01 | 08:17.600 - 08:20.600 | WS | Mặt ngoài căn hộ, inset chân bước | Thiết lập địa điểm và giờ hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening v2.35 / Hook v2.20 | Hoàng hôn ấm, trời hồng · Replay | Theo cut hoặc chuyển panel |
| **S101** | B01 | 08:20.600 - 08:22.133 | MS | Gemma ra khỏi phòng tắm | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S102** | B01 | 08:22.133 - 08:23.767 | MS | Đắn đo trước hai bộ đồ | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S103** | B01 | 08:23.767 - 08:25.433 | Panel split | Nhìn outfit và phản ứng đáp lại | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S104** | B01 | 08:25.433 - 08:28.100 | Panel split | Gemma chọn áo khoác | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S105** | B01 | 08:28.100 - 08:29.400 | CU | Đặt kính lên đầu | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S106** | B01 | 08:29.400 - 08:30.800 | Panel split | Kính hồng và sticker má | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S107** | B01 | 08:30.800 - 08:32.000 | Panel split | Thêm vòng cổ, ngắm sticker | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S108** | B01 | 08:32.000 - 08:33.900 | Panel split | Chuỗi phụ kiện, túi và áo | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S109** | B01 | 08:33.900 - 08:34.767 | MS | Xịt nước hoa | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S110** | B01 | 08:34.767 - 08:36.900 | Panel split | Hai góc mùi hương | Tạo đà hào hứng qua hành động và cận vật | Panel animation / đổi khung | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S111** | B01 | 08:36.900 - 08:40.567 | MS | Gemma tự cười trước khi thôi xịt | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S112** | B01 | 08:40.567 - 08:41.600 | MS | Phản chiếu trong gương | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S113** | B01 | 08:41.600 - 08:43.300 | MS | Finger guns với hình phản chiếu | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S114** | B01 | 08:43.300 - 08:46.900 | MS | Kiểm giờ trên cổ tay | Tạo đà hào hứng qua hành động và cận vật | Camera hoặc crop theo toàn cut; onset chưa đo riêng | Opening D / Hook / bộ hình v2.35 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S115** | B02 | 08:46.900 - 08:49.100 | Panel split | Thông báo xen cận tay và phản ứng | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S116** | B02 | 08:49.100 - 08:50.400 | Panel split | Màn hình báo cuộc gọi Cap | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S117** | B02 | 08:50.400 - 08:52.500 | CU | Cap cạnh lỗi Python trên laptop | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-040 / khung Python v2.36 | Phòng hồng mận, hoàng hôn qua kính · Replay | Theo cut hoặc chuyển panel |
| **S118** | B02 | 08:52.500 - 08:57.500 | Panel split | Hai đầu cuộc gọi dời hẹn | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Panel animation / đổi khung | VP-040 / khung Python v2.36 | Log màn hình và ánh hai không gian · Replay | Theo cut hoặc chuyển panel |
| **S119** | B02 | 08:57.500 - 09:03.000 | MS | Gemma hạ điện thoại | Làm rõ tin nhắn, cuộc gọi và lý do đổi hẹn | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-040 / khung Python v2.36 | Log màn hình và ánh hai không gian · Replay | Theo cut hoặc chuyển panel |
| **S120** | B03 | 09:03.000 - 09:16.700 | Panel split | Gemma từ hụt hẫng sang nhìn bếp và TV | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Panel animation / đổi khung | VP-032 S04 / pose v2.28 | Trong nhà ấm, nền mất năng lượng · Replay | Theo cut hoặc chuyển panel |
| **S121** | B03 | 09:16.700 - 09:17.567 | CU | Cận tóc và góc mưa | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Replay | Theo cut hoặc chuyển panel |
| **S122** | B03 | 09:17.567 - 09:18.900 | MS | Reveal đồ ngủ và tô mì | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Replay | Theo cut hoặc chuyển panel |
| **S123** | B03 | 09:18.900 - 09:21.000 | MS | Gemma bật cười với TV | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Replay | Theo cut hoặc chuyển panel |
| **S124** | B03 | 09:21.000 - 09:24.400 | MS | Nét cười dịu, thả lỏng trên sofa | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Replay | Theo cut hoặc chuyển panel |
| **S125** | B03 | 09:24.400 - 09:31.800 | WS | Mưa cửa sổ, cầu nối qua sáng | Nối thất vọng, ý tưởng và phần thưởng ở nhà | Giữ hình có mưa/bridge | VP-032 S04 / pose v2.28 | Đèn vàng, xanh cửa mưa và TV · Replay | Theo cut hoặc chuyển panel |
| **S126** | B04 | 09:31.800 - 09:35.400 | WS | Leo chào trước Corner Café | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Navy mưa chuyển sang sáng · Replay | Theo cut hoặc chuyển panel |
| **S127** | B04 | 09:35.400 - 09:36.467 | Panel split | Ngoại thất quán đến tay mở cửa | Thiết lập quán, đồ uống và đối thoại tối qua | Panel animation / đổi khung | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S128** | B04 | 09:36.467 - 09:37.467 | WS | Vào trong quán, giữ hướng nhìn bàn | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S129** | B04 | 09:37.467 - 09:39.967 | CU | Tách cà phê ở bàn | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S130** | B04 | 09:39.967 - 09:42.500 | MS | Gemma nhìn Cap và tách quen | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S131** | B04 | 09:42.500 - 09:46.500 | MS | Hai người ở bàn, Cap hỏi lại chuyện tối | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S132** | B04 | 09:46.500 - 09:52.900 | CU | Gemma kể tối qua | Thiết lập quán, đồ uống và đối thoại tối qua | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 / ENV05-E / v2.41 | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S133** | B05 | 09:52.900 - 10:02.100 | MS | Gemma mở lịch trình cho Cap | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S134** | B05 | 10:02.100 - 10:13.000 | Panel split | Checklist dày và hai người ở bàn | Tăng nhịp với checklist và chừa điểm rơi Cap | Panel animation / đổi khung | VP-032 cảnh café | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S135** | B05 | 10:13.000 - 10:15.600 | CU | Cap ngắt nhịp bằng câu hỏi deadpan | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S136** | B05 | 10:15.600 - 10:20.000 | Panel split | Phản ứng Cap và Gemma khi cân lại lịch | Tăng nhịp với checklist và chừa điểm rơi Cap | Panel animation / đổi khung | VP-032 cảnh café | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S137** | B05 | 10:20.000 - 10:28.700 | MS | Hai người đồng ý bỏ kế hoạch cứng | Tăng nhịp với checklist và chừa điểm rơi Cap | Camera hoặc crop theo toàn cut; onset chưa đo riêng | VP-032 cảnh café | Café ánh hổ phách · Replay | Theo cut hoặc chuyển panel |
| **S138** | B06 | 10:28.700 - 10:31.400 | Panel split | Phố mở rộng và bước chân hướng gallery | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Panel animation / đổi khung | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S139** | B06 | 10:31.400 - 10:35.400 | WS | Hai người đến cửa triển lãm | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S140** | B06 | 10:35.400 - 10:36.333 | WS | Biển CLOSED lộ bên cửa | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S141** | B06 | 10:36.333 - 10:56.033 | Shot group | Nhận ra triển lãm đóng và phát hiện chợ đối diện | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S142** | B06 | 10:56.033 - 10:58.600 | CU | Gemma nhìn lịch thay vì nhìn chợ | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S143** | B06 | 10:58.600 - 11:00.267 | CU | Cap đáp khô | Dẫn đường tới gallery, cho thấy lý do đổi hướng | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV06-B / VP-032 gallery | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S144** | B07 | 11:00.267 - 11:01.800 | WS | Điểm nhìn mở tới chợ và đồng ý đi | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng phố, đá gallery và bảng đỏ · Replay | Theo cut hoặc chuyển panel |
| **S145** | B07 | 11:01.800 - 11:03.733 | WS | Bước vào lối chợ | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S146** | B07 | 11:03.733 - 11:05.200 | WS | Rộng hơn khi đi giữa gian hàng | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S147** | B07 | 11:05.200 - 11:06.700 | Panel split | Toàn chợ và hai phản ứng | Khám phá chợ và trả payoff đổi kế hoạch | Panel animation / đổi khung | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S148** | B07 | 11:06.700 - 11:14.700 | CU | Cap với cốc gốm | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S149** | B07 | 11:14.700 - 11:17.400 | CU | Gemma đáp về chiếc cốc | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S150** | B07 | 11:17.400 - 11:30.900 | MS | Hai người chọn poster | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S151** | B07 | 11:30.900 - 11:35.500 | MS | Đi qua hàng với món tìm được | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S152** | B07 | 11:35.500 - 11:51.100 | MS | Hai người nói chuyện sau khi bỏ lịch | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S153** | B07 | 11:51.100 - 11:58.000 | MS | Hai người qua chợ, đề nghị ăn kem | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S154** | B07 | 11:58.000 - 12:01.100 | WS | Hai người đi xa dần | Khám phá chợ và trả payoff đổi kế hoạch | Camera hoặc crop theo toàn cut; onset chưa đo riêng | ENV07-B / VP-032 chợ | Nắng chợ nhiều sắc và bóng tán cây · Replay | Theo cut hoặc chuyển panel |
| **S155** | B08 | 12:01.100 - 12:32.000 | Page | Your Takeaways · 5 cụm | 22 s đọc sau ORI-06 | Static trong cửa sổ bảo vệ đọc | TPL-06 / ORI-06 v2.39 | Summary hồng tím và nền kem | Nối sang mục tiếp hoặc hết tập |
| **S156** | B08 | 12:32.000 - 12:32.867 | MS | Chuyển sang café | Kết thúc bài và trở lại nhân vật | Chuyển plate | VP-032 bridge | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S157** | B08 | 12:32.867 - 12:39.300 | MS | Gemma và Cap nối câu chuyện | Chuyển nhịp trước outro | Camera nhẹ | VP-032 bridge | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S158** | B08 | 12:39.300 - 12:41.267 | MS | Gemma nhớ điều cần nhắc | Đặt nhịp vào Signature Outro | Đổi pose / anticipation | Outro v2.35 | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S159** | B08 | 12:41.267 - 12:45.400 | MS | Gemma đưa sổ | Cho thấy vật tải về | Đổi pose / reveal | Outro v2.35 | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S160** | B08 | 12:45.400 - 12:50.400 | MS | Cap đáp, Gemma phản ứng | Đặt cú deadpan | Đổi sprite / cắt vai | Outro v2.35 / Cap B | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S161** | B08 | 12:50.400 - 12:56.500 | MS | Vẫy tay và chào kết | Khép tình huống trước màn cuối | Đổi biểu cảm / vẫy | Outro v2.35 | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
| **S162** | B08 | 12:56.500 - 13:03.500 | Page | Màn hình kết và lời nhắc Notebook | Chừa không gian cho CTA | Static trong cửa sổ End Screen | TPL-08 v2.35 | Ánh café hổ phách và hồng | Nối sang mục tiếp hoặc hết tập |
