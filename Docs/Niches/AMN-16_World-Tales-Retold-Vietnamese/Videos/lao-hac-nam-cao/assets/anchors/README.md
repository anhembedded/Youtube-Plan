# Anchor Index — *Lão Hạc* (`AMN-16`, `long/vi`)
<!-- SCHEMA: EPISODE_ANCHORS_V1 -->
<!-- REQUIRED: EPISODE, STYLE_REFS_PATH, CHAR_ANCHORS_DIR, BUDGET_PER_TURN -->

> **Nguồn sự thật duy nhất về ảnh tham chiếu nhân vật/bối cảnh của tập *Lão Hạc* (Nam Cao).** Tổng hợp & đối chiếu đầy đủ từ [`../Neo-nhan-vat.md`](../Neo-nhan-vat.md) (`7` neo gốc ngày `2026-12-22`), [`../../long/vi/LH-NEO-00-TONG-HOP-NHAN-VAT-20261227.md`](../../long/vi/LH-NEO-00-TONG-HOP-NHAN-VAT-20261227.md) (`12/12` vai ngày `2026-12-27`), và [`../../02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md) (manifest Drive + SHA-256).
>
> **Lưu ý lưu trữ hiện tại:** `0` file ảnh nhị phân đang lưu cục bộ trong repo — toàn bộ ảnh gốc nằm trên Google Drive ([gốc Lão Hạc](https://drive.google.com/drive/folders/1ytZA5utvBiqur9OOCjGg-nOgW0ImXabe) · [neo-nhan-vat](https://drive.google.com/drive/folders/1IYAP_U887vFfSX7SyzgPcoaFMytdrkWI) · [neo-boi-canh](https://drive.google.com/drive/folders/1W-1QrkoqDpAu5dLJIlQ98sL0vK-2G-BM)). Khi tải về repo để làm `boards/` `4K` đã cắt solo, mọi file phải **`PNG` lossless `< 50 MiB`** (`D-028`).

## 1. Tách rõ `3` lớp tham chiếu (KHÔNG trộn vai trò)

| Lớp | Đường dẫn chuẩn | Công dụng | Quy tắc dùng (`≤ 4` ảnh ref / lượt) |
| :--- | :--- | :--- | :--- |
| **A. Mỹ thuật kênh (`STYLE REF`)** | [`../../../../Channel/visual-references/README.md`](../../../../Channel/visual-references/README.md) (`BP-06`) | Chỉ khóa **chất sơn dầu Đông Dương, da/tay mịn matte, bảng màu ấm–lạnh & ánh sáng** | **`1` ảnh/lượt** đúng ánh sáng cảnh *(ngoại cảnh nắng → `golden-hanoi-courtyard-daylight`; đêm/mưa → `rainy-hanoi-night-tramway`; nội thất đèn dầu tối → `redlight-interior-male-mood` — **CẤM** copy mặt, áo gile, mũ phớt, đô thị Hà Nội sang làng quê!)* |
| **B. Bố cục / góc máy (`DO/DON'T`)** | [`../../../../Channel/visual-references/README.md`](../../../../Channel/visual-references/README.md) (`BP-05`) | Khóa chiều sâu trục Z, OTS, occlusion, chia sáng–tối | Tùy chọn **`0–1` ảnh/lượt** để chống bố cục sân khấu phẳng (**CẤM** đính mẫu `DON'T`) |
| **C. Anchor tập phim (`IDENTITY / WARDROBE`)** | Thư mục hiện tại (`assets/anchors/`, tải từ Drive) | Chỉ khóa **mặt, tuổi, vóc dáng, tỷ lệ & nhận diện nhân vật** | Tối đa **`2` ảnh/lượt**; ghi rõ **`face identity ONLY — DO NOT copy anchor outfit/hairstyle`** khi trang phục hoặc tạo hình dịp đặc biệt khác neo (vd đám giỗ `SC23`, đám cưới hụt `SC12`, hậu sự `SC85`) |

## 2. Danh mục `12/12` Nhân vật (`LH-NV-01..LH-NV-12` — đối chiếu `LH-NEO-00` & `Neo-nhan-vat`)

| Mã | Nhân vật | File Drive chuẩn (`neo-nhan-vat/`) | Ô / Kích thước | Phạm vi cảnh | Khóa nhận diện, giới tính & tạo hình cấm | Trạng thái duyệt |
| :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| `LH-NV-01` | **Lão Hạc** | `neo-gon-nhan-duoi-chan/01-lao-hac-mo-rong.jpg` | `27` ô (`2560×1980`) | Toàn tập `SC01–SC85` *(ký ức `SC86–SC94`)* | Nam già ~60–65t, gầy khắc khổ, râu thưa bạc, áo nâu bạc sờn; không làm mặt quá trẻ/sạch bóng | **Owner-approved bố cục** (`2026-12-22`) |
| `LH-NV-02` | **Cậu Vàng** | `neo-gon-nhan-duoi-chan/02-cau-vang-mo-rong.jpg` | `20` ô (`2560×1845`) | `SC01–SC50` *(nhắc lại `SC51–SC94`)* | Chó vàng ta lông mượt vừa, tai cụp nhẹ/vểnh khi nghe, gầy dần ở `SC42`; không hoạt hình hóa, không cười há miệng giả | Chờ Owner chốt cuối (`6` hình mới) |
| `LH-NV-03` | **Ông giáo** | `neo-gon-nhan-duoi-chan/03-ong-giao-mo-rong.jpg` | `23` ô (`2560×1952`) | Toàn tập `SC01–SC94` | Nam trí thức nghèo ~30–35t, plain dễ nhớ, không nam thần; áo dài/vải thô nâu hoặc sơ mi trắng ngà sờn | Chờ Owner chốt cuối |
| `LH-NV-04` | **Vợ ông giáo** | `neo-gon-nhan-duoi-chan/04-vo-ong-giao-mo-rong.jpg` | `14` ô (`2560×1200`) | `SC05, 09, 12–13, 16, 21–25, 28–30, 32, 40, 44, 48, 52, 54–55, 63–65, 68, 74, 82, 85, 87–88, 90, 92` | Nữ trung niên ~28–35t, tóc búi gọn thấp hoặc vấn khăn mỏ quạ đen, mặt hiền mệt thực tế; áo cánh nâu sẫm cài cúc vải tết + váy đụp đen | Chờ Owner chốt cuối |
| `LH-NV-05` | **Binh Tư** | `neo-gon-nhan-duoi-chan/05-binh-tu-mo-rong.jpg` | `14` ô (`2560×1580`) | `SC01, 18, 67, 77–81, 83, 86–89` | Nam nông dân ~30–35t, vóc chắc, mặt góc cạnh plain; áo nâu vá sờn, không vẽ mặt phản diện ác quỷ | Chờ Owner chốt cuối |
| `LH-NV-06` | **Con trai Lão Hạc** | `neo-gon-nhan-duoi-chan/06-con-trai-mo-rong.jpg` | `11` ô (`2560×1365`) | Vắng mặt/hồi tưởng `SC04, 11–12, 16, 22–24, 29, 35–36, 39, 42, 53, 70, 73, 88–90` | Nam trẻ ~20–24t, mặt giống nét lão Hạc trẻ hơn, không đặt tên riêng | Chờ Owner chốt cuối |
| `LH-NV-07` | **Hàng xóm / người làng** | `neo-gon-nhan-duoi-chan/07-hang-xom-mo-rong.jpg` | `15` ô (`2560×1720`) | `SC17, 19–20, 33, 35, 53, 70–71, 85` | Quần chúng làng quê Bắc Bộ 1940s, plain, không ai nổi bật lấn tuyến chính | Chờ Owner chốt cuối |
| `LH-NV-08` | **Người bán cá (chợ)** | `LH-NEO-08-nguoi-ban-ca-MAU-DUYET-20261227.jpg` | `10` ô | `SC08, 59` | **NAM** (`chú` — **cấm** gọi `cô` / vẽ nữ!), vui tính lanh lợi | **Owner-approved mẫu** (`2026-12-27`) |
| `LH-NV-09` | **Học trò lớp ông giáo** | `LH-NEO-09-hoc-tro-20261227.jpg` | `10` ô | `SC07, 43, 60, 66, 76, 91` | Trẻ em làng quê ~8–11t (đứa hay hỏi: bé trai), quần áo vải thô cũ vá sạch sẽ | QC trực quan đạt `27/12` — chờ chốt mắt cuối |
| `LH-NV-10` | **Người mua Cậu Vàng** | `LH-NEO-10-nguoi-mua-cau-vang-20261227.jpg` | `10` ô | `SC49, 50` | Nam trung niên lái chó/khách làng bên, dáng bình thường thản nhiên (càng bình thường càng đau) | QC trực quan đạt `27/12` — chờ chốt mắt cuối |
| `LH-NV-11` | **Người gạ mua vườn** | `LH-NEO-11-nguoi-ga-mua-vuon-20261227.jpg` | `10` ô | `SC36, 89` | Nam trung niên mặt riêng, vẻ tính toán bóng bẩy hơn dân thường làng quê | QC trực quan đạt `27/12` — chờ chốt mắt cuối |
| `LH-NV-12` | **Cô gái (người thương con trai)** | `LH-NEO-12-co-gai-hoi-tuong-20261227.jpg` | `10` ô | `SC12` *(hồi tưởng sepia)* | Nữ trẻ nông thôn ~18–20t, mộc mạc kín đáo, chỉ xuất hiện trong hồi tưởng | QC trực quan đạt `27/12` — chờ chốt mắt cuối |

## 3. Vai chỉ nhắc (KHÔNG tạo anchor dư)
- Nhà gái thách cưới (`SC12`): chỉ dùng `LH-NV-12` cho hồi tưởng.
- Chủ thuê / người thuê việc (`SC03, 15, 17, 27`): chỉ nhắc trong lời kể, không vẽ mặt riêng.
- Người đưa thư: không xuất hiện (chỉ thư bặt tin).

## 4. Lệch cần đóng trước khi gen batch `16:9` mới
- **Tạo `boards/` `4K` đã cắt solo cục bộ:** Khi tải `12` sheet từ Drive về máy dựng, cắt solo từng tư thế chính/đạo cụ sạch người lạ vào `assets/anchors/boards/` (`PNG` lossless `< 50 MiB`), không để nguyên sheet nhiều ô kèm chữ nhãn pill khi đính làm `image ref` (dễ làm AI vẽ lẫn chữ/nhiều người vào cảnh).
- **Đồng bộ `25` neo bối cảnh:** Danh sách `neo-boi-canh/raw/01..25` đã khóa SHA-256 ở [`../../02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md) — chỉ dùng tham chiếu kiến trúc/ánh sáng làng Bắc Bộ 1940s, **không** dùng làm ảnh nền dán phẳng vào cảnh mới (`VP-906`).
- **Nhật ký kiểm ảnh:** Khi bắt đầu gen lại `SC01..SC94`, tạo `long/vi/IMAGE_QA_LOG.md` từ `Docs/Documentary-System/common/artifact-templates/IMAGE_QA_LOG.template.md`.

## 5. Tài liệu Prompt Sheet đi kèm
- Prompt tạo mới **`14` bảng anchor** sạch nền (`VP-906` / `BP-06`, đủ `12/12` vai `LH-NV-01..12` + `14` đạo cụ + tạo hình nghi lễ `SC12/23/85`): [`ANCHOR-PROMPTS-LAO-HAC-2026-12-29.md`](ANCHOR-PROMPTS-LAO-HAC-2026-12-29.md).
