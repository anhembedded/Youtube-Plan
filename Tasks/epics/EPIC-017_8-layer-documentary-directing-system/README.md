# EPIC-017 — Hệ thống sản xuất phim tài liệu 3 quy trình × 8 tầng (kèm Tầng 0 Luật Ngách), xây sạch trên thư mục đề xuất kèm mẫu và kịch bản khởi tạo video trước khi chuyển ngách `AMN-8`, `AMN-13`

- **Status:** 🔵 Planned
- **Origin:** Owner, chat 2026-11-18: *"Tao đề xuất kiến trúc 8 tầng, trong đó có ba nhóm lớn: tư duy, sáng tác và kiểm định... 1, cứ để đạo diễn bay bỏng, tới khâu sản xuất sẽ cân nhăc. ko bóp cổ đạo diễn,. 2 tui chấp nhận, tuyệt đối ko bóp cổ đạo diễn... không merge trước, merge với rule cũ là bước sau cùng, tui muốn xây các dir chuẩn trước, các file trong dir v.v... cái này nên có templemt mẫu, khi làm video thì chỉ cần chạy scritp để tạo là dir cho video đó. hình như cần tracking vs decition log nữa , banjcos thể lập epic r"* (thiết kế hệ thống sản xuất phim tài liệu 3 quy trình × 8 tầng cộng Tầng 0 Luật Ngách; không giới hạn đạo diễn bởi công cụ dựng; xây sạch trên thư mục đề xuất có `common/`, `niche-template/`, mẫu thư mục video đủ `long`/`short`, `en`/`vi`, `TRACKING.md`, `DECISIONS.md` và kịch bản khởi tạo tự động trước; bước cuối mới chuyển hai ngách sống `AMN-8`, `AMN-13` sang và xóa cấu trúc cũ), ghi ở [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
- **North star:** [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md) (kiến trúc 3 quy trình × 8 tầng + Tầng 0 Luật Ngách, cấu trúc thư mục video đa định dạng/ngôn ngữ và lộ trình chuyển đổi sạch)
- **Phases:** Charter: skipped — owner đã chốt toàn bộ kiến trúc, phạm vi hai ngách sống (`AMN-8`, `AMN-13`) và nguyên tắc triển khai ở [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md); không tốn tiền · Discover: skipped — cấu trúc thực tế đã được rà soát trực tiếp từ thư mục video mới nhất [`southern-tour-scrolls-2026`](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026) và [`gulf-of-tonkin-1964`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964) · De-risk: skipped — toàn bộ hệ thống mới được xây độc lập trong thư mục đề xuất (`propose/documentary-system/`) ở các task A đến E, không chạm tới dữ liệu đang chạy cho tới khi owner duyệt ở task E · Decisions: written ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-127](../../../Docs/Decisions/D-127_harmonize-video-production-process-rules.md), [D-099](../../../Docs/Decisions/D-099_amn13-put-the-audience-in-the-moment.md), [D-098](../../../Docs/Decisions/D-098_amn13-cinematic-historical-prose.md), [D-095](../../../Docs/Decisions/D-095_amn13-story-begins-where-vietnamese-stood.md), [D-053](../../../Docs/Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-035](../../../Docs/Decisions/D-035_audience-lens-and-review-process.md)
- **Dependencies:** Không chặn các phiên đang dựng video của `AMN-8` và `AMN-13` trong suốt các task `EPIC-017A` đến `EPIC-017E`; chỉ khi chạy `EPIC-017F` mới đồng bộ và chuyển thư mục

---

## 1. Decisions already made
1. Tổ chức hệ thống làm phim tài liệu thành **Tầng 0 (Luật Ngách)** và **3 Quy trình × 8 Tầng** ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)):
   - **Tầng 0 — Hiến pháp & Luật Ngách (`00_PROJECT_CONSTITUTION` đến `03_STYLE_GUIDE`):** Bản sắc kênh, 5 nguyên tắc triết lý biên tập, đạo đức bằng chứng, trải nghiệm khán giả và phong cách thị giác/âm thanh riêng của từng ngách.
   - **Quy trình 1 — Nội dung & Chứng cứ (Editorial & Evidence):**
     - **Tầng 1 — Editorial Direction (`01_EDITORIAL_DIRECTION.md`):** Phân tích các hướng tiếp cận, đánh giá trade-off và chọn `Central Idea` (cổng `QG-1`).
     - **Tầng 2 — Research & Evidence (`02_EVIDENCE_LEDGER.md`):** Lập sổ bằng chứng phân loại 4 mức `F-n` (Fact), `I-n` (Interpretation), `H-n` (Hypothesis), `U-n` (Unknown) kèm nguồn `evidence/SRC-n` (cổng `QG-2`).
   - **Quy trình 2 — Đạo diễn & Sáng tác (Directing & Creation):**
     - **Tầng 3 — Documentary Directing (`03_DIRECTOR_BLUEPRINT.md`):** Thiết kế 6 module đạo diễn (*Central idea, Audience transformation, Dramatic engine, Information architecture, Visual storytelling, Authorial perspective* + Bản đồ khoảng lặng) (cổng `QG-3` / 🔴 Human Gate 1).
     - **Tầng 4 — Story Architecture (`04_STORY_ARCHITECTURE.md`):** Thiết kế *Sequence Map* và *Beat Sheet* (cổng `QG-4`).
     - **Tầng 5 — Scriptwriting & Voice Direction (`05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`):** Viết lời thoại qua 3 lượt (*Pass A Structural $\rightarrow$ Pass B Narrative $\rightarrow$ Pass C Compression*) và chỉ dẫn diễn xuất giọng đọc từng cảnh (cổng `QG-5`).
     - **Tầng 6 — Visual & Sound Direction (`06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`):** Bảng phân cảnh 10 trường và bảng thiết kế âm thanh 4 lớp *VO, BGM, Ambience, SFX* (cổng `QG-6` / 🔴 Human Gate 2).
   - **Quy trình 3 — Sản xuất & Kiểm định (Production & Quality Control):**
     - **Tầng 7 — Editorial Review (`07_REVIEW_REPORT.md`):** Phản biện độc lập qua 5 vai (*Executive Producer, Documentary Director, Story Editor, Historian/Fact Checker, Audience Editor*), mỗi lỗi bắt buộc có 6 trường kèm *Trade-off*, chấm `PASS / REVISE / BLOCKED` (cổng `QG-7`).
     - **Tầng 8 — Production Realization & Validation (`08_FINAL_QC.md`):** Hiện thực hóa kỹ thuật (`assets/VISUAL_ASSET_LIBRARY.md`, `clips/`, `produce/`, `publish/`) và nghiệm thu bản dựng thực tế qua checklist 9 mục (cổng `QG-8` / 🔴 Human Gate 3).
2. Tuyệt đối không bóp cổ Đạo diễn bằng giới hạn công cụ hiện tại; khâu Sản xuất tự cân nhắc cách hiện thực hóa và chấp nhận vòng lặp phản hồi ngược (Backtrack) về tầng trước khi thiếu bằng chứng hoặc hổng cấu trúc ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)).
3. Xây dựng sạch toàn bộ cấu trúc thư mục (`common/` và `niche-template/`) tại `propose/documentary-system/` trước; mỗi thư mục video mẫu có đủ phần gốc dùng chung (`01`, `02`, `TRACKING.md`, `DECISIONS.md`, `Results.md`, `evidence/`, `assets/`), hai nhánh định dạng (`long/`, `short/`), hai nhánh ngôn ngữ (`en/`, `vi/`) và kịch bản khởi tạo tự động `init_video.py` ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)).
4. Chỉ áp dụng chuyển đổi cho hai ngách đang sống là **`AMN-8` (Objects of Asia)** và **`AMN-13` (Where They Stood)** ở bước cuối cùng (`EPIC-017F`), sau khi owner đã duyệt bộ khung sạch ở `EPIC-017E` ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)).

## 2. Goals — measurable
| Hạng mục (Bao phủ toàn bộ Tầng 0 đến Tầng 8) | Today (measured 2026-11-18) | When the epic is done |
| :--- | :-: | :-: |
| **Tầng 0 (Luật Ngách — `niche-template/rules/00..03`)** | Nằm rải rác trong `Channel/` và quyết định lẻ | Chuẩn hóa thành 4 tệp mẫu (`00_PROJECT_CONSTITUTION`, `01_EDITORIAL_RULES`, `02_EVIDENCE_RULES`, `03_STYLE_GUIDE`), cổng `QG-0` |
| **Tầng 1 & Tầng 2 (Quy trình 1: Nội dung & Chứng cứ — `01`, `02`)** | `Pilot-Brief.md` và `Facts.md` chưa tách rõ 4 mức độ tin cậy | Có `WORKFLOW_01` (`01_EDITORIAL_DIRECTION.md` so sánh các hướng tiếp cận, cổng `QG-1`) và `WORKFLOW_02` (`02_EVIDENCE_LEDGER.md` tách rõ `F-n`, `I-n`, `H-n`, `U-n`, cổng `QG-2`) |
| **Tầng 3 & Tầng 4 (Quy trình 2: Tư duy Đạo diễn & Cấu trúc — `03`, `04`)** | 0 trong quy trình chuẩn (nhảy thẳng từ `Facts.md` sang viết thoại) | Có `WORKFLOW_03` (`03_DIRECTOR_BLUEPRINT.md` 6 module đạo diễn, cổng `QG-3` / Human Gate 1) và `WORKFLOW_04` (`04_STORY_ARCHITECTURE.md` Sequence Map & Beat Sheet, cổng `QG-4`); cấm viết thoại khi chưa qua `QG-3` |
| **Tầng 5 & Tầng 6 (Quy trình 2: Viết kịch bản 3 lượt & Ngôn ngữ điện ảnh — `05`, `06`)** | Viết kịch bản 1 lượt; phân cảnh và âm thanh chưa đồng bộ thành chuẩn chung | Có `WORKFLOW_05` (`05_SCRIPT.md` 3 lượt Pass A/B/C + `05b_VOICE_PRODUCTION.md`, cổng `QG-5`) và `WORKFLOW_06` (`06_VISUAL_STORYBOARD.md` 10 trường + `06b_AUDIO_DESIGN.md` 4 lớp âm, cổng `QG-6` / Human Gate 2) |
| **Tầng 7 & Tầng 8 (Quy trình 3: Phản biện 5 vai & Kiểm định sản xuất — `07`, `08`)** | Rà soát 2 lăng kính; thiếu biên bản kiểm định thực tế tách theo định dạng | Có `WORKFLOW_07` (`07_REVIEW_REPORT.md` 5 vai phản biện, 6 trường lỗi kèm Trade-off, cổng `QG-7`) và `WORKFLOW_08` (hiện thực hóa sản xuất + `08_FINAL_QC.md` 9 mục kiểm thực tế, cổng `QG-8` / Human Gate 3) |
| **Cấu trúc thư mục Video (`_video-template/`) & Kịch bản `init_video.py`** | 0 (các tệp Short và Long đặt lẫn ở gốc thư mục video) | 1 bộ mẫu `_video-template/` đủ cấp Đề tài $\rightarrow$ Định dạng (`long`/`short`) $\rightarrow$ Ngôn ngữ (`en`/`vi`), có `TRACKING.md`, `DECISIONS.md`, `Results.md` + 1 script `init_video.py` tạo tự động bằng 1 lệnh |
| **Chuyển đổi hai ngách đang sống (`AMN-8`, `AMN-13`)** | 0 (`AMN-8` và `AMN-13` đang ở cấu trúc cũ) | 2 (`AMN-8` và `AMN-13` chuyển hoàn tất sang cấu trúc mới ở `EPIC-017F`, xóa thư mục quy trình/ngách cũ, `check_docs.py` xanh) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-017A](incomplete/EPIC-017A_scaffold-propose-dirs-templates-and-init-script.md) | Tạo khung thư mục `propose/documentary-system/` (`common/`, `niche-template/`), mẫu Tầng 0 (`00`..`03`), mẫu bàn giao Tầng 1–8 (`01`..`08`, `TRACKING.md`, `DECISIONS.md`), cổng `QG-0`..`QG-8`, cây `_video-template/` (`long`/`short`, `en`/`vi`) và script `init_video.py` | None | 🟢 | 🔵 Planned |
| [EPIC-017B](incomplete/EPIC-017B_process-2-directing-and-creation-workflows.md) | Xây Quy trình 2 — Đạo diễn & Sáng tác (**Tầng 3, Tầng 4, Tầng 5, Tầng 6**: `WORKFLOW_03` đến `06` chuẩn 9 mục) và 2 tệp hướng dẫn Đạo diễn & Kể chuyện bằng hình ảnh | EPIC-017A | 🟡 | 🔵 Planned |
| [EPIC-017C](incomplete/EPIC-017C_process-1-editorial-and-evidence-workflows.md) | Xây Quy trình 1 — Nội dung & Chứng cứ (**Tầng 1, Tầng 2**: `WORKFLOW_01`, `WORKFLOW_02` chuẩn 9 mục) và hướng dẫn Kiểm toán bằng chứng (`F/I/H/U`) | EPIC-017A | 🟢 | 🔵 Planned |
| [EPIC-017D](incomplete/EPIC-017D_process-3-production-and-qc-workflows.md) | Xây Quy trình 3 — Sản xuất & Kiểm định (**Tầng 7, Tầng 8**: `WORKFLOW_07` 5 vai phản biện, `WORKFLOW_08` hiện thực hóa & nghiệm thu thực tế) và hướng dẫn Viết lời kể | EPIC-017B, EPIC-017C | 🟡 | 🔵 Planned |
| [EPIC-017E](incomplete/EPIC-017E_owner-review-and-calibration-on-propose.md) | Kiểm thử toàn bộ hệ thống (Tầng 0 đến Tầng 8) trên `propose/`, chạy thử `init_video.py` và trình owner duyệt trước khi hợp nhất | EPIC-017D | 🟡 | 🔵 Planned |
| [EPIC-017F](incomplete/EPIC-017F_migrate-amn8-amn13-and-retire-old-dirs.md) | Đổ dữ liệu 2 ngách sống (`AMN-8`, `AMN-13`) sang cấu trúc mới, cập nhật bộ hướng dẫn của trợ lý và xóa thư mục quy trình/ngách cũ | EPIC-017E | 🔴 | 🔵 Planned |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Khung sạch & Quy trình trên `propose/` (A, B, C, D) | Cây thư mục `propose/documentary-system/` có đủ `common/` (8 tệp quy trình Tầng 1–8 chuẩn 9 mục, 4 tệp hướng dẫn chuyên môn, cổng `QG-0`..`QG-8`, bộ mẫu bàn giao Tầng 1–8) và `niche-template/` (4 mẫu luật Tầng 0, mẫu thư mục video đa định dạng/ngôn ngữ kèm `TRACKING.md`, `DECISIONS.md` và `init_video.py`) | Chạy thử `init_video.py` sinh đúng cây thư mục; `check_docs.py` xanh. Not done |
| 2. Nghiệm thu khung `propose/` (E) | Owner xem và duyệt bộ khung trong `propose/documentary-system/` trước khi chạm vào dữ liệu thật | Phê duyệt của owner trong chat, ghi vào `Docs/README.md` §3. Not done |
| 3. Chuyển đổi `AMN-8`, `AMN-13` & Dọn dẹp (F) | `AMN-8` và `AMN-13` chuyển sang cấu trúc mới; các thư mục/quy trình cũ của hai ngách được dọn sạch; bộ hướng dẫn của trợ lý trỏ đúng vào hệ thống mới | `python3 .github/scripts/check_docs.py` và `status_page.py` xanh hoàn toàn. Not done |

## 5. Out of scope
- Các ngách đã dừng hoặc đóng băng (`AMN-1` đến `AMN-7`, `AMN-9` đến `AMN-12`): không chuyển đổi theo chỉ đạo của owner ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)).
- Sửa mã nguồn bộ dựng hình `tools/vidkit/` (thuộc [EPIC-016](../EPIC-016_vidkit-refactor-design-and-speed/README.md)), trừ khi một video cụ thể ở Quy trình 3 yêu cầu thêm hiệu ứng mới cho Đạo diễn.

## Notes (newest first)
- **2026-11-18** — Lập `EPIC-017` và [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md) gồm 6 task con (`EPIC-017A` đến `EPIC-017F`) bao phủ đầy đủ Tầng 0 đến Tầng 8 theo chiến lược xây sạch trên `propose/documentary-system/` trước, hợp nhất `AMN-8` và `AMN-13` ở bước cuối cùng.
