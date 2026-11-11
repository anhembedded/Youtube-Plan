# D-071 — `vidkit`: dựng walking skeleton trước, rồi đi sâu từng mô-đun (thêm mốc M0)

**Scope:** EPIC-009 (thứ tự làm của D-067 và D-068)
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-11: *"tui muốn build walking skeleton trước sau đó mới đi sau từng module"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | owner đổi thứ tự làm: bộ khung chạy xuyên suốt trước, thiết kế và cài đặt sâu từng mô-đun sau |

## 1. Context
EPIC-009 ban đầu đi theo thứ tự: thiết kế đủ mười mô-đun, rà soát chéo, owner duyệt, rồi mới viết mã. Thiết kế trên giấy cho mười mô-đun có thể sai ở chỗ giao nhau (cổng, kiểu dùng chung, cách đẩy khung vào ffmpeg) mà chỉ lộ ra khi chạy. Hiến pháp (bất biến 6) cũng yêu cầu làm nhỏ nhất đầu cuối trước.

## 2. Options
| Option | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- |
| A. Thiết kế hết rồi cài đặt (thứ tự cũ) | Hợp đồng đầy đủ trước khi viết mã | Lỗi giao nhau lộ muộn; thiết kế dựa trên đoán |
| B. Walking skeleton trước, rồi từng mô-đun (thiết kế, cài đặt, rà soát) | Lộ lỗi giao nhau sớm; mỗi hợp đồng viết sau khi đã chạy thử; có thứ để owner xem | Skeleton có thể bị bỏ đi một phần; phải giữ đúng lát cắt mỏng |

## 3. Decision
🔴 Phương án B (theo owner).
1. **Mốc M0 (mới): walking skeleton**, một lát cắt mỏng nhất chạy xuyên cả mười mô-đun: dựng một clip ngắn từ một ảnh, có đẩy chậm, chữ, dòng nguồn, ra `.mp4` và một dòng kiểm. Gồm ba task: EPIC-009X thiết kế lát cắt, EPIC-009Y dựng, EPIC-009Z xem cùng owner.
2. **Sau M0 mới đi từng mô-đun:** hợp đồng chung đầy đủ (EPIC-009A), rồi mỗi mô-đun thiết kế (B đến K) và cài đặt sâu (M đến W), mỗi thiết kế một lượt rà soát độc lập (D-070). EPIC-009L chỉ còn là rà soát chéo chỗ giao nhau, không chặn việc cài đặt.
3. M1 đến M5 của D-067 giữ nguyên, chạy sau M0.

## 4. Consequences
- EPIC-009 thêm ba task X, Y, Z và đổi phụ thuộc của A và M (cùng phụ thuộc Z); SAD §10 và SPEC §4 thêm M0.
- Ảnh hưởng (mã): R-14, R-19, C1, D-067, D-068.
