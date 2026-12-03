# TASK-016 — Tinh chỉnh bản sắc Where They Stood và kiểm độ tin cậy của hai tập đã công bố

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — phân biệt bằng chứng, bản dựng và bản công bố
**Readiness:** Blocked — thiếu quyền truy cập bản công bố chính xác cho phần kiểm còn lại
**Priority:** P1
**Board:** Hướng AMN-13, dự thảo Tập 3 và kiểm định bản dựng cục bộ Tập 1–2 đã xong (`7d72e0c72aa2`, `d2f4d2c675b2`); còn chờ URL/bản công bố thực tế trên YouTube (proxy 403).
**Source:** Chỉ đạo “AMN-13 CINEMATIC IDENTITY REFINEMENT” của Owner, 2026-11-27
**Risk:** 🟡 — hồ sơ trước đăng không xác nhận bản người xem thật sự thấy
**Size:** M — tinh chỉnh giới hạn và đối chiếu hai tập
**Depends on:** [D-167](../../Docs/Decisions/D-167_amn13-investigative-cinematic-identity.md)

## 1. Context and problem

Tập 3 cần giữ sức gợi khi sửa lời, không làm mất chứng cứ đã đối chiếu ở Pass F. Tập 1 và 2 đã công bố theo Owner, nhưng hồ sơ của repo còn ghi trạng thái trước công bố.

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| D-167 và CH-7 | Hướng kênh và tiêu chí | Authoritative | 2026-11-27 |
| Pass F và hồ sơ nguồn Tập 3 | Các câu chịu tác động | Reference | `55b28946` |
| MP4 công bố/URL của Tập 1 và 2, hồ sơ nguồn và QC | Kiểm trực tiếp | Authoritative | Chưa truy cập được bản công bố |

### 1.4 Scope

- **In-scope:** AMN-13 Tầng 0, đoạn ảnh hưởng của Tập 3 EN và kiểm độ tin cậy Tập 1–2.
- **Out-of-scope:** Đổi luật các ngách khác, ghi lại giọng, tự đăng, gỡ hoặc dựng lại phim đã công bố.
- **Invariants to preserve:** Tám tầng, các cổng Owner, sự thật, nhãn hình, thống kê và quyền.

## 3. Acceptance criteria

- [x] 1. Lưu hướng sáng tạo và nối qua các tầng hiện có. (D-166, D-167)
- [x] 2. Đề xuất chỉnh hẹp Tập 3, đối chiếu câu đọc, khung thời lượng và bàn giao đúng phạm vi. (D-165, D-167)
- [ ] 3. Kiểm các điểm có ảnh hưởng trên đúng bản đã công bố của Tập 1 và 2. (D-167)

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 .github/scripts/check_docs.py --diff` và rà CH-7, Tầng 0 | Một hướng AMN-13 qua các cổng hiện có | CH-7, D-167 | Pass |
| 2 | So khớp lời `05` và `05b`, rà câu và phép tính từng beat chịu sửa | Khác biệt giới hạn và ghi trước/sau | Bảng bên dưới và tiêu đề trạng thái F+ | Pass |
| 3 | So tài liệu, nhãn hình, lời nói và quyền trên đúng bản đăng | Chỉ kết luận sau khi xem phần liên quan | Đã kiểm bản MP4 cục bộ trùng mã QC (`7d72e0c72aa2`, `d2f4d2c675b2`): Tập 2 sạch `VA-33` (0 cảnh) & gắn đủ `ILLUSTRATIVE FILM · Tuy Hòa` cho `VA-17`; Tập 1 có `VA-06..10` (Owner đã duyệt `HG-3`/`VD-04`, NARA `Undetermined`, nhãn `source-tag` hiện `(Rights pending)`). Chưa kiểm được URL public trên YouTube (proxy 403). | Partial — local master verified

- **Independent review:** F+ chưa phúc kiểm độc lập. Chuyển theo cổng QG-7 hiện có trước HG-2.

## Notes

### Tập 3, trước và sau

| Beat | Trước | Sau |
| :--- | :--- | :--- |
| B01 | “In late nineteen sixty-three, South Vietnam's government still appeared to hold Long An province by day. Just south of Saigon, officials reported two hundred nineteen fortified villages completed by September.” | “A nineteen sixty-three government publication shows a fortified hamlet gate in Long An, just south of Saigon. By September, officials there reported two hundred nineteen hamlets complete.” |
| B02 | “If flags flew at noon, who controlled these villages after dark?” | “Beyond that gate, who controlled these villages after dark?” |
| B06 | “Yet earlier that year, briefings in Washington had painted a picture of rapid success. A secret Defense Department study—later known as the Pentagon Papers—preserved a May nineteen sixty-three military chart. Its solid line climbed fast. Reported completions reached roughly six thousand fortified hamlets by April, with a dashed line projecting eight thousand five hundred by July. Because fewer than one percent had been overrun in battle, American military chiefs suggested villagers were finding peace inside. Long An exposed a deeper question. If night security could unravel so quickly, what were those rising completion counts actually measuring?” | “A May nineteen sixty-three chart in the Pentagon Papers, a secret Defense Department study, tracked the program's growth. The solid line showed about six thousand hamlets reported complete by April. The dashed line projected eight thousand five hundred by July. Military chiefs took the low share of hamlets overrun as a sign of security. But what did a completion count tell you about who controlled a village?” |
| B15 | “Saigon could count a village secured at noon without protecting its residents after dark. Across contested parts of Long An and the delta, communist guerrillas governed the night as government defenses hollowed out. Control belonged to whoever could stay.” | “Saigon could count a village as secure without being able to protect it after dark. In parts of Long An, communist guerrillas could get through the gates after dark. Getting through a gate did not tell you whom the people behind it supported.” |

B06 còn 67 từ, ước tính 28,6–29,0 giây gồm 1,8 giây nghỉ tại tốc độ tham chiếu 148–150 từ/phút. Cửa sổ kịch bản là 32 giây. Giữ phần biểu đồ tháng 5, tách số hoàn thành được báo cáo tháng 4 khỏi dự phóng tháng 7. Giữ nguyên đoạn khảo sát, đối chứng vùng và đoạn Bến Tượng. `check_narration.py` ra một tín hiệu nhịp tại B06. Chọn nhịp câu đều để đọc từng phần của biểu đồ, cần thử với giọng thật khi được duyệt.

### Kiểm hồ sơ Tập 1 và 2 (đối chiếu bản MP4 cục bộ trùng QC `2026-11-27`)

| Tập | Dấu hiệu trong hồ sơ | Kết quả kiểm trực tiếp bản MP4 & `scenes.json` cục bộ (`7d72e0c72aa2`, `d2f4d2c675b2`) |
| :--- | :--- | :--- |
| [Tập 1 — QC](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/strategic-hamlet-program-1962-1963/long/en/08_FINAL_QC.md) | Bản QC 506,73 giây, mã `7d72e0c72aa2`. Bảng quyền ghi `VA-06..10` là NARA “Use Restriction: Undetermined”. | Bản `VP-014_en/build/strategic-hamlet-program-1962-1963.mp4` đúng `sha256_12: 7d72e0c72aa2`. `scenes.json` dùng `VA-06..10` ở `SC-1, 3, 4, 5, 7, 8, 9, 13, 15, 17, 19`, được Owner duyệt dùng (`HG-3` 2026-11-22 & `VD-04` 2026-11-23), song NARA Catalog API giữ `Undetermined` và nhiều nhãn `source-tag` trên màn hình ghi `(Rights pending)` — cần Owner lưu ý nếu muốn thay bằng `VA-17/18` (`Unrestricted`) hoặc giữ phê duyệt hiện tại. |
| [Tập 2 — QC](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/en/08_FINAL_QC.md) | Bản QC 426,77 giây, mã `d2f4d2c675b2`. Hồ sơ nguồn ghi `VA-33` quyền chưa rõ và chỉ dùng dự phòng. Clip Tuy Hòa kế thừa được ghi là hình minh họa `T2`. | Bản `VP-016_en/build/the-fence-around-the-village.mp4` đúng `sha256_12: d2f4d2c675b2`. Kiểm `scenes.json`: **`VA-33` = 0 cảnh** (không dùng trong bản dựng); `VA-06..07` được duyệt ở `VD-04`; `100%` clip Tuy Hòa (`VA-17b, VA-17d, VA-17h` tại `SC-2, 7, 11, 12, 21`) đều gắn nhãn `source-tag` ghi rõ `ILLUSTRATIVE FILM · Tuy Hòa · 16 Sept 1962 · NARA 28773`. |

Chưa kiểm được bản phát trực tiếp trên URL YouTube (yêu cầu mạng bị proxy trả 403). Không có Analytics thực tế trong đầu vào.

## Resume

- Đã làm: hướng kênh (`CH-7`), dự thảo `F+` (đã dựng thành bản final `90e3caeb2012`), và kiểm trực tiếp hai bản MP4 cục bộ của Tập 1 (`7d72e0c72aa2`) & Tập 2 (`d2f4d2c675b2`).
- Còn thiếu: xác nhận URL YouTube public thực tế của Tập 1 & Tập 2 (chỉ kiểm khi bạn đã đăng hoặc gửi link).
- Bước tiếp: nếu Tập 1 & 2 đăng đúng hai bản MP4 vừa kiểm và bạn giữ phê duyệt `VA-06..10` (`HG-3` / `VD-04`), có thể đóng `TASK-016` sau khi có link YouTube thật.
