# D-201 — Duyệt Gate 2 AMN-15 (OPT-A: vào De-risk hẹp theo góc SL-04)

**Scope:** [AMN-15](../Niches/AMN-15_English-Learning-System/Niche.md), [EPIC-037](../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md), [Strategy §1](../Project-Management/Strategy.md)
**Date:** 2026-12-02
**Status:** Accepted
**Decided by:** The owner: *"Chốt AMN-15"* (chat, 2026-12-02, phê duyệt đề xuất **Gate 2 `OPT-A`** sau khi hoàn tất [EPIC-036](../../Tasks/epics/EPIC-036_discover-english-learning-system/README.md)).
**Answers:** `G1` (góc `SL-04` cho `AMN-15`), **Gate 2 của `AMN-15`**

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |
| ✅ Fact | đã kiểm tra từ nguồn có tên và ngày |

## 1. Context
[EPIC-036](../../Tasks/epics/EPIC-036_discover-english-learning-system/README.md) đã hoàn tất Discover mỏng cho `AMN-15` ([Discover v1.0](../Niches/AMN-15_English-Learning-System/Research/Discover.md)), đo `124` dòng trên `13` truy vấn YouTube Việt Nam ([SRC-544](../README.md#7-source-register)) và trình owner hai phương án cho Gate 2:
- **OPT-A (Đề xuất):** Gate 2 PASS có điều kiện theo góc **`SL-04`** (người lớn / sinh viên mất gốc, `4` format *Learning by Entertainment*), khóa bước 1 De-risk chỉ gồm **`1` Spike kiểm giọng AI song ngữ (`A41`) + `1` tập Pilot đầu tiên đo `KPI-7` (`A43`)** nhằm bảo vệ tổng quỹ `35 giờ/tuần` đang chia cho `4` ngách (`C3`, [D-199](D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)).
- **OPT-B:** Giữ `AMN-15` ở Discover chờ `AMN-13` hoặc `AMN-14` hoàn tất loạt thử.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **OPT-A (Đã chọn).** Duyệt Gate 2 `AMN-15` vào De-risk hẹp (`SL-04`: `1` Spike giọng AI + `1` tập Pilot) | Kiểm chứng trực tiếp hai giả định rủi ro nhất (`A41` giọng tự nhiên và `A43` giờ làm `KPI-7`) mà chưa mở chuỗi `12–16` video | Thêm `1` luồng De-risk thứ `4` dưới trần `C3 = 35 giờ/tuần` (`R-42`) | Owner, 2026-12-02; [Discover AMN-15 §8](../Niches/AMN-15_English-Learning-System/Research/Discover.md#8-conclusion-and-gate-2) |
| **OPT-B.** Giữ ở Discover | Không tăng tải De-risk | Chậm kiểm chứng mảng học tiếng Anh | [D-199](D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) |

## 3. Decision
🟢 Phê duyệt **Gate 2 cho `AMN-15`** vào **De-risk** theo phương án **`OPT-A`**:
1. **Góc định vị (`SL-04`):** Tập trung vào người lớn / sinh viên Việt Nam muốn nói tiếng Anh tự nhiên (*Natural English* + *Active Recall* + *Learning by Entertainment*, `4` format *Situation / Nuance / Stories / Memory Challenge*); **không** chọn nhánh từ vựng sách giáo khoa THPT (`SL-01`) làm mũi nhọn chính (`AMN-15 DS-1`) và **không** nhắm trẻ em dưới `13` tuổi (`SRC-86`).
2. **Phạm vi bước 1 De-risk khóa hẹp:** Chỉ thực hiện **`1` Spike kiểm giọng AI song ngữ + *linguistic QA* (`S-1`, `A41`, `R-44`)** và **`1` tập Pilot đầu tiên đo giờ `KPI-7` (`A43`, `R-42`)** trên worktree riêng `wip/amn15` ([D-173](D-173_per-niche-git-worktree-production.md)). Chưa mở chuỗi `MVP 20` cụm (`12–16` video) và chưa xây `Vocabulary Database`.
3. **Giới hạn chi tiêu & tài khoản (`C7`):** Chưa chi tiền mua công cụ mới ngoài gói ElevenLabs sẵn có ([D-006](D-006_use-elevenlabs-starter-for-pilot.md)); việc đặt tên kênh, tạo tài khoản YouTube/Facebook công khai và đăng video vẫn do owner duyệt riêng sau khi có kết quả `S-1` và bản dựng Pilot 01.

## 4. Consequences
- Mở [EPIC-037](../../Tasks/epics/EPIC-037_derisk-english-learning-system/README.md) (De-risk `AMN-15`), kích hoạt thư mục [Channel/](../Niches/AMN-15_English-Learning-System/Channel/README.md) (`CH-1..CH-5`, `AX-1..AX-7`) và tạo nhánh làm việc `wip/amn15` ([D-173](D-173_per-niche-git-worktree-production.md)).
- Cập nhật [Docs/Niches/README.md](../Niches/README.md), [Docs/README.md](../README.md) (§1a, §2, §3, §4), [Strategy.md](../Project-Management/Strategy.md) và [Tasks/README.md](../../Tasks/README.md).
