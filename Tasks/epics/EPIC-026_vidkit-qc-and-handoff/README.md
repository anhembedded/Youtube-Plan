# EPIC-026 — Vidkit chỉ bàn giao bản dựng đã kiểm đúng cấu hình

- **Status:** 🔵 Planned · A Ready · 0/6 task hoàn tất.
- **Origin:** Owner, 2026-11-29, sau khi xem kết quả kiểm và phương án xử lý: “OK. viết epic đi.”
- **North star:** [D-067 — bộ công cụ dùng chung](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md), [D-076 — cấu hình theo ngách](../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md), [đặc tả VK-26, VK-31, VK-55](../../../tools/vidkit/docs/SPEC.md).
- **Phases:** Charter gộp vào phạm vi toolkit đã duyệt ở D-067. Discover dùng lại [bằng chứng SRC-518](../../../Docs/Evidence/SRC-518.txt). De-risk dùng các ca gây lỗi trên bản sao ở B–F. Task A chốt thiết kế và ghi quyết định kỹ thuật theo quy trình của kit.
- **Tracking:** [Lịch phụ thuộc và trạng thái](TRACKING.md). Chưa có hạn bàn giao (Clarify C4). Dùng máy và bộ công cụ hiện có.
- **Dependencies:** Dùng CLI của [EPIC-009](../EPIC-009_vidkit-video-toolkit/README.md). [EPIC-025](../EPIC-025_vidkit-preview-profile-and-gpu-pipeline/README.md) sở hữu profile preview và GPU. Khi hai epic cùng sửa đường dựng, đối chiếu cách ly đầu ra preview. EPIC-026 có thể bắt đầu riêng. Khung JSON chung của [EPIC-030A](../EPIC-030_vidkit-json-output/incomplete/EPIC-030A_json-envelope-check-and-new.md) ([D-179](../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md)) là dạng mà `EPIC-026E` dùng cho `video-next --json`; [EPIC-029F](../EPIC-029_vidkit-scene-file-authoring/incomplete/EPIC-029F_scene-include-files.md) đổi cách băm đầu vào `scenes` của manifest nhưng không đổi giản đồ.

## 1. Decisions already made

Owner giữ Vidkit làm công cụ dựng (D-067), mỗi ngách có cấu hình kiểm riêng (D-076), việc duyệt bản cuối thuộc owner (Clarify C7). Thứ tự sửa là QC và chỉ dẫn bàn giao (Ưu tiên 0), bảo toàn bản tốt (Ưu tiên 1), đầu ra JSON cho agent và phép thử tiếp quản độc lập. Trong lúc triển khai, người dựng chạy `video-review` trên MP4 với đúng `--niche` và `--srt`, đọc các dòng FLAG/REVIEW và xem tờ ảnh trước khi bàn giao.

## 2. Goals — measurable

Mốc so sánh là commit `0a83e03d` trên Windows, ngày 2026-11-29. [SRC-518](../../../Docs/Evidence/SRC-518.txt) ghi số đo và điều kiện để làm lại.

| Kết quả | Tại mốc so sánh | Nghiệm thu |
| :--- | :--- | :--- |
| QC trên cùng MP4, pack và SRT | Âm −13,9 LUFS. Luồng dựng dùng đích −14 và PASS, kiểm riêng dùng đích −25 và FLAG | Cùng ngưỡng, số đo, dòng AU/TX, phán quyết và mã thoát |
| Chỉ dẫn bàn giao | Cả 4 ca ảnh đổi, MP4 thiếu, manifest hỏng, QC có FLAG đều dẫn tới duyệt | 0/4 bàn giao sai, 4/4 nêu đúng nguyên nhân và hành động; ca sạch vẫn trình được |
| Giữ bản tốt | Ngắt ở 30/351 khung làm MP4 đổi hash và mất manifest cũ | Cặp file hiện hành mở được và khớp hash cũ sau ngắt hoặc FLAG |
| Tác vụ tiếp quản | CLI từ chối `video-next --json`; chưa đo phiên mới độc lập | Đầu ra phân tích được, lệnh chạy lại được với `--repo`; một phiên mới hoàn thành ca giao việc với 0 lần người sửa file/chỉ lệnh hộ |

## 3. Child tasks, ordered by risk

| Id | Kết quả | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-026A](incomplete/EPIC-026A_design-handoff-contract.md) | Khóa hợp đồng QC, trạng thái và bản dựng hiện hành (Design · High) | — | 🔴 | 🔵 Planned · Ready |
| [EPIC-026B](incomplete/EPIC-026B_shared-qc.md) | Ưu tiên 0 · Hai lệnh QC kiểm cùng ngách và phụ đề (Execution · Medium) | A | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026C](incomplete/EPIC-026C_handoff-state.md) | Ưu tiên 0 · Xác định đúng bước tiếp theo từ file thực tế (Execution · High) | A, B | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026D](incomplete/EPIC-026D_preserve-last-good-build.md) | Ưu tiên 1 · Bản tốt còn mở được sau khi dựng lỗi hoặc bị ngắt (Execution · High) | A, B, C | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026E](incomplete/EPIC-026E_machine-readable-next.md) | Trạng thái và lệnh tiếp theo đọc được bằng JSON (Execution · Medium) | A, C, D | 🟡 | 🔵 Planned · Blocked |
| [EPIC-026F](incomplete/EPIC-026F_independent-agent-trial.md) | Kiểm hồi quy và bàn giao bằng một phiên AI mới (Review · High) | B, C, D, E | 🟡 | 🔵 Planned · Blocked |

## 4. Phase exit criteria

| Mốc | Điều kiện qua | Bằng chứng |
| :--- | :--- | :--- |
| Thiết kế A | Chốt bảng trạng thái, trường manifest, cách đọc project cũ và con trỏ bản tốt | Đặc tả đã rà soát theo D-070, hợp đồng triển khai có thể chạy |
| Ưu tiên 0 sau C | Hai đường QC khớp nhau, chỉ dẫn đúng cho bốn ca lỗi và các ca đối chứng | Bảng AU/TX, mã thoát, lệnh tiếp theo và hash |
| Ưu tiên 1 sau D | Bản tốt tồn tại sau ngắt, FLAG và chạy đồng thời | So hash, mở MP4, thử chạy lại |
| Kết thúc sau F | Giao diện JSON khớp CLI chữ, phiên mới tự xử lý và bàn giao đúng | Nhật ký độc lập, số đo, test hồi quy và kết luận của F |

## 5. Out of scope

Hiệu năng GPU, hiệu ứng mới, thay ngưỡng thẩm mỹ của ngách, kiểm khớp lời đọc bằng nhận dạng giọng, đăng video và tự phê duyệt thay owner thuộc công việc khác. Kết quả một phiên mẫu chỉ có giá trị cho ca đã thử.

## Notes (newest first)

- **2026-11-29** — Lập kế hoạch từ lỗi đã tái hiện. Bước đầu tiên là [EPIC-026A](incomplete/EPIC-026A_design-handoff-contract.md).
