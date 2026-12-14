# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Hồ sơ Định mức Nghiên cứu (`ACTIVE_RESEARCH_PROFILE`):** `DUAL-SPLIT` (`LONG-FIT` `~4–5 phút` + `1` Short `~25–35s` trích thử; `Research Budget <= 0.5 giờ`)
- **Quản lý phiên bản & Hợp đồng Bàn giao Tầng 1 (`Versioning & Upstream Sync`):**
  - `ARTIFACT_VERSION:` `1.0` · `UPSTREAM_VERSIONS:` `01_EDITORIAL_DIRECTION v1.0` · `LAST_VALIDATED:` `2026-12-03`
  - `PACKAGING_STATUS:` `PACKAGING-EVIDENCE-COMPATIBLE` · `QG1_CONDITIONS_RESOLVED:` `Partial — từ điển EN-EN CK-01..CK-05 đã xác minh (5/5); Freesound CC0 là đầu mối từng cân nhắc. Bản v2.37 dùng âm thanh dự án; còn thiếu chứng từ VA-763 và danh mục stem ENV06-B trước HG-2`
  - `LEVEL_REVISION_LOG:` `Không có`
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟡 CONDITIONAL PASS <!-- ENUM: "🟡 Draft", "PASS", "CONDITIONAL PASS", "REVISE", "HOLD", "PIVOT", "REJECT" -->

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Pre_SRC, Source_Type, Author_Title, Year_Era, Archive_Status, Local_Path, Independence_Reliability_Critique -->

| Mã nguồn | Ánh xạ `PRE-SRC` | Loại nguồn | Tác giả & Tên tài liệu / Hồ sơ | Năm / Thời kỳ | Trạng thái lưu trữ (`Archive Status`) & Đường dẫn | Độc lập nguồn, Độ tin cậy & Phê bình nguồn sơ cấp |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| `SRC-553` | `PRE-SRC-01` | Thiết kế nội bộ | AMN-15, *[Learning-Coverage-Matrix-MVP20.md](../../Research/Learning-Coverage-Matrix-MVP20.md)* | `2026-12-02` | `VERIFIED FOR CLAIM` — tài liệu nội bộ kho | Cao về phạm vi chương trình `L1` (`CK-01..CK-05`); là bản quy hoạch nội bộ, không phải chứng cứ ngôn ngữ học |
| `SRC-554` | `PRE-SRC-02` | Kiểm thử nội bộ | AMN-15, *[S1_voice-and-linguistic-qa.md](../../Research/S1_voice-and-linguistic-qa.md)* | `2026-12-02` | `VERIFIED FOR CLAIM` — tài liệu nội bộ kho | Xác nhận owner nghe đạt giọng `Jessica + Mark` Khối B; chưa kiểm `A38` trên người học thật |
| `SRC-555` | `PRE-SRC-03` | Benchmark kỹ thuật | AMN-15, *[S2_cvls-coffee-spill-spike.md](../../Research/S2_cvls-coffee-spill-spike.md)* | `2026-12-03` | `VERIFIED FOR CLAIM` — tài liệu nội bộ kho | Đo thật `45.57 ms/khung` CPU (`1080p`), `~0.98 giờ / 15s` trên `vidkit.comic` |
| `SRC-556` | — | Từ điển chuẩn (Thứ cấp tham chiếu) | Cambridge University Press, *Cambridge Dictionary* (`take a rain check`, `play it by ear`, `come up / something came up`, `end up`, `chill`) | `2026-12-03` | `PERMALINK LOCKED` — `dictionary.cambridge.org` (tra trực tiếp `2026-12-03`) | Rất cao & độc lập hoàn toàn với `SRC-553..003`; xác minh nghĩa chuẩn, collocation và sắc thái trang trọng/thân mật |
| `SRC-557` | — | Kho âm thanh mở | Freesound.org, *Bộ lọc giấy phép CC0 (Creative Commons 0)* cho `coffee shop ambience`, `rain thunder`, `footsteps`, `phone notification` | `2026-12-03` | `DISCOVERED` — `freesound.org` (đầu mối của kế hoạch ban đầu; chưa ghi nhận dùng trong v2.37) | Chỉ là đầu mối tìm kiếm (`DISCOVERED`); từng tệp SFX tải về phải ghi URL + tác giả + xác nhận nhãn `CC0` mới được tính `🟢 CLEARED` |

---

## 2. Sổ Bằng chứng, Khả năng Chứng minh & Đóng băng Phân loại (Evidence Ledger — `RULE-02-FREEZING`)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi (chỉ ghi sự thật, không mớm lời thoại) | Loại mệnh đề · Trạng thái chứng minh · Ranh giới phạm vi · Giới hạn nguồn | Nguồn (`SRC-xx`) | Nhãn gán nguồn văn nói (`Spoken Alias`, `≤ 5 từ`) | Xử lý Bất định, Phê bình & Mâu thuẫn `[RED-01]` |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| `F-01` | Fact | `Take a rain check` là thành ngữ dùng để từ chối lời mời hiện tại một cách lịch sự kèm mong muốn nhận lời vào dịp khác (ví dụ: *"can I take a rain check on that cup of coffee?"*). | `Lexical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** Giao tiếp thân mật–bán trang trọng · **Giới hạn:** Không dùng cho hủy hợp đồng/văn bản chính thức | `SRC-556` | *Cambridge Dictionary* | ✅ Xác minh trực tiếp; cần kèm visual gợi ý hẹn lại để tránh hiểu nhầm từ chối thẳng |
| `F-02` | Fact | `Play it by ear` nghĩa là quyết định cách xử lý tùy theo diễn biến thực tế thay vì chốt kế hoạch cứng từ trước. | `Lexical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** Lên kế hoạch linh hoạt · **Giới hạn:** Không mang nghĩa chơi nhạc | `SRC-556` | *Cambridge Dictionary* | ✅ Xác minh trực tiếp |
| `F-03` | Fact | `Something came up` (từ *come up*) diễn tả một vấn đề, công việc hoặc sự kiện bất ngờ xuất hiện khiến người nói phải đổi hoặc hủy kế hoạch phút chót. | `Lexical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** Lý do khách quan bất ngờ · **Giới hạn:** *Come up* còn nghĩa B2 khác (nêu chủ đề/cơ hội), không trộn vào tập này | `SRC-556` | *Cambridge Dictionary* | ✅ Giữ đúng 1 nghĩa tình huống hủy hẹn trong `L1` |
| `F-04` | Fact | `End up` diễn tả việc cuối cùng rơi vào một tình huống hoặc địa điểm sau chuỗi sự kiện, thường ngoài dự tính ban đầu (`end up + -ing / in / as`). | `Lexical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** Kết quả sau chuỗi việc · **Giới hạn:** Tập trung mẫu `end up + V-ing` | `SRC-556` | *Cambridge Dictionary* | ✅ Xác minh trực tiếp các mẫu collocation |
| `F-05` | Fact | `Chill` (tính từ thân mật) mô tả trạng thái/bầu không khí thư giãn, thoải mái, không căng thẳng (*"a very chilled mood"*). | `Lexical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** Văn nói thân mật · **Giới hạn:** Tách biệt với nghĩa động từ *"làm lạnh"* | `SRC-556` | *Cambridge Dictionary* | ✅ Xác minh trực tiếp |
| `F-06` | Fact (`Stat`) | Khung hình `1080p` của `vidkit.comic` đạt tốc độ render thuần CPU `45.57 ms/khung` (`72` khung mẫu trong `3.281s`) và tổng `~0.98 giờ` cho `15s` `Spike S-2`. | `Technical Metric` · `DIRECTLY ENTAILED` · **Quant Scope:** `72` khung `1920×1080` / `3.281s` · máy Windows CPU · **Giới hạn:** Chưa đo trên tập `4` phút đầy đủ | `SRC-555` | *Spike S-2 benchmark* | ✅ Dùng để lập ngân sách `Master Frame` hợp lý ở Layer 3 |
| `I-01` | Interpretation | Chuỗi `Something came up` → `take a rain check` → `play it by ear` kết hợp ngữ điệu ấm áp giúp dời hẹn mà không tạo cảm giác né tránh hay căng thẳng. | `Pragmatic Interpretation` · `DIRECTLY ENTAILED` · **Phạm vi:** Quan hệ bạn bè/đồng nghiệp thân | `SRC-553`, `SRC-556` | *ngữ dụng giao tiếp* | 💬 Ràng buộc cảnh phải thể hiện thái độ chân thành + hẹn lại thật |
| `U-01` | Gap | Hiệu quả hiểu trực tiếp `A38` của người học `A2→B1` trên tập `4–5 phút` `No Vietnamese Narration` chưa có số đo thực nghiệm từ người học thật. | `Gap` · `GAP` · **Giới hạn:** Mới qua đánh giá thiết kế nội bộ | `SRC-553`, `SRC-554` | *chưa test người học* | 📖 Giữ nguyên trạng thái chưa kiểm chứng cho tới `EPIC-038C` |

### 2.1. Nguyên liệu Kể chuyện Thích ứng theo Ngách (`RULE-02-STORYTELLING-FUEL`)

<!-- REQUIRED: STORYTELLING_FUEL_TABLE -->
| Mã neo | Nhóm nguyên liệu ưu tiên | Nội dung nguyên bản / Cơ chế / Tương phản | Bối cảnh & Lập trường nguồn | Mã mệnh đề & Nguồn | Tiềm năng gợi mở cho Tầng 3–5 |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `SF-01` | `Pragmatic Contrast` | Đối lập giữa `Something came up` (sự cố bất ngờ lúc `17:55`) và `play it by ear` / `pretty chill` (sáng thứ Bảy thư giãn tại café) | `N/A — cấu trúc ngữ dụng` | `F-02`, `F-03`, `F-05` (`SRC-556`) | Tạo 2 nhịp cảm xúc đối lập giữa tối thứ Sáu gấp gáp và sáng thứ Bảy êm dịu |
| `SF-02` | `Misconception / Counter-Cue` | Bẫy hiểu nhầm *"take a rain check"* = *"xem thời tiết"* hoặc *"từ chối luôn"* nếu thiếu hình ảnh hẹn lại cụ thể | `SRC-556` (nghĩa bóng hẹn dịp khác) | `F-01`, `I-01` (`SRC-556`) | Gợi ý trực quan lịch/tin nhắn dời sang sáng thứ Bảy để `A2` hiểu ngay |

---

## 3. Rà soát Bản quyền (5 Trạng thái), Vai trò Thị giác (`T1–T8`) & Độ phủ Định dạng (`RULE-02-VISUAL-CLASSES`)

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
| Mã `VA-nn` | Tên tư liệu / Hình ảnh / Âm thanh | Lớp (`T1–T8`) | Vai trò bằng chứng · Biến đổi · Giới hạn hiển thị | Nguồn & Giấy phép | Trạng thái Quyền | Độ sẵn sàng Kỹ thuật |
| :---: | :--- | :---: | :--- | :--- | :---: | :--- |
| `VA-01` | Bộ `Character Bundles` (`gemma/`, `cap/`, `ref_plates`) | `[T5-RECONSTRUCTION]` | `Contextual` · `Synthesized` (`Zodiac Urban Pop`, `BP-20`) · `0%` trẻ em (`R-47`) | Tự tạo `100%` (`C1`, `D-207`) | `🟢 CLEARED` | `Sẵn sàng (6/6 bundles)` |
| `VA-02` | Bối cảnh & Master Frames gốc của Pilot 01 (`MF-01..MF-11`, `MF-01B`, `MF-04B`, `MF-05A` trong `assets/images/`) | `[T5-RECONSTRUCTION]` | `Explanatory` · `Synthesized` · `1024×576` nâng tỷ lệ `1920×1080` tách lớp `2.5D` | Tự tạo `100%` (`C1`, Owner gen) | `🟢 CLEARED` | `Đã lưu đủ 100% MF-01..11` |
| `VA-03` | Giọng thoại `Jessica` (`Gemma`) & `Mark` (`Cap`) bản Long (`VO-L01..L04`, `31` clip thoại tách lượt trong `assets/audio/`) | `[T4-EXPLANATORY]` | `Direct Proof` (phát âm & sắc thái `CH-6`, `83.98s` tổng thoại thực đo) · ElevenLabs | Tài khoản dự án (`D-006`, `"Narration: AI voice"`) | `🟢 CLEARED` | `Đã lưu đủ bản Long 4-Phase (chờ Short 9:16 sau)` |
| `VA-04` | Bộ `7/7` Foley SFX (`assets/audio/sfx/`) + `2` bản nhạc acoustic `BGM-01` & `AUD-END` (`assets/audio/music/`) + `SFX-25` phòng tĩnh (`Docs/Resources/Audio/SFX/`) | `[T6-CONTEMPORARY]` | `Contextual` (môi trường & nhạc nền sitcom sạch `0%` bản quyền thứ ba) | Owner tự tạo bằng ElevenLabs (`D-039`, `D-100`) + kho dự án `CC0` | `🟢 CLEARED` | `SFX 7/7 + BGM-01 + AUD-END đã lưu đủ` |

- **Kết luận Độ phủ Thị giác (`Visual Storytelling Coverage`):**
  - *Tổng quan tư liệu sạch (`🟢 CLEARED`):* Toàn bộ **`VA-01..04`** cho bản **Long 16:9 (`4` Phases: `MF-01..MF-11`, `VO-L01..L04`, `SFX-01..07`, `BGM-01`, `AUD-END`)** đều đã **`🟢 CLEARED`** với tệp vật lý lưu tại kho (`0` tài sản bên thứ ba chưa xác minh). Chỉ còn phần thoại `Short 9:16` ở bước tiếp theo.
  - *Đánh giá độ phủ:* `SUFFICIENT WITH T4-T5 VISUAL LANGUAGE` (bản Long 16:9 đủ điều kiện `Assembly Test` và tiến tới `QG-7 PASS` / `HG-2`).

---

## 4. Rà soát Khớp nối & Phán quyết Cổng QG-2 (Evaluation Matrix — Multi-Status Gate)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [x] `[QG2-CRIT-1]` (`[RULE-02-EVIDENCE]`, `[RULE-02-FREEZING]`): `100%` mệnh đề (`F-01..F-06`, `I-01`, `U-01`) đã phân hạng `F/I/H/U` kèm giới hạn nguồn và `Quant Scope` cho `F-06`.
- [x] `[QG2-CRIT-2]` (`[RULE-02-UNCERTAINTY]`, `[RULE-02-MULTI-SOURCE-BALANCE]`): Tách rõ nguồn độc lập `SRC-556` (*Cambridge Dictionary*) khỏi tài liệu nội bộ `SRC-553..003`; ghi rõ khoảng trống `U-01` (`A38`).
- [x] `[QG2-CRIT-3]` (`[RULE-02-LOCAL-STORE]`): `SRC-553..004` đã xác minh trực tiếp; `SRC-557` (`Freesound CC0`) ghi đúng trạng thái `DISCOVERED`, không giả mạo `VERIFIED`.
- [x] `[QG2-CRIT-4]` (`[RULE-02-STORYTELLING-FUEL]`): Đã gắn `Spoken Alias` (`≤ 5 từ`) cho `I-01` và điền Sub-table 2.1 (`SF-01`, `SF-02`).
- [ ] `[QG2-CRIT-5]` (`[RULE-02-RIGHTS-GATE]`, `[RULE-02-VISUAL-CLASSES]`): VA-04 trong bảng §3 đánh giá bộ Long 4-Phase. Với v2.37, [kiểm kê âm thanh](long/06b_AUDIO_DESIGN.md#11-đối-chiếu-âm-thanh-v237) đã khóa nguồn các loop và take mới; VA-763 và các stem ENV06-B còn mở.
- [x] `[QG2-CRIT-6]` (`[RULE-02-REVERSE-SYNC]`, `[RULE-02-SEPARATION]`): Ánh xạ đủ `PRE-SRC-01..03 -> SRC-553..003`; `PACKAGING-EVIDENCE-COMPATIBLE`; không viết lời thoại/shot list ở Layer 2.
- [x] `[QG2-CRIT-7]` (`Niche-Specific Handoff Binding`): Đã đáp ứng `QA-1` (`S-1` tra từ điển Anh–Anh `CK-01..CK-05`).

### Phán quyết Cổng `QG-2` (`QG-2` Gate Verdict & Condition Register)
- **Trạng thái cổng `QG-2`:** `CONDITIONAL PASS`
- **Điều kiện còn mở *(không chặn Layer 3 Blueprint `HG-1`, nhưng CẤM qua `HG-2` khi chưa đóng)*:**
  - *Hạng mục chưa đóng cho v2.37:* Xác nhận nguồn và quyền dùng VA-763, truy danh mục stem ENV06-B hoặc thay bằng âm thanh đã kiểm rồi phúc kiểm bản xuất. [Đối chiếu](long/06b_AUDIO_DESIGN.md#11-đối-chiếu-âm-thanh-v237). `SRC-557` giữ lịch sử đầu mối nguồn.

## Phúc kiểm nguồn bản duyệt v2.39

S04 thay nguyên vùng nhạc VA-763 bằng mix tái xuất từ VP-032 có BGM-01. Hai vùng âm thanh nhúng ENV06-B dùng BGM-01 và VA-321 theo recipe. [Hồ sơ thay thế và giới hạn kiểm](owner-review/qg7-audio-revision/README.md#bản-duyệt-v239--2026-12-14). Quyền dùng VA-763 trong các bản lịch sử và xác minh nguồn toàn bản v2.39 vẫn là các mục mở trong [ERR-L01](long/07_REVIEW_REPORT.md).

## Đối chiếu nguồn theo SHA v2.41

Hook, nền café/chợ, hai vùng thay S04/gallery, các take kiểm và phần lớn chuỗi VA-837 đã có đối chiếu waveform hoặc recipe tới bản xuất. Vùng đầu mix thừa kế còn thiếu xác nhận từng lớp ở mốc 00:19,1, 00:20,1 và 00:52,6, cùng Replay. [Đối chiếu và giới hạn](owner-review/qg7-audio-revision/v241-audio-and-craft-audit.md).
