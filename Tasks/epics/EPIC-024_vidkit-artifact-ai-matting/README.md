# EPIC-024 — Bộ công cụ tách nền hiện vật bảo tàng bằng AI cục bộ (`vidkit`)

- **Status:** ✅ Complete (2026-11-29) — owner chấp nhận các điểm còn mở ([SRC-520](../../../Docs/README.md#7-source-register))
- **Origin:** Owner (`2026-11-29`) nâng thẳng ý tưởng `PRO-012` thành Epic sau khi áp dụng `BiRefNet + pymatting` thành công cho `VA-30a..p` trong `VP-022_en` (*silk-road-persia-tang-nara-2026*, [D-174](../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) mục 6).
- **North star:** [`tools/vidkit/docs/SPEC.md`](../../../tools/vidkit/docs/SPEC.md) (`VK-93` sẽ khóa ở `EPIC-024A`), [`tools/vidkit/docs/SAD.md`](../../../tools/vidkit/docs/SAD.md) và quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md).
- **Phases:** Charter: skipped — phạm vi tách nền giữ nguyên 100% pixel bảo tàng gốc đã được chốt trực tiếp trong [D-174](../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) mục 6 · Discover: skipped — đã đối chiếu & chứng minh trực tiếp bằng 14 cutouts `VA-30a..p` trên `VP-022_en` (`BiRefNet + pymatting` thắng vượt trội flood-fill ở hốc quai, bóng kính và bệ trưng bày) · De-risk: lồng vào thiết kế phụ thuộc tùy chọn `[matting]` & bộ kiểm nghiệm hồi quy ảnh gốc ở `EPIC-024A/B` · Decisions: khóa đặc tả `VK-93` trong `EPIC-024A`.
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** [D-174](../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) mục 6; quyết định kiến trúc & giao diện CLI khóa tiếp trong `EPIC-024A`.
- **Dependencies:** [EPIC-009](../EPIC-009_vidkit-video-toolkit/README.md), [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-113](../../../Docs/Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md).

---

## 1. Decisions already made
1. Chỉ thực hiện **alpha matting + khử viền nền (color defringe)** từ ảnh gốc hợp lệ của bảo tàng; tuyệt đối **không** dùng AI tạo ảnh (generative diffusion/inpainting) chỉnh sửa chi tiết cổ vật (`D-113`, `D-174` mục 6).
2. Mọi phụ thuộc AI nặng (`rembg`, `onnxruntime`, `pymatting`) phải nằm sau cổng trừu tượng (`abc.ABC`) và nhóm cài đặt tùy chọn (`[matting]` / lazy import) để không làm nặng lõi `vidkit` hoặc gãy test ngoại tuyến khi thiếu model (`D-069`, `D-076`).
3. Đầu ra phải hỗ trợ kiểm tra trực tiếp trước khi đưa vào `scenes.json`: tỉ lệ che phủ mặt nạ, vùng giữ lại nguyên bản (`RGBA` thẳng), xử lý bệ trưng bày/bóng sàn dưới vật thể (`VA-30f`, `VA-30n`), và tương thích với luồng `assets` / `ArchivalPairedPlates` (`cutout`).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Quy trình tách nền hiện vật bảo tàng | Script rời một lần dùng cho `VA-30*` của `VP-022_en`; chưa có cổng/CLI trong `vidkit` | Một lệnh `vidkit` chuẩn + tham số batch & ghi nhận chất lượng mặt nạ |
| Bảo toàn pixel thật của cổ vật bên trong mặt nạ | Kiểm thủ công từng file PNG | Có kiểm tra tự động trong bộ test: pixel vùng lõi `alpha == 255` giữ nguyên `RGB` gốc 100% |
| Độ cô lập phụ thuộc & 4 tầng test `vidkit` | Chưa có cổng `matting` và `FakeMattingEngine` | `python tools/vidkit/run_tests.py` xanh đầy đủ cả trên máy không cài model `BiRefNet` |

## 3. Child tasks, ordered by dependency
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-024A](completed/EPIC-024A_design-artifact-ai-matting.md) | Thiết kế & khóa đặc tả `VK-93`: cổng tách nền AI cục bộ, biên ranh mô-đun DI, tùy chọn `[matting]` và CLI chuẩn (`Design` · Reasoning: `High`) | None | 🟡 | ✅ Done |
| [EPIC-024B](completed/EPIC-024B_implement-artifact-matting-cli.md) | Cài đặt cổng tách nền `BiRefNet + pymatting`, bộ kiểm tra chất lượng biên alpha, lệnh CLI `vidkit` và 4 tầng test (`Execution` · Reasoning: `Medium`) | EPIC-024A | 🟡 | ✅ Done |
| [EPIC-024C](completed/EPIC-024C_review-and-verify-matting.md) | Rà soát độc lập `D-070` kiến trúc, kiểm chứng thực tế trên ảnh cổ vật `AMN-8` và đóng gói tài liệu `USAGE.md` (`Review` · Reasoning: `High`) | EPIC-024B | 🟡 | ✅ Done |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Khóa thiết kế & đặc tả (`A`) | Khóa `VK-93` trong `SPEC.md`, hợp đồng mô-đun `vidkit/docs/`, ranh giới `[matting]`, và hợp đồng `DoR-1..7` cho `EPIC-024B` | `check_docs.py` xanh; không vi phạm quy tắc phụ thuộc `SAD §4` |
| 2. Cài đặt & kiểm thử (`B`, `C`) | Lệnh CLI mới xuất `RGBA` tách nền mượt (không sót nền/bệ kính, giữ 100% pixel lõi), toàn bộ test `vidkit` & kiểm định thực tế đạt chuẩn, `EPIC-024C` ký `PASS` | `python tools/vidkit/run_tests.py` xanh; ảnh kiểm chứng `AMN-8`; biên bản `EPIC-024C` |

## 5. Out of scope
- Dùng AI tạo ảnh vẽ lại hoặc suy đoán phần cổ vật bị che khuất (generative outpainting/inpainting).
- Tải tự động file trọng số ONNX lớn hơn 50 MiB vào kho Git (`D-028`: trọng số model tải về cache người dùng ngoài repo, tuyệt đối không commit vào Git).
- Xây giao diện đồ họa chỉnh tay từng điểm ảnh.

## Notes (newest first)
- **2026-11-29** — Khởi tạo `EPIC-024` trực tiếp theo chỉ đạo của Owner (`PRO-012 -> epic luôn`), mở sẵn `EPIC-024A` ở trạng thái `Ready`.
- **2026-11-29** — `A` và `B` xong; các mục tiêu và giả định đã đổi theo số đo ghi ở D-177/D-176 và ghi chú của `B`. Epic chưa đóng: `C` chưa chạy.
- **2026-11-29** — `C` rà hai vòng: FAIL, không còn lỗi chặn; chờ owner quyết (xem biên bản trong tác vụ `C`).
- **2026-11-29** — Đóng epic. Owner chấp nhận ([SRC-520](../../../Docs/README.md#7-source-register)): 16 golden đỏ và liên kết hỏng có sẵn; giới hạn của model (chốt và thanh đỡ mảnh, mép vỡ bị làm trơn, RAM); `MattingUnavailable` thay `ToolNotFound`; các sửa sau vòng rà 2 chưa được rà lại; chưa có test hợp đồng cho cổng mới và test chạy model thật.
