# D-200 — `vidkit`: dò lại thiết kế EPIC-036 so với mã đã làm, ba lỗi thiết kế chung và thiết kế sửa

**Scope:** [EPIC-036](../../Tasks/epics/EPIC-036_vidkit-compositing-and-motion/README.md), thiết kế [D-199](D-199_vidkit-thirteen-compositing-and-motion-capabilities.md)
**Date:** 2026-12-02
**Status:** Accepted (owner chọn OPT-B trong chat ngày 2026-12-02: "chọn OPT-B, chạy hết R đến W luôn")
**Decided by:** Trợ lý đề xuất; owner quyết. Không thêm gói bên thứ ba.
**Answers:** yêu cầu của owner trong chat ngày 2026-12-02: *"Do lai dessign cua ca epic nay"*

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đo hoặc đọc mã trên nhánh `claude/blissful-maxwell-w36j9b` (commit `5070347a`), ngày 2026-12-02, máy phiên làm việc (không phải máy owner) |
| 🔵 Proposed | thiết kế sửa, chờ owner duyệt |

---

## At a glance
- **Kết luận:** 13 khả năng đều chạy và có test, nhưng thiết kế D-199 mô tả từng khả năng riêng lẻ mà không thiết kế cách chúng **chồng lên nhau trên một lớp**. Ba lỗi chung sinh ra từ chỗ trống đó (§3). Lỗi nặng nhất: một nhãn nhỏ có `scale` (mặc định của `react`) tốn 60 ms mỗi khung 1080p, trong khi D-199 đặt đích cho `react` là dưới +2%.
- **Đề xuất:** phương án B ở §5. Mỗi lớp có một phép biến đổi duy nhất quanh điểm neo của chính nó. Thêm lớp nhóm (`group`) để hiệu ứng áp cho đúng những lớp được chọn. Mọi bộ lọc giữ kênh alpha. Bám chuyển động gắn lên lớp `null` để lớp con đi theo. Sáu task sửa, R đến W.
- **Chưa làm:** chưa sửa mã nào; tài liệu này chỉ đo và đề xuất.
- **Chờ owner:** chọn A, B hoặc C ở §5. Quyết định nào ở §6 thì bỏ hẳn, quyết định nào thì làm tiếp.
- **Tiếp theo:** khi owner chọn, mở task R đến W trong EPIC-036 theo §5.3; rà độc lập sau task cuối.

## 1. Cách dò
Đọc lại từng mục §3.1 đến §3.13 của D-199, đối chiếu với mã và test đã làm (`git diff a816d053..5070347a`). Mỗi lớp bọc (`AnimatedLayer`, `DepthLayer`, `MaskedLayer`) và mỗi lớp đọc phần bên dưới (`AdjustmentLayer`, `EffectLayer`, `WarpLayer`) được vẽ thật trên khung 1920×1080 và đo thời gian. Không chạy trên video thật của kênh.

## 2. Số đo (✅ Fact, 2026-12-02)

### 2.1 Chi phí lớp bọc, một nhãn 300×100 px trên khung 1920×1080 (trung bình 10 lần vẽ)
| Trường hợp | ms mỗi khung | So với vẽ thẳng |
| :--- | :-: | :-: |
| Vẽ thẳng | 9,0 | — |
| Một lớp bọc chỉ dời (`keys` không có `scale`) | 15,3 | +6,3 ms |
| Một lớp bọc có `scale` 1,1 (như `react` mặc định) | 60,3 | +51 ms |
| Ba lớp bọc (`keys` + `react` + `track`) | 90,9 | +82 ms |
| Bốn lớp bọc (thêm `depth`) | 143,0 | +134 ms |

So với khung 116 ms của máy owner mà D-199 §1.1 dùng làm mốc: một `react` mặc định thêm khoảng 44%, trong khi đích là dưới 2%. Lý do: mỗi lớp bọc cấp một tấm RGBA toàn khung, rồi phóng to hoặc xoay cả tấm, kể cả khi lớp chỉ chiếm 1,4% diện tích.

### 2.2 Phóng to và xoay lấy tâm khung, không lấy tâm lớp
Một ô 10×10 px vẽ bằng `AnimatedLayer` có `scale` 1,5 trên khung 100×100:

| Ô đặt ở | Vẽ ra ở | `bounds` (dùng cho `--info` và lint) báo |
| :--- | :--- | :--- |
| (0,0)–(10,10), góc trên trái | không còn trong khung | ô phóng quanh tâm của nó |
| (10,10)–(20,20) | (0,0)–(7,7), bị đẩy ra góc | ô phóng quanh tâm của nó |
| (45,45)–(55,55), giữa khung | (42,42)–(60,60) | gần đúng |

Hệ quả: một nhãn ở góc có `react` sẽ trôi ra mép và có thể ra khỏi khung. `--info` và các luật `LINT-SUBJECT`, `LINT-SAFE-AREA` đọc một hộp khác với hộp được vẽ. Lỗi này có từ EPIC-035 (`VK-114`); EPIC-036 làm nó lộ ra vì `react` mặc định là `scale`.

### 2.3 Bộ lọc làm mất kênh alpha
Vẽ một ô đỏ trên khung trong suốt, rồi đặt một lớp `adjust` (`brightness` 0,9) lên trên. Điểm trong suốt (0,0,0,0) thành đen đặc (0,0,0,255). `AdjustmentLayer`, `EffectLayer` và `WarpLayer` đều đổi sang RGB rồi dán lại, nên `video-scene --alpha` của một cảnh có các lớp này ra nền đen, không ra nền trong suốt.

## 3. Ba lỗi thiết kế chung
| ID | Lỗi | Triệu chứng đã thấy |
| :--- | :--- | :--- |
| PRB-1 | Biến đổi của một lớp không có điểm neo, và mỗi nguồn chuyển động là một lớp bọc riêng | §2.1 (chi phí), §2.2 (lệch tâm); `video-motion` chỉ đọc lớp bọc ngoài cùng nên báo sai tốc độ khi có nhiều nguồn; lớp con không đi theo `track` và `react` của cha (rà C–P mục N6) |
| PRB-2 | Hợp đồng `Layer` không phân biệt lớp tự vẽ với lớp đọc phần bên dưới | Lớp `adjust` bị bọc ra đen (rà C–P mục B2, hiện chặn bằng lỗi); không làm được `glow` cho riêng một chữ hay `warp` cho riêng một ảnh, vì hai lớp này áp lên mọi thứ bên dưới; khoá `over` của D-199 §3.2 không làm được |
| PRB-3 | Bộ lọc không giữ alpha | §2.3; xuất alpha (`VK-140`) hỏng khi cảnh có `adjust`, `effect` hoặc `warp` |

Gốc chung: D-199 có bảng năm nguyên tắc AI-first cho **từng** khả năng, nhưng không có mục nào thiết kế thứ tự ghép, điểm neo và chi phí khi nhiều khả năng cùng nằm trên một lớp. Các task C đến O mỗi task thêm một lớp bọc; test của từng task chỉ đo khả năng của nó.

## 4. Đối chiếu từng khả năng
✅ đúng thiết kế · 🟡 làm khác hoặc thiếu một phần · ❌ thiết kế hứa, mã chưa có.

| VK | Khả năng | Đúng | Lệch so với D-199 |
| :--- | :--- | :-: | :--- |
| 128 | Lớp cha, `null` | 🟡 | Cha phải khai trước con (không cần lint vòng, chấp nhận được). Con không theo `track` và `react` của cha (PRB-1) |
| 129 | Adjustment | 🟡 | Không có `over` (PRB-2), không có `lut3d` lúc mã hóa; không bọc được (PRB-2); mất alpha (PRB-3) |
| 130 | Easing có tên | ✅ | — |
| 131 | Trim, write-on | 🟡 | Chỉ dấu FX-24; `AnchoredShapeLayer` chưa có khoá trong tệp cảnh; tuyến bản đồ FX-18 chưa dùng chung |
| 132 | Hiệu ứng ánh sáng | 🟡 | Không gắn được vào **một** lớp như thiết kế (`fx: [{name}]` trên lớp) mà áp lên mọi thứ bên dưới (PRB-2); không đăng ký `FX-nn`; mặc định cường độ không ở gói; `glow` vượt đích chi phí |
| 133 | Particle | ✅ | Trần 500 hạt và 100 hạt ở `preview` có; mặc định ở `pack.particle_presets` |
| 134 | Time remap | 🟡 | Không lọc bằng `ffmpeg`; `time_map` theo giây của lớp, không neo vào mốc lời; không có trần 10 s cho `reverse`; chưa test đồng bộ tiếng |
| 135 | Bám chuyển động | 🟡 | Khoá `track` riêng, không phải `parent: track:<tên>`, nên lớp con không đi theo vật bám; mất dấu chỉ hiện ở `--info`, không có lint; ngưỡng không ở gói; `--json` không in gì thêm |
| 136 | Mesh warp | 🟡 | Biến dạng mọi thứ bên dưới, không phải một ảnh (PRB-2); không lint ghim ngoài khung; mất alpha (PRB-3) |
| 137 | Độ chính xác, banding | 🟡 | Chỉ `vignette`; không `glow`, không `look`; không `--linear` (owner đã chọn thu hẹp, SRC-543); luật banding tắt nếu gói không bật; dithering không có mặc định ở gói |
| 138 | Độ sâu trường ảnh | 🟡 | Không `focus: <chủ thể>`, không lưu ảnh mờ của lớp tĩnh, không camera `z`/`fov`; khoá tên `focus_depth`, `tilt_deg`; mỗi lớp `depth` thêm một tấm toàn khung (§2.1) |
| 139 | Theo âm thanh | 🟡 | `property` thay cho `drives`; không có `glow`; chỉ WAV; chuẩn theo đỉnh nên một tiếng bộp làm phẳng cả đường; `video-motion` không thấy giá trị `react`; chi phí vượt đích xa (§2.1) |
| 140 | Alpha, proxy | 🟡 | Không `export_profiles` ở gói, không kiểm `ffprobe` kênh alpha; `--alpha` chỉ ở `video-scene`; hỏng khi có bộ lọc (PRB-3) |

Nguyên tắc 2 của D-196 (mặc định ở gói) chỉ có ở `looks`, `easings` và `particle_presets`. Bảy khả năng (G, J, K, L, M, N, O) chưa có mặc định ở gói như D-199 hứa.

## 5. Thiết kế sửa

### 5.1 Ba phương án
| Phương án | Làm gì | Được | Mất |
| :--- | :--- | :--- | :--- |
| OPT-A Vá triệu chứng | Lớp bọc chỉ cắt vùng có hình trước khi phóng hoặc xoay; neo ở tâm lớp; bộ lọc trả lại alpha; giữ lỗi chặn ở PRB-2 | Ít mã (khoảng 2 task) | PRB-2 còn nguyên: không `glow` một chữ, không `warp` một ảnh, con vẫn không theo `track` |
| OPT-B Một biến đổi mỗi lớp và lớp nhóm | Như §5.2 | Sửa cả ba PRB; làm được phần D-199 hứa mà chưa có (`over`, `parent: track`) | Sáu task; ảnh vàng của lớp có `scale` hoặc `rotate` ngoài tâm khung sẽ đổi (có lý do ở `GOLDEN.md`) |
| OPT-C Bộ ghép mới bằng NumPy | Viết lại phần ghép trên mảng số | Nhanh nhất | NumPy thành bắt buộc (gói mới, cần owner duyệt); viết lại phần lớn `scene` |

**Khuyến nghị: OPT-B.** OPT-A để lại đúng những việc owner chọn EPIC-036 để có. OPT-C phá quy tắc không thêm gói và lớn quá mức cần.

### 5.2 OPT-B chi tiết 🔵
1. **Một biến đổi cho mỗi lớp, có điểm neo.** Một giá trị `LayerTransform` (vị trí, tỉ lệ, góc xoay, độ mờ, điểm neo; neo mặc định là tâm hộp của lớp) gộp mọi nguồn chuyển động theo thứ tự cố định, ghi trong SAD: `keys`/`enter`/`exit`, rồi `react`, rồi `track`, rồi biến đổi **cuối cùng** của cha. Một lớp bọc duy nhất `TransformedLayer` vẽ lớp trong một lần lên tấm cắt vừa hộp của nó, biến đổi tấm nhỏ đó quanh điểm neo, rồi dán vào khung. `bounds`, `--info` và `video-motion` đọc cùng một biến đổi. Sửa PRB-1. Đích chi phí: lớp có `scale` không quá +3 ms so với vẽ thẳng ở 1080p (đo lại bảng §2.1).
2. **Lớp nhóm.** `{"kind": "group", "id": ..., "layers": [...]}` vẽ các lớp con lên một tấm trong suốt; `effects`, `adjust`, `warp`, `mask`, `blend`, `depth` và biến đổi đặt trên nhóm thì chỉ áp lên nhóm. `glow` cho một chữ là một nhóm có một lớp. `over` của D-199 §3.2 chính là nhóm. Lớp `adjust`, `effect`, `warp` đứng ngoài nhóm vẫn áp lên mọi thứ bên dưới như hôm nay, và vẫn không bọc được (lỗi có `fix` chỉ sang nhóm). Sửa PRB-2.
3. **Bộ lọc giữ alpha.** Mọi bộ lọc xử lý RGB rồi trả lại kênh alpha gốc (warp thì biến dạng cả alpha). Sửa PRB-3.
4. **Bám chuyển động trên `null`.** `{"kind": "null", "id": "car", "track": {...}}`; chữ và mũi tên dùng `parent: car`. Đây là cách làm `parent: track:<tên>` của D-199 §3.8 bằng cơ chế cha sẵn có. Thêm luật `LINT-TRACK-LOST` khi một lớp giữ vị trí đã mất dấu.
5. **Mặc định ở gói** cho bảy khả năng thiếu (§4): cường độ hiệu ứng, độ mượt `react`, dithering, `blur_max`, ngưỡng bám, hồ sơ xuất.
6. **Đo chi phí bằng test.** Một test đo chi phí trên cảnh chuẩn cho mỗi khả năng so với đích D-199; đích chỉ được siết.

### 5.3 Task đề xuất (mở khi owner chọn OPT-B)
| Task | Việc | Phụ thuộc |
| :--- | :--- | :--- |
| EPIC-036R | `LayerTransform` có điểm neo, `TransformedLayer` cắt theo hộp; thay `AnimatedLayer` lồng nhau; cha theo biến đổi cuối | — |
| EPIC-036S | Lớp `group`; `effects`/`adjust`/`warp`/`mask`/`depth` trên nhóm; bộ lọc giữ alpha | R |
| EPIC-036T | `track` trên `null`, `LINT-TRACK-LOST` | R |
| EPIC-036U | Mặc định ở gói cho G, J, K, L, M, N, O | S, T |
| EPIC-036V | Các lệch còn lại theo quyết định ở §6 | U |
| EPIC-036W | Đo lại §2 và đích D-199, rà độc lập R đến V | V |

## 6. Lệch cần owner quyết: làm tiếp hay bỏ
| Lệch | Khuyến nghị |
| :--- | :--- |
| `lut3d` của `ffmpeg` cho màu cả video (D) | Bỏ đến khi có video cần; `adjust` trong Python đủ cho hôm nay |
| FX-18 tuyến bản đồ dùng chung `TrimPath` (F) | Làm ở V; hai bản vẽ dần là hai chỗ phải sửa |
| Đăng ký `FX-nn` cho hiệu ứng ánh sáng (G) | Làm ở V; giữ bảng hiệu ứng là một nguồn duy nhất |
| `time_map` neo vào mốc lời, trần `reverse` 10 s, test đồng bộ tiếng (I) | Làm ở V |
| `focus: <chủ thể>`, lưu ảnh mờ lớp tĩnh (M) | Làm ở V; camera `z`/`fov` thật thì bỏ |
| `react` cho `glow`, nguồn không phải WAV, chuẩn theo phân vị (N) | Làm chuẩn theo phân vị; hai việc kia bỏ |
| `export_profiles`, kiểm `ffprobe` alpha (O) | Làm kiểm `ffprobe` ở S; `export_profiles` ở U |

## 7. Ảnh hưởng
- **D-199:** giữ nguyên; D-200 thêm phần thiếu (cách các khả năng chồng lên nhau) và sửa §3.2, §3.5, §3.8, §3.9 theo §5.2 khi owner duyệt.
- **EPIC-036:** các mục tiêu ở README §2 "có" vẫn đúng ở mức từng khả năng; mục tiêu chi phí của N (dưới +2%) hiện **không đạt** (§2.1), M và G chưa đo đúng cách.
- **`VK-114`, `VK-128`..`VK-140`:** test mới cho chồng lớp, điểm neo và alpha; ảnh vàng có `scale` ngoài tâm sẽ đổi, có lý do trong `GOLDEN.md`.
- **Video đang làm:** chưa video nào của kênh dùng `react`, `track`, `group`; cảnh có `keys` với `scale` hoặc `rotate` ngoài tâm khung sẽ đổi vị trí sau R, nên R phải liệt kê các cảnh đó trước khi sửa.

- **Khác với §5.2 khi làm (rà độc lập R đến V):** R dựng bằng `AnimatedLayer` + `ComposedMotion` chứ không thêm `TransformedLayer`/`LayerTransform` có trường neo; điểm neo cố định ở tâm hộp lớp. Chi phí đo lại bởi người rà: lớp 300×100 có `scale` 1,3 từ 68,6 ms còn 7,7–8,3 ms (vẽ thẳng 5,8 ms). Nhóm cộng thêm khoảng 11,6 ms so với vẽ tối thiểu, nhưng nhóm kèm `adjust` đo 53 ms, kèm `glow` 73 ms, kèm `adjust` có `blur` 119 ms (bộ lọc chạy trên cả tờ nhóm cỡ khung); `adjust` ở cấp cảnh 25,8 ms. Con số "+3 ms" chỉ đúng so với một lớp vẽ rất nhẹ.

## 8. Giới hạn
- Số đo trên máy phiên làm việc, không phải máy Windows của owner; tỉ lệ so với khung 116 ms là ước tính theo D-199 §1.1.
- Lần dò này do một mô hình khác với mô hình đã viết mã EPIC-036, nhưng cùng phiên và có ngữ cảnh của người viết; chưa phải rà độc lập theo D-070.
