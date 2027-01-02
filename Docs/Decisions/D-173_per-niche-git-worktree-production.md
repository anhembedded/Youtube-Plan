# D-173 — Toàn dự án: Làm việc mỗi ngách sản xuất trên một Git Worktree & nhánh riêng, commit thường xuyên

**Scope:** Quy trình giao nhận (`AGENTS.md`, `execute-task`) cho mọi ngách đang ở giai đoạn sản xuất (`AMN-8`, `AMN-13`, `AMN-14` và các ngách về sau)
**Date:** 2026-11-28
**Status:** Accepted
**Decided by:** The owner, trong phiên `/grill-me` ngày 2026-11-28 ([`SRC-516`](../README.md#7-source-register))
**Amends:** Mở rộng quy tắc *Delivery* trong [`AGENTS.md`](../../AGENTS.md) (vẫn giữ nguyên nguyên tắc **No pull requests** từ `2026-11-02`).

---

## 1. Context

- ✅ Trước ngày 2026-11-28, toàn bộ tác vụ dự án và sản xuất video đều commit thẳng lên nhánh `main` trong một working tree duy nhất.
- ✅ Khi nhiều ngách và chuỗi nâng cấp đồ họa (`AMN-8` Visual Asset Pack & Remotion templates, `AMN-13`, `AMN-14`) chạy song song với nhiều bước thử nghiệm media/scene/kit liên tiếp, việc commit dở dang thẳng vào `main` dễ gây xung đột giữa các ngách hoặc làm `main` chứa bản cắt chưa hoàn thiện.

---

## 2. Decision

🟢 Owner chốt quy tắc chuẩn toàn dự án ([`SRC-516`](../README.md#7-source-register)):

1. **Mỗi ngách đang sản xuất có 1 Git Worktree + nhánh riêng:**
   - Ví dụ cho `AMN-8`: worktree `../Youtube-Plan-amn8` trên nhánh `wip/amn8` (tương tự `wip/amn13`, `wip/amn14` khi cần sản xuất độc lập).
2. **Commit thường xuyên theo từng bước nhỏ đã kiểm chứng trong worktree (không commit media nặng mới theo `D-253`):**
   - Sau mỗi bước nhỏ đạt kết quả (cập nhật proposal/spec, cập nhật `media-manifest.json` SHA256 theo [`D-253`](D-253_stop-committing-heavy-media-in-git.md) thay cho việc commit asset nhị phân theo `D-028` cũ, nâng cấp/kiểm thử cảnh hoặc sửa `vidkit` cho ngách), commit ngay vào nhánh `wip/<niche>` của worktree đó để có điểm phục hồi rõ ràng.
   - Trên Windows, các thư mục media master nằm ngoài Git được nối vào worktree qua **directory junction** tương tự cách nối `node_modules` ở mục 4 để không nhân bản tệp nặng và không đưa media vào Git.
3. **Nhịp hợp nhất về `main`:**
   - Chỉ merge trực tiếp về `main` (không mở Pull Request) **khi hoàn thành cả video** hoặc **khi owner yêu cầu merge**.
   - Các thay đổi quy chuẩn/tài liệu cấp toàn dự án không gắn riêng một video đang làm dở vẫn có thể commit thẳng lên `main`.
4. **Kỹ thuật Windows cho phụ thuộc local bị ignore (`node_modules`):**
   - Trong mỗi worktree mới cần chạy Remotion, tạo directory junction tới `tools/vidkit/remotion/node_modules` của thư mục gốc (đã nằm trong `.gitignore`) để không nhân bản thư viện nặng nhưng chạy được bridge bình thường.

---

## 3. Consequences

- Nhánh `main` luôn giữ trạng thái sạch, sẵn sàng phát hành hoặc kiểm CI (`check_docs.py`).
- Mọi phiên trợ lý sau khi mở phiên làm việc ở một ngách đang sản xuất cần kiểm tra `git worktree list` và làm việc đúng trong thư mục worktree của ngách đó thay vì sửa nhầm trên `main`.
