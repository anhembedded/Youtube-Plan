# CED-01 — Thiết kế phân loại minh họa và ràng buộc profile

**Version:** 0.1 — 2026-11-29
**Status:** Thiết kế §2–4 đã được Owner duyệt theo [D-183](../../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md). Tài liệu này giữ bản thiết kế/nghiên cứu; nguồn chính thức được H đồng bộ, chưa gọi production đã kiểm định.
**Authority:** [D-182](../../../../Decisions/D-182_ced01-production-method-epic-scope.md) cho phép thiết kế trong OPT-B; T8 và cập nhật acceptance cụ thể vẫn chờ Owner theo PRO-012 §5.

## At a glance

**Đề xuất:** Thêm T8 cho minh họa nghệ thuật không làm bằng chứng; giữ nguyên cấm T7 và RED-03; bind profile riêng với format; áp dụng 24 fps cho CED-01 theo D-181, giữ mặc định 30 fps cho profile còn lại. Đây là thiết kế cụ thể để Owner duyệt trước khi áp dụng.

**Kế thừa:** [CED-01](../Frameworks/CED-01_Cinematic-Editorial-2D.md) vẫn là nguồn duy nhất của style/palette/motion policy; không ban hành lại CED-MOTION-001 hay M0–M4.

**Next:** Owner đã chọn OPT-A ở §8 (Q-040 đóng, D-183). Trong lúc chờ, không sửa taxonomy hoặc cho T8 qua gate; C/D được tiếp tục sau khi khóa contract.

## 1. Problem, evidence and criteria

Căn cứ thực tế: [audit](CED-01_Production-Method-Audit.md) §2–5 và [SRC-524](../../../../Evidence/SRC-524.txt). Workflow02/06/07, dossier và checklist niche dùng T1–T6; trang HTML nhận regex T[1-7]. D-181 cho phép CED-01 nhưng không làm những điểm bàn giao đó tự hỗ trợ T8. Workflow08 QG8-CRIT-1 ghi 30 fps trong khi CED-01 §14 và spike dùng 24 fps.

| ID | Problem | Consequence | Trace |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tranh mới chưa có loại mô tả đúng bản chất | Gán vào tư liệu cùng thời hoặc tái dựng kỹ thuật ngoài mức chứng cứ | C5, R-8, R-33 |
| PRB-2 | Format, phương pháp dựng và fps chưa được bind nhất quán | Cấu hình đúng profile vẫn bị kết luận sai hoặc thiếu provenance | O2, AC3 |
| PRB-3 | Checklist hoặc config có thể bị hiểu là bằng chứng đã kiểm | Tự khai báo alpha/skeletal-free thay cho kiểm thực tế | C5, O3 |

| ID | Criterion | Check | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không biến tranh thành bằng chứng | Có positive/negative examples, labels và claim limitation | PRB-1 |
| CR-2 | Độc lập các loại quyết định | Format, visual profile/version, evidence class, rights và readiness là các trường riêng | PRB-2 |
| CR-3 | Bảo toàn hệ thống hiện có | Giữ 8 tầng/5 role/10 trường, legacy dự án cũ vẫn đọc được | PRB-2 |
| CR-4 | Chỉ xác nhận điều đã kiểm | Validation + inspect code + actual alpha/composite/video; không boolean-only | PRB-3 |

## 2. Proposed T8 definition

**Canonical class:** `T8-STYLIZED-ILLUSTRATION`.

> Original stylized artistic illustration, created or commissioned in the present and visibly distinct from historical camera evidence. It is non-evidentiary: it may orient, explain, convey scale or provide a disclosed artistic treatment, but cannot establish an historical claim. Historically meaningful details require cited grounding, and motion, montage, text and sound must remain within the documented claim boundaries.

| Property | Proposed requirement | Verification |
| :--- | :--- | :--- |
| Nature / evidence | Minh họa nghệ thuật hiện tại; không phải tư liệu gốc hoặc bằng chứng độc lập | Asset class + role + claim limitation trong dossier |
| Generation | Có thể source/commission/generate/derive trong phạm vi quyền đã duyệt | Provenance, reference, tool/method, version/transform, rights record |
| Historical detail | Người thật/khí tài/quân phục/kiến trúc/địa bàn mang nghĩa lịch sử có nguồn grounding | Đối chiếu source IDs; chi tiết không biết phải bỏ/khái quát hóa có nhãn hoặc quay lại evidence |
| Archive imitation | Cấm giả ảnh/chân dung tư liệu; nhãn “minh họa” không cứu một T7 | Reviewer xem treatment, khung hình, label, edit và sound tổng thể |
| Event implication | Không dựng hành động/sự kiện cụ thể không có nguồn rồi trình bày như đã xảy ra | Claim_refs + forbidden_implications; review đúng context lời và cắt dựng |
| Human dignity | Không bịa tâm lý/cảm xúc của người thật hoặc nhóm người như dữ kiện | Giữ RED-03; tư thế/biểu cảm không suy ra động cơ không có nguồn |
| Disclosure | VI: **Minh họa nghệ thuật**; EN: **Artistic illustration** khi track đó cho phép | Hiện trong shot T8 đủ để đọc ở kích cỡ xem đích; generic endcard không thay thế |
| Track restriction | Profile/track phải cho phép illustration; AMN-13 EN vẫn không dùng T8 | D-181, profile binding trước QG-6 |

### 2.1 Boundary cases

| Case | Class / decision | Why |
| :--- | :--- | :--- |
| Ảnh gốc đúng sự kiện | T1 | Chứng cứ lịch sử phù hợp claim, quyền và provenance được kiểm |
| Ảnh cùng thời khác địa bàn | T2 có nhãn bối cảnh | Không trở thành ảnh đúng sự kiện do crop hoặc animation |
| Bản đồ theo dữ liệu có nguồn | T4 | Giữ nhãn ngày/nguồn và ranh giới bất định, text/data không nhờ sinh ảnh |
| Mô hình tái dựng cơ chế/bố cục đã có chứng cứ | T5 | Chỉ khi các chi tiết được khẳng định nằm trong dữ kiện đã xác minh |
| Tranh có nét vẽ rõ, làng quê khái quát đúng thời kỳ, không gán sự kiện cụ thể | T8 nếu định nghĩa được duyệt | Nguồn chi tiết lịch sử + nhãn; cảnh là diễn giải nghệ thuật, không chứng minh ngôi làng thật có bố cục đó |
| Tranh chòi canh kèm tiếng bước chân/khám xét rồi lời dẫn ngụ ý một vụ kiểm tra có thật chưa có nguồn | Reject treatment | Nhãn T8 không cho phép tạo thêm sự kiện bằng montage/audio |
| Ảnh AI tả thực bạc màu như ảnh báo cũ | T7 / BLOCKED | Nhãn nghệ thuật không hợp thức hóa giả tư liệu |
| Gương mặt nhân vật thật thể hiện sợ hãi/căm giận được trình bày như trạng thái lịch sử nhưng không có căn cứ | Reject under RED-03 | Không lấy phong cách cách điệu để vượt hàng rào tâm lý |

### 2.2 Mixed shots and inherited material

Phân loại theo asset, không ép cả shot vào một nhãn. Shot có tranh T8 dưới thẻ tài liệu T1 giữ cả hai: tài liệu gốc không bị công cụ vẽ lại, nhãn/source của T1 tách rõ khỏi nhãn tranh; review quan hệ ghép không tạo claim sai. Layer dẫn xuất giữ lineage và giới hạn của asset gốc. Cảnh T8 không tự kéo mọi texture/overlay trở thành chứng cứ.

Quyền và readiness độc lập evidence class: `planned` không thành `cleared`; có file không chứng minh được quyền; `RGBA` không chứng minh mép sạch; có reference không đồng nghĩa reference được phép tái sử dụng trong phim. Phần ghi nguồn đầy đủ nằm ở dossier, giữ mã VA hiện hành.

## 3. Profile binding and motion names

- Giữ `ACTIVE_DIRECTING_PROFILE`, `ACTIVE_STORYBOARD_PROFILE`, `ACTIVE_PRODUCTION_PROFILE` cho Short/Long hiện có.
- Bind `VISUAL_REALIZATION_PROFILE: CED-01` và version ở Blueprint Module 4, storyboard/audio header, scene handoff và final QC. Chỉ track minh họa được duyệt mới chọn profile này; track EN AMN-13 giữ archive-only.
- Giữ L0–L4 đúng nghĩa trong CED-01 §8. M0–M4 trong attachment là ví dụ phương pháp, **không thêm hệ enum thứ hai**. Camera-only và recipe được mô tả ở motion intent; D chỉ rõ cách biểu diễn mà không tự gán các tier tương đương sai nghĩa.
- Production route trả lời cách có asset; motion level/recipe trả lời cách tạo chuyển động. Không đặt chỉ tiêu tối thiểu animation mỗi shot hoặc bắt mọi scene tách layer.
- Không copy palette/style core vào mỗi workflow; link profile/version. Art-direction decisions của niche/episode vẫn thuộc Blueprint.

## 4. Exact frame-rate change proposed

**Existing authority:** D-181 chọn CED-01 `1920×1080 @ 24 fps`; spike cũ có 24 fps thực tế. Điều này không chứng minh mọi profile được đổi về 24.

**Proposed replacement in WORKFLOW_08 QG8-CRIT-1:**

> Master `.mp4` matches the approved production format and visual realization profile: at least 1080p, H.264/AAC, 0 dropped frames; frame rate defaults to 30 fps unless an explicit approved profile requires another value. CED-01 uses 24 fps under D-181. Verify the exported rate, configured project rate, motion-render requests and frame counts agree; never transcode merely to make a checklist appear to pass.

H đồng bộ final-QC template và validator nào audit D xác nhận thực sự kiểm fps. D giữ một fps trong composition/request/render; không 24→30 giữa pipeline, không hạ minimum resolution. Dự án legacy không chọn CED giữ expectation cũ.

## 5. Rule and gate integration design

| Change | Proposed binding | Acceptance / proof |
| :--- | :--- | :--- |
| RULE-06-REALIZATION-PROFILE | Bind approved profile/version + niche/Blueprint trước treatment | QG6-CRIT-1; manifest/header và đúng track |
| RULE-06-LAYER-CONTRACT | Chỉ tách khi cần motion/composite; ghi asset role/order/alpha/mask/coverage/overscan/timing | QG6-CRIT-1/7/9/10 nếu phù hợp; so master/preview và review dependencies |
| Existing visual integrity rules | T8 sau duyệt; giữ T7/RED-03; asset + mixed-shot provenance | QG2/QG6/QG7 liên quan, case T8+T1 và T7 bị từ chối |
| Existing preview rules | Ghép đúng required layers, không badge/PNG-only certification | QG6 moving preview thật, pending asset/fallback có nhãn |
| Existing engineering fidelity | Kiểm actual required asset, full motion, alpha/ordering/coverage/texture/audio; chỉ fallback đã duyệt | QG8 criterion hiện hữu mở rộng; không thêm gate/role |
| CED-MOTION-001 | Dùng policy hiện có; không ban hành CED-R01..07 trùng | H/D chọn tập operation hữu hạn, E test/inspect code, G/J review độc lập |

Rule mới chỉ là proposal trong thiết kế này; H mới sửa workflow sau Owner duyệt. Mỗi rule/criterion có một nơi chính; gate index dẫn tới workflow, không lặp toàn bộ bảng.

## 6. Concrete impact and verification cases

Áp dụng danh mục audit §3: niche-template và AMN-13 Layer 0/evidence/style liên quan; workflow02/03/06/07/08; dossier/storyboard/final-QC template; các hướng dẫn thực thi liên quan; `storyboard_html.py` badge; schema/runtime phần D xác định. Audit đã tìm defect cụ thể ở Tầng 4: procedure 3.8 chỉ nêu planned T4/T5 và template Visual Anchor T1–T6; H mở rộng representation được duyệt, giữ nguyên 8 cột, beat và evidence. Tầng 5 không có lý do viết lại narration. Template 07_REVIEW_REPORT dòng59/94 cùng mở enum đã duyệt; template 08_FINAL_QC dòng 25/69 cùng phải theo scoped fps. Hướng dẫn build-evidence-ledger/review-preproduction cũng có enum cũ cần đồng bộ.

| Case | Expected outcome | Responsible task |
| :--- | :--- | :--- |
| T8 hợp lệ trong VI + đủ provenance | Nhãn đọc được, readiness riêng, HTML có badge | H + F/I |
| T8 trong AMN-13 EN | Reject, không render vào bản EN | E/H |
| T7 dù gắn nhãn T8 ở metadata | Bị review chặn; class claim không thay actual appearance | G/J |
| Asset planned nhưng chưa có file/rights | Chưa marked cleared; fallback/dependency theo gate | H/G |
| Bool skeletal-free nhưng component tùy ý | Không đủ chứng minh; inspect registered component + allowed config | D/E/G |
| CED24 project nhưng request/export30 | Fail consistency | D/E/G |
| Legacy30 không chọn CED | Giữ expectation30 | E/H regression cần thiết |
| T8 cùng T1, tài liệu thật bị gen lại | Reject representation của chứng cứ | G/J |

## 7. What remains open

Không thay policy chi tiêu/platform; không kết luận về luật/quyền AI hiện hành từ thiết kế này. Các quyền asset cụ thể vẫn phải kiểm theo cơ chế đã duyệt. Chưa có master CED được nghiệm thu, chưa có bộ layer CED mới hoặc cost benchmark.

Không đòi một engine bất khả kiểm mọi JavaScript: whitelist/config test chỉ chứng minh đường đã chọn; source review và motion sample vẫn cần để thực thi CED-MOTION-001.

## 8. Decision — Q-040 closed, D-183

| Option | Benefit | Cost / risk | Recommendation |
| :--- | :--- | :--- | :--- |
| OPT-A — duyệt T8 ở §2 và scoped fps ở §4, cùng profile binding §3 | Có phân loại đúng tranh; giải quyết xung đột trước khi mở pilot | Phải đồng bộ H và kiểm D/E, chưa khóa style hoặc readiness | Đề xuất |
| OPT-B — giữ taxonomy và criterion hiện tại, chưa mở production T8 | Ít thay đổi live rules | Pilot nghệ thuật còn chặn; chỉ dùng representation vốn đã hợp lệ, không gán ép T2/T5 | Có thể chọn nếu muốn giữ phạm vi hẹp |

Duyệt gói này không ký HG-1/HG-2/HG-3, không duyệt tài sản/chi phí mới và không tuyên bố style/pipeline Locked. Đây là phần định nghĩa và acceptance cụ thể PRO-012 §5 đã giữ quyền quyết cho Owner; không hỏi lại quyền thực hiện cả epic.

**Outcome:** Owner chọn OPT-A ngày 2026-11-29 (D-183). Tiếp tục C/D; H đồng bộ nguồn chính thức khi tới lượt. Duyệt định nghĩa không bằng nghiệm thu hình hoặc motion.
