# EPIC-039C — Đo các lớp nền thay thế: Skia, numpy hoặc OpenCV cho bộ lọc, mô hình tách nền, đọc âm thanh

**Status:** 🟡 In progress
**Task type:** Research
**Reasoning demand:** High — so nhiều thư viện bằng số đo và mắt, kết quả dẫn đến quyết định thêm gói
**Readiness:** Ready — đầu vào là cảnh chậm đã đo ở D-200; owner cho phép thử các lớp nền này (SRC-547); cài chỉ trong môi trường thử ở thư mục tạm của phiên, không vào `pyproject.toml` hay repo; tải mô hình qua mạng thì ghi cỡ và giấy phép
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — số đo ở máy phiên khác máy owner
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** None (chạy song song với A)

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
Đề xuất lớp nền (chat 2026-12-03): Pillow là phụ thuộc duy nhất của đường dựng; nhóm kèm `adjust` 53 ms, kèm `glow` 73 ms, kèm `adjust` có `blur` 119 ms, LUT khoảng 35 ms ở 1080p (D-200, D-199). Giữ ffmpeg, Remotion, `multiprocessing`; OpenCV Lucas-Kanade giữ (1,18 px, 3,7 ms/khung).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bộ lọc toàn khung chậm | CPU một luồng, Pillow | thời gian dựng |
| PRB-2 | Chữ, nét, gradient chưa mịn bằng app dựng | khử răng cưa, dải màu 8 bit | chất lượng hình |
| PRB-3 | Viền tách nền thô ở tóc, mép vật | mô hình tách nền hiện tại | chất lượng hình |
| PRB-4 | `react` chỉ đọc WAV 16 bit | đọc bằng thư viện chuẩn | tiện dùng |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md` | §2 số đo, §7 | Authoritative | 2026-12-02 |
| `tools/vidkit/vidkit/core/contracts/canvas.py` | `Canvas` | Authoritative | main 2026-12-03 |
| `tools/vidkit/vidkit/scene/impl/adjustment_layer.py` | `AdjustmentLayer.draw` | Reference | main |
| `tools/vidkit/pyproject.toml` | `dependencies`, `optional-dependencies` | Authoritative | main |

### 1.4 Scope
- **In-scope:** bản đo `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` (ms/khung, ảnh so cạnh nhau, khuyến nghị); câu hỏi owner cho từng gói muốn thêm
- **Out-of-scope:** đưa gói vào `pyproject.toml` hay đường dựng chính (H, sau khi owner chọn)
- **Invariants to preserve:** không sửa mã vidkit; ảnh so cạnh nhau lưu dưới 50 MiB mỗi tệp; ghi rõ máy đo

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tốc độ | ms/khung ở 1080p trên 4 cảnh chậm, 5 lần đo, trung vị | PRB-1 |
| CR-2 | Hình | ảnh cạnh nhau ở cùng khung; owner xem trên điện thoại | PRB-2, PRB-3 |
| CR-3 | Giá cài | gói, cỡ, có bản cho Windows và Python 3.12 | PRB-1..4 |

## 3. Acceptance criteria
- [ ] 1. Bảng ms/khung cho Pillow, numpy, OpenCV, Skia ở 4 cảnh (nhóm+adjust, nhóm+glow, nhóm+adjust blur, LUT) và cho chữ, gradient (CR-1, C3)
- [ ] 2. Ảnh so cạnh nhau của chữ, gradient tối, blur, glow (Pillow và Skia) (CR-2)
- [ ] 3. So viền tách nền của 2 mô hình trên 3 ảnh hiện vật; ghi cỡ tải và giấy phép của mô hình (CR-2)
- [ ] 4. Đo đọc độ to âm thanh cho `react`: thư viện chuẩn so với numpy (và soundfile nếu đọc mp3) trên giọng của VP-025_vi, ms mỗi lần đọc (CR-1)
- [ ] 5. Mỗi gói đề xuất thêm có một câu hỏi `Q-nnn` cho owner kèm số đo và phần trăm tiết kiệm trên cả lần dựng (dùng hồ sơ thời gian của A) (CR-3)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thử nghiệm có giới hạn 1–2 buổi, môi trường thử riêng
- **Rationale:** Chỉ đổi khi hơn rõ cả tốc độ lẫn hình
- **Decision / authority reference:** [SRC-547](../../../../Docs/README.md#7-source-register)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | môi trường thử | cài skia-python, numpy, opencv; viết bộ đo | chạy được |
| 2 | 4 cảnh chậm: lớp 300×100 trên khung 1080p theo cách đo của D-200 §2 (nhóm kèm `adjust`, nhóm kèm `glow`, nhóm kèm `adjust` có `blur`) và LUT toàn khung; thêm khung giây 7 của SC-4 VP-025_vi | đo 5 lần mỗi bản, lấy trung vị | bảng số |
| 3 | ảnh | xuất cạnh nhau | tệp PNG |
| 4 | đọc âm thanh | đo thư viện chuẩn và numpy trên tệp giọng VP-025_vi | ms mỗi lần |
| 5 | `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | viết kết quả, Q cho owner | bản đo |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu Skia không cài được trên máy phiên, ghi lý do và đo phần còn lại
- **Stop conditions:** dừng nếu cần trả tiền hay tạo tài khoản

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | số đo và khuyến nghị |
| `Docs/README.md` §5 | câu hỏi owner |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc bảng ở `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | đủ 4 cảnh, 4 bản | Not done | Not done |
| 2 | mở ảnh so | có ảnh | Not done | Not done |
| 3 | đọc `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | có 2 mô hình, 3 ảnh | Not done | Not done |
| 4 | đọc bảng âm thanh ở S1 | có số ms | Not done | Not done |
| 5 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Not required — thử nghiệm đo; owner xem ảnh

## Resume (optional; while unfinished)
Đã cài môi trường thử ở thư mục tạm của phiên: Python venv với skia-python 144.1 (cần `libegl1`, `libgl1`, `libfontconfig1` qua apt trong container). numpy 2.5.3 và OpenCV 5.1.0 có sẵn. Chưa đo gì. Việc kế: đợi hai lần dựng của task A xong (để khỏi làm lệch thời gian), rồi đo 4 cảnh chậm bằng Pillow, numpy, OpenCV, Skia.
