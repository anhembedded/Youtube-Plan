# EPIC-056F — Nâng cấp `video-sound --stems --dialogue-qc` (`VK-AUD-01`)

**Status:** ✅ Done (2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Ready — Design locked in EPIC-056A.
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md)


## 1. Context

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-056/Design.md` | Toàn bộ | Authoritative | `2026-12-25` |

### 1.4 Scope

- **In-scope:** Thực hiện đúng phạm vi của task theo [Design.md](../../../../Docs/Evidence/EPIC-056/Design.md).
- **Invariants to preserve:** Giữ idkit.fx PURE, hàm <= 40 dòng, file <= 400 dòng, tương thích ngược VP-905/VP-906.
- **Out-of-scope:** Không sửa media phim thật *Làm Đĩ*.

## 3. Acceptance criteria

- [ ] 1. `video-sound --stems --dialogue-qc` xuất JSON/CSV gồm LUFS theo cửa sổ thoại, mức BGM/SFX dưới thoại, chỉ số **phone-mono `300–3400 Hz`**, true peak/LRA, và danh sách **20 cửa sổ thoại tệ nhất** kèm cue ID/timestamp.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo [Design.md](../../../../Docs/Evidence/EPIC-056/Design.md).
- **Rationale:** Đảm bảo seam mở rộng và bảo trì lâu dài.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-056/Design.md) (EPIC-056A).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Module của task | Áp hợp đồng và chạy test | Xanh toàn bộ |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các phần nối CLI ghi follow-up rõ trong Pattern-Review.md.
- **Stop conditions:** Dừng nếu fail 	est_classes.py, 	est_dependencies.py hoặc 	est_no_hard_assumptions.py.

## 5. Output

Mã nguồn, test và [Pattern-Review.md](../../../../Docs/Evidence/EPIC-056/Pattern-Review.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_sound tests.integration.test_audio_tools` | Xanh toàn bộ, có test xuất worst-20 JSON/CSV & dải 300–3400 Hz. | [Pattern-Review.md](../../../../Docs/Evidence/EPIC-056/Pattern-Review.md) | PASS (`26/26` kiến trúc + `21/21` chức năng xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
