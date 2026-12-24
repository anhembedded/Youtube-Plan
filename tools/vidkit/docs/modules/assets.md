# vidkit — Thiết kế mô-đun `assets`

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009Q; chưa qua rà soát độc lập (D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** [CONTRACTS](../CONTRACTS.md).

## At a glance
- **Việc của mô-đun:** mọi thứ chạm vào tệp tài nguyên: tìm font (`FileFontSource`), nạp ảnh với màu nền (`ImageStore`), và đọc kiểm sổ tài sản của một kịch bản (`MarkdownAssetRegister`).
- **Không làm:** quyết định giấy phép nào chấp nhận được (người kiểm quyết); tải tài nguyên từ mạng; xử lý ảnh (cắt, đổi cỡ) cho cảnh (`core` lấy mẫu).
- **Phụ thuộc:** `core` (`FontSource`, `Picture`, `VidkitError`), `niche` (nhập `ImageSource` để cài đặt, D-072), thư viện chuẩn và Pillow. Chỉ `project` nhập `assets`.
- **Yêu cầu phục vụ:** VK-18, VK-19, VK-20, VK-42; D-076.
- **Giới hạn:** `ImageStore` đọc tệp theo yêu cầu. Bộ dựng timeline giữ ảnh trong bộ đệm riêng của [project](project.md). Sổ tài sản chỉ đọc Markdown và kiểm có ghi giấy phép.
- **Xong khi:** mọi hợp đồng có test bốn tầng; sổ tài sản của video 07 đọc và kiểm sạch (đã có).
- **Chờ:** rà soát độc lập chung của nhóm Q; owner xem ở EPIC-009L.
- **Tiếp theo:** nối kiểm sổ tài sản vào `project` (EPIC-009U).

## 1. Trách nhiệm và ranh giới
| Thuộc `assets` | Không thuộc `assets`, nhận bởi |
| :--- | :--- |
| Tìm font theo họ và độ đậm trong thư mục do bên gọi cho | Chọn họ font: hồ sơ ngách (`niche`) |
| Nạp ảnh, màu nền là trung bình bốn góc, từ chối tệp vượt trần do bên gọi đặt | Giá trị của trần (kênh dùng 50 MiB, D-028): `project` |
| Đọc bảng sổ tài sản, kiểm tệp, ID, nguồn, giấy phép | Cách đặt tên mục, tiêu đề, từ "bỏ", loại giấy phép không cần tệp: tham số của bên gọi |

## 2. Sơ đồ
```mermaid
classDiagram
  class FontSource { <<abstract, core>> load(size, bold) }
  class RoleFontSource { <<abstract, core>> load_role(role, size) }
  class ImageSource { <<abstract, niche>> load(path) }
  class AssetRegister { <<abstract>> read(script) check(records, root) }
  FontSource <|-- RoleFontSource
  RoleFontSource <|-- FileFontSource
  ImageSource <|-- ImageStore
  AssetRegister <|-- MarkdownAssetRegister
  MarkdownAssetRegister ..> AssetRecord
  MarkdownAssetRegister ..> AssetIssue
```

```mermaid
flowchart LR
  S["script.md: bảng dưới tiêu đề sổ tài sản"] --> R["read: AssetRecord (ID, tệp, nguồn, giấy phép, bỏ)"]
  R --> C["check(records, root)"]
  F["tệp trong thư mục video"] --> C
  C --> I["AssetIssue theo ID: thiếu tệp, tên không bắt đầu bằng ID, thiếu nguồn, thiếu giấy phép"]
```

## 3. Hợp đồng công khai
| Tên | Ký hiệu | Hợp đồng | Lỗi |
| :--- | :--- | :--- | :--- |
| `FileFontSource(family, roots, folder, fonts, niche_dir)` | `load(size, bold)`, `load_role(role, size)` | tìm font theo vai trò (`sans`, `sans_bold`, `serif`, `serif_semibold`, `serif_italic`, `display`) trong `niche_dir` hoặc `folder` (mặc định `Docs/Resources/Fonts`) dưới từng gốc; từ thư mục làm việc nào cũng thấy (VK-18, VK-68, D-174); đệm phông theo (vai trò, cỡ) trong thể hiện, nên một tệp `.ttf` chỉ đọc một lần mỗi cỡ (EPIC-014A, D-116) | `FontNotFound` nêu mọi đường dẫn đã thử |
| `CachedNaturalEarthSource(cache_dir=None, search_dirs=())` (`MapSource`, VK-72, VK-89) | `features(dataset)` | nạp tập hợp GeoJSON bản đồ: ưu tiên đọc tệp `.geojson` cục bộ trong `search_dirs` (ví dụ thư mục dự án và `tools/vidkit/cache/natural_earth/`) hoặc đường dẫn tệp hợp lệ mà không cần mạng (`VK-89`), sau đó mới đọc/tải về `cache_dir` từ Natural Earth | `VidkitError` nếu không đọc hoặc tải được |
| `ImageStore(max_bytes=None)` | `load(path)`, `size(path)` | `load` giải mã ảnh RGBA và đo màu nền. `size` lấy kích thước qua Pillow mà không giải mã pixel. Hai đường dùng cùng giới hạn dung lượng tệp (D-076) | `AssetError` (không có tệp, không đọc được), `ImageTooLarge` |
| `AssetRecord` | `id`, `files`, `source`, `licence`, `dropped` | giá trị bất biến, `files` là đường dẫn viết trong ô | — |
| `AssetIssue` | `id`, `message`, `file` | một vấn đề, nêu mã tài sản | — |
| `AssetRegister` (cổng) | `read(script)`, `check(records, root)` | `read` trả các hàng theo thứ tự; `check` trả mọi vấn đề, hàng "bỏ" không bao giờ là vấn đề | `AssetError` khi không có sổ |
| `MarkdownAssetRegister(heading, id_pattern, dropped, no_file_licences)` | như trên | bảng dưới tiêu đề khớp `heading`: cột 1 mã, cột 2 tài sản và tệp trong dấu nháy ngược, cột 3 nguồn, cột 4 giấy phép; hàng nào có ô đầu giống mã đều được đọc (không viết thường hay in đậm làm mất; hàng dưới 4 ô là `AssetError` nêu dòng; tiêu đề phụ và khối mã không kết thúc sổ); hàng bị bỏ khi ô tài sản **bắt đầu bằng** từ đánh dấu; một hàng cần **ít nhất một tệp có tên bắt đầu bằng mã tại ranh giới** (VA-1 không khớp VA-10_x.jpg), tệp đó phải có trên đĩa (tệp khác trong hàng, như mã dựng bản đồ, là tham chiếu, không kiểm); hàng có giấy phép thuộc `no_file_licences` (làm trong dự án) không cần tệp; nguồn hay giấy phép trống hoặc "—" là vấn đề; mã trùng và tệp ngoài thư mục video là vấn đề | `AssetError` |

## 4. Phụ thuộc
Nhập `core` (`FontSource`, `Picture`, `VidkitError`), `niche` (`ImageSource`), Pillow, thư viện chuẩn. Cả ba bộ cài đặt nhận tham số qua hàm khởi tạo; không đọc biến môi trường. Thư mục font là bố cục của repo, là tham số `folder`.

## 5. Hành vi chính
1. **Sổ tài sản (VK-20).** Quy tắc tài liệu của dự án: mỗi tài sản có mã `VA-nn`, tên tệp bắt đầu bằng mã, nguồn và giấy phép được ghi. `MarkdownAssetRegister` kiểm máy móc đúng các điều đó; sổ viết thành bảng hoặc thành mục con (`### VA-nn — tên` cùng ba dòng `- **Tệp:**`, `- **Nguồn:**`, `- **Giấy phép:**`, tham số `labels`), trộn hai kiểu được; mọi từ riêng của ngách (tiêu đề, mẫu mã, từ "bỏ", giấy phép tự làm) là tham số (D-076).
2. **Tệp tham chiếu.** Một hàng có thể nhắc tệp không phải tài sản (ví dụ tệp sinh bản đồ); chỉ tệp có tên bắt đầu bằng mã được coi là tài sản.
3. **Phát hiện lúc thử thật:** lần đầu chạy trên sổ của video 07, kiểm "mọi tệp trong hàng phải bắt đầu bằng mã" báo sai ở VA-03 (tệp sinh bản đồ); đổi thành "ít nhất một tệp bắt đầu bằng mã".

## 6. Lỗi
`FontNotFound`, `AssetError`, `ImageTooLarge` (đều là `VidkitError` nêu tệp và cách sửa).

## 7. Kế hoạch test
| Tầng | Ca kiểm | Yêu cầu |
| :--- | :--- | :--- |
| Module | `test_reads_only_the_register_table_with_files_sources_and_dropped_rows`, `test_missing_files_wrong_names_and_missing_licences_are_reported_by_asset`, `test_a_script_without_a_register_is_an_asset_error_with_a_fix`, `test_the_words_of_a_niche_are_parameters` (đã có) | VK-20, D-076 |
| Module | các ca font và ảnh của skeleton (`test_assets.py`: tìm font từ thư mục lạ, thiếu font nêu đường dẫn, ảnh vượt trần, ảnh hỏng, màu nền) (đã có) | VK-18, VK-19, VK-42 |
| Integration | `test_the_asset_register_of_video_07_has_no_problems` (tệp thật) (đã có) | VK-20 |
| Regression | `test_regression_font_found_from_other_working_directory` (đã có) | VK-18, VK-48 |

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng | Test |
| :--- | :--- | :--- |
| VK-18 | `FileFontSource` | `test_regression_font_found_from_other_working_directory` |
| VK-68 | `RoleFontSource`, `FileFontSource` | `test_font_roles.py` (unit và module: 5 vai trò, nạp tệp, bộ thử tiếng Việt) |
| VK-19 | `ImageStore` | `test_image_over_the_cap_rejected_with_file_in_error` (vế "giữ ảnh đã nạp": chưa làm) |
| VK-20 | `AssetRegister` | các ca ở mục 7 |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay | Đích trong `assets` | Giữ, tránh |
| :--- | :--- | :--- |
| `FONTS`, `BOLD()`, `REG()` trong `render_lib.py` | `FileFontSource` | tìm theo vị trí mã, không theo thư mục làm việc (lỗi Windows) |
| `Image.open` rải rác, `MAX_BYTES` | `ImageStore` | trần là tham số của bên gọi |
| `.github/scripts/editor_brief.py --check` (kiểm sổ trong tài liệu) | `MarkdownAssetRegister` kiểm cùng điều ở mã | hai nơi kiểm cùng luật: về sau cần một nơi (ghi ở mục 10) |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| `editor_brief.py` và `MarkdownAssetRegister` kiểm cùng một luật ở hai nơi | EPIC-009U | gộp về một |
| Giữ ảnh đã nạp trong một lần dựng (VK-19 vế sau) | EPIC-009R | đo xem có cần |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Agent mới, cùng loại mô hình; 38 đột biến | Xem nhật ký của `qa.md` mục 11 (cùng một lượt): năm lỗi của sổ tài sản (bỏ sót hàng, va chạm tiền tố, từ bỏ, giấy phép, dấu cách) đã sửa kèm test | Một lượt; owner xem ở EPIC-009L |

## 12. Tách nền hiện vật (VK-93, [D-177](../../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md))
- Cổng (`contracts/matting.py`): `AlphaPredictor.alpha(image) -> L`, `ForegroundEstimator.foreground(image, alpha) -> RGB`, `ArtifactMatter.cut(image, CutoutSettings) -> Cutout`, `CutoutSheet.write(rows, out, background)`.
- Cài đặt: `StandardArtifactMatter` (chỉ Pillow), `RembgAlphaPredictor`, `PymattingForegroundEstimator` (hai adapter nhập muộn), `PillowCutoutSheet`.
- Bất biến: đầu ra cùng khổ hoặc là phần cắt của ảnh gốc; mặt nạ `>= 250` chốt thành 255 và `<= 5` thành 0 (`CutoutSettings.opaque_from`, `clear_to`); mọi pixel `alpha == 255` trùng `RGB` gốc, sai thì `AssetError`. Ảnh xám ra PNG xám có kênh alpha (`LA`), giữ hồ sơ màu.
- Lỗi: thiếu gói hay model là `MattingUnavailable` (dừng cả lần chạy); mặt nạ rỗng, ảnh hơn 8 bit mỗi kênh, CMYK hay trong suốt, hay model lỗi trên một ảnh là `AssetError` (ghi vào báo cáo, chạy tiếp).
- CLI: `video-cutout <ảnh hoặc thư mục>... --out T [--model] [--erode] [--no-defringe] [--crop-margin] [--contact-sheet] [--background] [--force]`; không đầu ra nào được trùng ảnh đầu vào.
- Tầng test: đơn vị và mô-đun có; chưa có test tích hợp hay hồi quy chạy model thật (đo tay, ghi ở EPIC-024).
- Test: `tests/unit/assets/test_artifact_matter.py`, `tests/module/project/test_video_cutout.py`, đối tượng giả `tests/fakes/matting.py`.

```mermaid
classDiagram
    ArtifactMatter <|-- StandardArtifactMatter
    AlphaPredictor <|-- RembgAlphaPredictor
    ForegroundEstimator <|-- PymattingForegroundEstimator
    CutoutSheet <|-- PillowCutoutSheet
    StandardArtifactMatter --> AlphaPredictor
    StandardArtifactMatter --> ForegroundEstimator
    ArtifactMatter ..> Cutout : returns
    Cutout --> CutoutReport
    StandardCutoutCommand --> ArtifactMatter
    StandardCutoutCommand --> CutoutSheet
```
