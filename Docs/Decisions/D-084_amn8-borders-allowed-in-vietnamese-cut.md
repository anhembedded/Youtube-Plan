# D-084 — Bản tiếng Việt của video được vẽ biên giới quốc gia trên bản đồ; bản quốc tế vẫn không

**Scope:** AMN-8, bản đồ của mọi video; gói ngách `pack.json` mục `map`; `tools/vidkit` (VK-17)
**Date:** 2026-11-13
**Status:** Amended by [D-159](D-159_amn8-borders-allowed-in-english-cut.md) (2026-11-26: mở rộng phép vẽ biên giới đất liền sang cả bản tiếng Anh `en` của AMN-8)
**Decided by:** The owner: *"bản tiếng việt thì bản đồ có ranh giới quốc gia, bản quốc tế thì ko cần, hay update rule."* (chat, 2026-11-13). Dịch: bản tiếng Việt thì bản đồ có biên giới quốc gia, bản quốc tế thì không cần; hãy cập nhật quy tắc.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
D-022 cấm biên giới quốc gia trên bản đồ của ngách (rủi ro thể hiện lãnh thổ với khán giả quốc tế). Bản đồ `VA-03` của video 06 vẽ biên giới giữa các nước nên gói ngách chặn cảnh SC-6 ở mọi ngôn ngữ, kể cả bản tiếng Việt, nơi khán giả quen bản đồ có biên giới.

## 2. Decision
🟢 Biên giới quốc gia chỉ được vẽ ở bản tiếng Việt (`vi`). Bản quốc tế (tiếng Anh và các ngôn ngữ khác) vẫn không vẽ biên giới theo D-022. Tên Hoàng Sa và Trường Sa vẫn bị cấm ở mọi bản, vì owner chỉ nới phần biên giới.
Cách làm: mục `map.layers_allowed_in` của `pack.json` liệt kê theo ngôn ngữ các lớp được phép; bộ kiểm bản đồ nhận ngôn ngữ của dự án.

## 3. Consequences
- Một video cần hai ảnh bản đồ: bản có biên giới cho `vi`, bản chỉ có bờ biển cho `en`; mục `map` trong `scenes.json` khai theo ngôn ngữ (`$lang`) đúng với ảnh mỗi bản.
- Video 06: bản Việt (VP-004) qua được kiểm bản đồ với `VA-03` hiện có; bản Anh (VP-003) vẫn chờ bản đồ chỉ có bờ biển.
- D-022 vẫn đúng cho bản quốc tế; không thay đổi mục tiêu của nó.
- Ảnh hưởng (mã): R-19, D-022, VK-17.
