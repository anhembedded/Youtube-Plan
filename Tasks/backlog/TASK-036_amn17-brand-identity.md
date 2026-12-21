# TASK-036 — Cập nhật nhận diện AMN-17

**Status:** ✅ Done (2026-12-21)
**Task type:** Execution
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Risk:** 🟢 · quy chuẩn và ảnh tham chiếu.
**Size:** S
**Source:** [SRC-687, SRC-688](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md).

## 1. Context and problem

Tên và hướng hình đã được owner chốt. Các hồ sơ hiện hành cần cùng trỏ tới bộ nhận diện và ảnh hướng mới.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| Brief nhận diện và bốn PNG do owner gửi | Tên, hệ nhận diện, ảnh định hướng và việc còn lại | Authoritative | SRC-687 |
| ART STYLE SPEC do owner gửi | Vật liệu, biến thể, prompt và QA | Authoritative | SRC-688 |
| [CH-5](../../Docs/Niches/AMN-17_Boc-Nghia/rules/03_STYLE_GUIDE.md) | Điểm vào quy chuẩn hình | Reference | v1.0 trước khi cập nhật |
| [D-046](../../Docs/Decisions/D-046_drop-tiktok-from-validation.md) | Phạm vi nền tảng kiểm chứng của dự án | Authoritative | Accepted 2026-11-10 |

### 1.4 Scope

- **In-scope:** Cập nhật quy chuẩn Tầng 0, chỉ mục kênh, quyết định và mẫu tham chiếu.
- **Out-of-scope:** Claim handle, làm tài sản final và đăng video.
- **Invariants to preserve:** Quy trình và phạm vi BN-01, lịch sử quyết định, giới hạn tệp 50 MiB và phạm vi kiểm chứng nền tảng.

## 3. Acceptance criteria

- [x] 1. Tên, handle, tagline, định vị, bảng màu, typography, biểu tượng, bốn thanh ghi và checklist được ghi đúng bản chốt (SRC-687, DNA-04, DNA-07).
- [x] 2. Spec tạo ảnh và bốn PNG có đường dẫn từ CH-5 và chỉ mục BP, phân biệt mẫu hướng với tài sản final (SRC-687, SRC-688, R-55).
- [x] 3. Đồng bộ tên hiện hành và ghi rõ phạm vi handle, nền tảng và việc còn lại (D-046, C5).

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Một tài liệu nhận diện, một spec tạo ảnh và chỉ mục BP dẫn tới ảnh gốc.
- **Rationale:** Quy trình hình có một điểm tham chiếu nhận diện và một điểm tham chiếu prompt, mỗi nơi giữ phần quy chuẩn riêng.
- **Decision / authority reference:** [D-245](../../Docs/Decisions/D-245_amn17-brand-identity.md), SRC-687 và SRC-688.

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | CH-8, CH-9 và D-245 | Lưu nhận diện và spec, dẫn nguồn owner | Hai quy chuẩn có thể tìm độc lập |
| 2 | BP-01 đến BP-04 và CH-5 | Lưu nguyên PNG, nối chỉ mục với quy trình | Duyệt được đủ bốn ảnh hướng |
| 3 | Sổ nguồn, mục lục, bảng việc và Status | Đồng bộ tên, trạng thái và chạy guard | Người đọc đi được từ trạng thái tới quy chuẩn hiện hành |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Để claim và tài sản sản xuất ở checklist CH-8. Giữ tên cũ trong hồ sơ lịch sử.
- **Stop conditions:** Dừng phần lưu ảnh nếu thiếu ảnh gốc, hash lệch hoặc ảnh vượt giới hạn Git.

## 5. Output

[CH-8 Brand Identity](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/BRAND-IDENTITY.md) · [CH-9 Art Style Spec](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/ART-STYLE-SPEC-genz-machiavelli-red.md) · [Chỉ mục BP và PNG](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/visual-references/README.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đối chiếu tên, tagline, mã màu, tỷ lệ và bốn thanh ghi với bản chốt` | Các mục nhận diện khớp | [CH-8](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/BRAND-IDENTITY.md) | Pass |
| 2 | `Đối chiếu SHA-256 với bốn tệp gốc và đọc chiều rộng, chiều cao từ PNG` | Hash khớp, từng ảnh dưới 50 MiB | [BP-01 đến BP-04](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/visual-references/README.md) | Pass |
| 3 | `Rà tên cũ, D-046 và đường dẫn từ chỉ mục, rồi chạy python .github/scripts/check_docs.py --diff` | Tên hiện hành đồng nhất, lịch sử giữ đúng ngữ cảnh | [D-245](../../Docs/Decisions/D-245_amn17-brand-identity.md) | Pass |

**Independent review:** Không yêu cầu cho lượt ghi nhận quyết định đã chốt. Lượt này không trình cổng duyệt video.

## Notes

Checklist claim và tài sản final nằm ở CH-8. Prompt ở CH-9 dùng biến tỷ lệ khung và vật neo để áp dụng cho avatar, Shorts và chủ đề ngoài BN-01.
