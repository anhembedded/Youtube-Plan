# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Dao găm chiến binh Tlingit (`tlingit-warrior-dagger-2026`)
- **Ngách:** AMN-8 — Museum Object Stories (*Hồ sơ thử nghiệm ngoài phạm vi châu Á — xem `DECISIONS.md` `VD-02`*)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn bằng chứng](../../rules/02_EVIDENCE_RULES.md).
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟢 Pass (QG-2)

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Học thuật) | Tác giả & Tên tài liệu / Hồ sơ / Nhân chứng | Năm / Thời kỳ | Lưu trữ cục bộ trong `Docs/Evidence/` | Ghi chú & Độ tin cậy |
| :---: | :--- | :--- | :---: | :--- | :--- |
| [SRC-472](../../Sources.md) | Sơ cấp / Hồ sơ bảo tàng chính thức & ảnh gốc (`CC0`) | Cleveland Museum of Art Open Access API — Bản ghi hiện vật `1916.720` (*Dagger (Gwálaa)*) và hiện vật đối chứng `1916.719` (*Dagger (Gwálaa)*), Gift of J. H. Wade (1916), kèm 4 ảnh độ phân giải in (`2357×3400` đến `2026×3400 px`) | Cuối TK 19 – đầu TK 20 (vào bảo tàng 1916) | [`Docs/Evidence/SRC-472.txt`](../../../../Evidence/SRC-472.txt) & [`assets/images/`](assets/images/) | **Cao (L0):** Dữ liệu giám tuyển chính thức, kích thước, chất liệu, mô tả và 4 file ảnh `CC0` xác thực trực tiếp qua API bảo tàng. |
| [SRC-473](../../Sources.md) | Thứ cấp / Bảo tàng đối chứng & Cơ quan Di sản Bản địa | Tổng hợp hồ sơ bảo tàng & cơ quan di sản Tlingit: (1) Princeton University Art Museum (`PU 5214`, dao *gwálaa* thu thập ở Klukwan, Alaska trước 1894); (2) Sealaska Heritage Institute (`sealaskaheritage.org`: *at.óow*, *crests*, *koo.éex'* / *potlatch*); (3) Hood Museum of Art (Dartmouth) & Denver Art Museum | Cuối TK 19 / Tư liệu đối chiếu 2026 | [`Docs/Evidence/SRC-473.txt`](../../../../Evidence/SRC-473.txt) | **Cao (L1):** Bổ sung tiếng nói thiết chế văn hóa Tlingit (Sealaska Heritage Institute) và hiện vật đối chứng có địa danh Klukwan rõ ràng (`PU 5214`). |
| [SRC-474](../../Sources.md) | Thứ cấp / Tư liệu dân tộc học kinh điển | Lt. George Thornton Emmons (1852–1945), *The Tlingit Indians* (Frederica de Laguna biên tập): vai trò dao găm chiến đấu ở nam giới Tlingit, dao một lưỡi và hai lưỡi, kỹ thuật luyện kim đồng sông Copper sang sắt/giũa thép châu Âu | Cuối TK 19 – đầu TK 20 | [`Docs/Evidence/SRC-474.txt`](../../../../Evidence/SRC-474.txt) | **Trung bình – Cao (L1/gián tiếp):** Ghi chép dân tộc học thực địa nền tảng, được đọc gián tiếp qua tóm tắt trích nguồn đối chứng ngày 2026-11-25; không gán chi tiết riêng của sách lên hiện vật `1916.720` nếu chưa đọc trang gốc. |

---

## 2. Sổ Bằng chứng & Đóng băng Phân loại (Evidence Ledger)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Level Freezing enforced; no later layer may inflate certainty. Source conflict calibration per [RED-01]. -->
- `F-n` (Fact): Dữ kiện vật chất hoặc thông số xác thực trực tiếp từ hồ sơ bảo tàng và ảnh gốc đã kiểm tra.
- `I-n` (Interpretation): Nhận định giám tuyển, học giả hoặc tổ chức di sản bản địa (bắt buộc nêu rõ chủ thể quy gán).
- `H-n` (Hypothesis): Các giả thuyết về ý nghĩa tạo hình cụ thể của từng mẫu vô danh (bắt buộc giữ ngữ khí giả định *có thể / dường như*).
- `U-n` (Unverified / Myth): Chi tiết khuyết trong hồ sơ (tên chủ nhân, gia tộc cụ thể của hai chiếc dao Cleveland) hoặc giai thoại chưa kiểm chứng.

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi | Nguồn chứng thực (`SRC-xx`) | Trích dẫn / Vị trí trang / Tài liệu | Xử lý Bất định & Mâu thuẫn nguồn `[RED-01]` |
| :---: | :---: | :--- | :---: | :--- | :--- |
| `F-01` | Fact | Hiện vật chính là chiếc **Dagger (*Gwálaa*)** mang mã số **`1916.720`** tại **Cleveland Museum of Art**, thuộc văn hóa **Tlingit** (vùng duyên hải Tây Bắc, **Alaska**, Bắc Mỹ bản địa), có niên đại **cuối thế kỷ 19 – đầu thế kỷ 20**. | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1 (`tombstone`, `culture`, `creation_date`) | ✅ Xác thực trực tiếp qua API Open Access của bảo tàng Cleveland. |
| `F-02` | Fact | Chiếc **`1916.720`** làm từ **ngà (*ivory*), sợi (*fiber*), da (*leather*), kim loại (thép — *steel*) và vỏ trai/bào ngư (*shell*)**; kích thước phần tay cầm/tổng thể ghi trong hồ sơ là `3,8 × 4,8 cm`, chiều dài lưỡi thép là **`19,1 cm`** (`7 1/2 in.`). Quan sát ảnh gốc `VA-01` và `VA-01b` cho thấy lưỡi thép có gờ sống giữa ở mặt trước, tay cầm quấn dây tối màu, kèm một quai dây da dài gắn ở phần cán. | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1 (`technique`, `measurements`) & kiểm tra trực tiếp ảnh `VA-01`, `VA-01b` | ✅ Khớp hoàn toàn giữa hồ sơ và hai ảnh độ phân giải in (`2357×3400 px`). Lưu ý kích thước `3,8 × 4,8 cm` là mặt cắt/tổng thể khối chuôi theo ghi nhận `overall` của bảo tàng, tách biệt với chiều dài lưỡi `19,1 cm`. |
| `F-03` | Fact | Hiện vật đối chứng cùng bộ là chiếc **Dagger (*Gwálaa*)** mã số **`1916.719`** (Tlingit, Alaska, cuối thế kỷ 19 – đầu thế kỷ 20), làm từ **kim loại, vỏ trai/bào ngư, da, sợi và ngà hoặc sừng**; phần chuôi tối màu chạm một **đầu người** phía trên có một con **cá** khảm mảnh vỏ bào ngư óng ánh ở mắt, răng và thân cá; lưỡi dài **`21 cm`** (`8 1/4 in.`). | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 2 & kiểm tra trực tiếp ảnh `VA-02`, `VA-02b` | ✅ Khớp trực tiếp với ảnh `VA-02`, `VA-02b`. Chỉ dùng `1916.719` làm đối chứng song hành cho thấy sự đa dạng gia huy (*crest*) trên chuôi dao. |
| `F-04` | Fact | Cả hai chiếc **`1916.720`** và **`1916.719`** đều là quà tặng của **J. H. Wade** cho Cleveland Museum of Art vào năm **1916** (trước mốc Công ước UNESCO 17/11/1970 là 54 năm) và đều mang giấy phép **CC0**. | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1–2 (`creditline`, `accession_number`, `share_license_status`) | ✅ Đạt sạch điều kiện pháp lý `CC0` và mốc nguồn gốc trước 1970 của `CH-6`. |
| `F-05` | Fact | Trong truyền thống Tlingit, dao găm chiến đấu (*gwálaa* / *gwáłaa*) có nguồn gốc luyện kim bản địa từ đồng tự nhiên (vùng sông Copper) và sau thế kỷ 18 sử dụng thêm sắt, giũa thép và thép thương mại châu Âu; nam giới tự do thường mang theo dao bên mình (nhiều chiếc đeo trong bao da trước ngực bằng dây quanh cổ). Một mẫu đối chứng điển hình có xuất xứ địa danh cụ thể là chiếc `PU 5214` (bằng đồng khảm vỏ bào ngư, khắc đầu gấu và quạ non) do Trung úy G. T. Emmons thu thập tại làng **Klukwan, Alaska** trước năm **1894** (nay ở Princeton University Art Museum). | [SRC-473](../../Sources.md), [SRC-474](../../Sources.md) | `SRC-473.txt` mục 1 & `SRC-474.txt` mục 1 | ✅ Độc lập với bảo tàng Cleveland; không gán xuất xứ Klukwan cho hai chiếc dao ở Cleveland (`1916.720`/`719`). |
| `F-06` | Fact | Theo tư liệu của **Sealaska Heritage Institute** (Juneau, Alaska), hình chạm động vật hoặc sinh vật siêu nhiên (như Gấu, Quạ, Cá voi sát thủ, Sói, Cá hồi...) gắn với hệ thống **gia huy (*crest*)** và khái niệm tài sản thiêng của gia tộc (**_at.óow_**); tính hợp pháp của *at.óow* cùng các nghi lễ hòa giải sau xung đột được cộng đồng xác nhận công khai trước sự chứng kiến của phân nhánh đối ứng trong nghi lễ **_koo.éex'_ (*potlatch*)**. | [SRC-473](../../Sources.md) | `SRC-473.txt` mục 2 (`sealaskaheritage.org`) | ✅ Neo thuật ngữ bản địa chuẩn xác từ thiết chế văn hóa của chính người Tlingit. |
| `I-01` | Interpretation | **Giám tuyển Cleveland Museum of Art nhận định:** sau khi người châu Âu du nhập súng đạn, dao găm bản địa vùng duyên hải Tây Bắc đã **chuyển hóa từ vũ khí chiến đấu thành biểu tượng địa vị** (*status symbol*), được đeo trong bao da treo từ cổ xuống trước ngực. | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1–2 (`description`) | 💬 Bắt buộc giữ đúng giọng quy gán (*"Theo hồ sơ bảo tàng Cleveland..."*) và không tự ý mở rộng sang nhận định tâm lý cá nhân. |
| `I-02` | Interpretation | **Tư liệu bảo tàng & học thuật (Sealaska Heritage Institute, Princeton, Emmons) giải thích:** chuôi dao khắc gia huy không chỉ để trang trí, mà biểu thị **huyết thống, địa vị gia tộc và quyền sở hữu thiêng (*at.óow*)**; trong bối cảnh không còn giao tranh cận chiến bằng dao, các vũ khí có gia huy trở thành vật phẩm nghi lễ trưng bày tại các kỳ *potlatch* (*koo.éex'*). | [SRC-473](../../Sources.md), [SRC-474](../../Sources.md) | `SRC-473.txt` mục 2 & `SRC-474.txt` mục 1 | 💬 Quy gán rõ cho nghiên cứu bảo tàng và cơ quan di sản Tlingit; giải thích rõ *potlatch* là nghi lễ xác nhận danh phận và hòa giải cộng đồng. |
| `H-01` | Hypothesis | Về tạo hình cụ thể trên hai chiếc dao của Cleveland (cả hai đều khuyết tên nghệ nhân và gia tộc gốc): (a) bảo tàng nêu **`1916.720`** *có thể* nằm trong nhóm dao chuyển sang biểu tượng địa vị thời súng đạn, với phần chuôi khắc **đầu một con gấu đè lên hình người nằm ngửa** (*"a bear’s head over a supine human"*); (b) trên **`1916.719`**, con cá khắc trên đầu người *có thể* là **cá hồi** (*"perhaps a salmon"*). | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1–2 (`"That may be the case..."`, `"perhaps a salmon"`) | ⚖️ **Level Freezing (`[RED-01]`):** Giữ nguyên từ ngữ giả định (*"có thể là..."*) như bản ghi gốc, tuyệt đối không khẳng định chắc chắn đó là cá hồi hay tự bịa tên gia tộc chủ nhân. |
| `U-01` | Myth | Hồ sơ Cleveland không ghi lại tên người thợ rèn, tên chiến binh sở hữu, trận đánh hay gia tộc cụ thể nào đã đeo `1916.720` và `1916.719` trước khi J. H. Wade tặng cho bảo tàng năm 1916. | [SRC-472](../../Sources.md) | `SRC-472.txt` mục 1–2 (trường tác giả/lai lịch trước 1916 trống) | 📖 **Tuân thủ `CH-13` & `CH-16`:** Nếu nhắc tới chủ nhân ban đầu, phải nói rõ lịch sử không lưu lại tên người đeo chiếc dao này, không hư cấu tên nhân vật. |

---

## 3. Rà soát Bản quyền & Phân loại Thị giác 7 Nhóm (T1–T7) `[RED-04]`

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Mã VA | Tên tư liệu / Hình ảnh / Đồ họa | Phân loại thị giác | Nguồn cung cấp & Tệp cục bộ | Giấy phép & Quyền sử dụng | Trạng thái (`Tier B` / `Tier C`) | Ghi chú thẩm quyền |
| :---: | :--- | :---: | :--- | :--- | :---: | :--- |
| `VA-01` | Ảnh chính diện **Dao găm chiến binh Tlingit (`1916.720`)** — thấy rõ gờ sống giữa lưỡi thép, dây da, chuôi ngà đầu gấu & người nằm ngửa khảm vỏ bào ngư (`2357 × 3400 px`) | `[T1-ARCHIVE]` | Cleveland Museum of Art ([`SRC-472`](../../Sources.md)) · [`assets/images/VA-01_tlingit_dagger_1916_720.jpg`](assets/images/VA-01_tlingit_dagger_1916_720.jpg) | `CC0 1.0` (Open Access) | 🟢 Tự do sử dụng (`Tier B`) | Đã tải bản `print` `4,06 MiB` (< 50 MiB, `D-028`), phù hợp cắt khung dọc 9:16 lẫn phóng cận chuôi ngà. |
| `VA-01b` | Ảnh mặt sau **Dao găm chiến binh Tlingit (`1916.720`)** — thấy mặt lưng phẳng của lưỡi thép, dây da vắt ngang và mặt đối diện của đầu gấu khảm bào ngư (`2358 × 3400 px`) | `[T1-ARCHIVE]` | Cleveland Museum of Art ([`SRC-472`](../../Sources.md)) · [`assets/images/VA-01b_tlingit_dagger_1916_720_alt.jpg`](assets/images/VA-01b_tlingit_dagger_1916_720_alt.jpg) | `CC0 1.0` (Open Access) | 🟢 Tự do sử dụng (`Tier B`) | Đã tải `4,05 MiB`, cho phép quay góc đổi mặt vật thật (`AX-3`). |
| `VA-02` | Ảnh đối chứng **Dao găm Tlingit (`1916.719`)** — chuôi sừng/ngà tối màu chạm mặt người và con cá khảm vỏ bào ngư (`2190 × 3400 px`) | `[T2-ILLUSTRATIVE]` | Cleveland Museum of Art ([`SRC-472`](../../Sources.md)) · [`assets/images/VA-02_tlingit_dagger_1916_719.jpg`](assets/images/VA-02_tlingit_dagger_1916_719.jpg) | `CC0 1.0` (Open Access) | 🟢 Tự do sử dụng (`Tier B`) | Đã tải `3,95 MiB`; khi hiện trên màn hình phải gắn nhãn phân biệt `"Đối chứng: Tlingit Dagger (1916.719) · Cleveland Museum of Art"` (`CH-6`, `CH-9`). |
| `VA-02b` | Ảnh mặt đối diện **Dao găm Tlingit (`1916.719`)** — thấy rõ mảnh vỏ bào ngư ánh xanh trên vây/thân cá và mắt, răng mặt người (`2026 × 3400 px`) | `[T2-ILLUSTRATIVE]` | Cleveland Museum of Art ([`SRC-472`](../../Sources.md)) · [`assets/images/VA-02b_tlingit_dagger_1916_719_alt.jpg`](assets/images/VA-02b_tlingit_dagger_1916_719_alt.jpg) | `CC0 1.0` (Open Access) | 🟢 Tự do sử dụng (`Tier B`) | Đã tải `3,61 MiB`, dùng cho cảnh cận chi tiết khảm vỏ bào ngư. |
| `VA-03` | Bản đồ địa lý miền công cộng vùng **duyên hải Đông Nam Alaska** & Thẻ hồ sơ bảo tàng cuối video (`FX-21`) | `[T4-EXPLANATORY]` | Đồ họa tự dựng bằng `vidkit` từ dữ liệu Natural Earth (`D-022`) và hồ sơ `F-01`..`F-04` | Bản quyền nội bộ kênh (`Original graphic` / `Map: Natural Earth`) | 🟢 Tự do sử dụng (`Tier B`) | Tuân thủ `D-022`, `CH-9`, `CH-15` ([D-121](../../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)). |

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [x] `[QG2-CRIT-1]` 100% of core factual claims classified into exactly one of `F-n`, `I-n`, `H-n`, `U-n` (`F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`).
- [x] `[QG2-CRIT-2]` Every `F-n` cites a specific `SRC-xx` (`SRC-472`, `SRC-473`, `SRC-474`) with document identifier and checkable excerpt saved in `Docs/Evidence/`.
- [x] `[QG2-CRIT-3]` No `I-n`, `H-n` or `U-n` is inflated into an `F-n` fact (Level Freezing enforced: mục đích chuyển sang biểu tượng địa vị giữ ở `I-01`, giả thuyết nhận diện con cá là cá hồi giữ ở `H-01`, khuyết tên chủ nhân giữ ở `U-01`).
- [x] `[QG2-CRIT-4]` Source conflicts and historical uncertainties are recorded without arbitrary selection `[RED-01]` (tách bạch giữa phạm vi bảo tàng Cleveland không ghi tên chủ nhân với thông tin bối cảnh chung từ Princeton/Sealaska/Emmons).
- [x] `[QG2-CRIT-5]` Visual assets (`VA-01`, `VA-01b`, `VA-02`, `VA-02b`, `VA-03`) mapped to `T1`/`T2`/`T4`; 100% verified `CC0` (`Tier B`), `0` `Tier C` items, `0` `T7` synthetic fakes `[RED-04]`.
- [x] `[QG2-CRIT-6]` Toàn bộ 4 ảnh `print` độ phân giải cao (`3,61–4,06 MiB`) và 3 tệp bản lưu nguồn (`SRC-472.txt`, `SRC-473.txt`, `SRC-474.txt`) đã có sẵn trong repo để kiểm trực tiếp.
