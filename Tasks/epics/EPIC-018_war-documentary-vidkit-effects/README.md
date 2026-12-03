# EPIC-018 — Ba cải tiến vidkit cho phim tài liệu chiến tranh dài (bản đồ nền tối, clip nhỏ ở góc khung, gạch chân và làm nổi bật tài liệu, chớp sáng nhịp pháo)

- **Status:** ✅ Done (2026-11-19)
- **Origin:** [PRO-006](../../proposal/PRO-006.md) — Owner, chat 2026-11-19 khi duyệt storyboard `gulf-of-tonkin-1964`: *"Hình bản đồ đơn giản quá, ko có theme lịch sử chiến tranh, vừa vào video để cái bản đồ thật nhàm chán"* (S01); *"nên chiếu cảnh tàu chạy và cái rada hiện nhỏ ở 1 góc nào đó thôi"* (S07, S23); *"hiệu ứng gạch chân chữ. highlight chổ cần thiết"* (S08, S31); *"OK, mở task đi bạn"*.
- **North star:** [PRO-006](../../proposal/PRO-006.md) và [`tools/vidkit/docs/modules/fx.md`](../../../tools/vidkit/docs/modules/fx.md)
- **Phases:** Charter: skipped — [PRO-006](../../proposal/PRO-006.md) covers it · Discover: skipped — yêu cầu trực tiếp từ vòng duyệt storyboard `gulf-of-tonkin-1964` của owner · De-risk: skipped — mọi giả định kỹ thuật được kiểm bằng task con và khung thử `video-frame`
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** [D-145](../../../Docs/Decisions/D-145_amn13-approve-pro006-war-documentary-vidkit-effects.md)
- **Dependencies:** [EPIC-013](../EPIC-013_vidkit-niche-visual-identity/README.md) (bản sắc hình ảnh ngách), [EPIC-016](../EPIC-016_vidkit-refactor-design-and-speed/README.md) (chiến lược tiêm tại nơi nối dây `standard_layer_registry` và mô hình `SceneModel`)

---

## 1. Decisions already made
1. [D-108](../../../Docs/Decisions/D-108_amn13-maps-borders-and-zoom-in.md) — Quy tắc bản đồ AMN-13: biên giới đất liền nét đứt, phóng 3 cấp, không ghi tên biển nhạy cảm (D-022).
2. [D-112](../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md) — Duyệt bản sắc hồ sơ nhiều nguồn cho AMN-13 (khung nền tối, thẻ nhãn giấy, màu theo loại nguồn).
3. [D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md) — Quy tắc thiết kế `vidkit`: tiêm chiến lược tại nơi nối dây (`standard_layer_registry`), không rẽ nhánh chuỗi trong `fx`, kiểm tra một lượt ở `SceneFileReader`.
4. [D-145](../../../Docs/Decisions/D-145_amn13-approve-pro006-war-documentary-vidkit-effects.md) — Duyệt [PRO-006](../../proposal/PRO-006.md): làm 3 cải tiến cộng mục chớp sáng nhịp pháo tùy chọn theo EPIC-018; mục gạch chân tài liệu thử bằng `loupe-inset`/`detail-grid` trên S08 trước và cài đặt `document-highlight` để đối chiếu trực tiếp.

## 2. Goals — measurable
| Metric | Today (measured 2026-11-19) | When the epic is done |
| :--- | :-: | :-: |
| Kiểu bản đồ nền tối (`map_style: "dark"`) cho `MapPlate` (`map-journey`) | Chỉ có 1 kiểu nền giấy sáng (`T5_map-plate`) | Có 2 chiến lược `PaperMapStyle` và `DarkMapStyle` chọn từ `Theme.map_style`; khung thử S01 nền than, biển đen, bờ biển vàng đồng |
| Lớp clip thu nhỏ ở góc khung (`FootageLayer` `footage-clip` `rect`) | Chỉ chạy toàn khung (`cover` / `contain`) | Khai báo được `rect: [x0, y0, x1, y1]` kèm viền mảnh; khung thử S07 và S23 hiện radar ở góc trên cảnh tàu chạy |
| Gạch chân & tô sáng vùng chữ trên ảnh tài liệu theo lời đọc (`document-highlight`) | Chưa có hiệu ứng nhấn từng dòng/từ trên tài liệu | `DocumentHighlight` (`document-highlight`) bám `Camera`, hỗ trợ `underline` và `highlight` theo mốc `[start, until]`; khung thử S08 và S31 |
| Hiệu ứng chớp sáng theo nhịp pháo đêm (`artillery-flash`, tùy chọn S24) | Chưa có hiệu ứng chớp sáng theo danh sách thời điểm | `ArtilleryFlash` (`artillery-flash`) chớp sáng theo danh sách `bursts`; khung thử S24 |
| Tương thích ngược với dự án & ảnh vàng hiện có | 4 tầng test xanh | 0 điểm ảnh khác biệt khi không khai khóa mới; 4 tầng test và `check_docs.py` xanh |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-018A](completed/EPIC-018A_dark-battlefield-map-style.md) | Bổ sung kiểu bản đồ nền tối (`DarkMapStyle`, `Theme.map_style`) cho `MapPlate` `map-journey` | None | 🟡 | ✅ Done (2026-11-19) |
| [EPIC-018B](completed/EPIC-018B_inset-corner-footage-clip.md) | Hỗ trợ hiển thị lớp clip thu nhỏ ở góc khung (`rect`, `border`) cho `FootageLayer` `footage-clip` | None | 🟡 | ✅ Done (2026-11-19) |
| [EPIC-018C](completed/EPIC-018C_document-highlight-and-underline.md) | Cài đặt hiệu ứng gạch chân và tô sáng vùng chữ trên tài liệu (`DocumentHighlight` `document-highlight`) | None | 🟡 | ✅ Done (2026-11-19) |
| [EPIC-018D](completed/EPIC-018D_artillery-flash-and-shake-overlay.md) | Cài đặt hiệu ứng chớp sáng theo nhịp pháo đêm (`ArtilleryFlash` `artillery-flash` cho S24) | None | 🟢 | ✅ Done (2026-11-19) |
| [EPIC-018E](completed/EPIC-018E_catalog-docs-and-gulf-of-tonkin-trial-frames.md) | Cập nhật danh mục FX, tài liệu `USAGE.md`/`fx.md` và xuất khung thử S01, S07, S08, S23, S24, S31 | EPIC-018A, EPIC-018B, EPIC-018C, EPIC-018D | 🟢 | ✅ Done (2026-11-19) |
| [EPIC-018F](incomplete/EPIC-018F_province-boundaries-on-map-plate.md) | Bản đồ nền tối vẽ được ranh giới tỉnh (Owner yêu cầu khi xem khung bản đồ Short) | EPIC-018A | 🟡 | ⚪ Dropped |
| [EPIC-018G](incomplete/EPIC-018G_map-plate-art-direction.md) | Bản đồ nền tối có phân cấp thị giác (nhãn ba cấp, nền biển, chú giải đường, tick không bị cắt) | EPIC-018A, EPIC-018F | 🟡 | 🟡 In progress |
| [EPIC-018H](incomplete/EPIC-018H_text-card-opacity-and-emphasis.md) | Thẻ chữ `info-card` có độ mờ và nhấn cụm chữ (khung S01, S02 của Short) | EPIC-018A | 🟡 | 🟡 In progress |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Cài đặt 4 cải tiến trong `vidkit` (A, B, C, D) | `Theme.map_style` (`paper`/`dark`), `FootageLayer(..., rect=...)`, `DocumentHighlight` (`document-highlight`), `ArtilleryFlash` (`artillery-flash`) hoạt động với đầy đủ unit + module + contract tests | `python tools/vidkit/run_tests.py` xanh; 0 điểm ảnh khác biệt trên cấu hình mặc định |
| 2. Đồng bộ danh mục, tài liệu & khung thử (E) | Danh mục `fx/README.md`, `modules/fx.md`, `USAGE.md` khớp mã; 6 khung thử (`S01`, `S07`, `S08`, `S23`, `S24`, `S31`) được xuất để owner duyệt | `check_docs.py --full` xanh; owner duyệt các khung thử |

## 5. Out of scope
Các mục của [PRO-005](../../proposal/PRO-005.md); tìm kiếm và tải tệp video tư liệu MP4 từ kho lưu trữ (thuộc [EPIC-012E](../EPIC-012_derisk-vietnam-war-vietnamese-eyes/completed/EPIC-012E_clips-for-gulf-of-tonkin-storyboard.md)); thay đổi kiểu bản đồ giấy mặc định của ngách `AMN-8`.

## Notes (newest first)
- **2026-11-21** — Đã sửa các phát hiện về bố cục, nguồn ảnh, bản đồ và hiệu ứng từ bản dài AMN-13. Còn cần bố trí nguồn và phụ đề trên hai trang S51, rồi xem bản dựng trên điện thoại. [Biên bản và kết quả kiểm](../../../tools/vidkit/docs/reviews/design_epic018.md#bản-sửa-và-kiểm-lại--2026-11-21)
- **2026-11-19** — Hoàn thành toàn bộ 5 task con (`EPIC-018A` đến `EPIC-018E`): `Theme.map_style` & `DarkMapStyle`/`PaperMapStyle`, `FootageLayer` inset `rect`/`border`, `DocumentHighlight` (`document-highlight`) + `HighlightMark`, `ArtilleryFlash` (`artillery-flash`), đồng bộ `fx/README.md`/`USAGE.md`/`modules/fx.md`/`Vocabulary §4`/`amn_fx_demo_specs.py`, bổ sung ảnh vàng `document-highlight`/`artillery-flash`, xuất 7 khung thử thật `1920×1080` tại `theme-trial/PRO006_*.jpg`, và xử lý xong toàn bộ phát hiện từ rà soát độc lập D-070 (`design_epic018.md`).
- **2026-11-19** — Khởi tạo epic từ [PRO-006](../../proposal/PRO-006.md) với 5 task con (`EPIC-018A` đến `EPIC-018E`) viết theo mẫu `TASK_TEMPLATE.md` cho executor thực thi độc lập.
