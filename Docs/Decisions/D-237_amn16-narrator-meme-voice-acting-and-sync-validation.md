# D-237 — Chuẩn hóa Cấp Ngách `AMN-16`: Narrator Personality, Meme Văn hóa, Diễn xuất Giọng đọc & Kiểm định Đồng bộ `05`/`05b`

| Trường | Giá trị |
| :--- | :--- |
| **Scope** | Cấp Ngách [`AMN-16_World-Tales-Retold-Vietnamese`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Niche.md) (luật Tầng 0 `rules/00..03`, `Channel/`, `Workflow/`) — **không áp đặt phong cách Gen Z của `AMN-16` sang các ngách khác**; bổ sung công cụ kiểm đồng bộ kỹ thuật dùng chung [`.github/scripts/check_voice_sync.py`](../../.github/scripts/check_voice_sync.py) |
| **Date** | `2026-12-16` |
| **Status** | Accepted (`Owner directive — nâng cấp quy trình cấp Ngách cho toàn bộ video tương lai của AMN-16`) |
| **Decided by** | Owner (`Nathan Tran`, yêu cầu rà soát và nâng cấp quy trình `AMN-16`, 2026-12-16) |
| **Extends / Integrates** | [D-212](D-212_voice-split-per-line-for-all-niches.md), [D-218](D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md), [D-222](D-222_amn16-adult-audience.md), [D-223](D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md), [D-228](D-228_amn16-production-standard.md) |

---

## 1. Bối cảnh & Khoảng trống Đã Rà soát

1. Trước quyết định này, `AMN-16` mới chỉ có [`Workflow/Production-Standard.md`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Workflow/Production-Standard.md) (`v1.1`) và [`Workflow/Style-Menu.md`](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Workflow/Style-Menu.md) (`v0.1`), **chưa có bộ quy tắc Tầng 0 (`rules/00..03`) và hồ sơ kênh chính thức (`Channel/`)** mà hệ thống 8 tầng (`WORKFLOW_05`, `WORKFLOW_07`) tự động đọc.
2. `Production-Standard v1.1` vẫn còn dấu vết áp quota (*"nửa số cảnh kết bằng câu đùa"*), chưa bắt buộc bước khảo sát meme & văn hóa Gen Z Việt Nam có nguồn/ngày/ngữ cảnh trước khi khóa kịch bản, chưa chuẩn hóa 5 yếu tố diễn xuất giọng đọc + 2 profile `CLEAN`/`EXPRESSIVE_TAGGED`, và chưa phân biệt rõ kiểm định kỹ thuật tự động với nghiệm thu nghệ thuật của Owner.
3. Công cụ `strip_voice_tags.py` trước đây chỉ quét `` ```text `` sạch ở `§4`, chưa tự động kiểm 1:1 giữa `05_SCRIPT.md`, `§3b`, `§4` (`CLEAN`) và `§4b` (`EXPRESSIVE_TAGGED` TSV), chưa khóa thẻ cấm bên trong `§4b` và chưa cảnh báo gắn tag tràn lan.

---

## 2. Quyết định Thiết kế

1. **Thiết lập đầy đủ Tầng 0 (`rules/00..03`) & Hồ sơ Kênh (`Channel/`) riêng cho `AMN-16`:**
   - **Narrator Personality Pass (`rules/01`, `CH-2`):** Người kể là người bạn mê truyện có cá tính, quan điểm, châm biếm, *deadpan* và liên tưởng bất ngờ (tham khảo tinh thần gần gũi của *Vui Vẻ* / *Văn Vở*, không sao chép); giữ `[NO-HUMOR ZONE]` tuyệt đối trước cái chết, tang lễ, nô lệ.
   - **Meme & Cultural Relevance Pass (`rules/02`, `templates/Meme-Cultural-Research-Log.md`, `CH-3`):** Bước nghiên cứu bắt buộc trước khi khóa `05_SCRIPT.md` và tạo giọng qua các cộng đồng Facebook, nhóm meme, TikTok, Threads và văn hóa Gen Z Việt Nam; ghi rõ nguồn, ngày nghiên cứu, ngữ cảnh, ý nghĩa, đánh giá phù hợp; khai báo trung thực giới hạn nếu bị chặn nền tảng (0 bịa trend) và **không áp quota meme tối thiểu**.
   - **Voice Acting & Audio Tag Pass (`rules/03`, `Channel/Voice-Acting-and-Sound-Direction.md`, `CH-6`):** Mỗi cụm beat khai báo đủ 5 chiều diễn xuất và chuyển trực tiếp thành tham số/Audio Tags tương thích model; duy trì song song **`CLEAN`** (`§3b`/`§4`, `0` tag) và **`EXPRESSIVE_TAGGED`** (`§4b` TSV) trên cùng mã `T-ID` (`D-212`); loại bỏ `BANNED_TAGS` bằng thẻ tự nhiên tiết chế; chống gắn tag máy móc và **khóa cấu hình giọng đã được Owner phê duyệt**.
   - **Voice Quality Gate & Phân tầng 8 Tầng (`rules/01 §2–3`, `CH-7`):** Quy định rõ nhiệm vụ từ `Layer 0` đến `Layer 8`, bắt buộc chạy `Scratch A/B` và nghe audio thật vượt 8 tiêu chí `Voice Quality Gate` trước khi Owner cho phép gen trọn bộ.
2. **Nâng cấp kiểm định kỹ thuật dùng chung (`check_voice_sync.py` + `check_docs.py`):**
   - Bổ sung [`.github/scripts/check_voice_sync.py`](../../.github/scripts/check_voice_sync.py) và [`.github/scripts/test_check_voice_sync.py`](../../.github/scripts/test_check_voice_sync.py) kiểm đồng bộ 1:1 `T-ID`, tên tệp audio, parity chữ `05_SCRIPT` ↔ `CLEAN` ↔ `EXPRESSIVE_TAGGED`, `0` `BANNED_TAGS`/`<break>` ở cả `§4` và `§4b`, và cảnh báo gắn tag tràn lan.
   - Tích hợp chạy tự động trong `check_docs.py` cho mọi `05b` của `AMN-16` và mọi `05b` có `§4b` ở các ngách khác (giữ nguyên tương thích ngược với các ngách chỉ dùng `CLEAN`).
3. **Cách ly Ngách nghiêm ngặt:** Toàn bộ quy tắc Gen Z/hài bình luận nằm trong `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/`. Cập nhật nhẹ ghi chú ưu tiên Tầng 0 ngách trong `edit-narration/references/vi.md` để không cấm nhầm tiếng lóng đã kiểm chứng ở `AMN-16`, đồng thời giữ mặc định không dùng tiếng lóng ở các ngách khác.

---

## 3. Hạng mục Vẫn Chờ Owner Duyệt Cho Từng Video Cụ thể
- Với từng video mới của `AMN-16` (kể cả `ali-baba-forty-thieves-2026` đang chạy thử): Owner vẫn giữ toàn quyền chốt **`Voice ID`**, **`model`**, **`stability`/`similarity_boost`**, **`K1` vs `K2`**, duyệt **`Voice Quality Gate` trên audio thật**, duyệt **`HG-1`/`HG-2`/`HG-3`** và quyết định đăng công khai.

## 4. Cập nhật 2026-12-16 (Chỉ đạo Owner: Rút gọn `05b` về 1 Luồng Section/Subsection)
- **Thay đổi:** Owner yêu cầu bỏ dạng lặp 3 bản (`§3b` bảng + `§4` sạch + `§4b` TSV) trong `05b_VOICE_PRODUCTION.md` của `AMN-16`, chuyển về **1 luồng duy nhất dạng section & subsection (`§4`)** có sẵn Audio Tags để dễ đọc/review trực tiếp từng câu, còn bản sạch `CLEAN` rút tự động bằng `strip_voice_tags.py --markdown`.
- **Cập nhật kèm:** `Workflow/templates/05b_VOICE_PRODUCTION.amn16.template.md`, `ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md`, `rules/01`, `rules/03`, `Channel/README.md`, `Channel/Voice-Acting-and-Sound-Direction.md`, `Workflow/Production-Standard.md`, `Workflow/Style-Menu.md`, và hỗ trợ mode `SINGLE_STREAM` trong `.github/scripts/check_voice_sync.py` + `.github/scripts/check_docs.py` (giữ nguyên tương thích ngược cho file cũ có `§3b`/`§4b`).

## 5. Cập nhật 2026-12-16 (Chỉ đạo Owner: Định vị Entertainment-first Storytelling & Short Narrative Trailer)
- **Chỉ đạo cốt lõi:** **`AMN-16` là kênh kể chuyện có chiều sâu, không phải kênh kiến thức sử dụng truyện làm ví dụ.**
- **Áp dụng:** `Ali Baba long/vi` nâng lên **`Rev 2.6`** (bỏ lời hứa khảo cứu ở mở đầu, thu gọn Cảnh 9 về *payoff* nhân vật Morgiana và chuyển phần khảo cứu sang Show Notes/mô tả `§2d`); `Ali Baba short/vi` mở hướng **Short Narrative Trailer `60–90 s` (`v3.0`, `ali-baba-forty-thieves-2026-trailer-cassim`)** trích cung Cassim quên mật khẩu dẫn về Long, đồng thời bảo toàn nguyên vẹn thư mục lịch sử `aladdin-hanna-diyab-2026`. Đồng bộ lại `Niche.md`, `rules/00`, `rules/01`, `Channel/README.md`, `Channel/Editorial-and-Trust.md`, `Workflow/Production-Standard.md` và `Workflow/Style-Menu.md`.
