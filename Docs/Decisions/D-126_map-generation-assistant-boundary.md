# D-126 — Thống nhất ranh giới tạo bản đồ: trợ lý được dùng công cụ nội bộ tuân thủ D-022, owner duyệt trên storyboard

**Scope:** Mọi ngách có dùng bản đồ địa lý; bổ sung quy định ranh giới tự chủ của trợ lý và quy trình sản xuất video (`produce-video`, `use-vidkit`, `Video-Workflow`)
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: *"A"* (chọn Phương án A: trợ lý được phép dùng `maps.py` / công cụ bản đồ của `vidkit` để tạo bản đồ tuân thủ nghiêm ngặt D-022, sau đó owner duyệt trên Storyboard D-119 trước khi dựng video)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |
| 🔵 Trợ lý soạn cách làm | chuyển lời owner thành quy tắc kiểm được |

## 1. Context
Trước quyết định này có sự mâu thuẫn giữa các tài liệu dự án:
- `use-vidkit/SKILL.md` và `HANDOVER.md` ghi câu cấm chung: *"Never make a voice, a map or a third-party asset yourself"*.
- Trong khi đó, `produce-video/SKILL.md` bước 5 và `Video-Workflow.md` bước 4 lại giao trợ lý chạy script `maps.py` hoặc dùng bộ sinh bản đồ của `vidkit` để vẽ bản đồ Natural Earth theo quy chuẩn [D-022](D-022_map-from-natural-earth.md).
Cần phân định rõ: việc gì trợ lý được làm tự động, và điểm dừng phê duyệt của owner nằm ở đâu.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| **A. Trợ lý được dùng công cụ bản đồ tuân thủ D-022, owner duyệt trên Storyboard (chọn)** | Tự động hóa khâu vẽ bản đồ chuẩn xác; cơ chế chặn vi phạm đường biên/hải đảo D-022 hoạt động tự động; owner duyệt trước khi dựng video (D-119) | Trợ lý phải kiểm tra kỹ bộ tham số theo D-022 |
| B. Cấm trợ lý hoàn toàn; owner phải tự làm mọi bản đồ | Tuyệt đối an toàn về trách nhiệm | Mất thời gian của owner vào việc dựng đồ họa thủ công, làm chậm tiến độ |

## 3. Decision
🟢 **Chọn A.**
1. **Ranh giới thực thi:** Trợ lý **được phép** sử dụng script tạo bản đồ nội bộ (`maps.py`, mô-đun bản đồ / `MapPlate` / `FX-08` / `FX-23` của `vidkit`) từ dữ liệu mở Natural Earth để phục vụ các cảnh video.
2. **Tuân thủ bắt buộc:** Mọi bản đồ được tạo phải tuân thủ nghiêm ngặt quy định [D-022](D-022_map-from-natural-earth.md) (chủ quyền quần đảo Hoàng Sa và Trường Sa của Việt Nam; quy tắc đường biên giới đất liền và ranh giới theo thời kỳ lịch sử).
3. **Cổng kiểm soát (Human Gate):** Bản đồ đã tạo bắt buộc phải được đưa vào Storyboard (theo cổng kiểm soát D-119) để **owner duyệt bằng mắt** trước khi trợ lý tiến hành dựng bản cut chính thức.
4. **Không nhầm lẫn với tư liệu bên thứ ba:** Quy định *"Never make a voice, or use unverified third-party assets"* tiếp tục áp dụng nghiêm ngặt cho giọng đọc (owner tự thu hoặc chọn dịch vụ AI voice được duyệt) và tư liệu hình ảnh bên thứ ba (D-113). Bản đồ tự sinh từ công cụ nội bộ tuân thủ D-022 không bị coi là vi phạm.

## 4. Consequences
- Sửa câu mâu thuẫn trong `.agents/skills/use-vidkit/SKILL.md`, `.agents/skills/produce-video/SKILL.md`, `.agents/HANDOVER.md` §1 và `Video-Workflow.md` bước 4 để dẫn chiếu về D-126.
- Loại bỏ mâu thuẫn PRB-2 của EPIC-015B.
- Ảnh hưởng: D-022, D-119, R-15, EPIC-015B.
