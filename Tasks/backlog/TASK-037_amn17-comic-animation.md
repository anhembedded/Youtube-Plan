# TASK-037 — Quy chuẩn comic animation cho AMN-17

**Status:** ✅ Done (2026-12-21)
**Task type:** Execution
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Chỉ thị owner về comic animation, 2026-12-21.

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Chỉ thị owner ngày 2026-12-21 | Comic animation tham chiếu AMN-15 Pilot 01 long | Authoritative | Lượt cập nhật hiện hành |
| [Storyboard AMN-15](../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | §1, §5 và opening bản D | Reference | Pilot 01 long |
| [Chỉ mục AMN-17](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/README.md) | CH-5, CH-7, CH-8, CH-9 và BP | Authoritative | D-245 |

### 1.4 Scope

- **In-scope:** Quy chuẩn hình, quy trình storyboard đến animatic, đối chiếu nguồn và bước tiếp BN-01.
- **Out-of-scope:** Tạo hình, thu thoại, thiết kế toàn tập, đăng hoặc đổi phạm vi sản xuất.
- **Invariants to preserve:** Bản lời đã chọn, nhận diện Gen Z Machiavelli Red và các cổng duyệt hiện hành.

## 3. Acceptance criteria

- [x] 1. Chỉ mục và Tầng 0 định nghĩa comic animation, trỏ nguồn Pilot 01 và đặt đúng phạm vi của tham chiếu (DNA-07).
- [x] 2. Workflow nối lời thoại với beat, storyboard, danh sách hình cần tạo, animatic và QC (CH-5, CH-7, CH-9).
- [x] 3. Tracking BN-01 trỏ đúng bước tiếp với bản lời hiện hành (SRC-685, SRC-686).

### 4.1 Selected solution

- **Locked option / approach:** Dùng comic animation 2D làm hình thức của Think Deep.
- **Rationale:** Học cách dàn trang, chuyển động và ráp nhịp của Pilot 01, dùng mỹ thuật của AMN-17 cho hình mới.
- **Decision / authority reference:** [D-246](../../Docs/Decisions/D-246_amn17-comic-animation.md), SRC-691.

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | CH-7, Tầng 0, nhận diện, spec và BP | Ghi quy chuẩn comic animation và mẫu tham chiếu | Người dựng tìm được hướng hình và mẫu động |
| 2 | Sổ nguồn, D-246 và Tracking BN-01 | Ghi nguồn, quyết định và bước áp dụng | Bản lời hiện hành đi tới storyboard |
| 3 | Bảng việc và Status | Đồng bộ hồ sơ và chạy guard | Cập nhật được lập chỉ mục |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Để các lựa chọn thực thi theo từng cảnh cho lượt storyboard.
- **Stop conditions:** Dừng ở quy chuẩn khi bước tiếp chuyển sang tạo tài sản hoặc duyệt video.

## 5. Output

[CH-7](../../Docs/Niches/AMN-17_Boc-Nghia/Workflow/Social-Commentary.md) · [BP-05](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/visual-references/README.md#bp-05--comic-animation) · [D-246](../../Docs/Decisions/D-246_amn17-comic-animation.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đối chiếu Tầng 0, CH-8 và BP-05 với SRC-691` | Nhận diện AMN-17 và kỹ thuật AMN-15 được áp dụng đúng | [BP-05](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/visual-references/README.md#bp-05--comic-animation) | Pass |
| 2 | `Đọc CH-7 và CH-9 theo thứ tự sản xuất` | Mỗi bước có đầu ra dùng được để tạo hình và ráp thử | [CH-7](../../Docs/Niches/AMN-17_Boc-Nghia/Workflow/Social-Commentary.md) | Pass |
| 3 | `Đối chiếu Tracking với bản 05 và chạy python .github/scripts/check_docs.py` | Bản lời đúng, bước tiếp rõ, liên kết hợp lệ | [Tracking BN-01](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/TRACKING.md) | Pass |

**Independent review:** Không yêu cầu cho lượt ghi quy chuẩn hình đã được owner chỉ định. Lượt này không trình cổng duyệt video.

## Notes

Pilot 01 là mẫu tham chiếu cách dựng. Tài sản và nhịp cụ thể của BN-01 sẽ được xác định khi làm storyboard từ bản lời hiện hành.
