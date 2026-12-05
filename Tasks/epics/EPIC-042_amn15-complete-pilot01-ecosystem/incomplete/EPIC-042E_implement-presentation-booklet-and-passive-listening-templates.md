# EPIC-042E — Xây code `TPL-01..08`, `BK-01..06` (`PNG/PDF`), `PL-01` & `Mode B Starter Pack` (`Gemma + Cap`)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Triển khai đồng bộ component video (`16:9`), booklet (`Portrait PNG/PDF`), `PL-01` (`Mode B`) từ cùng `episode-learning.json` và chuẩn bị sprite RGBA khởi điểm cho `Gemma + Cap`
**Readiness:** Draft — `EPIC-042B` và `EPIC-042C` đã xong (`2026-12-05`); sẵn sàng hoàn thiện DoR để chuyển `Ready`
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md), [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md))
**Risk:** 🔴 — Chưa có bộ sprite RGBA rời cho `Gemma`/`Cap` và nền sạch *The Corner Café*; cần đảm bảo đồng nhất giữa `PNG` và `PDF`
**Size:** L — Code `15` template tái sử dụng + script xuất `PNG/PDF/HTML` + `Mode B Starter Pack`
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042B](../completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md), [EPIC-042C](../completed/EPIC-042C_static-screen-prototypes-and-owner-visual-signoff.md)

---

## 1. Context and problem
### 1.1 Context
Thực thi Bước `5` của [PRO-015 v2.0](../../../proposal/PRO-015.md) cùng [PRO-016](../../../proposal/PRO-016.md) và [PRO-017](../../../proposal/PRO-017.md) sau khi Owner duyệt static prototypes (`EPIC-042C`).

### 1.2 Scope
Bộ template và asset nền cho `3` sản phẩm.

## 2. Evaluation criteria
*Draft — sẽ hoàn thiện đầy đủ DoR (`1.3–1.4`, `2`, `4–6`) khi `EPIC-042B` và `EPIC-042C` hoàn tất.*

## 3. Acceptance criteria
- [ ] 1. Bộ template Video (`TPL-01..08`) và Passive Listening (`PL-01`) nhận dữ liệu từ `episode-learning.json` và xuất được khung/clip trong `vidkit`/Remotion (`D-214`, `AX-1..AX-7`, `CH-2`).
- [ ] 2. Bộ template Booklet (`BK-01..06`) nhận cùng `episode-learning.json` và xuất được bộ `PNG` dọc + `1` tệp `PDF` gộp + trang đọc web tĩnh (`index.html`, `D-214`, `C1`).
- [ ] 3. Hoàn tất **Mode B Starter Pack** cho `Pilot 01`: `1–2` nền sạch nhân vật (*The Corner Café* / nội thất) + bộ sprite RGBA biểu cảm/tư thế rời của `Gemma` và `Cap` (sạch alpha, đúng `ZUP-01`, `0` skeletal animation; `C1`, `D-214`).
