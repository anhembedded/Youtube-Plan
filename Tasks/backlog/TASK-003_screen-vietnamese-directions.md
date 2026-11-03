# TASK-003 — Sàng lọc hai hướng Việt Nam và ghi sổ mọi hướng ngách đã nêu

**Status:** ✅ Done (2026-11-03)
**Board:** Đo truyện dân gian và văn học Việt Nam trên YouTube (16 truy vấn); đánh giá hướng trend Việt Nam; lập sổ mọi hướng ngách đã nêu.
**Source:** Owner, 2026-11-03: *"tất cả chủ đề bạn để ghi lại nhé, truyện ngụ ngôn việt nam thì sao? văn học việt nam. dịch tiếng anh"*
**Risk:** 🟡 — Truy vấn chung đo nhu cầu và người chiếm chỗ, chưa đo nhu cầu theo từng truyện
**Size:** S — 16 truy vấn, hai mục đánh giá, một sổ
**Gate:** Discover
**Depends on:** [TASK-002](TASK-002_screen-four-niche-directions.md)

---

## 1. Context and problem
Owner hỏi thêm hai hướng Việt Nam (trend xã hội nhắm Việt kiều; truyện ngụ ngôn và văn học dịch tiếng Anh) và yêu cầu ghi lại mọi hướng đã nêu.

## 2. Evaluation criteria
Như [TASK-002](TASK-002_screen-four-niche-directions.md).

## 3. Acceptance criteria
- [x] 1. Đo và lưu (SRC-85); đọc trang "made for kids" (SRC-86) và *Truyện Kiều* (SRC-87).
- [x] 2. Đánh giá hai hướng trong [Sàng lọc §2.5, §2.6](../../Docs/Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md).
- [x] 3. Sổ mọi hướng ngách ở [Docs/Niches/README.md](../../Docs/Niches/README.md).

## 4. Approach
Dùng lại công cụ đo; sửa công cụ để mã hóa đúng truy vấn có dấu tiếng Việt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md` | §2.5, §2.6, thứ tự mới |
| `Docs/Niches/README.md` | Sổ các hướng ngách |
| `.github/scripts/youtube_search.py` | Mã hóa URL cho truy vấn có dấu |

## 6. Verification
Từng số đối chiếu với SRC-85; đã kiểm 2026-11-03.

## Notes (written when done)
Lần chạy đầu, 4 truy vấn tiếng Việt trả 0 kết quả vì công cụ không mã hóa chữ có dấu; đã sửa và chạy lại.
