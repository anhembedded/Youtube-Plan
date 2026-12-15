# EPIC-050B — Phát hiện và cắt tiếng ngân đầu câu của tệp giọng

**Status:** ✅ Done (2026-12-15)
**Task type:** Execution
**Reasoning demand:** Medium — đo từ 22 tệp thật, cần chống cắt nhầm phụ âm đầu
**Readiness:** Ready — DoR-1..7 đã điền; mã làm trước theo yêu cầu của chủ kênh, hợp đồng bổ sung khi đóng
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — cắt sâu quá làm mất âm đầu câu
**Size:** M
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Cả 22 tệp giọng của video Aladdin có tiếng ngân khoảng 100 ms ở mốc 50 ms, rồi im 150 đến 400 ms, owner nghe thành tiếng "hớ" (đo 2026-12-15). Trợ lý cắt tay bằng đoạn mã tạm; cần đưa vào vidkit để không còn lỗi này ở video sau (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tiếng ngân đầu câu lọt tới bản dựng | Bộ nhân bản giọng tạo ra, không bước nào kiểm | `AC2` |
| PRB-2 | Cắt tay dễ cắt nhầm phụ âm đầu câu như "Một" hay "Các" | Ngưỡng độ ồn chưa chuẩn hóa | `AC2` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-023](../../../proposal/PRO-023.md) | §4, kiểm tự động số 1 | Authoritative | chấp nhận một phần ở [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md), 2026-12-15 |
| [EPIC-049C](../../EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) | `## Resume`, số đo tiếng "hớ" | Reference | 22 tệp, mốc 50 ms, đoạn 90 đến 180 ms (một tệp 230 ms) |
| commit `466ffc93` | 22 tệp giọng gốc trong `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/voice/` | Reference | bản chưa cắt, lấy bằng `git show 466ffc93:<tệp>` |
| [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md) | toàn bộ | Authoritative | D-067, D-069, D-072; mô-đun `audio` chỉ dùng thư viện chuẩn |

### 1.4 Scope
- **In-scope:** mô hình `LeadingBurst`/`LeadingBurstRules`, hợp đồng `LeadingBurstDetector` và `VoiceHeadTrimmer`, bản `WaveLeadingBurstDetector` và `WaveHeadTrimmer`, lệnh `video-voice-trim`, kiểm thử, `VK-181`, `docs/modules/audio.md` §13, USAGE.
- **Out-of-scope:** tiếng "hớ" ở cuối câu; định dạng ngoài WAV 16-bit; tự gọi lệnh trong `video-make` (chạy tay trước khi dựng).
- **Invariants to preserve:** mô-đun `audio` chỉ dùng thư viện chuẩn; tối đa 400 dòng mỗi tệp, 40 dòng mỗi hàm; mặc định không ghi gì; bản gốc luôn giữ trong `_original/`; chỉ cắt đến hết tiếng "hớ", không sâu hơn, để không mất phụ âm đầu câu.

## 3. Acceptance criteria
- [x] 1. `AC2`: lệnh kiểm báo tệp giọng có tiếng ngân đầu câu (đỉnh ngắn rồi im) và cắt đến hết tiếng ngân, giữ phần còn lại nguyên.
- [x] 2. `AC2`: trên 22 tệp của video Aladdin, kết quả giống bản cắt tay (cắt đến hết tiếng ngân, 140 đến 230 ms) và không tệp nào mất âm đầu câu.
- [x] 3. Có kiểm thử đơn vị với tệp tổng hợp có và không có tiếng ngân (`AC2`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** tách khung 10 ms, ngưỡng -30 dBFS; tiếng "hớ" là đoạn to bắt đầu trước 80 ms, dài 50 đến 250 ms, theo sau quãng yên từ 50 ms rồi lại to; cắt đúng đến hết đoạn to, fade-in 10 ms; chỉ cắt cả thư mục khi từ một nửa số tệp có dấu hiệu hoặc có `--force`.
- **Rationale:** các con số lấy từ 22 tệp thật; thư viện chuẩn đủ dùng; ngưỡng một nửa chặn báo nhầm trên tệp lời đọc ngắn (2 trên 22 tệp đã cắt).
- **Decision / authority reference:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md) (PRO-023 §4)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `vidkit/audio/models/leading_burst.py`, `contracts/leading_burst.py` | khai báo mô hình, luật và hai hợp đồng | giao diện trừu tượng |
| 2 | `vidkit/audio/impl/wave_leading_burst_detector.py`, `wave_head_trimmer.py` | cài bộ phát hiện và bộ cắt | phát hiện đủ 22 tệp gốc |
| 3 | `vidkit/project/impl/video_voice_trim_cli.py`, `cli.py` | lệnh `video-voice-trim [--write] [--force]` | báo cáo mặc định, ghi có bản gốc |
| 4 | `tests/unit/audio/test_leading_burst.py`, `tests/module/project/test_voice_trim_command.py` | 8 kiểm thử với tệp tổng hợp | cả 8 qua |
| 5 | `docs/SPEC.md`, `docs/modules/audio.md`, `docs/USAGE.md`, hướng dẫn use-vidkit | `VK-181` và hướng dẫn | tài liệu khớp mã |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp không đọc được hoặc không phải 16-bit thì báo lỗi nêu tên tệp và cách chuyển đổi, không cắt tệp nào.
- **Stop conditions:** trên tệp thật có tệp mất phụ âm đầu sau khi cắt; cắt tay và lệnh lệch hơn 60 ms; cần thêm gói ngoài.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/audio/`, `vidkit/project/impl/` | bộ phát hiện, bộ cắt, lệnh `video-voice-trim` |
| `tools/vidkit/tests/` | 8 kiểm thử |
| `tools/vidkit/docs/`, hướng dẫn use-vidkit | `VK-181`, thiết kế, hướng dẫn |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -X utf8 -m unittest tests.unit.audio.test_leading_burst tests.module.project.test_voice_trim_command` (từ `tools/vidkit`) | báo tệp có tiếng "hớ", cắt đến hết đoạn, giữ phần còn lại và bản gốc | 2026-12-15: 8 kiểm thử OK | Pass |
| 2 | `python -X utf8 -m vidkit video-voice-trim <bản sao 22 tệp gốc> --write` rồi so độ dài với 22 tệp đã cắt tay | phát hiện 22 trên 22; lệch dưới 60 ms ở cả 22 tệp | 2026-12-15: 22 trên 22, 0 tệp lệch quá 60 ms; không nghe lại từng tệp | Pass |
| 3 | `python run_tests.py --module audio` (từ `tools/vidkit`) | tệp có và không có tiếng "hớ" đều qua | 2026-12-15: unit 54 và module 42 OK | Pass |

- **Independent review:** Not required — rà soát độc lập đang tạm dừng (D-041); kết quả là phép đo của người thực hiện, không phải xác nhận độc lập.

## Notes (written when done)
Làm xong 2026-12-15, commit `fb5fae5d`. Báo nhầm 2 trên 22 tệp đã cắt tay (lời đọc ngắn ở đầu); đã bù bằng ngưỡng một nửa số tệp. Điều chưa đo: nghe lại từng tệp sau khi lệnh cắt; chỉ so độ dài với bản cắt tay chủ kênh đã nghe là ổn. Chưa thử với giọng khác giọng nhân bản `giongHaiNgoai`.
