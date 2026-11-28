# D-174 — AMN-8 & vidkit: Phê duyệt PRO-011 (Bộ Asset Pack dùng chung, `FONT_ROLES["display"]` & Gói Remotion + WebGL Three.js)

**Scope:** Ngách [`AMN-8`](../Niches/AMN-8_Museum-Object-Stories/Niche.md), bộ công cụ [`tools/vidkit/`](../../tools/vidkit/docs/README.md) và video `VP-022_en` (*silk-road-persia-tang-nara-2026*)
**Date:** 2026-11-28
**Status:** Accepted
**Decided by:** The owner, trong chat ngày 2026-11-28: *"OK làm hết"* ([`SRC-517`](../README.md#7-source-register)), sau khi nghiệm thu 4 khung PoC của [PRO-011](../../Tasks/proposal/PRO-011.md).
**Supersedes / extends:** Mở rộng [D-111](D-111_amn8-approve-pro003-option-b-serif.md) (`pack.json` 8 sắc tố mới + phông `display` `Cinzel` EN, fallback `Source Serif 4` + `Be Vietnam Pro` cho VI) và [D-171](D-171_pro009-remotion-supplementary-motion-engine.md) (4 Remotion template mới + lớp hiệu ứng WebGL Three.js nội bộ).

---

## 1. Nội dung được phê duyệt

1. **Chuẩn hóa vai trò phông `"display"` trong `FONT_ROLES`:** bổ sung `"display"` vào `vidkit.core` (`FileFontSource` tự rơi về `serif_semibold`/`Bold` nếu ngách không khai báo), cấu hình `"display": "Cinzel[wght].ttf"` (`SIL OFL 1.1`) trong `AMN-8/pack.json`.
2. **Bảng màu 8 sắc tố bảo tàng `AMN-8`:** `#0D0F12`, `#2B2E34`, `#574935`, `#C5A059`, `#E8DFC9`, `#F3EAD8`, `#7F8C8D`, `#7A1F1F` lưu làm nguồn sự thật duy nhất trong `AMN-8/pack.json` và `Channel/visual-assets/manifest.json`.
3. **Bộ Asset Pack `BG-01..08` & `ORN-01..08` + Bốn Remotion Template (`Hero`, `A1–A3`, `B1–B3`, `C1–C3`):** áp dụng quy tắc phân bổ 3 Theme theo mạch truyện trên toàn bộ `VP-022_en` và các video `AMN-8` về sau.
4. **Gói WebGL Three.js (`WEBFX-01..03` trong `FX-17` `motions`):** cài đặt `three` trong `tools/vidkit/remotion/` để bổ sung *Volumetric Spotlight* (`WEBFX-01`), *3D Plinth & Cast Shadow* (`WEBFX-02`) và *Metallic Specular Sweep* (`WEBFX-03`), đồng bộ tất định theo chỉ số khung `frame`; giữ nguyên mã `FX-01..FX-29` sẵn có của `vidkit`.
5. **Sửa lỗi tranh chấp đa worker của `ContentAddressedMotionCache`:** ghi nguyên tử `last_used.txt` và tự băm toàn bộ `Channel/visual-assets/*.png` vào khóa cache; cấu hình `auto_prune_entries=64` trong `video-build`.
6. **Tách nền hiện vật bảo tàng bằng AI Matting cục bộ (`2026-11-29`):** Owner phê duyệt (`"OK dùng cách 1. và sửa backgrund lại cho cùng màu nền cổ vật"`) sử dụng `rembg[cpu]` (`birefnet-general`) kết hợp `pymatting` khử viền nền (giữ nguyên 100% pixel gốc bảo tàng, không dùng AI tạo ảnh sửa hiện vật) cho cutout `VA-30*`, đồng thời bổ sung `frameStyle: "cutout"` (nền trong suốt đồng bộ hoàn toàn với nền cảnh) và `aspect: "wide"` cho `ArchivalPairedPlates` (`v1.2.0`).
7. **Nâng cấp toàn bộ 7 bản đồ sang `HistoricalMap v1.1.0` không nén (`2026-11-29`):** Khử răng cưa và nét mảnh bằng SVG `viewBox` zoom thuần vector (`shapeRendering="geometricPrecision"`), tăng độ dày/halo các tuyến `dark` (`3.35 px`) và `dashed` `---` (`3.25 px`), chuyển cả 6 phân đoạn bản đồ còn lại (`SC-4`, `SC-5`, `SC-15`, `SC-16`, `SC-17`, `SC-21`) khỏi clip `.mp4` cũ sang chuỗi PNG lossless trực tiếp từ Remotion.
