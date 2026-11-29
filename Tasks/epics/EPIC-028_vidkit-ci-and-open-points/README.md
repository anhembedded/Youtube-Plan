# EPIC-028 — CI của `main` xanh lại và đóng các điểm còn mở của EPIC-024, EPIC-025

- **Status:** 🔵 Planned · 0/6 task hoàn tất (A, B, C, E, F Ready).
- **Origin:** Owner, 2026-11-29, sau bản rà vidkit: *"Viêt Epic cho các việc đó cho tui, chia epic như nòa là việc của bạn, thêm fearure thì bạn nên có desin luôn, task chỉ đề AI nhẹ làm thui"* (viết epic cho các việc đó; chia epic là việc của assistant; tính năng mới phải có thiết kế; task để AI nhẹ làm).
- **North star:** [D-067 — bộ công cụ](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md), [D-116 — thư viện tăng tốc phải có đường lùi về Pillow](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-177 — tách nền hiện vật](../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md), [quy tắc mã vidkit](../../../.agents/rules/vidkit-code-rules.md).
- **Phases:** Charter: bỏ, vì sửa lỗi trong phạm vi D-067 · Discover: bỏ, bằng chứng ghi ở từng task · De-risk: bỏ, không có giả định tốn kém · Decisions: không cần quyết định mới (mỗi cách sửa đã nằm trong D-116 hoặc D-177).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** Không. Chạy được song song với [EPIC-029](../EPIC-029_vidkit-scene-file-authoring/README.md), [EPIC-030](../EPIC-030_vidkit-json-output/README.md), [EPIC-031](../EPIC-031_vidkit-storyboard-without-voice/README.md); nên làm `A` trước để CI kiểm được các epic kia.

---

## 1. Decisions already made
1. Thư viện tăng tốc (`numpy`, `cv2`) phải có đường lùi về Pillow khi máy không cài ([D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)); CI chỉ cài Pillow.
2. Đường dẫn tới tệp trong `build/` (Git bỏ qua) viết bằng chữ mã, không viết thành liên kết (cách đang dùng ở `Results.md` và `Publish-Pack.md` của nhiều video).
3. Pixel đục của ảnh tách nền phải trùng ảnh gốc ([D-177](../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md)).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Liên kết hỏng `check_docs.py` | 11 | 0 |
| Nhập `numpy` ở cấp module trong `tools/vidkit/vidkit` | 1 (`fx/impl/editorial_title.py`) | 0, có test kiến trúc giữ |
| Ảnh xám (`L`) giữ hồ sơ màu khi tách nền | Không | Có, có test hồi quy |
| Cài đặt của `MotionCache` và bốn cổng tách nền có test hợp đồng | 0/6 | 6/6 (adapter cần gói tùy chọn thì bỏ qua có lý do) |
| Trạng thái `PRB-1` đến `PRB-17` của bản soát 2026-11 | Không ai ghi | Mỗi PRB có trạng thái và bằng chứng |
| Đỉnh RAM theo pha khi dựng `VP-022` preview | Chỉ có đỉnh cả lần (87,8 %) | Có số theo pha |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-028A](incomplete/EPIC-028A_ci-green-links-and-optional-numpy.md) | CI xanh: sửa 11 liên kết hỏng, `numpy` không bắt buộc ở `EditorialTitle` (`Execution` · Reasoning: `Low`) | None | 🟡 | 🔵 Planned (`Ready`) |
| [EPIC-028B](incomplete/EPIC-028B_grey-cutout-keeps-colour-profile.md) | Ảnh xám giữ hồ sơ màu khi tách nền (`Execution` · Reasoning: `Low`) | None | 🟢 | 🔵 Planned (`Ready`) |
| [EPIC-028C](incomplete/EPIC-028C_contract-tests-motion-cache-and-matting.md) | Test hợp đồng cho `MotionCache` và cổng tách nền (`Execution` · Reasoning: `Medium`) | None | 🟢 | 🔵 Planned (`Ready`) |
| [EPIC-028D](incomplete/EPIC-028D_review-a-to-c.md) | Rà độc lập `D-070` cho A, B, C (`Review` · Reasoning: `Medium`) | A, B, C | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-028E](incomplete/EPIC-028E_usage-truth-and-prb-status.md) | `USAGE` ghi đúng hiện trạng; trạng thái `PRB-1..17` (`Execution` · Reasoning: `Medium`) | None | 🟢 | 🔵 Planned (`Ready`) |
| [EPIC-028F](incomplete/EPIC-028F_measure-ram-by-phase.md) | Đo RAM theo pha khi dựng `VP-022` preview (`Execution` · Reasoning: `Low`) | None | 🟢 | 🔵 Planned (`Ready`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Sửa | A, B, C xong; `check_docs.py` 0 phát hiện; bốn tầng test xanh trong môi trường chỉ có Pillow (trừ golden đã biết của Windows) | Kết quả lệnh trong task A |
| Rà | D không còn lỗi chặn | Biên bản trong task D |
| Đóng | E, F xong; kết quả CI trên GitHub của commit cuối xanh | Liên kết lần chạy CI, hoặc owner xác nhận |

## 5. Out of scope
- Giảm đỉnh RAM: chờ số đo của F; nếu cần sửa thì lập task sau với số đo đó.
- Đường lùi GL thử lại backend hỏng ở mỗi lần dựng: mỗi lần chỉ tốn một lần thử, chưa có số đo cho thấy đáng sửa.
- Báo cáo cắt nền chỉ nhớ một tờ đối chiếu gần nhất: chưa ai cần nhiều hơn.
- Thêm `numpy` hay OpenCV vào CI: trái D-116 (CI phải chứng minh đường Pillow).

## Notes (newest first)
- **2026-11-29** — Lập epic từ bản rà vidkit. Ghi chú: `--motion-cache-gb nan` đã bị từ chối đúng (`render_adapters.motion_settings` kiểm `math.isfinite`), nên không có task cho nó.
