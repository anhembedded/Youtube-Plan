# EPIC-042H — Xuất bản thư viện GitHub Pages cho `Pilot 01`, cập nhật `Publish-Pack.md` & chốt giờ `KPI-7`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — Đưa gói công khai sạch lên public GitHub Pages, gắn link vào `Publish-Pack.md` và tổng kết giờ làm thực tế
**Readiness:** Draft — Owner đã chọn [repo công khai](https://github.com/anhembedded/Corner-Stories-English). Còn nghiệm thu của `EPIC-042G` và triển khai thư viện GitHub Pages.
**Source:** Owner (`2026-12-05`, [PRO-016](../../../proposal/PRO-016.md) §4 & §6)
**Risk:** 🟡 — Cần bảo đảm không rò rỉ tệp hoặc mã nội bộ (`AMN-15`, `CK-01`, `MF-01`) sang repo công khai
**Size:** S — Xuất gói sạch lên public repo + cập nhật `Publish-Pack.md` & `Results.md`
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042G](EPIC-042G_review-qc-and-human-gates-for-pilot01.md) & Owner duyệt public GitHub repo

---

## 1. Context and problem
### 1.1 Context
Hoàn tất khâu đóng gói xuất bản của `Pilot 01`: đưa *Companion Learning Booklet* (`cover.png`, `pages/*.png`, `.pdf`, `index.html`, `episodes.json`) lên public GitHub Pages repo riêng, kiểm `HTTP 200`, gắn link miễn phí vào `Publish-Pack.md` (Description + Pinned Comment), và ghi tổng số giờ làm thực tế (`KPI-7`) cho cả `3` sản phẩm vào `Results.md` để chuẩn bị đánh giá trước khi mở Tập 2+.

### 1.2 Scope
Xuất bản GitHub Pages và cập nhật `Publish-Pack.md` + `Results.md`.

## Cập nhật 2026-12-16

Đã đưa [PDF Notebook tập 1](https://raw.githubusercontent.com/anhembedded/Corner-Stories-English/main/notebooks/ep01-weekend-plans/en/corner-notebook.pdf) và [quy ước thư mục](https://github.com/anhembedded/Corner-Stories-English/blob/main/AGENTS.md) vào commit [4c42f29](https://github.com/anhembedded/Corner-Stories-English/commit/4c42f2911014608b30d72b939dfecb65c97d4f5e). Link tải trực tiếp trả HTTP 200 không cần đăng nhập, đủ 6 trang và đúng SHA-256 nguồn. Copy YouTube Long đã điền URL cho mô tả và bình luận ghim. Nghiệm thu GitHub Pages và số giờ thực tế vẫn mở.

## 2. Evaluation criteria
*Draft — sẽ hoàn thiện đầy đủ DoR (`1.3–1.4`, `2`, `4–6`) khi `EPIC-042G` và chốt tên public GitHub repo hoàn tất.*

## 3. Acceptance criteria
- [ ] 1. Thư viện GitHub Pages công khai hoạt động (`HTTP 200`), tải được `PDF` và đọc được trên điện thoại, `0` mã nội bộ bị rò rỉ, không yêu cầu đăng nhập/trả phí (`D-214`, `C1`, `C7`).
- [ ] 2. `long/en/publish/Publish-Pack.md` có đủ `Booklet URL` trong Description & Pinned Comment (cùng metadata cho bản Passive Listening; `C5 d`).
- [ ] 3. `Results.md` (`pilot01-weekend-plans`) ghi đầy đủ giờ thực tế (`KPI-7`) của AI và Owner cho cả `3` sản phẩm làm cơ sở cho cổng `Plan` (`A43`, `R-42`, `C3`, `AC3`).
