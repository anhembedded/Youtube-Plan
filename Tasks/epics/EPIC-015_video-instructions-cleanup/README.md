# EPIC-015 — Hướng dẫn làm video của trợ lý nhất quán, gọn, mỗi quy tắc một chỗ

- **Status:** 🟢 Done
- **Origin:** owner, chat 2026-11-16: *"lập epic và tưng task de fix skil đi"*. Dịch: lập epic và từng task để sửa các hướng dẫn của trợ lý. Đầu vào là buổi rà soát cùng ngày (hướng dẫn trợ lý, quy tắc tài liệu, `Video-Workflow.md` của AMN-8).
- **North star:** [Video-Workflow AMN-8](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) (quy trình owner đã duyệt, [D-026](../../../Docs/Decisions/D-026_amn8-video-workflow.md), [D-129](../../../Docs/Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md)) và các quyết định sau nó (D-104 đến D-128). Epic này không đổi quy trình đã duyệt; nó làm cho các file hướng dẫn trong `.agents/` khớp với quy trình đó. Mọi chỗ cần đổi quy trình đều đi qua EPIC-015G, EPIC-015F, EPIC-015H và owner.
- **Phases:** Charter: skipped (owner giao việc trực tiếp, phạm vi là sửa lỗi trong quy trình đã duyệt) · Discover: skipped (buổi rà soát 2026-11-16 đã có bằng chứng; mỗi phát hiện ghi ở §1 của task con) · De-risk: skipped (mọi thay đổi đều đảo lại được bằng Git) · Decisions: một quyết định mới ở EPIC-015G (số lấy khi viết; hiện cao nhất là D-123)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** Không chặn epic nào. Chạm tới các file mà phiên AMN-8 (cuộn Nam tuần) và phiên AMN-13 cũng đang dùng: mỗi task chạy `git pull --rebase` trước khi sửa và chỉ commit file của mình.

---

## 1. Decisions already made
1. Chữ trên hình trơn, nhỏ, không hộp; không dùng `info-card`, `question-card`, `source-tag`, `dateline` làm nhãn ([D-121](../../../Docs/Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)). EPIC-015B lan quyết định này tới các chỗ còn sót.
2. Dựng video bằng `vidkit` từ khi kịch bản và tài nguyên đã sẵn (D-081, D-083); cách dựng cũ chỉ còn cho các video chưa chuyển.
3. Thay đổi quy trình đã duyệt (D-026, D-048, D-053, D-055) là việc owner quyết (EPIC-015G).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-16) | When the epic is done |
| :--- | :-: | :-: |
| Mâu thuẫn đã biết giữa các file hướng dẫn và quyết định của owner | 6 | 0, hoặc mỗi chỗ còn lại có một dòng chờ owner |
| Quy tắc được chép ở từ 3 nơi trở lên | 6 | 0 (một nơi gốc, các nơi khác chỉ dẫn link) |
| Dung lượng file hướng dẫn chính `produce-video/SKILL.md` | 25 978 byte | e.g. ≤ 10 000 byte, máy kiểm chặn khi vượt |
| Tổng dung lượng 9 file hướng dẫn về video | 81 609 byte | e.g. ≤ 60 000 byte |
| Phiên Gemini nạp các quy tắc gốc (`constitution.md`) | Không (chỉ có link) | Có, máy kiểm bắt lỗi khi mất |
| `Video-Workflow.md` AMN-8 phản ánh các quyết định tới D-123 | Bản 2.2 (2026-11-11) | Bản 3.0, owner duyệt |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-015A](completed/EPIC-015A_gemini-loads-core-rules.md) | Phiên Gemini nạp các quy tắc gốc và đọc bàn giao giống phiên Claude; máy kiểm bắt lỗi khi mất | None | 🔴 | ✅ Done (2026-11-16) |
| [EPIC-015B](completed/EPIC-015B_fix-contradictions-with-decisions.md) | Sửa các mâu thuẫn đang làm sai video: `question-card` theo D-121, ai làm bản đồ, số hiệu và chỗ chứa SFX | EPIC-015A | 🔴 | ✅ Done (2026-11-16) |
| [EPIC-015G](completed/EPIC-015G_process-rules-decision.md) | Owner quyết các luật quy trình còn vênh: ngôn ngữ nguồn, video ngắn và dài, kiểm độc lập, nhãn giọng, tên file kịch bản | None | 🔴 | ✅ Done (2026-11-16) |
| [EPIC-015C](completed/EPIC-015C_small-defects.md) | Sửa lỗi nhỏ: đánh số bước, mô tả sai, API cũ, TikTok cho bản tiếng Anh | EPIC-015A | 🟡 | ✅ Done (2026-11-16) |
| [EPIC-015D](completed/EPIC-015D_split-produce-video.md) | Tách hướng dẫn làm video: đưa đường dựng cũ ra ngoài, đưa luật riêng của ngách về ngách, đặt trần dung lượng | EPIC-015B, EPIC-015C | 🟡 | ✅ Done (2026-11-16) |
| [EPIC-015E](completed/EPIC-015E_one-home-per-rule.md) | Mỗi quy tắc một chỗ: gỡ sáu quy tắc bị chép lặp, để link về nơi gốc | EPIC-015D | 🟡 | ✅ Done (2026-11-16) |
| [EPIC-015F](completed/EPIC-015F_video-workflow-3.md) | `Video-Workflow.md` AMN-8 bản 3.0 và phần khai báo riêng của từng ngách | EPIC-015E, EPIC-015G | 🟡 | ✅ Done (2026-11-16) |
| [EPIC-015H](completed/EPIC-015H_batch-owner-touchpoints.md) | Đề xuất gom các lần chờ owner của một video từ khoảng 8 xuống 3, đo bằng KPI-7 | EPIC-015F | 🟢 | ✅ Done (2026-11-16) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Implement | Các chỉ số §2 đạt; mọi task con Done hoặc có dòng chờ owner | `check_docs.py` xanh; bảng §2 đo lại bằng lệnh; owner duyệt Video-Workflow 3.0 và quyết định của EPIC-015G, D-129 |

## 5. Out of scope
- Mã của `vidkit` (`tools/vidkit/`): thuộc EPIC-009, EPIC-013.
- Q-019 (bản tiếng Việt để làm gì) và câu hỏi lập kênh YouTube tiếng Việt: nằm ở hàng chờ owner (`Docs/README.md` §1, §5). EPIC-015G chỉ ghi quy trình theo câu trả lời nào owner đã có.
- Quy trình riêng của AMN-13: phiên AMN-13 viết. Epic này chỉ chuẩn bị chỗ khai báo (EPIC-015F).
- Thư mục `duc-pho-tunnel-1967` (đề tài chiến tranh) đang nằm trong `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/`: cần kiểm xem có để nhầm ngách không. Ghi ở đây cho phiên AMN-8 xử lý, không sửa trong epic này.

## Notes (newest first)
- **2026-11-16** — Hoàn thành 100% EPIC-015 (8/8 task con hoàn thành). Toàn bộ bộ hướng dẫn làm video được làm gọn, nhất quán quanh `vidkit`, mỗi quy tắc về một nơi định nghĩa gốc; `Video-Workflow.md` lên bản 3.0 chính thức kèm phương thức gom 3 cụm tương tác (D-129).
- **2026-11-16** — Lập epic sau buổi rà soát cùng ngày. Cũng trong buổi đó, trợ lý đã gợi ý dùng SIM ngoại và VPN cho TikTok (bị cấm ở `project-context.md`) và đưa một con số không có nguồn. Nguyên nhân là phiên Gemini không nạp quy tắc gốc; EPIC-015A sửa cơ chế này.
