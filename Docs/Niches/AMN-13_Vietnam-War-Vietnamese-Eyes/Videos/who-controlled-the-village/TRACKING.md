# Theo dõi Tiến độ Video — Tập 3: Who Controlled the Village?

- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Định dạng khóa:** Bản dài `16:9` (`Profile B: Long 16:9`, mục tiêu `8–10 phút`)
- **Track & Ngôn ngữ chuẩn:** `Track EN (Channel/)` (`International-EN`, bản dài EN làm chuẩn); `Track VI (Channel-vi/)` rẽ ở Tầng 5–8 (`Domestic-VN` — 2D Comic AI Hybrid, [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md))
- **Trạng thái tổng thể:** 🟢 Đã dựng xong bản cuối **`VP-021_en`** (`552.17 s` / `9:12.17`, `-14.5 LUFS`, `0` `FLAG`, `sha256_12: d06cc293ef17`, `0` `c2pa`) · **🟡 Đang chờ Owner kiểm trên điện thoại thật & ký `🔴 HG-3`** ([08_FINAL_QC.md](long/en/08_FINAL_QC.md))

---

## 1. Tiến độ Cấp Đề tài Dùng chung (`QG-0` đến `QG-2`)

| Cổng | Tên cổng | Hồ sơ đầu ra | Trạng thái | Ghi chú |
| :---: | :--- | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [01_EDITORIAL_DIRECTION.md](01_EDITORIAL_DIRECTION.md) | 🟢 Pass | Tập kết bộ ba *The Strategic Hamlet Program* (`[SCOPE-MAIN]` / `[SCOPE-PRE]` / `[SCOPE-POST]`). |
| **QG-1** | Định hướng Biên tập | [01_EDITORIAL_DIRECTION.md](01_EDITORIAL_DIRECTION.md) | 🟢 Pass | Đủ 7 câu sàng lọc, nghịch lý 3 vế (`219 → 45` & `77 → 27`), Packaging B làm hướng chính (`VD-03`), `4` điểm mù `International-EN`, bảng Anti-Overlap Tập 1–2–3. |
| **QG-2** | Sổ Bằng chứng & Nguồn | [02_SOURCE_DOSSIER.md](02_SOURCE_DOSSIER.md) | 🟢 Pass | Khóa `LONG-FIT`, `23` mệnh đề `F/I/H/U` (`14/14` `I-n` có `Spoken Alias ≤ 5 từ`), `6` `SF-n`, `36` tư liệu sạch `🟢` (`0` mục hạn chế quyền, `0` `T7`), [`sources/README.md`](sources/README.md) đầy đủ. |

---

## 2. Ma trận Tiến độ Biến thể (`QG-3` đến `QG-8`)

| Biến thể | `QG-3` / 🔴 `HG-1` | `QG-4` | `QG-5` | `QG-6` | `QG-7` | 🔴 `HG-2` | Dựng `vidkit` | 🔴 `HG-3` / `QG-8` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài EN (`long/en` · `Track EN`)** | 🟢 [PASS HG-1 · `VD-04`](long/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS QG-4 · 16 nhịp `9:00`](long/04_STORY_ARCHITECTURE.md) | 🟢 [PASS QG-5 · `VD-05`](long/en/05_SCRIPT.md) | 🟢 [PASS QG-6 · `62` shot + `76 s` motion](long/06_VISUAL_STORYBOARD.md) | 🟢 [PASS QG-7 · 5-role audit](long/07_REVIEW_REPORT.md) | 🟢 Đã duyệt (`VD-06`, 2026-11-26) | 🟢 Xong `VP-021_en` (`552.17 s` · `d06cc293ef17`) | 🟡 [Chờ Owner (`🔴 HG-3`)](long/en/08_FINAL_QC.md) |
| **Bản dài VI (`long/vi` · `Track VI` D-153)** | ⚪ Dùng lõi `03`–`04` | ⚪ Dùng lõi `04` | ⚪ [Pending](long/vi/05_SCRIPT.md) | ⚪ Pending (`vi/06` 2D Comic) | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ [Pending](long/vi/08_FINAL_QC.md) |

---

## 3. Quy tắc Quay lui (`Backtrack Reset Rule`)
- Khi phát hiện lỗi hệ thống từ bất kỳ cổng nào (`QG-7`, `QG-8` hoặc hậu nghiệm), quay lui về tầng gốc phát sinh lỗi, chuyển toàn bộ cổng sau đó về `🟡 Re-verify` và ghi vào §4 trước khi trình lại Owner.

## 4. Nhật ký Quay lui (`Backtrack Log`)

| Ngày | Điểm phát hiện | Quay lui về tầng | Mã lỗi & Lý do | Hành động khắc phục & Phúc kiểm | Trạng thái |
| :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-26 | `QG-7` (`07_REVIEW_REPORT.md`) | **Tầng 5 (`QG-5`)** & **Tầng 6 (`QG-6`)** | `ERR-05` (`B12`, `B13` thiếu `Spoken Alias` cho `[I-n]`), `ERR-01` (`S30/32/37` gắn sai `[T1-ARCHIVE]` / mốc `1/11/1963` trên ảnh `1964`), `ERR-02` (`VA-25k` phóng vỡ toàn khung ở `S01, S15`), `ERR-03` (giấy trắng `VA-25f/g/c`, lệch gạch chân `S33`, chồng thẻ `S38`), `ERR-04` (xe jeep `VA-24j` ở `S17, S42`), `ERR-06/07` (`SRC-nnn` rò rỉ, chú giải `S54`, lỗi đồng bộ nhỏ) | Đã bổ sung `Spoken Alias ≤ 5 từ` vào `B12–B13` (`05`, `05b`), dựng `5` bảng lồng nền `#0F1216`, đổi `S17` sang `VA-18c`, dịch `S42` sang `00:21.5`, sửa nhãn `T2-ILLUSTRATIVE` (`S30/32/37`), chuẩn hóa gạch chân `S33`, tách thẻ `S38`, gỡ `SRC-nnn` trên hình và kết xuất lại đủ `62/62` khung + `preview_motion_76s.mp4`. `layer7_review_board` đã phúc kiểm toàn bộ `ERR-01..07` (`🟢 Đã sửa`) và cấp **`🟢 PASS (QG-7)`**. | 🟢 Đã sửa & PASS `QG-7` |
