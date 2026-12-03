# EPIC-013 — Bản sắc hình ảnh riêng của từng ngách trong bộ công cụ dựng video (vidkit)

- **Status:** 🟡 In progress
- **Origin:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004). Dịch: lập epic, để phiên khác viết mã, trợ lý quay lại video của AMN-8.
- **North star:** [PRO-003](../../proposal/PRO-003.md) mục 4 (AMN-8, bản sắc "nhãn bảo tàng") và [PRO-004](../../proposal/PRO-004.md) mục 4 (AMN-13, bản sắc "nơi họ đứng: hồ sơ nhiều nguồn"); epic chỉ lập kế hoạch và theo dõi
- **Phases:** Charter: skipped — PRO-003, PRO-004 và D-111, D-112 cho phạm vi và bản sắc · Discover: skipped — hình mẫu đã làm ở hai đề xuất · De-risk: skipped — không có giả định tốn kém; rủi ro mã chặn bằng ảnh vàng và mặc định cũ
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-111](../../../Docs/Decisions/D-111_amn8-approve-pro003-option-b-serif.md), [D-112](../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md); mã theo [D-067, D-069](../../../.agents/rules/vidkit-code-rules.md) và [D-077](../../../Docs/Decisions/D-077_vidkit-niche-packs.md)
- **Dependencies:** EPIC-009 (bộ công cụ); task F cần bản đồ do bộ công cụ vẽ (EPIC-009W, D-083 phần C)

---

## 1. Decisions already made
1. Phương án B của PRO-003: khối `theme` trong gói ngách cộng đợt việc ở bộ công cụ ([D-111](../../../Docs/Decisions/D-111_amn8-approve-pro003-option-b-serif.md)).
2. Thêm họ chữ có chân Source Serif 4 cho tiêu đề và chú thích đồ họa; phụ đề giữ họ không chân ([D-111](../../../Docs/Decisions/D-111_amn8-approve-pro003-option-b-serif.md)).
3. Bản sắc dùng cho cả khung dọc và khung ngang (D-111).
4. AMN-13: bản sắc "nơi họ đứng: hồ sơ nhiều nguồn", màu gắn loại nguồn ([D-112](../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md)).
5. Mã viết một lần cho hai ngách (A đến F, phiên viết mã); mỗi ngách điền giá trị riêng trong `pack.json` ở task của chính nó (G cho AMN-8, H cho AMN-13), do phiên đang giữ ngách đó làm (owner, 2026-11-15) (owner chưa xác nhận câu hỏi 4 của PRO-004, nhưng không chặn).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-15) | When the epic is done |
| :--- | :-: | :-: |
| Thuộc tính diện mạo ngách ghi được trong `pack.json` | 9 (`background`, `text`, `stroke`, `accent` và vị trí) | thêm khoảng 14 thuộc tính ở task A (e.g., số cuối theo thiết kế) |
| Kiểu thẻ chọn được | 1 (`panel`) | 2 (`panel`, `label`) |
| Họ chữ khai được trong gói | 1 | 2, năm kiểu chữ |
| Ảnh vàng của video 06 và 07 đổi khi gói không khai khóa mới | — | 0 điểm ảnh khác |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-013A](completed/EPIC-013A_theme-properties.md) | `Theme` và gói ngách ghi được các thuộc tính diện mạo mới; gói không ghi thì ra đúng hình như trước | None | 🟡 | Done |
| [EPIC-013B](completed/EPIC-013B_font-roles.md) | Gói ngách khai họ chữ có chân bên cạnh họ không chân; thẻ chọn chữ theo vai trò | EPIC-013A | 🟡 | Done |
| [EPIC-013C](completed/EPIC-013C_label-card-painter.md) | Thẻ thông tin, thẻ câu hỏi và thẻ kết vẽ được như nhãn bảo tàng, theo `card_style: label` | EPIC-013A, EPIC-013B | 🔴 | Done |
| [EPIC-013D](completed/EPIC-013D_source-tag-dateline.md) | Hai hiệu ứng mới: thẻ nguồn gắn màu theo loại nguồn và dòng định vị đầu cảnh (nơi và lúc) | EPIC-013A, EPIC-013B | 🟡 | ✅ Done (2026-11-15) |
| [EPIC-013E](completed/EPIC-013E_ruler-timeline.md) | `timeline` có kiểu `ruler`: thước có vạch, đoạn đứt, vùng gạch chéo cho khoảng nguồn im, đường kích thước | EPIC-013A, EPIC-013B | 🟡 | ✅ Done (2026-11-15) |
| [EPIC-013F](completed/EPIC-013F_museum-label-map.md) | Bản đồ do bộ công cụ vẽ có kiểu nhãn bảo tàng: giấy, bờ biển mảnh, khung chia vạch, thang tỉ lệ, tuyến mực đứt nét; luật biên giới theo gói | EPIC-013A, EPIC-013B; D-022, D-083, D-108, VK-72 | 🔴 | ✅ Done (2026-11-15) |
| [EPIC-013G](incomplete/EPIC-013G_pack-values-and-trial.md) | AMN-8: gói ghi giá trị bản sắc đã duyệt; video cuộn Nam tuần dựng thử và owner duyệt trên máy. Phiên của ngách AMN-8 làm | EPIC-013A đến EPIC-013F | 🟡 | Planned |
| [EPIC-013H](incomplete/EPIC-013H_amn13-pack-values-and-trial.md) | AMN-13: gói ghi giá trị bản sắc đã duyệt; cảnh mẫu dựng thử và owner duyệt. Phiên của ngách AMN-13 làm | EPIC-013A đến EPIC-013E (EPIC-013F nếu đã có) | 🟡 | In progress |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Implement | Mọi task A đến E (và F nếu bản đồ đã vào bộ công cụ) xong; G (AMN-8) và H (AMN-13) ghi giá trị; video thử mỗi ngách dựng ra đúng hình mẫu | Kiểm tài liệu qua (có chạy bốn tầng test); lượt đọc riêng của phiên khác cho mỗi nhóm không quá ba task (D-070); owner duyệt khung đối chiếu |

## 5. Out of scope
Ngách AMN-11 và AMN-12 (chưa có gói riêng); dựng lại video 01 đến 07; đổi ảnh đại diện hay ảnh bìa (hồ sơ kênh); nội dung kịch bản. Việc còn lại của hồ sơ kênh AMN-13 (quân hiệu tưởng tượng `WTS` ở ảnh đại diện B và dấu mờ) ở [D-112](../../../Docs/Decisions/D-112_amn13-approve-pro004-identity-many-sources.md) mục 3.

## Hand-off cho phiên viết mã
Bắt đầu từ [EPIC-013A](completed/EPIC-013A_theme-properties.md) và làm theo thứ tự A, B, rồi C, D, E song song được, F chỉ khi có bản đồ trong bộ công cụ. Dừng ở F: G và H là của phiên từng ngách, không làm giúp. Mỗi task: đọc các tài liệu nêu ở mục 1.1 của task, viết thiết kế ngắn, làm, cập nhật `docs/` cùng commit, chạy `python3 .github/scripts/check_docs.py`. Đẩy thẳng `main`. Một lượt đọc riêng của phiên khác sau mỗi nhóm không quá ba task. Hình mẫu nằm ở `Tasks/proposal/PRO-003_assets/` và `PRO-004_assets/`; script tạm `museum_plates.py` (thư mục script dựng video) cho thấy kiểu vẽ mong muốn.

## Notes (newest first)
- **2026-11-15** — A đến F xong (phiên viết mã). G (AMN-8) bắt đầu: gói ghi giá trị, năm khung thử; ba lỗi của bộ công cụ thấy ở khung thử (xem Resume của G).
- **2026-11-15** — Epic lập theo lời owner; chưa có mã; phiên khác viết.
