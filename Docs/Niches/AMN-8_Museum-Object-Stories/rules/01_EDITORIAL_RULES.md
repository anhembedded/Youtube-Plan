# Tầng 0 — Quy chuẩn Biên tập Ngách (Niche Editorial Rules)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật đồng bộ hệ thống `V3` ngày 2026-11-25, theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/Editorial-Manifesto.md`](../Channel/Editorial-Manifesto.md)

---

## 1. Năm Nguyên tắc Biên tập Cốt lõi (Core Editorial Principles)

1. **Nguyên tắc 1: Tiếp cận qua Hiện vật cụ thể (`Object-First Anchor`, `CH-6`):**
   - Không giảng giải lịch sử trừu tượng. Mọi câu chuyện phải bắt đầu và neo chặt vào các chi tiết vật lý có thật trên một hiện vật cụ thể trong bảo tàng (vết nứt, mối ghép, chất liệu, kích thước, hình chạm) ([CH-6](../Channel/README.md)).
2. **Nguyên tắc 2: Lưỡi dao biên tập — Insight trước khối lượng thông tin (`CH-7`, [D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)):**
   - Mỗi video chỉ truyền tải **Một Insight trung tâm** duy nhất được phát biểu trọn vẹn trong 1 câu rõ ràng.
   - Mọi chi tiết dữ kiện phụ làm cảnh quá 1 ý / 40 từ hoặc cạnh tranh làm loãng Insight trung tâm phải kiên quyết cắt bỏ (*"Insight before information volume"*).
3. **Nguyên tắc 3: Tuyên ngôn Biên tập — Tôn trọng câu hỏi để ngỏ (`CH-13`, [D-063](../../../Decisions/D-063_amn8-editorial-interpretation-layer-and-manifesto.md)):**
   - *"Thà để ngỏ một câu hỏi lịch sử chưa có lời giải còn hơn đưa ra một câu trả lời dễ dãi mà bằng chứng học thuật không bảo vệ được."*
   - Phân định rạch ròi giữa điều hồ sơ bảo tàng khẳng định chắc chắn (`F-n`) và điều giới học giả nhận định hoặc phỏng đoán (`I-n`, `H-n`).
4. **Nguyên tắc 4: Quy tắc Tổng hợp Văn phong — 80% Căng thẳng Trò chuyện / 20% Chiêm nghiệm Văn học (`Synthesis Rule`, `CH-8` + `CH-17`, [D-034](../../../Decisions/D-034_channel-tone-warm-conversational.md), [D-118](../../../Decisions/D-118_amn8-literary-voice-central-idea.md)):**
   - **80% Conversational Tension (Xương sống giữ chân):** Kể trực diện, sắc gọn như một người bạn thông thái đang chỉ tay vào từng chi tiết lạ trên hiện vật; ưu tiên danh từ vật lý cụ thể và động từ mạnh hơn tính từ cảm thán.
   - **20% Poetic Insight (Đỉnh lắng đọng):** Dành ngôn từ giàu nhạc tính và ẩn dụ triết học cho khoảnh khắc lật mở cú Twist (`~80–88%`) và câu đúc kết Insight cuối bài. Mọi ẩn dụ phải mọc ra từ chính chất liệu/kỹ nghệ của hiện vật, không vay mượn sáo ngữ thiên nhiên chung chung.
   - **Danh sách từ cấm & Chống văn dịch mở đầu (`CH-17`, `CH-17b`, `AX-1`):**
     - Cấm 5 cụm sáo mòn: *"bí ẩn ngàn năm"*, *"chứng nhân lịch sử"*, *"kho báu vô giá"*, *"tinh hoa hội tụ"*, *"bức màn bí mật"*.
     - Cấm câu mở đầu rập khuôn kiểu AI: *"Look closely at..."*, *"Look at..."*, *"If you look closely..."*, *"Have you ever wondered..."*, *"Nhìn kỹ vào..."*, *"Hãy nhìn kỹ..."* (đi thẳng vào vật thể/chi tiết đang hiện trên khung hình thay vì ra lệnh cho người xem nhìn).
     - **Chống văn dịch cấu trúc ở Hook nói `0–3 s` (`CH-17b`):** Khi chuyển thể từ kịch bản nguồn tiếng Anh sang tiếng Việt, tuyệt đối không giữ nguyên mệnh đề quan hệ kiểu Anh (*"...mà giám tuyển gợi ý..."*) hoặc cụm ẩn dụ trừu tượng kéo chậm `3 s` đầu (*"bước ra từ hai thế giới"*); phải đi thẳng bằng cú pháp tiếng Việt gãy gọn ($\le 25$ âm tiết/câu) đánh trực diện vào đối lập vật lý trên khung hình.
     - **Tách văn gõ phím khỏi văn đọc TTS khi đóng gói (`PM-17`):** Quy tắc viết chữ toàn bộ cho số và đơn vị (*"mười chín xăng-ti-mét"*, *"một nghìn chín trăm mười sáu"*) chỉ áp dụng trong file đọc TTS (`05_SCRIPT.md`, `05b`). Toàn bộ Tiêu đề, Ảnh bìa, Caption và Bình luận ghim phải viết chữ số tự nhiên (`19 cm`, `19,1 cm`, `1916`).
      - **Chuẩn định hướng địa danh & văn hóa cho kênh tiếng Anh (`International-EN` · `AA-20`, [D-160](../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)):** Trên kịch bản tiếng Anh quốc tế, **cấm dùng từ *"western" / "the west"* một cách mơ hồ** để chỉ Ba Tư, Iran hoặc Trung–Tây Á (vì khán giả toàn cầu mặc định đọc *"Western"* thành châu Âu/Mỹ); luôn gọi thẳng *Persian*, *Iranian*, *Central Asian* hoặc *West Asian*, trừ trường hợp đối chiếu Đông–Tây đã định nghĩa ngữ cảnh. Đồng thời tách bạch `4` cấp bằng chứng (*Representation* / *Artistic Influence* / *Cultural Transmission* / *Object Provenance*, `AA-15`), tách *vai diễn / diễn viên / nghệ nhân* (`AA-14`), và tách *hiện vật chứng cứ chính* vs. *hiện vật bối cảnh* (`AA-16`).
5. **Nguyên tắc 5: Tối ưu cho Đôi tai & Người dẫn đường điềm tĩnh (`CH-8`, `CH-16`, [D-055](../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md), [D-102](../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md)):**
   - Người kể chuyện đóng vai trò người dẫn đường điềm đạm, tự tin, kiềm chế đưa khán giả đi xuyên qua lịch sử mà không bao giờ thêm thắt dữ kiện ngoài nguồn.
   - Lời văn viết cho tai nghe lần đầu hiểu ngay: bắt buộc có sự tương phản độ dài câu theo 3 rổ `S (≤7 từ) / M (8–15 từ) / L (>15 từ)` (cấm quá 3 câu liên tiếp cùng rổ `M` hoặc `L`) và vượt qua cổng đọc to trước khi duyệt.

---

## 2. Cơ chế Dẫn chuyện, Bao bì & Kiến trúc Giữ chân theo Định dạng (`AX-1` đến `AX-12`, `WORKFLOW V4`)

### 2.1. Cơ chế Dẫn chuyện (`RULE-01-NARRATIVE-ENGINE`) & Đóng gói Thử nghiệm (`PACKAGING-CANDIDATE`)
Ở Tầng 1 (`01_EDITORIAL_DIRECTION.md`), mọi đề tài của `AMN-8` phải vượt qua 2 bài kiểm tra trước khi đầu tư nghiên cứu sâu ở Tầng 2 (`D-161`):
- **Cơ chế dẫn chuyện tự nhiên & Điểm xuất phát Khán giả (`Audience Starting Point`):** Không ép mọi hiện vật phải có nghịch lý 3 vế hay tự bịa niềm tin mặc định (`Default Viewer Belief`). Có thể dùng *Object Discovery*, *Historical Mystery*, *Comparative Discovery*, *Survival & Preservation*, *Cognitive Contradiction* (nếu thực sự có nghịch lý được vật chứng chứng minh), hoặc *Hybrid*. Khi khán giả chưa có hiểu biết nền (`NO PRIOR MODEL`), neo tò mò vào `Observable Anchor` (chi tiết vật lý nhìn thấy trên hiện vật) $\rightarrow$ `Verified Discovery` (dữ kiện sơ bộ từ hồ sơ bảo tàng) $\rightarrow$ `Curiosity Gap` (câu hỏi giữ chân).
- **Packaging Candidate & Format Fit:** Lập ít nhất 2 phương án Tiêu đề ứng viên (nên ưu tiên gọn `≤ 55` ký tự; ngoại lệ có lý do nếu tăng độ rõ hoặc từ khóa tìm kiếm, `no unnecessary/unexplained jargon`) kết hợp với **Khung hình `0–3 s` (`Visual Hook` / `Thumbnail`)** ở trạng thái `PACKAGING-CANDIDATE` (Tầng 2 kiểm tương thích bằng chứng $\rightarrow$ Tầng 3/`HG-1` khóa phiên bản). Chấm `Format Fit` theo chiều sâu tự nhiên và mật độ bằng chứng/hình ảnh (`SHORT-ONLY` / `LONG-FIT` / `DUAL-SPLIT` — không ép một hiện vật đơn lẻ phải có đủ 3 cú lật mới được làm `LONG-FIT` nếu vật chứng đủ chiều sâu, và không độn nội dung cho đủ phút).

### 2.2. Khung Kiến trúc Giữ chân Tách biệt: Short `9:16` vs. Long `16:9` ([D-114](../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md))

| Tiêu chí Kiến trúc | Short-form `9:16` (`60–120 giây`, trung bình ~2 phút) | Long-form `16:9` (`Natural Runtime` — bỏ trần `8–15 phút`, [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) |
| :--- | :--- | :--- |
| **Cửa mở `0–3 s` (`AX-1` — *Quiet Pattern Interrupt*)** | Mở ngay bằng chi tiết vật lý dị biệt hoặc nghịch lý thị giác trên hiện vật đang phóng cận; cấm mở bài kiểu nhãn bảo tàng, cấm câu mở AI, và **cấm vượt ranh giới bằng chứng** (`02_SOURCE_DOSSIER.md`). | **0–30 s Click-Promise Validation:** Xác nhận ngay lời hứa của Title/Thumbnail bằng hình ảnh hiện vật thật và đặt câu hỏi trung tâm trong 30 giây đầu. |
| **Luật Cấm Hành chính `0–15 s` (`Anti-Admin Guard`)** | Trong `0–15 s` đầu (`~40–45` từ đầu): nhận diện nhanh hiện vật ở `5–12 s` và khóa câu hỏi ở `10–15 s`, nhưng **cấm đọc số hiệu lưu trữ, số đo quy chuẩn dài dòng hoặc tên đầy đủ của viện bảo tàng** (nhường cho thẻ chữ nhỏ `pan-and-tilt-reveal` hoặc thẻ kết `end-card`). | Không dồn lý lịch bảo tàng khô khan vào 60 giây đầu; cài thông tin định danh tự nhiên qua câu chuyện khám phá. |
| **Nhịp mở khóa & Tái kích hoạt (`AX-2`, `AX-3`)** | Mở khóa theo 3 lớp `Surface → Context → Insight`; đổi góc nhìn/chi tiết macro mỗi `15–20 s`; bắt buộc có **1 cú Mid-Shift Re-hook ở `~45–60%`** (lật sang chi tiết vật lý hoặc bối cảnh bất ngờ thứ hai). | Chia làm **5 Phân đoạn (`SEQ-01..05`)**; cứ mỗi **`2–3 phút`** phải có một **Open-Loop Re-hook** (đóng vòng lặp nhỏ vừa giải mã và mở ngay câu hỏi lớn hơn trước khi chuyển đoạn). |
| **Đỉnh giải mã (`Late Climax / Twist`, `AX-2`, `AX-4`)** | Đặt ở **`80–88%` thời lượng** — nơi chi tiết vật lý cuối cùng khớp với bối cảnh lịch sử để bật ra Insight trung tâm. | Đặt ở **`85–92%` thời lượng** — giữ căng thẳng nhận thức xuyên suốt trước khi mở khóa tầng Insight sâu nhất. |
| **Nhịp thoát & Thẻ kết (`Punch Exit`, `AX-7`, `CH-9`)** | **Tổng thời lượng sau đỉnh $\le 8\text{–}14\text{ giây}$** (gồm câu đúc kết Insight + câu hỏi mở `CH-12` + `3–4 s` thẻ hồ sơ `end-card` im lặng không lời đọc, không SFX theo [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)). | **Tổng thời lượng `SEQ-05` $\le 45\text{–}50\text{ giây}$** để bảo vệ tỷ lệ xem hết và tỷ lệ bấm End-Screen sang video tiếp theo; chừa sạch vùng End-Screen trong **`10–15 s` cuối** (giữ `3–4 s` cuối thẻ `end-card` im lặng theo `D-156`) và hiển thị số hiệu kiểm kê bảo tàng trên hình ở lần xuất hiện chính đầu tiên (`AA-24`). |

### 2.3. Quy chuẩn Định dạng Thử: The Artifact Showdown (`CH-14`, [D-064](../../../Decisions/D-064_amn8-artifact-showdown-format-trial.md))
Khi sản xuất tập phim thuộc định dạng so sánh 2–3 hiện vật (`Artifact Showdown`):
- Tuân thủ 6 tiêu chí `SH-1` đến `SH-6` ([`../Channel/Editorial-and-Trust.md` §8](../Channel/Editorial-and-Trust.md#8-ch-14--the-artifact-showdown-định-dạng-thử-tiêu-chí-kịch-bản-chung)): các hiện vật phải cùng thời đại, cùng loại hình hoặc giải quyết cùng một bài toán nhân sinh; thời lượng chia đều; kênh cung cấp bằng chứng vật lý công tâm và **nhường quyền phán xử cuối cùng cho khán giả ở câu hỏi kết**.

---

## 3. Ranh giới Nội dung Cấm (Forbidden Territory)

- Cấm bịa đặt các thuyết âm mưu ma quái, nguyền rủa quanh cổ vật (`[RED-02]`).
- Cấm suy diễn thiên kiến chính trị, phán xét đạo đức tiền nhân bằng tiêu chuẩn hiện đại (*presentism*), hoặc tự bịa cảm xúc của nghệ nhân khuyết danh (`[RED-03]`).
- Cấm dùng từ ngữ giật gân rẻ tiền (*clickbait*) hoặc gán nhãn sai bản chất hiện vật ở câu Hook (ví dụ: gọi một hiện vật nghi lễ hoặc chưa rõ công năng là *"vũ khí đẫm máu"* khi hồ sơ bảo tàng không khẳng định, `[RED-06]`).

---

## 4. Quy chuẩn CTA & Đánh giá Chiêu trò Kêu gọi Hành động (`CH-12`, [D-054](../../../Decisions/D-054_amn8-subtle-comment-prompt-every-video.md), [D-062](../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md), [D-066](../../../Decisions/D-066_amn8-closing-line-follow-only.md))

Mọi kịch bản và bản thiết kế đạo diễn (`Module 2` ở Tầng 3 `QG3-CRIT-7` và Tầng 5–6 `QG6-CRIT-8`) bắt buộc thiết kế phần CTA dựa trên đánh giá thuật toán nền tảng ngắn (YouTube Shorts, Facebook Reels):

| Kỹ thuật / Chiêu trò CTA | Cơ chế tác động & Đánh giá thuật toán | Quy định áp dụng trong `AMN-8` |
| :--- | :--- | :--- |
| **Mồi tương tác thô (*Engagement Bait*)** (*"Bình luận số 1 nếu...", "Like để...", xin từ khóa*) | Bị thuật toán nền tảng hạ phân phối rõ rệt (`SRC-121`, `SRC-122`, `SRC-317`), làm nhiễu tín hiệu bình luận và tăng tỷ lệ vuốt bỏ (*swipe-away*). | ❌ **Cấm tuyệt đối.** |
| **CTA xin đăng ký tách rời ở cuối phim** (*"Nhớ like và subscribe nhé!"*) | Báo hiệu cho người xem rằng giá trị câu chuyện đã hết $\rightarrow$ tụt giữ chân (*retention drop-off*) ngay trước khi hết video. | ❌ **Không dừng mạch phim để xin tương tác.** |
| **Câu hỏi mở gắn trực tiếp vào hiện vật (*Genuine Question CTA*)** | Khuyến khích người xem suy ngẫm, đọc lại chi tiết và để lại bình luận có chiều sâu. Không ép chọn phe nhị nguyên; gắn với Insight để người xem tự nhìn lại hiện vật (`CH-12`, [D-054](../../../Decisions/D-054_amn8-subtle-comment-prompt-every-video.md)). | 🟢 **Bắt buộc ở beat lời kết cuối & lặp lại ở đoạn 1 bình luận ghim (`AX-9`).** |
| **CTA Theo dõi gắn với Lời hứa & Thẻ hồ sơ (`Value-Add + Visual Card CTA`)** | Nối tự nhiên lời mời theo dõi với giá trị thật của kênh (đọc cổ vật bảo tàng thật, mọi điều có nguồn) trong nhịp kết của lời dẫn ([D-062](../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md)) và hiển thị gọn trên thẻ hồ sơ bảo tàng `end-card` ([D-066](../../../Decisions/D-066_amn8-closing-line-follow-only.md)). | 🟢 **Bắt buộc ở beat lời dẫn cuối (nhẹ, gọn) & hiển thị chữ trên thẻ `end-card` cuối video.** |
| **Vòng lặp dẫn tiếp (*Loop / Part-2 Hook*)** | Có thể dùng khi chuỗi series có tập tiếp theo thực sự; không tạo vòng lặp giả hoặc hứa tập 2 khi chưa có kế hoạch. | 🟡 **Tùy chọn có điều kiện** (chỉ dùng khi đã có tập kế tiếp). |

### Đặc thù CTA cho khán giả Việt Nam (video tiếng Việt `vi`)
- **Giọng điệu đồng hành, tránh ra lệnh hoặc xin xỏ lộ liễu:** Khán giả Việt trên Shorts/Reels rất dị ứng với kiểu *"nhớ bấm follow ngay đi"* hoặc *"cho mình xin 1 tim"* — dễ gây phản cảm và vuốt bỏ ngay trước khi hết video. CTA nói chỉ nên dài **2–3 giây cuối**, dùng giọng chia sẻ/gợi ý và nêu rõ giá trị người xem nhận được (*"Theo dõi kênh để cùng đọc tiếp những cổ vật thật trong bảo tàng"*).
- **Tránh bẫy tranh luận độc hại (*toxic*) khi đặt câu hỏi mở lịch sử – văn hóa:** Câu hỏi mở ở cuối video **bắt buộc neo vào chi tiết cụ thể trên hiện vật** (ví dụ: chi tiết tạo hình, chất liệu, dấu tích) thay vì phán xét đạo đức nhân vật lịch sử theo chuẩn hiện đại.
- **Bình luận ghim (`AX-9`) làm neo tư liệu:** Với video tiếng Việt, bình luận ghim không chỉ lặp lại câu hỏi mở (`CH-12`) mà cần đính kèm nguồn bảo tàng/sử liệu cô đọng để định hướng thảo luận có căn cứ.
- **Bắt nhịp người xem tắt tiếng ở 3–4 giây cuối (`end-card`, [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)):** Thẻ hồ sơ `end-card` ở cảnh cuối giữ im lặng (không lời đọc, không SFX chuông/tiếng động, chỉ có nhạc nền hạ êm và room tone) cùng dòng mời theo dõi ngắn, dễ đọc lướt bằng mắt ([D-066](../../../Decisions/D-066_amn8-closing-line-follow-only.md)).
