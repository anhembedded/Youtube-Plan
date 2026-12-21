# TASK-042 — Chọn bố cục theo ý kể và thử ô xiên, ô chồng

**Status:** ✅ Done (2026-12-22)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner yêu cầu bổ sung cách chọn bố cục và thử một trang có ô xiên và ô chồng từ cùng master.

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-249](../../Docs/Decisions/D-249_comic-page-master-first.md) | Một master mỗi trang, crop từng ô | Authoritative | 2026-12-21 |
| Ảnh mẫu số 3 owner gửi | Trang đối chiếu có mép xiên và ô đan tre chồng ở tiền cảnh | Reference | 2026-12-22 |
| [Ví dụ mô-đun Vidkit Comic](../../tools/vidkit/docs/modules/comic.md) | Khung đa giác và cue lộ ô | Reference | Mô-đun hiện hành |

### 1.4 Scope

- **In-scope:** Quy tắc chọn bố cục theo ý kể, mẫu bàn giao ô xiên/chồng và ráp thử ảnh mẫu.
- **Out-of-scope:** Dựng tập hoàn chỉnh, thay mã nguồn Vidkit hoặc đưa ảnh thử lên kho xuất bản.
- **Invariants to preserve:** Một master và các crop trực tiếp từ master, hình trong ô tĩnh và quy chuẩn mỹ thuật của tập.

## 3. Acceptance criteria

- [x] 1. Rule và template nối chức năng kể với bố cục, thứ tự đọc và kích thước ô.
- [x] 2. Rule và template quy định mask, thứ tự lớp và cách xử lý vùng bị che trên master.
- [x] 3. Bản ráp Vidkit từ một master kiểm được ô xiên và ô chồng trước/sau cue.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà các dạng bố cục theo ý kể | Có lý do dùng ô xiên, ô chen hoặc ô chồng | [Mẫu trang truyện](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) | Pass |
| 2 | Ghép lại ba crop PNG trên lớp giấy lấy từ ảnh mẫu | Cùng một nguồn, trạng thái ghép khớp master | So pixel trên ảnh nguồn 2560×1440, ba mask và lớp giấy ghép lại đúng master. Vùng kín dưới ô nổi dùng nền giấy, không dựng bù phần hình bị che. | Pass |
| 3 | Rà cue, giải mã video và đối chiếu khung về master | Ô xiên và ô nổi được lộ đúng thứ tự, hình ghép giữ vị trí | Vidkit preview 5,5 giây, 854×480, 55 frame. Ô xiên lộ ở 1,20 s, ô nổi lộ ở 2,55 s. So các vùng đại diện giữa khung đã ráp và master hiển thị cuối, sai lệch vị trí 0–1 px. | Pass |

**Independent review:** Lượt kiểm bản ráp kỹ thuật, các cổng duyệt của từng tập áp dụng như hiện hành.
