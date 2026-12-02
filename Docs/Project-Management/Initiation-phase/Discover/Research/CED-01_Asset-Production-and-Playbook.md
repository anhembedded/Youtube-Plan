# CED-01 — Phương pháp tạo asset và playbook từ shot đến MP4

**Version:** 0.2 — 2026-11-29
**Status:** Design updated after `D-184` and `VP-025_vi` findings, ready for independent review (`EPIC-032C`). H chỉ chuyển phần được kiểm sang hướng dẫn chính thức sau F/G.
**Authority:** D-181, D-182; phân loại/profile/fps theo [D-183](../../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md); Master Look ưu tiên tham chiếu tư liệu, nhãn T8 cố định và mở bàn giao Phase 2 theo [D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md). Nguồn thực tế: [audit](CED-01_Production-Method-Audit.md), SRC-523/SRC-524/SRC-525.

## At a glance

Mặc định lấy master frame hoàn chỉnh làm chuẩn rồi dẫn xuất đúng các layer cần chuyển động. Nếu thư viện đã có asset phù hợp thì dựng composite master từ asset, không gen lại vì hình thức. Mỗi bước có đầu vào, đầu ra, phép kiểm và đường sửa. Đây là phương pháp đề xuất để thử; hình đẹp riêng lẻ hoặc tài liệu đầy đủ chưa chứng minh production readiness.

Tạo master/decompose/ghép lại rồi mới mở motion. Preview có thể dùng proxy timing có nhãn; final asset/voice/build vẫn theo HG-2. Hình lịch sử và dữ liệu luôn có nguồn riêng, không dùng generation làm bằng chứng.

## 1. Problem and criteria

| ID | Problem | Failure mode | Trace |
| :--- | :--- | :--- | :--- |
| PRB-1 | Các thành phần sinh riêng không ăn khớp | Sticker look, phối cảnh/ánh sáng/tỷ lệ lệch | O2, AC3 |
| PRB-2 | Layer không đủ vùng che khuất/camera | Lộ lỗ, mép tranh hoặc asset bị cắt qua motion | O2, R-35 |
| PRB-3 | Vòng generation/sửa không có giới hạn và số đo | Không kiểm được tính lặp lại trong C2/C3 | C2, C3, R-18 |

| ID | Criterion | Target / check | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một bố cục nhất quán | Composite lại khớp master về tiêu điểm, vị trí/tỷ lệ, horizon, hướng sáng, palette và nét vẽ; thay đổi có chủ đích được ghi | PRB-1 |
| CR-2 | Motion thực thi đủ coverage | Kiểm camera extrema, required regions và xem video toàn cảnh; 0 lỗ/cắt hình/halo/flicker chưa xử lý | PRB-2 |
| CR-3 | Có đường sửa hữu hạn và dữ liệu thật | Ghi từng attempt, thời gian thao tác/chờ/render và tối đa hai vòng sửa trước verdict | PRB-3 |

## 2. The shot packet before making images

Dùng storyboard 10 trường. Cột 5 mô tả master/composition; cột 7 ghi motion intent/recipe/timing; cột 8 dẫn asset/layer plan, evidence class, provenance/readiness và fallback. Không thêm cột. Layer plan chi tiết đặt trong scene handoff được D ánh xạ vào engine, không tạo timeline thứ hai.

Shot packet có: stable shot/beat IDs, purpose trong sequence, track/profile/version, illustration/evidence relationship, thời kỳ/địa bàn/chi tiết cần nguồn, framing/focal point, reference cần dùng, camera endpoints, yếu tố chuyển động độc lập, on-screen text/disclosure và audio intent. Dữ liệu/script/time chưa khóa được ghi provisional; không ghi file chưa có như file ready.

## 3. Visual development and reference locking

Chỉ phát triển nhân vật/môi trường/đồ vật xuất hiện trong shot/slice. Mỗi subject lặp có identity reference ID/version; địa điểm có horizon/scale/architecture reference; ánh sáng có hướng/thời điểm/palette subset; nét vẽ theo CED-01 §1–3. Reference lịch sử và reference mỹ thuật là hai vai trò riêng, ghi nguồn và giới hạn từng cái.

Khóa một bộ reference tối thiểu cho lần production: style master, subject identity nếu có, environment/object historically significant details, palette subset và lighting direction. **Quy tắc ưu tiên tham chiếu tư liệu ([D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)):** khi sinh bất kỳ asset minh họa T8 nào (`master frame` hoặc layer bổ sung), ưu tiên truyền trực tiếp ảnh/khung hình tham chiếu vật thật từ hồ sơ tư liệu (`VA-nn`, ví dụ `VA-24b`) vào bước tạo hình thay vì chỉ mô tả bằng chữ, đồng thời giữ đúng chất liệu biên tập `CED-01` (`40% Ligne Claire · 30% Mid-Century Editorial · 20% Cinematic Illustration · 10% Archival Print Texture`, bảng 9 màu, tránh trượt sang anime/Ghibli nắng vàng và bám đúng địa hình lịch sử của cảnh). Thay identity/style core sau khi đã gen layer là đổi baseline, phải ghi version và review lại những asset chịu tác động. Không bắt turnaround, nhiều góc hoặc nhiều pose nếu shot không dùng.

## 4. Production routes — choose by need

| Route | Use when | Deliverable | Avoid |
| :--- | :--- | :--- | :--- |
| Archive composition | Cần xem chứng cứ gốc hoặc context cùng thời | Archive gốc + crop/label/graphic không phá hủy nguồn | Vẽ lại tài liệu thật hoặc giả provenance |
| Single illustration | Hold/camera-only đủ truyền đạt | Một master đủ native resolution/overscan cho camera | Tách layer không có công dụng |
| Layered illustration | Depth/object/compositing có ý nghĩa | Master + required layers + restored hidden regions + aligned composite | Gen các layer độc lập không dùng master |
| Modular assembly | Có asset đã duyệt hợp period/view/light/scale/identity | Composite mới và manifest reuse lineage | Dùng cùng asset như cùng địa điểm/sự kiện khi không có chứng cứ |
| Procedural editorial | Map/chart/date/quote/timeline cần dữ liệu đúng và chỉnh được | Code/config + data/source + text editable | Để generation vẽ số liệu, nhãn địa lý hoặc trích dẫn |

Route không phải motion tier hoặc thang chất lượng. Chọn L0–L4 theo CED-01 §8 và ghi camera/recipe cụ thể; chuyển động không có hạn mức tối thiểu.

## 5. Master frame first

1. Chọn route và lịch sử/reference; mô tả một bố cục hoàn chỉnh với framing, horizon, focal point, foreground/midground/background, ánh sáng và negative space có mục đích.
2. Với illustration mới, tạo master theo STYLE_CORE/profile và reference đã khóa. Giữ text/quote/data/source label ở compositor; không gen chúng vào tranh.
3. Xem master ở full frame và kích thước xem đích: period/detail, anatomy nếu có, focal hierarchy, phối cảnh, ánh sáng, màu, texture và ý nghĩa claim. Master chưa đạt thì sửa master; không tách nhiều layer để che lỗi thiết kế.
4. Lưu master ID/version, reference inputs và status. Master là chuẩn bố cục; một bức tranh approved về craft vẫn không làm bằng chứng lịch sử.

Có thể dự tính motion envelope trước generation để chừa không gian; thứ tự ở đây không ngăn đạo diễn cân nhắc camera sớm.

## 6. Motion-driven layer decomposition

| Operation | Input | Output | Required check / failure handling |
| :--- | :--- | :--- | :--- |
| EXTRACT | Master + vùng chủ thể cần độc lập | Một asset đúng angle/scale/texture, alpha thật khi cần | So silhouette/registration với master; nếu mép không sạch, repair hoặc regenerate với master |
| INPAINT | Master/plate + occluder cần loại + reference | Clean plate phục hồi vùng sẽ lộ | Kiểm continuity địa hình/kiến trúc/ánh sáng, không bịa chi tiết mang nghĩa claim; không chỉ vá vùng ở frame đầu |
| OUTPAINT | Plate + camera envelope + style/reference | Plate mở đủ khung camera/translation | Xem toàn path/extrema; overscan 15–30% chỉ là starting target, không tự chứng minh đủ |
| REGENERATE | Master + subject/reference khóa + exact role | Layer thay thế theo cùng perspective/light/identity | Ghép vào scene trước chấp nhận, ghi lineage/attempt/version; không sửa ý đồ để hợp asset lỗi |

Gộp vật thể không cần chuyển động tương đối; ví dụ ground+tower có thể cùng layer. Tách foreground fence nếu cần parallax/occlusion. Nhân vật là full pose/state, không chia khớp/rig/deform. FX không cần gen khi procedural đã đáp ứng phong cách và evidence.

Dùng khả năng chỉnh ảnh đã được phép và công cụ tách alpha đã có khi phù hợp; không thêm dịch vụ/model/paid plan chỉ để làm bước này. Công cụ nào không đạt chất lượng thì ghi failure, không gọi thao tác đã hoàn thành vì có tên tool.

## 7. Asset preparation and recomposition QA

Kiểm file tồn tại và hash/version; native dimensions theo footprint/crop/zoom (**tối thiểu `>= 1920×1080` cho master và mọi lớp toàn khung trước camera pan/zoom + overscan, không dùng nguồn thấp hơn rồi upscale như `1672×941` làm bản đạt chuẩn**); color space đã khai; alpha thật với vùng không đục. `min alpha < 255` chỉ chứng minh có transparency, không chứng minh đúng contour, không caro/halo hoặc không mất nét.

Ghép từng lớp trên nền sáng/tối để thấy mép; ghép lại bằng đúng canvas, anchor và thứ tự của scene. So composite với master và đánh dấu khác biệt có chủ đích. Kiểm cả khung và detail: horizon/scale, source identity, texture/ink, cast/contact shadows, vùng che khuất, sự liền mạch mặt đất. Một PNG đẹp riêng không được dùng làm verdict scene.

Kiểm camera start/end và các extrema trung gian; vùng ngoài frame đầu có thể vào frame sau. Mở overscan/restore nền đúng nhu cầu; không chỉ scale toàn scene lên để giấu mọi lỗi hoặc crop đi chi tiết quan trọng.

Sau đó mới đổi status asset từ planned sang produced/QA, vẫn tách rights/evidence/historical review. Ảnh sheet/contact sheet không mặc nhiên là production asset. Bản thử có placeholder phải ghi rõ và không dùng placeholder để tuyên bố layer motion đã hoạt động.

## 8. Limited motion recipes for the pilot

Các recipe sau là tổ hợp kỹ thuật cần thử, không phải preset đã có hoặc template bố cục cứng.

| Recipe | Treatment | Intended purpose | What to test |
| :--- | :--- | :--- | :--- |
| Establishing depth | Camera push + foreground drift/parallax + restrained ambience | Định vị không gian, hướng chú ý | Foreground không trượt sai, nền kín, camera không hở mép |
| Suspense hold | Slow/held composition + light change + khoảng lặng có chủ đích | Cho người xem quan sát sự bất định trong hồ sơ | Không tạo sự kiện/giờ cụ thể không có nguồn; hình/âm không lấn narration |
| Archive inspection | Document pan/crop + readable source + highlight theo lập luận | Cho xem chứng cứ thật | Không highlight mất context, không làm document thành tranh giả |
| Data contrast | Reveal tuần tự + verified chart + typography | Làm rõ khác biệt con số và scope | Data/date/denominator/source đúng; không dùng trục hoặc montage sai nghĩa |

Implied action chỉ dùng khi cần và có nguồn: pose nguyên vẹn → insert/detail → pose khác + sound minh họa, không dùng cắt dựng để tạo sự kiện lịch sử mới. Không cần thêm pose cho pilot nếu master/parallax đã kiểm được rủi ro chính.

## 9. Reuse at three levels

Global: primitives/FX/camera/mix utility; niche: environment/objects/style references đúng lịch sử; episode: master/layers/claim-bound data. Một registry hiện có giữ scope/lineage và variant, không dựng một hệ asset thứ hai.

Trước reuse so period, địa bàn, architecture/uniform/equipment, angle, lighting, scale/identity và ý nghĩa người xem suy ra. Đổi ánh sáng có thể dùng compositing nếu vẫn đúng style và nhận diện; đổi view/pose/hidden regions có thể cần asset mới. Không dùng asset để ngầm nói hai nơi là một.

## 10. End-to-end playbook and stage boundary

| Step | Input → output | Exit check | Stage |
| :--- | :--- | :--- | :--- |
| 1. Bind shot/reference | Approved upstream → shot packet + reference lock | Purpose/grounding/profile có căn cứ, pending rõ | Layer 6 |
| 2. Choose route/master | Packet → master proposal/composite | Craft/evidence check trước decomposition | Layer 6 |
| 3. Motion and layers | Master + camera intent → layer/asset plan | Chỉ tách cần thiết, coverage/timing/fallback rõ | Layer 6 |
| 4. Preview realization | Required trial assets → recomposite + motion sample + sound | Xem video thực, ghi điều đã/không kiểm; 2 vòng sửa tối đa | Layer 6 preview; F/G |
| 5. Sequence preview | Representative shots → moving preview 60–90 giây | Continuity, archive/art/data, timing và sound thật/proxy có nhãn | Layer 6; I/QG-6 |
| 6. Independent review | Pre-production package → 5-lens verdict | QG-7 rồi Owner HG-2, không thêm role/gate | Layer 7 |
| 7. Final realization | HG-2 signed + locked timing → final assets/composite/mix/render | Resolve deferred checks, lint và scene-first | Layer 8 |
| 8. Export QC | Actual MP4 → final QC/publish handoff | Technical/video review và Owner HG-3 thật | Layer 8 |

Technical preview không được ghi thành final build hoặc nghiệm thu toàn tập. Voice-free storyboard frame không chứng minh audio/moving preview. Một cảnh đủ kỹ thuật không tự ký các gate nội dung của video.

## 11. Measurement, bounded repair and fallback

Ghi đơn vị và basis: thao tác của Owner/producer (phút), generation wait (giây/phút), render wall time, cache warm/cold, số call/variant/output accepted/rejected, lý do reject, reuse assets và chi phí biết được. Quota/rate limit không tính như ảnh được gen thành công; khoản chi chưa biết ghi Unknown. Không biến elapsed chat thành tổng giờ lao động.

Mỗi trial tối đa hai vòng repair trước verdict theo PRO-012. Trong mỗi vòng xác định một defect chính, sửa asset/config ở nơi gây lỗi, dựng lại sample có ảnh hưởng. Sau hai vòng chưa đạt thì ghi failure và đề xuất thay đổi route/treatment; không âm thầm flatten, bỏ motion hay giảm payoff. Chỉ fallback đã được duyệt và thực thi được mới dùng.

## 12. Document responsibility map and readiness

| # | Trách nhiệm đề xuất | Nơi nằm trong hệ thống / tài liệu | Trạng thái |
| :--- | :--- | :--- | :--- |
| 1 | Triết lý, style, 9 màu, `24 fps` và phân loại `T8` | [CED-01 Framework](../Frameworks/CED-01_Cinematic-Editorial-2D.md) & [Design B](CED-01_Integrity-and-Profile-Design.md) (`D-181`, `D-183`) | Đã duyệt định nghĩa; H đồng bộ guide |
| 2 | Gói mô tả cảnh (`shot packet`, 10 cột storyboard, không timeline thứ 2) | Playbook §2 (`this doc`) | Design ready |
| 3 | Phát triển thị giác & ưu tiên tham chiếu vật thật từ tư liệu (`D-184`) | Playbook §3 & §5 (`this doc`, `D-184`) | Design ready |
| 4 | Phân luồng Route (Archive / Single / Layered / Modular / Procedural) | Playbook §4 (`this doc`) | Design ready |
| 5 | Thao tác `EXTRACT / INPAINT / OUTPAINT / REGENERATE` & native `>= 1080p` QA | Playbook §5–§7 (`this doc`) | Design ready |
| 6 | Thủ pháp & công thức chuyển động (`L0–L4`, giữ nguyên không lập `M0–M4`) | Playbook §8 (`this doc`) | Design ready |
| 7 | Tái sử dụng 3 cấp (Global / Niche / Episode) & Asset Contract / Bridge `vidkit` | Playbook §9 (`this doc`) & [Scene Contract](CED-01_Asset-and-Scene-Contract.md) (`D`) | Design ready |
| 8 | Quy trình 8 bước đầu-cuối, đo lường và sửa tối đa 2 vòng | Playbook §10–§11 (`this doc`) | Design ready |

Như vậy cả tám trách nhiệm đều có vị trí rõ ràng mà không phải tạo tám file rời trùng lặp hoặc sao chép style bible.

**Design exit:** đủ phương pháp để D khóa scene/asset contract và F thực hiện thử, không còn bước “tự nghĩ cách gen/ghép” không có hướng xử lý; `EPIC-029/030/031` đã hoàn tất trên `main` (`b12b1851`), cung cấp sẵn tách tệp cảnh `include` (`VK-99`), `video-storyboard --scenes` (`VK-101`), `scene_schema`/`video-describe` (`VK-98`) và `--json` (`VK-100`). **Readiness exit:** chỉ sau sample và pilot đạt với evidence; hiện chưa đạt.

**Điều kiện D-181 ([D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)):** Owner đã mở bàn giao Phase 2 cho `E/F/G` dùng playbook này cùng bộ `vidkit` hiện có (nhãn `Minh họa nghệ thuật` dùng dòng chú thích nhỏ gọn cố định `0.0s → cuối cảnh`, không hộp xám to đè hình và không fade mất). Trước khi mở pilot dài I vẫn giữ `HG-1`/`HG-2` theo quy trình.

**Next:** D chọn scene và contract hữu hạn; E chỉ làm gap có bằng chứng; F/G kiểm một cảnh. H chuẩn hóa guide chính thức theo bài học thực tế rồi I/J kiểm đoạn dài. Không mở toàn tập trong epic này.
