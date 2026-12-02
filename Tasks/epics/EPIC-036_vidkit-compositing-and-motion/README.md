# EPIC-036 — `vidkit` có đủ khả năng của một app dựng kiểu After Effects: lớp cha, bám chuyển động, lớp điều chỉnh, hiệu ứng, ghép màu chất lượng cao

- **Status:** 🟡 23/23 task xong; chờ owner duyệt đóng epic và các mục còn mở ([D-200](../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md)).
- **Origin:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* ([SRC-542](../../../Docs/README.md#7-source-register)), sau khi nói rõ chỉ muốn tính năng của app dựng kiểu After Effects, không lấn sang việc của kênh (ảnh bìa, giữ chân, cắt Short không thuộc epic này).
- **North star:** [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) (năm nguyên tắc AI-first, module `intent`; mục §10 quy tắc mã owner đã duyệt), [D-197](../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) (14 khả năng của EPIC-035), [D-076](../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md); kiến trúc `tools/vidkit/docs/SAD.md`.
- **Phases:** Charter: bỏ, owner duyệt thẳng phạm vi (SRC-542) · Discover: bỏ, dữ kiện là mã hiện có, soát 2026-12-02 ở §2 · De-risk: trong EPIC-036A (đo banding ở cảnh tối, thử bám chuyển động bằng OpenCV, đo chi phí dựng của particle, puppet warp, DOF trước khi khóa) · Decisions: một bản ghi thiết kế do EPIC-036A viết.
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** chưa có; EPIC-036A viết bản ghi thiết kế 13 khả năng.
- **Dependencies:** [EPIC-035](../EPIC-035_vidkit-ai-first-engine/README.md) (đã đóng 2026-12-02): module `intent`, keyframe và kiểu vào ra cho mọi lớp, mask và blend, hình vẽ neo vào hiện vật, 2.5D, mẫu cảnh có tham số, `video-motion`. Mọi khả năng của epic này xây trên chúng, không làm bản thứ hai.

---

## 1. Decisions already made
1. **Chỉ tính năng của app dựng**, không có gì thuộc về kênh hay nền tảng đăng (owner, 2026-12-02).
2. **Mọi khả năng theo năm nguyên tắc của D-196** và mục §10 của `.agents/rules/vidkit-code-rules.md`: ý định có tên trước, khóa thô là lối thoát; mặc định từ gói ngách; kiểm được không cần mắt (`--info`, lint, `video-motion`, `--compare`); lỗi có `pointer` và `fix`; sửa một dòng.
3. **13 khả năng** (bảng so với After Effects, 2026-12-02): parenting và null object; motion tracking; adjustment layer; đường cong easing tùy ý; bộ hiệu ứng ánh sáng và chất liệu dùng chung; particle; puppet và mesh warp; time remap, freeze frame, reverse; trim path và write-on cho mọi đường; camera 3D có độ sâu trường ảnh; chuyển động theo âm thanh; ghép màu tuyến tính 16 bit; xuất có kênh alpha và proxy.
4. **Không thêm gói bên thứ ba** khi owner chưa duyệt. Soát 2026-12-02: OpenCV là phụ thuộc tùy chọn đang dùng; NumPy có trên máy nhưng chưa khai báo trong `tools/vidkit/pyproject.toml`. Thiết kế nào cần NumPy hay gói mới thì A hỏi owner bằng một câu `Q-nnn`.
5. **Ảnh vàng (golden) không đổi** khi khả năng mới tắt. Ghép màu 16 bit là ngoại lệ có thể đổi ảnh vàng: A phải nêu cách bật dần và lý do ghi ở `GOLDEN.md`.
6. Các task cài đặt sửa chung `layer_factories.py`, danh mục khóa, `intent_keys`, USAGE, `KEYS.md`, `use-vidkit`, nên chạy **một chuỗi** theo thứ tự A chốt.

## 2. Goals — measurable
| Metric | Today (soát mã 2026-12-02) | When the epic is done |
| :--- | :-: | :-: |
| Lớp đi theo lớp khác (parenting) | Không có | Có, khai bằng `parent` |
| Ghi chú bám vật đang chuyển động trong clip | Không có | Có; sai số vị trí đo được (A đặt đích, ví dụ dưới 2% chiều rộng khung) |
| Hiệu ứng áp cho một đoạn mọi lớp bên dưới | Không có | Có (adjustment layer) |
| Kiểu easing | 3 kiểu cố định (`smooth`, `linear`, `curve`) | Đường cong tùy ý có tên trong gói; `video-motion` báo đỉnh tốc độ |
| Hiệu ứng ánh sáng, chất liệu dùng chung | 0 (chỉ nằm trong vài FX riêng) | Bộ hiệu ứng có tên, gắn được vào mọi lớp |
| Particle, puppet warp, camera 3D có DOF, chuyển động theo âm thanh | Không có | Có, mỗi thứ có đầu ra kiểm bằng dữ liệu |
| Time remap, freeze, reverse cho footage | Không có | Có, neo vào mốc lời |
| Trim path cho đường và gạch chân | Chỉ tuyến bản đồ | Mọi lớp hình vẽ |
| Banding ở cảnh tối và chuyển màu | Chưa đo (ghép 8 bit sRGB) | Đo ở A; sau epic giảm theo đích A đặt; có lint |
| Xuất có alpha, proxy | Chỉ `.mkv` H.264 | Thêm chuỗi PNG có alpha hay ProRes 4444; proxy cho xem nhanh |
| Gói mới thêm | 0 | 0, trừ khi owner duyệt |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-036A](completed/EPIC-036A_design-thirteen-capabilities.md) | Thiết kế 13 khả năng theo D-196, đo trước banding, bám chuyển động, chi phí dựng; chốt thứ tự (`Design` · Reasoning: `High`) | EPIC-035 | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-036B](completed/EPIC-036B_review-design.md) | Rà độc lập bản thiết kế của A (`Review` · Reasoning: `High`) | A | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036L](completed/EPIC-036L_linear-sixteen-bit-compositing.md) | Ghép màu tuyến tính 16 bit, lint banding (`Execution` · Reasoning: `High`) | B (thứ tự) | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-036J](completed/EPIC-036J_motion-tracking.md) | Bám chuyển động trên footage (`Execution` · Reasoning: `High`) | B (thứ tự) | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-036C](completed/EPIC-036C_parenting-and-null.md) | Lớp cha và null object (`Execution` · Reasoning: `High`) | B | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036D](completed/EPIC-036D_adjustment-layer.md) | Adjustment layer (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036K](completed/EPIC-036K_puppet-and-mesh-warp.md) | Puppet và mesh warp cho ảnh tĩnh (`Execution` · Reasoning: `High`) | B (thứ tự) | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036M](completed/EPIC-036M_camera-3d-and-depth-of-field.md) | Camera 3D, độ sâu trường ảnh (`Execution` · Reasoning: `High`) | B (thứ tự) | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036G](completed/EPIC-036G_light-and-texture-effects.md) | Bộ hiệu ứng ánh sáng và chất liệu dùng chung (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036H](completed/EPIC-036H_particles.md) | Particle có hạt giống cố định (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036E](completed/EPIC-036E_easing-curves.md) | Đường cong easing tùy ý có tên (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036F](completed/EPIC-036F_trim-path-and-write-on.md) | Trim path và write-on cho mọi đường (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036I](completed/EPIC-036I_time-remap-freeze-reverse.md) | Time remap, freeze frame, reverse cho footage (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036N](completed/EPIC-036N_audio-reactive-motion.md) | Chuyển động theo âm thanh (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036O](completed/EPIC-036O_alpha-export-and-proxy.md) | Xuất có alpha và proxy (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036P](completed/EPIC-036P_guides-and-workflows.md) | Đưa vào hướng dẫn và quy trình dùng `vidkit` (`Execution` · Reasoning: `Medium`) | C đến O | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036Q](completed/EPIC-036Q_review-c-to-p.md) | Rà độc lập C đến P (`Review` · Reasoning: `High`) | P | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036R](completed/EPIC-036R_transform-per-layer.md) | Một biến đổi cho mỗi lớp, có điểm neo (D-200 PRB-1) (`Execution` · Reasoning: `High`) | Q | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-036S](completed/EPIC-036S_group-layer-and-alpha.md) | Lớp nhóm và bộ lọc giữ kênh alpha (D-200 PRB-2, PRB-3) (`Execution` · Reasoning: `High`) | R | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036T](completed/EPIC-036T_track-on-null.md) | Bám chuyển động gắn trên lớp `null` và `LINT-TRACK-LOST` (D-200 PRB-1) (`Execution` · Reasoning: `High`) | R | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036U](completed/EPIC-036U_pack-defaults.md) | Mặc định ở gói cho G, J, K, L, M, N, O (D-200 §4) (`Execution` · Reasoning: `High`) | S, T | 🟢 | ✅ Done (2026-12-02) |
| [EPIC-036V](completed/EPIC-036V_remaining-deviations.md) | Các lệch còn lại theo D-200 §6 (`Execution` · Reasoning: `High`) | U | 🟡 | ✅ Done (2026-12-02) |
| [EPIC-036W](completed/EPIC-036W_remeasure-and-review.md) | Đo lại D-200 §2 và rà độc lập R đến V (`Review` · Reasoning: `High`) | V | 🟡 | ✅ Done (2026-12-02) |

Thứ tự chạy của C đến O do A chốt ([D-199](../../../Docs/Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) §2.1): C, D, E, F, G, H, I, K, M, N, O, J, L; C, D, E làm nền vì J, K, M, N dựa vào lớp cha và đường cong; J và L cuối vì chờ owner (Q-047, Q-048). Q-047 đến Q-049 đã đóng (SRC-543); cả 13 task chờ rà của B.

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | Bản ghi thiết kế của A đạt rà độc lập; số đo trước (banding, bám chuyển động, chi phí dựng) có trong bản ghi; câu hỏi owner có `Q-nnn` và câu trả lời; C đến P đặt `Ready` | Biên bản B; DoR từng task |
| Triển khai | 13 khả năng chạy trên một dự án dọc và một dự án ngang thật; mỗi khả năng có đầu ra kiểm bằng dữ liệu; ảnh vàng không đổi khi tắt; bốn mức test sạch | Mục 6 của C đến O |
| Đưa vào quy trình và rà | Hướng dẫn nêu ý định và khả năng ở đúng bước; Q không còn lỗi chặn | Mục 6 của P; biên bản Q |

## 5. Out of scope
Việc của kênh: ảnh bìa, đọc số giữ chân, cắt Short từ video dài, sổ nguồn bản quyền (chờ đề xuất riêng nếu owner muốn). Rotoscoping bằng mô hình AI, ước độ sâu bằng mô hình (cần gói mới, owner duyệt). Giao diện kéo thả.

## Notes (newest first)
- **2026-12-02** — Dò lại thiết kế cả epic ([D-200](../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md)): một nhãn có `scale` tốn 60 ms mỗi khung 1080p (đích `react` dưới +2%), phóng và xoay lấy tâm khung thay vì tâm lớp, bộ lọc làm mất alpha, lớp đọc phần bên dưới không bọc được. Đề xuất OPT-B, sáu task R đến W, chờ owner.
- **2026-12-02** — Lập epic. Soát mã sau EPIC-035: không có lớp cha, bám chuyển động, adjustment layer, easing bezier, particle dùng chung, warp ngoài affine, time remap, trim path ngoài bản đồ, camera 3D, DOF, chuyển động theo âm thanh, ghép 16 bit, xuất có alpha.
