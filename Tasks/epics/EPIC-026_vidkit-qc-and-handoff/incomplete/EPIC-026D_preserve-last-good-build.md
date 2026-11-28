# EPIC-026D — Ưu tiên 1 · Bản tốt còn mở được sau khi dựng lỗi hoặc bị ngắt

**Status:** 🔵 Backlog

**Task type:** Execution

**Reasoning demand:** High

**Readiness:** Blocked — cần kết quả EPIC-026A, EPIC-026B, EPIC-026C.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🔴 — Lượt dựng bị ngắt sau 30/351 khung đã thay nội dung MP4 tại đường dẫn cũ và làm mất manifest.

**Size:** L

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** [EPIC-026A](EPIC-026A_design-handoff-contract.md), [EPIC-026B](EPIC-026B_shared-qc.md), [EPIC-026C](EPIC-026C_handoff-state.md)

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Lượt dựng bị ngắt sau 30/351 khung đã thay nội dung MP4 tại đường dẫn cũ và làm mất manifest.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [video_make_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_make_cli.py) | StandardMakeCommand._run_step2 | Reference | `0a83e03d` |
| [json_build_manifest.py](../../../../tools/vidkit/vidkit/project/impl/json_build_manifest.py) | _run_steps4_5 | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Dựng mỗi lượt vào chỗ riêng cùng manifest, kiểm xong mới chuyển con trỏ hiện hành. Giữ bản lỗi để chẩn đoán và thông tin lượt dở để tiếp quản.
- **Out-of-scope:** Các task còn lại của epic và thay đổi nội dung video đang sản xuất.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Ngắt tiến trình con của mẫu, mở bản tốt bằng ffprobe và so hash MP4 cùng manifest. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Ngắt sau mốc 30/351 khung trên bản sao có bản tốt. Lệnh đọc bản hiện hành vẫn mở được cặp MP4–manifest cũ, cả hai hash giữ nguyên và trạng thái nêu lần dựng dở. (EPIC-026 §2, C7.)
- [ ] 2. Một lượt FLAG giữ riêng bằng chứng lỗi; một lượt thành công công bố đúng cặp mới. Một lần dựng đầu tiên bị ngắt phải báo chưa có bản tốt. (EPIC-026 §2, C7.)
- [ ] 3. Thử hai lượt dựng chồng nhau và thử lại sau lỗi. Con trỏ luôn chọn một cặp cùng lượt. Lối đọc project cũ, dựng một cảnh và preview vẫn dùng được. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Dựng mỗi lượt vào chỗ riêng cùng manifest, kiểm xong mới chuyển con trỏ hiện hành. Giữ bản lỗi để chẩn đoán và thông tin lượt dở để tiếp quản.

### 4.2 Execution plan

1. Chuyển bước render và review sang thư mục riêng cho từng lượt. Văn bản trạng thái chỉ ra lượt gần nhất và bản tốt đang hiện hành.
2. Sau QC đạt, chuyển tham chiếu đến cặp MP4/manifest bằng một thao tác nguyên tử. Giữ chứng cứ lượt lỗi và chặn lượt cũ hoàn tất muộn ghi đè lựa chọn mới.
3. Thử ngắt, lỗi QC, chạy đồng thời và đường đọc project schema 1 theo đặc tả A, ghi hash trước/sau.

### 4.3 Conditional handling and stop conditions

Khi hợp đồng A và bằng chứng thực tế mâu thuẫn, ghi ca tái hiện và trả về A trước khi thay hành vi CLI. Với dữ liệu cũ thiếu bằng chứng, dùng lối khôi phục mà A quy định.

## 5. Output

Thư mục theo lượt dựng, con trỏ hiện hành, đường đọc tương thích và test ngắt/chạy lại.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Ngắt tiến trình con của mẫu, mở bản tốt bằng ffprobe và so hash MP4 cùng manifest. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Chạy lần đầu, lần FLAG rồi lần đạt; đối chiếu con trỏ và nguyên nhân trạng thái sau mỗi lần. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Chạy hai lượt gối nhau, đọc liên tục cặp file và dựng riêng một cảnh trên mẫu cũ. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
