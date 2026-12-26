# Làm Đĩ — Thủ tục kiểm soát thay đổi script làm việc

## Ba mốc không được trộn

1. **PRE — bản gốc khôi phục trước audit ngoài**  
   `SCRIPT-REVISION-PRE-EXTERNAL-AUDIT-2026-12-24.md`  
   Chỉ đọc để đối chiếu. Không sửa trực tiếp.

2. **WORKING — bản owner đang dò/sửa**  
   `SCRIPT-WORKING-FROM-PRE-EXTERNAL-2026-12-25.md`  
   Đây là file duy nhất sửa trong đợt này.

3. **LOCKED VOICE — bản đã gen 348 WAV + storyboard/timeline hiện tại**  
   `SCRIPT-REVISION-2026-12-24.md`  
   Chỉ dùng để biết voice nào dùng lại được, hình nào đang map theo thoại nào. Không lấy làm nền sáng tác nữa trừ khi owner chỉ định từng câu.

## Sau mỗi đợt sửa

1. Chỉ sửa `WORKING`, theo đúng T/cảnh owner bảo. Câu owner tự viết/chốt giữ nguyên văn.
2. Không renumber T001–T348 nếu chưa có lệnh riêng. Thêm câu mới dùng hậu tố như `T015A` và ghi mapping; xóa câu thì ghi `DELETED` trong changelog, không dồn số làm lệch voice/hình.
3. Chạy:
   `python3 diff_working_script.py`
4. Kiểm hai file sinh ra:
   - `SCRIPT-WORKING-CHANGE-LEDGER.csv`: từng T, speaker/pause/số từ/hash ở PRE/WORKING/LOCKED, trạng thái owner sửa, hành động voice, hành động hình.
   - `SCRIPT-WORKING-CHANGE-SUMMARY.md`: số đếm và danh sách T.
5. Ghi một dòng vào `SCRIPT-WORKING-CHANGELOG.md`: ngày giờ, cảnh/T, nguồn chọn (giữ PRE / lấy LOCKED / hybrid / câu mới owner), lý do ngắn, T cần gen voice, T cần review hình.
6. Copy nguyên cảnh/đoạn vừa sửa ra chat cho owner duyệt. Chưa duyệt thì không gen voice/hình, không canonical, không push/merge.

## Quy tắc gen mới

### Voice

- `REUSE_LOCKED_WAV`: WORKING giống hệt LOCKED về **speaker + text**. Dùng lại WAV cũ.
- `REUSE_WAV_RETIME_PAUSE`: text/speaker giống, chỉ pause khác. Không gen voice; chỉ chỉnh timeline.
- `REGEN_VOICE`: text hoặc speaker khác LOCKED. Phải gen lại đúng T đó, kể cả khi câu lấy nguyên từ PRE, vì WAV hiện có đang đọc câu LOCKED.
- `GEN_NEW_T`: T mới chưa có WAV.
- Đổi cảm xúc/chỉ đạo diễn mà text không đổi: ghi tay `MANUAL_REGEN` trong changelog/ledger note, vì diff text không tự biết.

### Hình/storyboard

- `KEEP`: T giống LOCKED, giữ map hình hiện tại.
- `REVIEW_*`: T khác LOCKED. **Review không đồng nghĩa gen lại.** Chỉ remap/gen khi thay đổi làm sai người nói, hành động, địa điểm, vật chứng, thời điểm, cảm xúc chính hoặc thời lượng đủ lớn để clip hiện tại không còn khớp.
- Block `[HÌNH/ÂM — KHÔNG ĐỌC]` đổi thì summary báo theo cảnh; phải review storyboard/âm của cảnh đó dù thoại không đổi.

## Mốc khởi đầu 2026-12-25

- WORKING sao y PRE, owner chưa sửa T nào.
- So với LOCKED voice: 209 T dùng lại WAV được, 139 T nếu giữ nguyên PRE sẽ phải gen voice lại. Đây là chi phí quay về nền cũ, phải báo owner trước khi gen, không tự gen.
- Hình của 139 T khác LOCKED chỉ ở trạng thái review; phần lớn khả năng giữ/remap/crop được, chỉ gen khi review thấy sai beat thật.
