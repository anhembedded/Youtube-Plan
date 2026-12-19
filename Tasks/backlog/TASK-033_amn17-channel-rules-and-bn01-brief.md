# TASK-033 — Ban hành quy chuẩn AMN-17 và rà brief BN-01

**Status:** ✅ Done (2026-12-19)
**Task type:** Execution
**Reasoning demand:** Medium — đối chiếu quy chuẩn kênh và điều kiện ở cấp tập.
**Readiness:** Ready — tên, văn bản duyệt, phạm vi và cách kiểm đã rõ.
**Priority:** P2
**Board:** Ban hành tám DNA và quy chuẩn Tầng 0, rà brief BN-01.
**Source:** Owner, 2026-12-19 ([SRC-675](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md)).
**Risk:** 🟢 — tài liệu nội bộ trong workspace hiện tại.
**Size:** S — chuẩn hóa hai bản đã duyệt và cập nhật brief có sẵn.
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md).

## 1. Context and problem

### 1.1 Context

Owner duyệt tám DNA, Tầng 0 và tên chính thức. Brief BN-01 cần áp dụng quy chuẩn vừa duyệt.

### 1.2 Core problems

- **PRB-1.** Nội dung được duyệt còn nằm trong bản nghiên cứu và bản nháp.
- **PRB-2.** Brief còn lấy thẻ chữ làm hình trung tâm và chưa dẫn quy chuẩn của kênh.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-241](../../Docs/Decisions/D-241_amn17-channel-name-and-layer0.md) | § Quyết định, tên kênh và phạm vi | Authoritative | Owner duyệt 2026-12-19 |
| [CH-1](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/CH-1_Niche-Charter.md) | DNA-01 đến DNA-08 | Authoritative | Nội dung owner duyệt, v1.0 |
| [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md) | § Phạm vi và căn cứ | Authoritative | Gate 2, 2026-12-19 |
| [Brief BN-01](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md) | §1–7, định hướng và điều kiện QG-1 | Reference | v0.1 trước rà |

### 1.4 Scope

- **In-scope:** Tên và chỉ mục ngách, Channel và rules/00–03, brief và trạng thái BN-01, bản ghi quyết định và bảng việc.
- **Out-of-scope:** Kịch bản, storyboard, tạo ảnh, tạo thoại, dựng, đăng, chỉnh tài khoản.
- **Invariants to preserve:** Cùng workspace, góc hẹp D-239, hai phản ứng và một phản ví dụ, điều kiện nguồn và hình của QG-1.

## 2. Evaluation criteria

- **CR-1.** Tên chính xác, có đủ tám DNA và bốn hồ sơ Tầng 0 có thể truy từ Niche.
- **CR-2.** Brief trỏ quy chuẩn, làm rõ người kể, giới hạn luận điểm, vai trò của thoại và hình, cùng trạng thái QG-1.

## 3. Acceptance criteria

- [x] 1. Ban hành tám DNA và bốn hồ sơ, có nguồn phê duyệt và chỉ mục.
- [x] 2. Rà brief BN-01 và đồng bộ Tracking, mỗi điều kiện đang mở được ghi rõ (PB-1–6, C3, C7).

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Ban hành Charter trong Channel và phân bổ Tầng 0 vào bốn đường dẫn chuẩn D-141.
- **Rationale:** Giữ một bản Charter chuẩn và áp quy chuẩn vào brief hiện hữu.
- **Decision / authority reference:** [D-241](../../Docs/Decisions/D-241_amn17-channel-name-and-layer0.md).

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Niche.md, Channel/ và chỉ mục ngách | Ghi tên và quyết định | Tên nhất quán, CH-1 đến CH-5 có đường dẫn |
| 2 | rules/00–03 | Ban hành nội dung Tầng 0 | Bốn hồ sơ chính thức có liên kết về Charter |
| 3 | BN-01, 01_EDITORIAL_DIRECTION.md, TRACKING.md và DECISIONS.md | Rà theo Tầng 0 | Brief v0.2, giữ QG-1 CONDITIONAL PASS |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Giữ QG-1 có điều kiện khi nguồn hoặc hình còn mở.
- **Stop conditions:** Dừng ở tài liệu khi việc tiếp theo đòi hỏi tạo tài sản hoặc thay đổi cổng.

## 5. Output

- [Quy chuẩn chính thức](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/README.md).
- [Brief BN-01](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md).

## 6. Verification

| AC | Phép kiểm | Kết quả mong đợi | Bằng chứng | Kết quả |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đếm DNA-01 đến DNA-08 và rules/00–03. So tên từng chữ với SRC-675.` | Nội dung và chỉ mục đầy đủ | [CH-1 đến CH-5](../../Docs/Niches/AMN-17_Boc-Nghia/Channel/README.md) | Pass |
| 2 | So brief/Tracking, chạy `python .github/scripts/check_docs.py` và kiểm phạm vi Git | Hai điều kiện khớp, không có tài sản trong thay đổi | Brief v0.2 và Tracking khớp, kiểm tài liệu đạt | Pass |

- **Independent review:** Việc rà và sửa tài liệu. Trạng thái kiểm độc lập của tập ghi tại Tracking.
