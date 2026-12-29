# Image QA Log — `SC-02` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-02` Câu hỏi không ai trả lời — audit **outfit** 32 take
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` Take `SC-02` + `subframes/SC02-05.md` mục `SC-02` + `assets/anchors/README.md` + `rules/image-producer.md`
- **Thư mục take:** `images/sc02-20261229/` (khôi phục file take từ commit `e3867792` do sparse checkout thiếu; không reset)
- **Bối cảnh reviewer:** Phiên độc lập audit outfit — không phải producer đã gen lô này
- **Kết luận lô:** **`REVISE 1 FRAME`** · `PASS: 23` · `Minor: 8` · `Major: 1` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có

> **Khóa outfit chấm:** Huyền 16t áo dài trắng + **quần thâm** + mặt mộc + tóc thẳng khô mượt; mẹ áo bà ba nâu sẫm ở nhà, tóc búi; cha vét thẳng ~50t; Quý/Tôi/học trò sơ mi trắng. Ngoại lệ duy nhất: `KF10o` quần trắng là hook chủ ý sang `SC-03`. Minor giữ nguyên không gen lại. Major chặn timeline.
>
> **Gen lại Major:** đã thử gen `KF06c-v2` theo Intent-Lock dưới đây (ref-02 mặt 16, không đính ảnh fail, `EDIT_FROM_KF` → `1920×1080`) nhưng công cụ gen ảnh chặn request ở safety check — **chưa có file v2**, không retry/vòng qua trong phiên này. Take đổi duy nhất khi gen được: `SC02-KF06c.png` → `SC02-KF06c-v2.png`.

## 1. Bảng chấm từng frame (outfit)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `SC02-KF01a` | `MASTER_KF` | `SC02-KF01a.png` | PASS | — | — | Huyền áo dài trắng quần thâm, tóc thẳng, cặp ôm ngực; học trò nền áo trắng | Chờ owner |
| 2 | `SC02-KF01c` | `NEW_IMG` | `SC02-KF01c.png` | Minor | DEF-2 | ACCEPT_MINOR | Huyền xa áo trắng quần thâm đạt; FG áo trắng mờ che, quần FG không đọc được | Chờ owner |
| 3 | `SC02-KF01d` | `EDIT_FROM_KF` | `SC02-KF01d-v2.png` | Minor | DEF-1 | ACCEPT_MINOR | Áo dài trắng, tóc thẳng đạt; môi hồng nhẹ hơn mặt mộc | Chờ owner |
| 4 | `SC02-KF02a` | `MASTER_KF` | `SC02-KF02a.png` | PASS | — | — | Huyền lưng áo dài trắng quần thâm; Quý/Tôi/học trò sơ mi trắng | Chờ owner |
| 5 | `SC02-KF02c` | `NEW_IMG` | `SC02-KF02c.png` | PASS | — | — | Cận vở, tay áo sơ mi trắng học trò đúng | Chờ owner |
| 6 | `SC02-KF02d` | `EDIT_FROM_KF` | `SC02-KF02d.png` | PASS | — | — | Hai học trò sơ mi trắng; Huyền nền áo trắng | Chờ owner |
| 7 | `SC02-KF03a` | `MASTER_KF` | `SC02-KF03a-v5.png` | PASS | — | — | FG tóc thẳng/áo trắng Huyền; Quý sơ mi trắng úp vở | Chờ owner |
| 8 | `SC02-KF03c` | `NEW_IMG` | `SC02-KF03c.png` | PASS | — | — | Tĩnh vật vở; người nền mờ áo trắng quần thâm | Chờ owner |
| 9 | `SC02-KF04a` | `MASTER_KF` | `SC02-KF04a.png` | PASS | — | — | Huyền áo dài trắng quần thâm giữa sân tan học | Chờ owner |
| 10 | `SC02-KF04c` | `EDIT_FROM_KF` | `SC02-KF04c-v2.png` | Minor | DEF-6 | ACCEPT_MINOR | Áo trắng quần thâm tóc thẳng đạt; guốc hơi to | Chờ owner |
| 11 | `SC02-KF04d` | `NEW_IMG` | `SC02-KF04d.png` | PASS | — | — | Mặt tiền nhà, không người | Chờ owner |
| 12 | `SC02-KF05a` | `MASTER_KF` | `SC02-KF05a-v2.png` | Minor | DEF-2 | ACCEPT_MINOR | Cha vét thẳng đạt; Huyền quần thâm đạt nhưng tà áo dài hơi ngắn/ngả kem | Chờ owner |
| 13 | `SC02-KF05c` | `EDIT_FROM_KF` | `SC02-KF05c-v2.png` | PASS | — | — | Cha vét 3 mảnh, cổ phẳng, giày bóng | Chờ owner |
| 14 | `SC02-KF06a` | `MASTER_KF` | `SC02-KF06a-v2.png` | PASS | — | — | FG vét cha occlusion; mẹ bà ba nâu sẫm cúi khâu BG (minor kim chỉ nhỏ ngoài outfit) | Chờ owner |
| 15 | `SC02-KF06b` | `NEW_IMG` | `SC02-KF06b.png` | PASS | — | — | Phòng khách vắng, khe sáng cửa, không người | Chờ owner |
| 16 | `SC02-KF06c` | `EDIT_FROM_KF` | `SC02-KF06c.png` | **Major** | DEF-2 | REGEN_PACKET | Huyền đồ trắng/xanh nhạt toàn thân + **quần trắng** ngồi mép giường — sai áo dài trắng/quần thâm, phá hook quần trắng `KF10o` | **Chặn timeline — gen lại v2 (bị chặn, xem trên)** |
| 17 | `SC02-KF06d` | `NEW_IMG` | `SC02-KF06d.png` | PASS | — | — | Huyền áo dài trắng quần thâm rìa hành lang, cửa buồng nửa khung | Chờ owner |
| 18 | `SC02-KF07a` | `MASTER_KF` | `SC02-KF07a-v4.png` | PASS | — | — | Áo dài trắng quần thâm mặt mộc, mẹ bà ba BG — **owner đã duyệt 2026-12-29** | Đã duyệt |
| 19 | `SC02-KF07c` | `EDIT_FROM_KF` | `SC02-KF07c-v7.png` | Minor | DEF-1 | ACCEPT_MINOR | Outfit trắng/thâm + mẹ bà ba đạt; môi hồng nhẹ | Chờ owner |
| 20 | `SC02-KF08a` | `MASTER_KF` | `SC02-KF08a.png` | PASS | — | — | Macro tay mẹ, tay áo bà ba nâu sẫm, vải ren trắng là đạo cụ khâu | Chờ owner |
| 21 | `SC02-KF08b` | `EDIT_FROM_KF` | `SC02-KF08b.png` | PASS | — | — | Mẹ bà ba nâu sẫm, tóc búi, cúi khâu tránh mắt | Chờ owner |
| 22 | `SC02-KF08d` | `NEW_IMG` | `SC02-KF08d-v3.png` | Minor | DEF-1 | ACCEPT_MINOR | Áo dài trắng quần thâm tóc thẳng, mẹ bà ba BG; môi hồng nhẹ | Chờ owner |
| 23 | `SC02-KF09a` | `MASTER_KF` | `SC02-KF09a.png` | PASS | — | — | Tay mẹ bà ba gấp áo; FG Huyền áo trắng | Chờ owner |
| 24 | `SC02-KF10a` | `MASTER_KF` | `SC02-KF10a.png` | PASS | — | — | Mẹ bà ba cầm kéo; Huyền áo trắng khuất khe cửa buồng | Chờ owner |
| 25 | `SC02-KF10c` | `NEW_IMG` | `SC02-KF10c.png` | PASS | — | — | Phòng khách đồ Tây, không người | Chờ owner |
| 26 | `SC02-KF10e` | `EDIT_FROM_KF` | `SC02-KF10e.png` | PASS | — | — | Kéo/chỉ + vệt nắng ngưỡng cửa, không người | Chờ owner |
| 27 | `SC02-KF10f` | `NEW_IMG` | `SC02-KF10f.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo dài trắng tóc thẳng đạt; quần thâm hơi ngả xanh, môi hồng nhẹ | Chờ owner |
| 28 | `SC02-KF10h` | `EDIT_FROM_KF` | `SC02-KF10h-v2.png` | PASS | — | — | Áo dài trắng quần thâm, tóc thẳng mốc chuẩn | Chờ owner |
| 29 | `SC02-KF10j` | `NEW_IMG` | `SC02-KF10j.png` | PASS | — | — | Hành lang đêm, không người | Chờ owner |
| 30 | `SC02-KF10l` | `NEW_IMG` | `SC02-KF10l.png` | PASS | — | — | Cổng he hé phố đêm, không người rõ outfit | Chờ owner |
| 31 | `SC02-KF10m` | `EDIT_FROM_KF` | `SC02-KF10m.png` | PASS | — | — | Nhà chìm nền tối, không người | Chờ owner |
| 32 | `SC02-KF10o` | `NEW_IMG` | `SC02-KF10o.png` | Minor | DEF-6 | ACCEPT_MINOR | **Quần trắng hook đạt chủ ý** + tà áo dài trắng, chưa lộ mặt; guốc hơi to | Chờ owner |

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

### `SC02-KF06c` (`v1` → `v2`)
- **Mã lỗi & tuyến sửa:** `DEF-2` (costume/body-state) · **`REGEN_PACKET`**
- **Kiểm tra ref đính kèm:** KHÔNG đính ảnh fail; ref-02 mặt Huyền ~16t (face identity ONLY, không copy outfit/texture tóc) + BP-06 style ref nội thất ấm (chỉ nét cọ/da matte/bảng màu). `EDIT_FROM_KF` → `1920×1080`; master mới `2048×1152`.
- **`KEEP` *(Intent-Lock từ `06` / `subframes/`)*:**
  - `Subtext / Ai nắm quyền:` cô gái 16t bị nhà nghiêm khóa ngoài mọi lời giải thích; quyền thuộc về cánh cửa đóng/đồng hồ.
  - `Withhold / Eyeline:` máy chéo thấp cạnh giường, trụ giường + chăn FG occlusion trái → Huyền MG ngồi mép giường 3/4 → cửa buồng đóng + đồng hồ BG; mắt ngước về đồng hồ/cửa, không nhìn máy, mắt khô; cha mẹ/câu trả lời giấu ngoài khung; light split xanh lạnh phía Huyền vs khe sáng ấm dưới cửa; anti-stage, không frontal/catalog.
  - `Trang phục / Trạng thái cơ thể:` ngồi mép giường tối, tay xếp yên trong lòng, tóc thẳng khô mượt sau vai, mặt mộc.
  - `Nhịp kề cạnh:` sau `KF06b` phòng khách vắng khe cửa, trước `KF06d` Huyền áo dài trắng quần thâm ở hành lang — outfit phải khớp hai nhịp kề.
- **`CHANGE` *(đúng lỗi cần sửa)*:** chỉ outfit — bỏ đồ trắng toàn thân/quần trắng, thay **áo dài trắng tà dài phủ qua gối + quần thâm đen-nâu thấy rõ dưới tà**, guốc mộc; cấm quần trắng/đồ ngủ trắng/áo cánh ngắn.
- **Chấm lại `v2` (Dual-Axis Regression Gate):**
  - `Fix Check`: **Chưa chấm được — gen bị safety check của công cụ chặn, chưa có file `SC02-KF06c-v2.png`.**
  - `Director-Intent Regression Check (6 trục)`: Chưa chấm được như trên; brief v2 đã khóa đủ 6 trục để gen lại ở phiên được phép.

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` | Đã sửa tại |
| :--- | :--- | :--- |
| — | Không có: brief `subframes/SC02-05.md` mục SC-02 khóa rõ áo dài trắng/quần thâm/mẹ bà ba/cha vét và hook quần trắng `KF10o`; lỗi `KF06c` là lỗi gen, không phải brief. Không sửa `06` trong phiên này. | — |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** Chưa duyệt (trừ `SC02-KF07a-v4.png` owner đã duyệt 2026-12-29) — `KF06c` Major chặn timeline tới khi có v2 đạt.
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `SC02-KF06c.png` (bản Major, chờ thay bằng v2); các bản cũ ngoài take giữ nguyên trên đĩa.
