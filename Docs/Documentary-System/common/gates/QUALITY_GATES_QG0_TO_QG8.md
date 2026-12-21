# Quy chuẩn 9 Cổng Kiểm Định Chất Lượng (Quality Gates QG-0 đến QG-8)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)) và các chuẩn mực Tầng 0A của ngách đang sản xuất.

---

## 1. Nguyên tắc Vận hành Cổng & Cơ chế Đánh giá

**Áp dụng theo *Genre Profile* (`Docs/Documentary-System/README.md §1.1` — chống mỏ neo tên gọi):** `Documentary-System/` là tên di sản kỹ thuật từ `D-141`/`EPIC-017`, không mặc định giọng phim tài liệu lịch sử cho mọi ngách. Ngách **Documentary / History** (`AMN-13` EN, `AMN-8`) chạy đủ `QG-0..QG-8`; ngách **Story / Comic / Learning** (`AMN-15`, `AMN-16`, `AMN-13` VI comic) giản lược kiểm toán sử học dày; ngách **Lean Commentary / Podcast / Comic** (`AMN-17`, ngách nhẹ) dùng luồng gọn theo `rules/` và `Workflow/` riêng của ngách; ngách/lớp hình **Video AI / Generative Visuals** (`AMN-16` comic + Video AI, ngách AI mới) bổ sung kiểm tra đồng nhất nhân vật, prompt sheet, gắn nhãn AI và QC chuyển động ở `QG-6..QG-8` (nếu cổng không áp dụng thì ghi `N/A`, vẫn giữ nguyên các cổng `Tier C` của Hiến pháp). Khi khác biệt với mặc định `common/`, **`rules/` của ngách và các quyết định Owner luôn thắng trong khung `.agents/rules/constitution.md`**.

**Ràng buộc riêng AMN-15:** kèm bằng chứng theo [tiêu chí The Corner Stories](../../../Niches/AMN-15_English-Learning-System/rules/01_EDITORIAL_RULES.md#tiêu-chí-theo-cổng) khi duyệt QG-1, QG-4, QG-5, QG-6, QG-7 và QG-8.

| Trạng thái | Biểu tượng | Điều kiện xác lập | Quyền hạn & Hành động |
| :--- | :---: | :--- | :--- |
| **PASS** | 🟢 | Đạt 100% tiêu chí bắt buộc (`[MUST]`). Không còn lỗi Critical hoặc Major. | Được phép bàn giao hồ sơ sang tầng kế tiếp. |
| **CONDITIONAL PASS** *(Tầng 1–2)* | 🟡 | Nền tảng biên tập hoặc hồ sơ bằng chứng cơ bản vững nhưng còn điều kiện kiểm chứng cụ thể, khoanh vùng rõ (`QG-1` → `QG-2` hoặc mục phi-cốt lõi/tài sản thay thế ở `QG-2` → `QG-3`). | Chỉ cho phép tiến bước trong phạm vi điều kiện đã ghi rõ (`chưa giải quyết`, `tầng chịu trách nhiệm`, `bằng chứng cần thu`, `tiêu chí đạt`, `hành động nếu không đạt`). **Cấm chuyển sang Tầng 3 khi điều kiện `QG-1` bắt buộc chưa đóng, và cấm vượt qua `HG-1` / sản xuất với mệnh đề lõi chưa chứng minh hoặc tài sản `🔴` đang dùng chưa xử lý.** |
| **REVISE** | 🟡 | Cơ sở nền tảng vững nhưng có điểm yếu hoặc lỗi cần chỉnh sửa trực tiếp tại tầng hiện tại. | Chỉnh sửa tại tầng hiện tại và đánh giá lại trước khi chuyển cổng. |
| **HOLD** | ⏸️ | Thiếu đầu vào bắt buộc, thiếu bằng chứng sơ bộ then chốt, hoặc phát sinh xung đột quy tắc cần Owner phân xử. | Tạm dừng luồng; ghi rõ hạng mục chặn hoặc lập Decision Record (`[PREC-02]`). |
| **PIVOT** | 🔄 | Góc tiếp cận hoặc định dạng ban đầu không đứng vững trước bằng chứng/khả thi thị giác, cần đổi hướng. | Quay lại lựa chọn `Narrative Engine`, góc kể hoặc `Format Fit` khác ở Tầng 1. |
| **BLOCKED / REJECT** | 🔴 | Vi phạm lằn ranh đỏ ngách, thiếu bằng chứng xác thực, hổng cấu trúc, bị Owner từ chối (`BLOCKED`), hoặc đề tài không khả thi ở `QG-1` (`REJECT`). | Đình chỉ công việc, kích hoạt Backtrack về tầng gốc (`BLOCKED`), hoặc loại đề tài và ghi sổ `DECISIONS.md` (`REJECT`). |

### 1.1. Ba Cổng Cứng của Người Phụ trách (Human Gates - HG)
Nhằm bảo vệ thời gian của Owner và bảo đảm chất lượng tác phẩm, có 3 cổng phê duyệt trực tiếp:
1. 🔴 **HG-1 (tại Cổng QG-3):** Owner duyệt Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi bắt đầu Tầng 4.
2. 🔴 **HG-2 (sau Cổng QG-7):** Owner duyệt **Gói Tiền kỳ hoàn chỉnh** (Kịch bản, Storyboard, Kế hoạch âm thanh và Bản đọc thử nháp `audio_dry_run`).
   - **Quy tắc D-053:** Owner chỉ duyệt `HG-2` **sau khi Hội đồng phản biện 5 vai ở Tầng 7 (`QG-7`) đã thẩm tra và ký PASS**. Cấm trình nộp sản phẩm chưa qua phản biện độc lập.
3. 🔴 **HG-3 (tại Cổng QG-8):** Owner nghiệm thu bản dựng video hoàn chỉnh (`.mkv`) trên thiết bị di động thật và duyệt gói xuất bản trước khi công chiếu.

### 1.2. Cơ chế Quay lui (Backtrack Matrix) & Quy tắc Hủy Hiệu lực (Reset Rule)
- Khi phát hiện lỗ hổng ở tầng sau, cấm tự ý vá víu cục bộ; bắt buộc quay lui về tầng chịu trách nhiệm gốc:

| Lỗ hổng phát hiện | Tầng cần quay lui | Cổng đích | Hành động bắt buộc |
| :--- | :---: | :---: | :--- |
| Thiếu dữ kiện / nguồn không độc lập / nghi ngờ ngụy tạo | Tầng 2 *(Profile 1)* / cạnh kịch bản *(Profile 3)* | `QG-2` *(Profile 1)* / `N/A` *(Profile 3)* | Profile 1: cập nhật Sổ bằng chứng & tải vào `Evidence/`. Profile 3 (`AMN-17`): ghi chú nguồn/quyền ngay cạnh kịch bản hoặc `Sources.md` theo `Workflow/Social-Commentary.md`. |
| Xung đột góc nhìn biên tập / cơ chế dẫn chuyện hoặc bằng chứng phản chứng làm đổi hướng | Tầng 1 | `QG-1` | Định nghĩa lại câu hỏi trọng tâm, `Narrative Engine`, `Packaging` và ranh giới In/Out Scope. |
| Vỡ cảm xúc / hỏng nhịp / thừa beat | Tầng 4 hoặc 3 | `QG-4` / `QG-3` | Tái cấu trúc Sequence Map hoặc thiết kế lại Blueprint. |
| Thoại lê thê / lệch nhịp hình ảnh / suy diễn tâm lý | Tầng 5 | `QG-5` | Nén từ ngữ, rà soát lại căn cứ tư liệu của cảm xúc. |
| Lỗi phân cảnh / tư liệu vi phạm bản quyền / sai tỷ lệ | Tầng 6 | `QG-6` | Đổi phương án thị giác, thay thế ảnh hoặc chỉnh Spec mới. |

- **Quy tắc Reset Trạng thái:** Khi phải quay lui vì đổi câu hỏi, engine, mệnh đề cốt lõi, định dạng, phạm vi, lời hứa packaging, hướng sáng tạo hoặc payoff trọng yếu đã duyệt, mở lại cổng gốc và các cổng bị tác động theo `REVALIDATION_SCOPE`. Chỉnh nhịp nhỏ đúng ý đồ và chỉnh marketing giữ nguyên lời hứa không mở lại HG-1.
- **Chính sách Chuyển đổi & Tương thích Ngược (`Migration Policy`, [D-161](../../../../Docs/Decisions/D-161_layer1-editorial-direction-upgrade-and-system-sync.md), [D-233](../../../../Docs/Decisions/D-233_audience-first-packaging-system-standard.md)):** Thay đổi cấu trúc biểu mẫu (`schema/template`) hoặc chuẩn `Audience-First Packaging` **không đồng nghĩa** với hủy hiệu lực nội dung (`content invalidation`) hay sửa đè hàng loạt các tập đã khóa `HG-1..3` / đã xuất bản. Không tự động đánh dấu `STALE` các video cũ chỉ vì biểu mẫu có thêm trường phiên bản/siêu dữ liệu hoặc tách bề mặt đóng gói:
  - *`Topic Pool`:* áp dụng quy trình mới ngay từ đầu.
  - *Đang ở Tầng 1–2:* ưu tiên chuyển sang quy trình mới.
  - *Đang ở Tầng 3–5:* đánh giá tác động thực tế trước khi chuyển.
  - *Đang ở Tầng 6–8:* giữ nguyên bản khóa trừ khi cần sửa lỗi thực tế về bằng chứng, bản quyền, độ chính xác, hoặc Owner phê duyệt đề xuất thử `Publish-Pack` mới tại `HG-3` mà không sửa đổi phần cắt/lời đã khóa.
  - *Đã xuất bản:* không tự động chuyển đổi hàng loạt; chỉ đối chiếu dữ liệu mới trong `Results.md`.

---

## 2. Danh mục Chi tiết 9 Cổng Kiểm Định

### Cổng QG-0: Thẩm định Đề tài & Bản sắc Ngách (Topic & Niche Fit)
- **Tầng sở hữu:** Tầng 0 (Hiến pháp & Luật Ngách).
- **Hồ sơ đầu vào:** Đề tài trong `topic-pool/Topic-Pool.md` hoặc đề xuất mới.
- **Hồ sơ đầu ra:** Bản ghi đề tài được chấp thuận trong kế hoạch sản xuất.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG0-CRIT-1]` | Đề tài thuộc phạm vi được phép của ngách (`[SCOPE-MAIN]` / `[SCOPE-PRE]`). | Trích dẫn phạm vi hoặc mốc thời gian sự kiện. | [ ] | Loại bỏ đề tài hoặc ghi rõ nhãn tiền đề. |
| `[QG0-CRIT-2]` | Tồn tại nguồn tư liệu sơ cấp/thứ cấp khả thi có thể tiếp cận được. | Tối thiểu 2 nguồn lưu trữ, kỹ thuật hoặc công trình uy tín. | [ ] | Chuyển về danh sách chờ nghiên cứu thêm. |
| `[QG0-CRIT-3]` | Có câu hỏi trung tâm đáng khám phá và cơ chế dẫn chuyện tự nhiên (`Narrative Engine` hoặc cơ chế rõ ràng, không ép nghịch lý). | Tóm tắt câu hỏi trọng tâm và giá trị người xem trong 1–2 câu. | [ ] | Bác bỏ đề tài nếu chỉ là tóm tắt tiểu sử/tin tức rời rạc. |

---

### Cổng QG-1: Định hướng Biên tập (Editorial Direction)
- **Tầng sở hữu:** Tầng 1 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** Đề tài đã qua `QG-0` + Tài liệu khảo sát sơ bộ.
- **Hồ sơ đầu ra:** `01_EDITORIAL_DIRECTION.md` (theo mẫu chuẩn).

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_01](../workflows/P1_editorial-and-evidence/WORKFLOW_01_EDITORIAL_DIRECTION.md), mã `[QG1-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-2: Sổ Bằng chứng & Hồ sơ Nguồn (Evidence Ledger & Dossier)
- **Tầng sở hữu:** Tầng 2 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` đã `PASS` hoặc `CONDITIONAL PASS` tại `QG-1`.
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md` và thư mục `Evidence/` của ngách.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_02](../workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md), mã `[QG2-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-3: Bản Thiết kế Đạo diễn (Director Blueprint) — 🔴 HUMAN GATE 1
- **Tầng sở hữu:** Tầng 3 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` (QG-1, mọi điều kiện bắt buộc đã đóng), `02_SOURCE_DOSSIER.md` (QG-2, chỉ dùng phạm vi được phép) và quy tắc Tầng 0 của ngách.
- **Hồ sơ đầu ra:** `03_DIRECTOR_BLUEPRINT.md`.
- **Trước khi duyệt:** Khi tiêu chí 1–7 đã đạt, ghi `🟡 Chờ Owner duyệt (HG-1)` và để tiêu chí 8 chờ quyết định. Chỉ ghi QG-3 PASS và mở Tầng 4 sau khi có chấp thuận của Owner cho đúng phiên bản.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_03](../workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md), mã `[QG3-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-4: Cấu trúc Chuyện kể (Story Architecture)
- **Tầng sở hữu:** Tầng 4 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `03_DIRECTOR_BLUEPRINT.md` có `HG-1` cho đúng phiên bản, cùng phạm vi được phép của Tầng 1–2.
- **Hồ sơ đầu ra:** `04_STORY_ARCHITECTURE.md`. Chỉ `PASS` mở Tầng 5 trong phạm vi được phép. Ghi `REVISE`, `HOLD` hoặc `BLOCKED` nếu còn vấn đề tương ứng. Điều chỉnh nhịp nhỏ kiểm lại phần bị ảnh hưởng. Đổi trọng yếu ý đồ mở lại `HG-1` theo `REVALIDATION_SCOPE`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_04](../workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md), mã `[QG4-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-5: Kịch bản Hoàn chỉnh & Chuẩn bị Thu âm (Script & Voice)
- **Tầng sở hữu:** Tầng 5 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `04_STORY_ARCHITECTURE.md` đã PASS `QG-4`.
- **Hồ sơ đầu ra:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_05](../workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md), mã `[QG5-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

## 2b. Hệ thống Chất lượng Xuyên tầng — *Experience First, `7` Trục `A–G` & `4` Cấp Phạm vi* (`Owner directive 2026-12-20`)

> ***"Technical compliance is necessary, but audience experience determines creative quality."***

Mọi cổng kiểm duyệt (`QG-1..QG-8`) đánh giá độc lập qua **`7` trục `A–G`** (**không** dùng điểm kỹ thuật cao để bù cho lỗ hổng trải nghiệm hay trung thực; không dồn toàn bộ kiểm tra nghệ thuật xuống Tầng 8):
- **`A.` Technical Quality** (schema, asset, sync script/storyboard/audio/timeline, quyền & kỹ thuật).
- **`B.` Editorial Integrity** (phân biệt `fact / interpretation / hypothesis / analogy / reconstruction / archival evidence`, đúng ngữ cảnh, license & disclosure).
- **`C.` Audience Comprehension** (*Knowledge Gap Audit*, tải nhận thức `Cognitive Load`, phụ đề cho accessibility — **không** xóa phụ đề máy móc theo *redundancy*).
- **`D.` Entertainment & Experience** (tò mò, cảm xúc, khoảng lặng có chủ đích vs. *dead air*, giá trị ngoài thông tin).
- **`E.` Creative Originality** (dùng linh hoạt [`GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md`](../guides/GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md), tránh lặp khuôn/template).
- **`F.` Narrator & Channel Identity** (persona riêng của từng kênh, *không* sao chép `AMN-13` sang `AMN-8`, `AMN-14`, `AMN-15` hay ngách tương lai).
- **`G.` Integrated Audiovisual Quality** (nhìn & nghe thật, `4` lớp âm, `J-cut/L-cut`, chữ đọc tốt trên điện thoại).

- **Phân bổ trách nhiệm nghệ thuật sớm theo từng tầng:**
  - **Tầng 1 (`QG-1`):** trải nghiệm, *Search vs. Browse*, lời hứa với khán giả & *Knowledge Gap Audit*.
  - **Tầng 3 (`QG-3`):** ý đồ đạo diễn, hành trình cảm xúc, *audio design sơ bộ* & cơ hội `Silent Storytelling`.
  - **Tầng 4 (`QG-4`):** nhịp chương (`Chapter-Level Engagement & Closure`), khám phá, cao trào & bản đồ khoảng lặng không lời.
  - **Tầng 5 (`QG-5`):** văn nói, cá tính narrator, hài tự nhiên, biểu cảm (`Performance-First`), giả định kiến thức & cầu nối văn hóa.
  - **Tầng 6 (`QG-6`):** chống slideshow, diễn tiến hình ảnh, `silence map`, *emotional sound design*, *music direction* & **cơ hội `0–2` CTA tùy chọn** (*Early Soft CTA* + *Closing CTA*, không phải quota, không ngắt cảm xúc/câu hỏi treo, tùy chỉnh theo từng ngách).
  - **Tầng 7 (`QG-7`):** phản biện độc lập 5 vai dưới góc nhìn khán giả (chủ động phản biện cả brief lẫn giải pháp sáng tạo).
  - **Tầng 8 (`QG-8`):** nghiệm thu trải nghiệm trên video & audio thực tế (tách rõ *Verified / Provisional / Pending Validation / Failed*).

### 2b.1. Phân tách `4` Cấp Phạm vi Rule (*không trùng lặp, không đồng hóa ngách*)
- **Global Principles (Toàn Project / `VidKit`):** `QUALITY_GATES_QG0_TO_QG8.md`, [`GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md`](../guides/GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md), `WORKFLOW_04`, `WORKFLOW_05`, `WORKFLOW_06`, và khung `Track A/B` + `16` câu hỏi trải nghiệm + `9` câu hỏi chương + `6` câu hỏi Toolkit + `15` review pass (phần đặc thù `AMN-8` trong file tham chiếu bảo tàng chỉ áp dụng cho `AMN-8`).
- **Niche-Specific Creative Direction:** `Docs/Niches/<niche>/rules/` (`01_EDITORIAL_RULES.md`, `02_EVIDENCE_RULES.md`, `03_STYLE_GUIDE.md` — giữ bản sắc riêng từng ngách).
- **Channel Identity:** persona, văn hóa, giọng đọc, ngôn ngữ và lời hứa riêng của từng kênh (khai báo tại hồ sơ kênh/tập của ngách đó, không hardcode trong file `common/`).
- **Episode-Specific Direction:** giải pháp sáng tạo, dữ kiện, giọng đọc, `silence cues`, âm nhạc và asset riêng của từng video (`Docs/Niches/<niche>/Videos/<slug>/`).

### 2b.2. Vòng lặp Học sau Xuất bản (*Post-Publish Learning Loop*)
- Đọc kết hợp: `CTR`, `retention`, `AVD`, `watch time`, `traffic sources`, `new vs. returning viewers`, `subscriber conversion`, bình luận, đoạn xem lại/bỏ qua và độ khớp `title/thumbnail ↔ nội dung`.
- **Không** tối ưu đơn lẻ một chỉ số; **không** mặc định *retention spike* là thành công (kiểm xem người xem có tua lại vì **chưa hiểu** không).
- Khi A/B test, kiểm soát biến và tránh kết luận vội từ mẫu nhỏ; chỉ nâng bài học lên cấp **Global** khi đã chứng minh phù hợp nhiều ngách/kênh.

### 2b.3. Preserve Entertainment Value & Anti-Overcorrection (*Global Review Rule*)
> ***"Review is not eliminating every risk by eliminating every trace of personality. Review makes the work better while staying truthful and distinct."***

1. **Phân biệt `5` lớp phát ngôn** (không áp văn phong học thuật cho cả 5):
   - **`FACT`:** dữ kiện, con số, niên đại, trích dẫn — bắt buộc trung thực theo nguồn.
   - **`INTERPRETATION`:** góc nhìn/giải thích ý nghĩa từ dữ kiện — rõ là diễn giải, không ngụy tạo thành sự kiện.
   - **`OPINION`:** nhận xét, chính kiến và cá tính riêng của narrator (trung lập ≠ vô cảm).
   - **`RHETORICAL DEVICE`:** ẩn dụ, ví von, understatement, hài quan sát, callback — được phép sống động, không biến thành tuyên bố lịch sử sai.
   - **`ARTISTIC EXPRESSION`:** hình ảnh, âm thanh, nhịp điệu, khoảng lặng, bố cục.
2. **Evidence Behind the Story:** Hồ sơ hậu trường (`02_SOURCE_DOSSIER.md`, mục nguồn cuối `05_SCRIPT.md`, source cards) giữ đầy đủ provenance, bất đồng nguồn và uncertainty. **Lời thoại (`VO`) chỉ nêu giới hạn chứng cứ khi bỏ qua sẽ khiến khán giả hiểu sai bản chất câu chuyện** — không lặp disclaimer, không ngắt mạch khám phá để đọc phương pháp nghiên cứu, không tự biện hộ liên tục.
3. **Minimum Necessary Correction (`5` bước trước khi sửa bất kỳ đoạn nào):** *(1)* xác định lỗi thật sự → *(2)* gọi tên giá trị sáng tạo của bản gốc → *(3)* chọn phương án sửa ít tổn thất nhất → *(4)* so sánh trải nghiệm Before/After → *(5)* kiểm dây chuyền hình/âm/timeline liên quan. Không viết lại đoạn hay chỉ vì reviewer thích cách diễn đạt khác.
4. **Creative Regression Review (bắt buộc sau mỗi revision):** kiểm lại 6 câu hỏi: *(a)* bản mới có thú vị hơn không? *(b)* có làm mất chi tiết đáng nhớ hoặc phá hỏng câu đùa/callback không? *(c)* có làm yếu hook, reveal hoặc payoff không? *(d)* có làm narrator mất cá tính hoặc biến văn nói thành văn học thuật không? *(e)* có giải thích quá mức thay vì để khán giả tự khám phá không? *(f)* có sửa một lỗi nhỏ nhưng tạo lỗi trải nghiệm mới không? Nếu có *creative regression*, sửa lại thay vì cắt mặc định.
5. **Humor & Persona Protection:** Không xóa câu đùa chỉ vì nó không thêm dữ kiện học thuật. Giữ deadpan, understatement, relatable analogy, callback đúng persona của từng ngách; không giải thích punchline, không ép số lượng câu đùa, tuyệt đối không gây cười từ nạn nhân hoặc bi kịch.
6. **Ví dụ thực tế (`McNamara v1.7 → v1.8`, `AMN-13`):**
   - *Before (`v1.7`, overcorrected):* Lặp nhiều caveat ngân sách/chứng cứ và lời bình đạo đức trong VO (`2,919` từ, `~20:05`), làm nặng đoạn payoff và kết.
   - *After (`v1.8`, entertainment-first):* Giữ phạm vi dự toán bằng một cụm ngắn (*"initial price estimate"* / *"broader proposal"*), đẩy chi tiết nguồn và bất đồng năm `1971/1973` vào `§3` & source card (`2,619` từ, `~18:01`), gieo/trả callback `pinball → scoreboard`, `museum label → "What would you call it?"`, `bedroom noise → ending`. *(Trạng thái: `Pending Validation` — còn chờ take thật `Michael Tran` & cold listen `1x`.)*

---

### Cổng QG-6: Phân cảnh Hình & Âm (Storyboard & Audio Design)
- **Tầng sở hữu:** Tầng 6 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `05_SCRIPT.md` đã PASS `QG-5`.
- **Hồ sơ đầu ra:** `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_06](../workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md), mã `[QG6-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-7: Kiểm duyệt Phản biện 5 Vai (5-Role Review) $\rightarrow$ 🔴 HUMAN GATE 2
- **Tầng sở hữu:** Tầng 7 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Toàn bộ Gói Tiền kỳ (Kịch bản Tầng 5, Storyboard Tầng 6, File đọc thử nháp `05b`).
- **Hồ sơ đầu ra:** `07_REVIEW_REPORT.md`.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_07](../workflows/P3_production-and-qc/WORKFLOW_07_EDITORIAL_REVIEW.md), mã `[QG7-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

### Cổng QG-8: Kiểm định Bản dựng Cuối & Xuất bản (Final QC) — 🔴 HUMAN GATE 3
- **Tầng sở hữu:** Tầng 8 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Video hoàn chỉnh (`produce/final_render.mkv`) + `Publish-Pack.md`.
- **Hồ sơ đầu ra:** `08_FINAL_QC.md` và gói phát hành sẵn sàng công chiếu.

- **Tiêu chí kiểm:** bảng ACCEPTANCE của [WORKFLOW_08](../workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md), mã `[QG8-CRIT-k]`. Đó là nguồn duy nhất; file này không lặp lại các tiêu chí để hai nơi không thể mâu thuẫn nhau.

---

## 3. Ma trận Tổng hợp Cổng, Trách nhiệm & Điểm Dừng Cứng

| Cổng | Tên cổng kiểm định | Quy trình | Trách nhiệm chính | Cổng cứng Owner | Hành vi bắt buộc khi BLOCKED |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | Tầng 0 | Biên tập viên / Niche Lead | — | Loại bỏ đề tài khỏi danh mục sản xuất. |
| **QG-1** | Định hướng Biên tập | Quy trình 1 | Biên tập viên chính | — | Giữ `REVISE` / `HOLD` / `PIVOT` / `REJECT`; nếu `CONDITIONAL PASS`, cấm vào Tầng 3 khi điều kiện chưa đóng. |
| **QG-2** | Sổ Bằng chứng & Hồ sơ Nguồn | Quy trình 1 | Chuyên viên Nghiên cứu | — | Hỗ trợ `PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT`: xử lý lỗi entailment/định lượng/bản quyền trong Tầng 2, giữ `HOLD` khi chờ truy cập/Owner, hoặc trình `Editorial Lead` / Owner quyết `PIVOT`/`REJECT` nếu chạm tiêu chí phản chứng. |
| **QG-3** | Bản Thiết kế Đạo diễn | Quy trình 2 | Giám đốc Sáng tạo / Đạo diễn | 🔴 **HG-1** | Làm lại thiết kế cảm xúc và nhịp thở; cấm viết thoại khi chưa duyệt. |
| **QG-4** | Cấu trúc Chuyện kể | Quy trình 2 | Nhà biên kịch / Cấu trúc | — | Tái cấu trúc lại nhịp và thứ tự chuyển động tâm lý của Beat Sheet. |
| **QG-5** | Kịch bản Hoàn chỉnh | Quy trình 2 | Biên kịch thoại / Giọng đọc | — | Sửa lời theo nguyên nhân, giữ nội dung có căn cứ và ý đồ kể. Theo WORKFLOW_05 để ghi các phần đo và nghe được phép bàn giao. |
| **QG-6** | Phân cảnh Hình & Âm | Quy trình 2 | Đạo diễn Hình ảnh & Âm thanh | — | Điều chỉnh storyboard; loại bỏ ảnh sai quy chuẩn Visual Integrity. |
| **QG-7** | Phản biện Độc lập 5 Vai | Quy trình 3 | Hội đồng Phản biện (5 vai) | 🔴 **HG-2 (sau QG-7)** | Backtrack về đúng tầng gốc; chỉ trình Owner duyệt HG-2 khi QG-7 PASS. |
| **QG-8** | Kiểm định Bản dựng Cuối | Quy trình 3 | Quản đốc Kỹ thuật & QA | 🔴 **HG-3** | Render lại bản khắc phục lỗi; cấm phát hành công khai nếu thiếu lệnh duyệt. |
