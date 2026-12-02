# EPIC-037A — Spike S-1: kiểm định giọng AI song ngữ, linguistic QA & thiết kế Pilot 01 (AMN-15)

**Status:** 🟡 In progress
**Task type:** Research
**Reasoning demand:** High — Đánh giá định tính/định lượng độ tự nhiên ngữ điệu, nối âm và sắc thái cảm xúc của giọng AI song ngữ (`A41`, `R-44`) trước khi dựng Pilot
**Readiness:** Ready — Đủ đầu vào sau [D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)
**Source:** Owner, 2026-12-02 ([D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md))
**Risk:** 🔴 — Nếu giọng AI đọc sắc thái/trêu đùa thiếu tự nhiên (`R-44`), toàn bộ giá trị *Natural English* sụp đổ ngay ở Pilot
**Size:** M — Thiết kế bài thử âm thanh, lập quy trình *linguistic QA* và ma trận `20` cụm
**Epic:** [EPIC-037](../README.md)
**Gate:** De-risk
**Depends on:** [D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)

---

## 1. Context and problem

### 1.1 Context
[D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) duyệt Gate 2 `AMN-15` vào De-risk hẹp theo góc `SL-04`. Trước khi tốn công dựng Pilot 01 hay mở `MVP 20` cụm, rủi ro cao nhất cần kiểm chứng là giả định `A41` (giọng AI ElevenLabs song ngữ + *linguistic QA* có đủ tự nhiên cho *Natural English* không) và thiết kế sẵn *Learning Coverage Matrix* + đề tài Pilot 01 để trình owner.

### 1.2 Core problems (`PRB-3`, `PRB-4`, `PRB-6`)
Xem [Discover AMN-15 §2](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#2-problems) (`PRB-3`, `PRB-4`, `PRB-6`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) | §3 (ranh giới De-risk hẹp) | Authoritative | Accepted (2026-12-02) |
| [Channel/README](../../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) | `CH-1..CH-5`, `AX-1..AX-7` | Authoritative | v1.0 (2026-12-02) |
| [Đánh giá SL-04](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md) | §2–§4 (*Coverage Matrix*, `4` format, tham số thử) | Reference | v0.2 (2026-12-02) |

### 1.4 Scope
- **In-scope:** (1) Soạn đoạn kịch bản thử giọng `S-1` (gồm sắc thái trung tính vs thân mật vs trêu đùa/cảm xúc + đoạn chuyển Anh–Việt + đoạn *Active Recall* thử các nhịp chờ) và xuất/kiểm phương án tạo âm thanh bằng ElevenLabs (`D-006`) hoặc chỉ dẫn tạo lấy mẫu cho owner; (2) Viết quy trình kiểm duyệt ngôn ngữ (*linguistic QA* checklist cho `R-44`, `CR-41`); (3) Lập *Learning Coverage Matrix* mẫu cho `20` cụm (`4` *Learn* + `2` *Immerse* + `2` *Memory Challenge* + `4–8` *Shorts*) và đề xuất đề tài Pilot 01 (`Format A` hoặc `B`).
- **Out-of-scope:** Dựng video hoàn chỉnh (`EPIC-037B`), lập kênh YouTube/Facebook, chi tiền mua gói mới hoặc mở sản xuất `12–16` video.
- **Invariants to preserve:** Không sao chép ví dụ/clip bên thứ ba (`C1`, `R-47`); không dùng hook *"Đừng nói X"*; mọi nội dung chữ/bài học nằm trên worktree `wip/amn15` ([D-173](../../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md)).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khả năng kiểm định `A41` | Đoạn thử `S-1` kiểm được cả `3` sắc thái (*trung tính, thân mật, cảm xúc/đùa*) và chuyển ngữ EN–VI; có phiếu nghe chấm đạt/trượt cho owner | PRB-6, R-44 |
| CR-2 | Sẵn sàng cho Pilot 01 | Có *Learning Coverage Matrix* cho `20` cụm và đề tài Pilot 01 độc lập `100%` theo `AX-1..AX-7` | PRB-3, PRB-4 |

## 3. Acceptance criteria
- [ ] 1. Hồ sơ Spike `S-1` (`A41`, `R-44`, `CR-37`, `CH-4`) có kịch bản thử sắc thái EN–VI, quy trình *linguistic QA* (`CR-41`, `AX-3`, `AX-5`), và kết quả/mẫu nghe chờ owner xác nhận.
- [x] 2. Bảng *Learning Coverage Matrix* mẫu cho `MVP 20` cụm (tách `Re-exposure / Recognition / Active Recall / Transfer`, `A42`, `CH-3`) được lập đầy đủ bằng Markdown/CSV.
- [x] 3. Đề xuất đề tài Pilot 01 (`AX-1..AX-7`, `C1`, `R-47`, `A38`, `A39`) sẵn sàng trình owner mở khóa `EPIC-037B`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thiết kế và chạy Spike `S-1` trên worktree `wip/amn15` theo [D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) trước khi dựng video Pilot.
- **Rationale:** Nếu giọng AI không truyền tải được sắc thái *Natural English*, phát hiện ngay ở `S-1` tiết kiệm toàn bộ công dựng video (`R-42`, `R-44`).
- **Decision / authority reference:** [D-201](../../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md` (trên `wip/amn15`) | Viết kịch bản thử giọng EN–VI đa sắc thái, checklist *linguistic QA* và phiếu chấm nghe (`A41`) | Hồ sơ `S-1` hoàn chỉnh |
| 2 | `Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md` | Chọn `20` cụm từ kho `115` cụm và phân bổ `Re-exposure / Recognition / Active Recall / Transfer` cho `8` bài dài + `4–8` Shorts | Ma trận phủ đủ không lỗi toán |
| 3 | Đề xuất Pilot 01 (`wip/amn15`) | Chọn 1 tình huống giàu sắc thái (`Format A` hoặc `B`) làm đề tài Pilot 01 và trình owner duyệt cùng `S-1` | Đủ đầu vào mở `EPIC-037B` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu không có API key ElevenLabs trong môi trường cục bộ, xuất sẵn văn bản đã gắn dấu nhịp/ngữ điệu để owner bấm tạo audio mẫu trên tài khoản `D-006` và nghe đánh giá.
- **Stop conditions:** Mẫu giọng AI bị đánh giá không đạt độ tự nhiên để dạy *Natural English* → dừng, báo cáo và đề xuất chuyển sang giọng thật của owner (`D-045`) trước khi mở `EPIC-037B`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md` (`wip/amn15`) | Kịch bản thử giọng + *linguistic QA* + phiếu nghe |
| `Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md` (`wip/amn15`) | Ma trận độ phủ `MVP 20` cụm |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm [S1_voice-and-linguistic-qa.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md) đủ `3` sắc thái, checklist *linguistic QA* và phiếu nghe + kết quả nghe mẫu thật của owner | Có đủ mục, kịch bản thử EN–VI và kết luận đạt/chưa đạt từ audio thật (`A41`) | [S1_voice-and-linguistic-qa.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md) | Đã chốt cặp giọng EN `Jessica` + `Mark`, quy chuẩn copy Dialogue và bộ *Show, Don't Explain QA* (`No Vietnamese Narration`); giữ khóa sản xuất theo chỉ đạo `2026-12-02` |
| 2 | Kiểm [Learning-Coverage-Matrix-MVP20.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md) đủ `20` cụm và `4` loại hoạt động | `0` cụm thiếu lượt phủ `Recall/Transfer` | [Learning-Coverage-Matrix-MVP20.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md) | Đủ `20` cụm `CK-01..CK-20`, `86` lượt phủ sau *Learn* (`4,3×/cụm`), cập nhật `5` chức năng *Experience → Transfer* |
| 3 | Kiểm đề xuất đề tài Pilot 01 + chạy `python .github/scripts/check_docs.py --diff --skip-tests` trên `wip/amn15` | `0` lỗi liên kết và ID | [Learning-Coverage-Matrix-MVP20.md](../../../../Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md#3-thiết-kế-bài-học-mẫu-theo-meaning-through-experience-chờ-owner-mở-khóa-chưa-sản-xuất) | Bản thiết kế mới sẵn sàng trình owner; `EPIC-037B` giữ khóa (chưa mở sản xuất) |

- **Independent review:** Tạm dừng theo [D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md) cho tới khi owner chỉ định.

## Resume
- **Last verified result:** Đã đồng bộ toàn bộ hồ sơ `AMN-15` trên `wip/amn15` (`Series-28-Day-Evaluation.md v0.3`, `Discover.md v1.1`, `Niche.md v1.2`, `Channel/README.md`, `S1_voice-and-linguistic-qa.md`, `Learning-Coverage-Matrix-MVP20.md`) theo triết lý mới **`Meaning Through Experience` & `No Vietnamese Narration`** (bỏ lời dẫn tiếng Việt, `5` chức năng giáo dục *Experience → Discover → Reinforce → Participate → Transfer*, tiêu chí hiểu không cần bản dịch, giữ cặp giọng EN `Jessica` + `Mark` và format copy `[tag cảm xúc]`).
- **Unchecked criteria:** `AC 1` tạm giữ mở phần thử nghiệm *Show, Don't Explain* không lời dẫn Việt (`Khối C` / `A38`) vì owner chỉ đạo giữ trạng thái Discover, chưa mở sản xuất.
- **Blocker:** Cần owner chọn hướng tiếp: (1) bổ sung đối chứng đối thủ *Comprehensible Input* quốc tế (`DA-7`, `CR-24`) trong `Discover` & cập nhật quyết định phạm vi thay `D-200`/`D-201` trước khi mở Pilot, hoặc (2) test `1` bài kiểm chứng *Show, Don't Explain* (`"I didn't mean to"` / `"That's great"` hoặc `L1`) cho `A38` rồi mới chốt mở `EPIC-037B`.
- **Next action:** Chờ owner chọn giữa bổ sung `DA-7` quốc tế ở `Discover` hay thử `1` mẫu *Show, Don't Explain* (không mở sản xuất khi chưa có lệnh).
