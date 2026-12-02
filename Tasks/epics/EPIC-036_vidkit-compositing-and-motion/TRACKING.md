# EPIC-036 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (23/23)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

Các bar là ngày dự kiến, chạy một chuỗi; thứ tự C đến O do EPIC-036A chốt (D-199 §2.1): C D E F G H I K M N O J L; J và L cuối vì chờ owner.

```mermaid
gantt
    title EPIC-036 - vidkit compositing va chuyen dong
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lap epic                               :done, s1, 2026-12-02, 1d

    section Design
    EPIC-036A Thiet ke 13 kha nang          :done, a, 2026-12-02, 1d
    EPIC-036B Ra doc lap thiet ke           :done, b, 2026-12-02, 1d

    section Work
    EPIC-036C Lop cha va null               :done, c, 2026-12-02, 1d
    EPIC-036D Adjustment layer              :done, d, 2026-12-02, 1d
    EPIC-036E Duong cong easing             :done, e, 2026-12-02, 1d
    EPIC-036F Trim path va write-on         :done, f, 2026-12-02, 1d
    EPIC-036G Hieu ung anh sang chat lieu   :done, g, 2026-12-02, 1d
    EPIC-036H Particle                      :done, h, 2026-12-02, 1d
    EPIC-036I Time remap freeze reverse     :done, i, 2026-12-02, 1d
    EPIC-036K Puppet va mesh warp           :done, k, 2026-12-02, 1d
    EPIC-036M Camera 3D va DOF              :done, m, 2026-12-02, 1d
    EPIC-036N Chuyen dong theo am thanh     :done, n, 2026-12-02, 1d
    EPIC-036O Xuat alpha va proxy           :done, o, 2026-12-02, 1d
    EPIC-036J Bam chuyen dong               :done, j, 2026-12-02, 1d
    EPIC-036L Ghep mau 16 bit               :done, l, 2026-12-02, 1d

    section Close
    EPIC-036P Huong dan va quy trinh        :done, p, 2026-12-02, 1d
    EPIC-036Q Ra doc lap C den P            :done, q, 2026-12-02, 1d
    section Sua thiet ke D-200
    EPIC-036R Một biến đổi cho mỗi lớp, có điểm   :done, r, 2026-12-02, 1d
    EPIC-036S Lớp nhóm và bộ lọc giữ kênh alpha   :done, s, 2026-12-02, 1d
    EPIC-036T Bám chuyển động gắn trên lớp null  :done, t, 2026-12-02, 1d
    EPIC-036U Mặc định ở gói cho G, J, K, L, M,   :done, u, 2026-12-02, 1d
    EPIC-036V Các lệch còn lại theo D-200 §6  :done, v, 2026-12-02, 1d
    EPIC-036W Đo lại D-200 §2 và rà độc lập R đế  :done, w, 2026-12-02, 1d
    Dong epic                              :milestone, m1, after w, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-036A](completed/EPIC-036A_design-thirteen-capabilities.md) | Thiet ke 13 kha nang | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-036B](completed/EPIC-036B_review-design.md) | Ra doc lap thiet ke | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036C](completed/EPIC-036C_parenting-and-null.md) | Lop cha va null | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036D](completed/EPIC-036D_adjustment-layer.md) | Adjustment layer | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036E](completed/EPIC-036E_easing-curves.md) | Duong cong easing | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036F](completed/EPIC-036F_trim-path-and-write-on.md) | Trim path va write-on | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036G](completed/EPIC-036G_light-and-texture-effects.md) | Hieu ung anh sang chat lieu | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036H](completed/EPIC-036H_particles.md) | Particle | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036I](completed/EPIC-036I_time-remap-freeze-reverse.md) | Time remap freeze reverse | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036J](completed/EPIC-036J_motion-tracking.md) | Bam chuyen dong | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-036K](completed/EPIC-036K_puppet-and-mesh-warp.md) | Puppet va mesh warp | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036L](completed/EPIC-036L_linear-sixteen-bit-compositing.md) | Ghep mau 16 bit | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-036M](completed/EPIC-036M_camera-3d-and-depth-of-field.md) | Camera 3D va DOF | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036N](completed/EPIC-036N_audio-reactive-motion.md) | Chuyen dong theo am thanh | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036O](completed/EPIC-036O_alpha-export-and-proxy.md) | Xuat alpha va proxy | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036P](completed/EPIC-036P_guides-and-workflows.md) | Huong dan va quy trinh | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036Q](completed/EPIC-036Q_review-c-to-p.md) | Ra doc lap C den P | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036R](completed/EPIC-036R_transform-per-layer.md) | Một biến đổi cho mỗi lớp, có điểm neo (D | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-036S](completed/EPIC-036S_group-layer-and-alpha.md) | Lớp nhóm và bộ lọc giữ kênh alpha (D-200 | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036T](completed/EPIC-036T_track-on-null.md) | Bám chuyển động gắn trên lớp `null` và ` | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036U](completed/EPIC-036U_pack-defaults.md) | Mặc định ở gói cho G, J, K, L, M, N, O ( | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-036V](completed/EPIC-036V_remaining-deviations.md) | Các lệch còn lại theo D-200 §6 | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-036W](completed/EPIC-036W_remeasure-and-review.md) | Đo lại D-200 §2 và rà độc lập R đến V | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-02 | Scaffold | Owner mở epic (SRC-542) cho 13 khả năng kiểu After Effects còn thiếu sau EPIC-035; 17 task: A thiết kế và đo trước, B rà, C đến O cài đặt, P hướng dẫn, Q rà. |
| 2026-12-02 | EPIC-036A | Đo trước ba chỗ (banding: ghép 16 bit không thêm mức xám; bám chuyển động: Lucas-Kanade 1,18 px; chi phí dựng); viết D-199 (Proposed), `VK-128..140`, DoR của C đến O; mở Q-047, Q-048, Q-049; C đến O giữ `Blocked` |
| 2026-12-02 | EPIC-036W | Rà độc lập R đến V, sửa B1, B2, N1 đến N6, đo lại chi phí; đóng EPIC-036W |
| 2026-12-02 | EPIC-036V | Các lệch còn lại (một phần). |
| 2026-12-02 | EPIC-036U | Mặc định ở gói (VK-144). |
| 2026-12-02 | EPIC-036T | Bám trên lớp null và LINT-TRACK-LOST (VK-143). |
| 2026-12-02 | EPIC-036S | Lớp nhóm và bộ lọc giữ alpha (VK-142). |
| 2026-12-02 | EPIC-036R | Một biến đổi mỗi lớp (VK-141). |
| 2026-12-02 | EPIC-036Q | Rà C đến P; sửa 2 lỗi chặn và N1 đến N4, N7. |
| 2026-12-02 | EPIC-036P | Cập nhật 6 hướng dẫn. |
| 2026-12-02 | EPIC-036L | L: vignette số thực + dithering, lint LINT-BANDING; không làm --linear |
| 2026-12-02 | EPIC-036J | J: video-track (Lucas-Kanade), khóa track, đo M2b trên clip thật |
| 2026-12-02 | EPIC-036O | O: xuất alpha (PNG và ProRes 4444) + video-proxy; sửa lớp bọc làm đen nền |
| 2026-12-02 | EPIC-036N | N: react theo giọng/nhạc, EnvelopeSamples + WaveEnvelopeAnalyst + EnvelopeMotion |
| 2026-12-02 | EPIC-036C–K | Rà độc lập mã C–K (phiên mới chỉ đọc, độc lập về ngữ cảnh): 3 lỗi chặn và nhiều điểm cần sửa, đã sửa trong cùng commit; còn lại ghi ở Notes từng task |
| 2026-12-02 | EPIC-036M | Độ sâu trường ảnh và nghiêng (VK-138) |
| 2026-12-02 | EPIC-036K | Mesh warp (VK-136) |
| 2026-12-02 | EPIC-036I | Time remap, freeze, reverse (VK-134) |
| 2026-12-02 | EPIC-036H | Hạt có hạt giống cố định (VK-133) |
| 2026-12-02 | EPIC-036G | Hiệu ứng ánh sáng và chất liệu (VK-132) |
| 2026-12-02 | EPIC-036F | Trim path và write-on (VK-131) |
| 2026-12-02 | EPIC-036E | Đường cong easing có tên (VK-130) |
| 2026-12-02 | EPIC-036D | Lớp điều chỉnh (VK-129) |
| 2026-12-02 | EPIC-036C | Gắn lớp cha và lớp rỗng (VK-128) |
| 2026-12-02 | EPIC-036B | Rà độc lập D-199 ba vòng, đạt; D-199 Accepted |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| EPIC-035 (module `intent`, keyframe mọi lớp, mask, 2.5D, `video-motion`) | Cả epic | Đã đóng 2026-12-02 | ✅ Resolved |
| Bản ghi thiết kế của A đạt rà | C đến P | EPIC-036B | 🟡 Open |
| Nhóm gói `motion` (OpenCV, NumPy) cho bám chuyển động và `--linear` | J, L | Q-047, owner | ✅ Resolved (SRC-543) |
| Thu hẹp ghép màu 16 bit | L | Q-048, owner | ✅ Resolved (SRC-543) |
| 13 kiểu giá trị đông cứng mới (`VK-49`) | C đến O | Q-049, owner | ✅ Resolved (SRC-543) |
