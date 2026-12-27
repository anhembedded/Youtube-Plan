# LH-MA-25 — Định nghĩa mã số Lão Hạc (đọc file này trước khi làm việc với dự án)

> **CẬP NHẬT 27/12/2026 22:42 — Owner chọn PA2 + khuyến nghị mục 4:** chuẩn mở rộng `<TÁC PHẨM>-<NGÔN NGỮ>-<LOẠI>-<SỐ>`, file mới thêm `-VI-`/`-JA-`/`-EN-`; file cũ giữ mã legacy, sổ ghi ánh xạ `code_pa2`, không đổi tên hàng loạt. Rule chính thức: `LH-VI-RULE-32`.

> **Mã của file này: LH-MA-25.** MA = bảng tra **mã** số. File này giải thích mọi mã đang dùng trong dự án Lão Hạc để người mới đọc vào hiểu ngay: mã này là loại file gì, số phía sau nghĩa là gì, bản nào là bản chính, bản nào chỉ là test, bản nào đã bị thay thế. Owner chốt 27/12/2026: mỗi file sửa đều phải có mã số để gọi tên cho chuẩn; 27/12 21:12 owner yêu cầu viết định nghĩa cho từng mã số.

## 1. Cách đọc một mã số (cấu tạo chung)

Mọi mã đều theo khuôn:

```
LH - <LOẠI> - <SỐ> [- TEST] [- mô tả ngắn] [- ngày YYYYMMDD]
 │       │        │        │
 │       │        │        └─ TEST = bản thử, CHƯA thay bản chính, chưa duyệt thì không dùng làm bản cuối
 │       │        └─ Số thứ tự tăng dần theo thời gian làm (số càng lớn = càng mới)
 │       └─ Loại việc/file: SCRIPT, MP3, NEO, NV, HINH, RA, QC, DIFF, LOG, MA
 └─ LH = Lão Hạc (tên dự án/tác phẩm). Thấy LH là biết thuộc dự án này, không lẫn tác phẩm khác
```

Ví dụ đọc thành tiếng:

- **LH-SCRIPT-24** = kịch bản (SCRIPT) Lão Hạc, bản số 24 — mẫu script cảnh 01–08 trình bày theo mẫu format Làm Đĩ, owner đã duyệt làm mẫu cho LH-SCRIPT-26.
- **LH-MP3-24** = file tiếng MP3 mẫu đi kèm kịch bản số 24 (cùng số = cùng một đợt sửa, nghe để duyệt kịch bản đó).
- **LH-SCRIPT-23-TEST** = kịch bản số 23 nhưng chỉ là bản **test** (thử nghiệm), chưa phải bản chính.
- **LH-NEO-08** = bảng neo hình nhân vật số 08 (người bán cá).
- **LH-NV-08** = nhân vật số 08 trong danh sách nhân vật (cũng là người bán cá — NV và NEO dùng chung số cho cùng một nhân vật).
- **GM-1230** là mã riêng của thư viện giọng (xem mục 3), không phải mã Lão Hạc.

Quy tắc số:

1. **Số tăng dần theo thời gian**, dùng chung một dãy cho các đợt sửa lớn (18 → 19 → 20 → 21 → 23 → 24 → 25...). Số 22 đã dùng cho báo cáo rà soát LH-RA-22 nên đợt sửa tiếp theo nhảy sang 23 — thiếu một số không phải mất file, chỉ là số đó thuộc loại file khác.
2. **SCRIPT và MP3 cùng số = một cặp**: kịch bản số N và file tiếng mẫu đọc từ kịch bản số N. Muốn nghe thử kịch bản nào thì mở MP3 cùng số.
3. **Có chữ TEST = chưa duyệt, chưa thay bản chính.** Không có TEST mới là bản được coi là chính thức của đợt đó (vẫn có thể chờ owner duyệt cuối).
4. Ngày ở cuối tên file (vd `-20261227`) là ngày tạo/sửa file đó, đọc là 27/12/2026.

## 2. Định nghĩa từng loại mã (họ mã)

| Họ mã | Đọc là | Là gì | Dùng để làm gì / lưu ý |
|---|---|---|---|
| **LH-SCRIPT-\<số\>** | Lão Hạc – kịch bản – số… | File kịch bản (văn bản): cảnh, mục đích/hook, bối cảnh/shot, nhân vật, thoại VO kèm thẻ diễn, chuyển cảnh | Nguồn gốc của mọi thứ: giọng đọc theo đây, hình vẽ theo đây. Sửa thoại là sửa ở đây trước |
| **LH-MP3-\<số\>** | Lão Hạc – MP3 – số… | File tiếng mẫu (MP3) đọc từ kịch bản cùng số, thường cảnh 01–08 khoảng 5–6 phút | Owner nghe duyệt chất giọng/nhịp/hài trước khi gen toàn tập. Chưa duyệt mẫu thì không gen cả tập |
| **LH-NEO-\<số\>** | Lão Hạc – neo – số… | Bảng neo hình nhân vật: một tấm hình nhiều ô (trước, 3/4, nghiêng, cận mặt, biểu cảm, đạo cụ) + nhãn dưới chân | Khóa ngoại hình nhân vật để mọi hình cảnh vẽ giống nhau, không trôi mặt. Gen hình cảnh phải đối chiếu neo |
| **LH-NV-\<số\>** | Lão Hạc – nhân vật – số… | Mã định danh một nhân vật trong danh sách 12 nhân vật (NV = nhân vật) | Gọi tên nhân vật cho chuẩn kèm giới tính/xưng hô/giọng. NV-08 và NEO-08 là cùng một người (bán cá) |
| **LH-HINH-\<số\>** | Lão Hạc – hình – số… | Đợt hình cảnh/bối cảnh: bảng đối chiếu cảnh thiếu/sai vị trí hoặc bộ ảnh cảnh ngang + dọc | Hình minh họa từng cảnh theo ý đồ điện ảnh; ngang 2560×1440 cho YouTube, dọc 1080×1920 cho TikTok |
| **LH-RA-\<số\>** | Lão Hạc – rà – số… | Báo cáo rà soát: kiểm tra toàn bộ kịch bản/hình theo một tiêu chí (từ nối, xưng hô, nhạy cảm...) | Ghi lỗi hệ thống + quy tắc khóa để không lặp lại; không phải kịch bản, không đọc thành tiếng |
| **LH-TEST-\<số\>** | Lão Hạc – test – số… | Báo cáo/ghi chép của một đợt test (khác với hậu tố -TEST gắn sau SCRIPT/MP3) | Giải thích test đó thử cái gì, lỗi cũ là gì, đã sửa ra sao |
| **LH-QC-\<số\>** | Lão Hạc – QC – số… | Báo cáo kiểm tra độc lập (QC = quality control) cho kịch bản cùng số | Người/agent khác kiểm tra chéo, kết luận PASS/FAIL; chưa PASS + chưa owner duyệt thì không giao/đăng |
| **LH-DIFF-\<số\>** | Lão Hạc – diff – số… | Bản tóm tắt thay đổi (DIFF = phần khác nhau) giữa kịch bản số đó và bản trước, kèm file `.patch` | Đọc nhanh bản mới sửa gì mà không cần đọc lại toàn bộ kịch bản |
| **LH-LOG-\<số\>** | Lão Hạc – log – số… | Nhật ký gen giọng của mẫu MP3 cùng số (dòng nào giọng nào, tempo, segment nào tái dùng) | Truy vết khi nghe thấy lỗi: biết đúng dòng/giọng cần gen lại |
| **LH-MA-\<số\>** | Lão Hạc – mã – số… | Bảng định nghĩa/tra cứu mã số (file này là LH-MA-25) | Người mới đọc đầu tiên |
| **LH-\<số\>** (không có loại) | Lão Hạc – số… | Gọi tắt một đợt sửa/bảng khóa của đợt đó, vd **LH-17** = bảng giọng khóa ở đợt 17, **LH-23** = đợt test số 23 | Nói chuyện nhanh; khi cần chính xác thì gọi đầy đủ LH-SCRIPT-23-TEST / LH-MP3-23-TEST |
| **GM-\<số\>** | Giọng mẫu – số… | Mã một giọng trong thư viện giọng mẫu VoiceStudio (GM = giọng mẫu), vd GM-1230 | Xem mục 3 |
| **VO-\<số\>** | Voice-over – số… | Một dòng thoại/lời dẫn đánh số trong kịch bản (VO-001, VO-002...) | Định vị chính xác một câu khi góp ý/sửa/gen lại giọng |
| **SC\<số\>** | Scene – số… | Một cảnh trong kịch bản (SC01 = cảnh 01, SC45 = cảnh 45; tổng 94 cảnh) | Định vị hình cảnh: LH-HINH-20-SC08 = ảnh cảnh 08 của đợt hình 20 |

## 3. GM — mã giọng mẫu

- **GM** = **giọng mẫu** trong bộ sưu tập giọng để clone (VoiceStudio), hiện hơn 1.229 giọng, mỗi giọng một file mẫu ngắn 3–7 giây, đánh số GM-0001, GM-0002...
- **GM-1230** = giọng **Nguyễn Ngọc Ngạn AI** (tải từ Saydi 27/12/2026), owner duyệt "đúng chất giọng này, giữ y nguyên, không thêm bớt gì cả". Đây là giọng của **ông giáo — người dẫn truyện** trong bảng khóa LH-17.
- Các giọng còn lại trong bảng LH-17 gọi bằng số thư viện VieNeu (224 Đào Tấn Thành = Lão Hạc, 245 Minh Hào = Binh Tư, 128 Liên Hương = vợ ông giáo, 229 Khôi Nguyên = người bán cá, 238 Kiều Linh = học trò). Số trần như "224" là số giọng trong thư viện, không phải mã Lão Hạc.

## 4. Bảng tra từng mã cụ thể đang có (27/12/2026)

### 4.1 Kịch bản + MP3 theo từng đợt (đọc từ cũ đến mới)

| Mã | Là gì | Trạng thái |
|---|---|---|
| LH-17 (bảng giọng) | Bảng khóa giọng: mỗi nhân vật một giọng (ông giáo GM-1230, Lão Hạc 224, Binh Tư 245, vợ 128, bán cá 229, học trò 238) | **Đã khóa** — owner chốt giữ hết 27/12; mọi mẫu sau đều theo bảng này |
| LH-MP3-17 | Mẫu MP3 đầu tiên áp bảng giọng LH-17, mỗi nhân vật một giọng | Đã nghe, là mốc khóa giọng |
| LH-SCRIPT-18 | Kịch bản 94 cảnh thêm sân khấu cho nhân vật phụ (bán cá, học trò, người mua chó, người gạ vườn, cô gái, hàng xóm) | Đã bị thay bởi LH-SCRIPT-19 (owner phán chưa truyền cảm) |
| LH-QC-18 / LH-DIFF-18 | Kiểm tra độc lập + tóm tắt thay đổi của kịch bản 18 | Lưu vết |
| LH-SCRIPT-19 | Kịch bản viết lại truyền cảm + hài tinh tế + meme theo tài liệu rules/08, 94 cảnh | Đã bị thay bởi LH-SCRIPT-26; đã push Drive + GitHub (VoTaTuan PR #47, anhembedded PR #86) |
| LH-MP3-19 | Mẫu tiếng cảnh 01–08 của kịch bản 19 | Owner nghe và bắt lỗi: bán cá nghe như dẫn truyện, mất từ nối |
| LH-QC-19 / LH-DIFF-19 | Kiểm tra độc lập + tóm tắt thay đổi của kịch bản 19 | QC PASS chờ duyệt |
| LH-SCRIPT-20-TEST / LH-MP3-20-TEST | Test: người dẫn (ông giáo) nói nhiều hơn, thoại nhân vật giao tiếp thật | Chỉ test, chưa thay bản chính |
| LH-TEST-20 | Báo cáo rà thoại giao tiếp của đợt test 20 (lỗi tiền tố dẫn truyện trong thoại) | Lưu vết |
| LH-SCRIPT-21-TEST / LH-MP3-21-TEST | Test: khôi phục từ nối/hư từ (thì…thì, còn, nhưng, vậy mà, chứ, nhé, ạ...) | Chỉ test |
| LH-RA-22 | Báo cáo rà toàn bộ kịch bản 19: bỏ từ nối hệ thống, ý đồ điện ảnh, ý đồ văn học | Quy tắc khóa cho các bản sau |
| LH-SCRIPT-23-TEST / LH-MP3-23-TEST | Test: sửa bán cá là **nam** gọi "chú" (không phải "cô"), giọng bán cá tươi tỉnh tempo 1.10; kèm bảng giới tính + xưng hô 12 nhân vật | Chỉ test; nội dung thoại này được đưa vào LH-SCRIPT-24 |
| LH-SCRIPT-24 / LH-MP3-24 | Kịch bản cảnh 01–08 trình bày theo mẫu `05_SCRIPT` format Làm Đĩ, nội dung thoại lấy từ test 23 | **Mẫu owner đã duyệt 27/12**; đã áp format + nguyên tắc cho toàn 94 cảnh thành LH-SCRIPT-26 |
| LH-SCRIPT-26 / LH-MP3-26 | Kịch bản toàn tập 94 cảnh viết lại theo mẫu LH-24: người dẫn nhiều (305/406 VO = 75,1%), giao tiếp thật, từ nối, bảng giới tính, hài tinh tế/meme, truyền cảm; MP3 mẫu cảnh 01–08 gen lại thật 39/39 segment | **Bản chính mới nhất, QC độc lập PASS (LH-QC-26), chờ owner duyệt toàn tập + nghe MP3**; độ dài ước lượng ~66–74 phút chờ owner quyết; 3 vai phụ chờ cast; chưa đăng |
| LH-DIFF-26 / LH-QC-26 / LH-LOG-26 | Tóm tắt thay đổi / QC độc lập PASS / nhật ký gen MP3 của đợt 26 | Lưu vết đợt 26 |
| LH-MA-25 | File định nghĩa mã số này | Đang đọc |

Các mẫu MP3 cũ hơn (LH-MP3-06 → LH-MP3-16, LH-LOG-13 → LH-LOG-17) là vòng thử giọng/nhịp ngày 27/12 trước khi khóa LH-17: giữ để truy vết, không dùng làm chuẩn nữa.

### 4.2 Nhân vật (LH-NV) và neo hình (LH-NEO)

Số NV và NEO trùng nhau cho cùng một nhân vật. NEO-00 là bảng tổng hợp cả 12 nhân vật; NEO-01 → NEO-07 là bảng neo 7 nhân vật chính làm trước (file `01-lao-hac-mo-rong.jpg`... `07-hang-xom-mo-rong.jpg`); NEO-08 → NEO-12 bổ sung 27/12 cho nhân vật phụ.

| Mã nhân vật | Nhân vật | Giới tính | Mã neo | Giọng (bảng LH-17) |
|---|---|---|---|---|
| LH-NV-01 | Lão Hạc | Nam, già | NEO-01 | 224 Đào Tấn Thành |
| LH-NV-02 | Cậu Vàng | Chó đực | NEO-02 | Không thoại |
| LH-NV-03 | Ông giáo (người dẫn) | Nam, trung niên | NEO-03 | GM-1230 Nguyễn Ngọc Ngạn AI |
| LH-NV-04 | Vợ ông giáo | Nữ, trung niên | NEO-04 | 128 Liên Hương |
| LH-NV-05 | Binh Tư | Nam | NEO-05 | 245 Minh Hào |
| LH-NV-06 | Con trai Lão Hạc (vắng mặt) | Nam, trẻ | NEO-06 | Không thoại, không bịa tên |
| LH-NV-07 | Hàng xóm / người làng | Đại diện có thoại: nam | NEO-07 | Chưa cast |
| LH-NV-08 | Người bán cá | **Nam** trung niên — lão gọi "chú", cấm gọi "cô" | LH-NEO-08 | 229 Khôi Nguyên, tươi tỉnh |
| LH-NV-09 | Học trò (đứa hay hỏi) | Bé trai | LH-NEO-09 | 238 Kiều Linh |
| LH-NV-10 | Người mua Cậu Vàng | Nam trung niên | LH-NEO-10 | Chưa cast |
| LH-NV-11 | Người gạ mua vườn | Nam trung niên | LH-NEO-11 | Chưa cast |
| LH-NV-12 | Cô gái hồi tưởng | Nữ trẻ | LH-NEO-12 | Không thoại, không bịa tên |
| LH-NEO-00 | Bảng tổng hợp 12 nhân vật (neo + giọng + sân khấu) | — | — | Đọc trước khi viết thoại/cast/gen hình |

### 4.3 Hình cảnh (LH-HINH)

| Mã | Là gì |
|---|---|
| LH-HINH-19 | Bảng đối chiếu cảnh thiếu/sai vị trí so với kịch bản sân khấu phụ + ảnh mẫu SC45 (người mua ghé cổng) ngang/dọc |
| LH-HINH-20 | Bộ 40 ảnh cảnh thêm/gen lại: 20 cảnh × ngang 2560×1440 + dọc 1080×1920 (SC01, 02, 07, 08, 12, 20, 22, 35, 36, 43, 46, 49, 50, 59, 60, 66, 76, 83, 89, 91), đồng bộ kho hình + neo 12/12 |

Tên file hình đọc như sau: `LH-HINH-20-SC08-dau-ca-hai-mieng-an-ngang-2560x1440.jpg` = đợt hình 20, cảnh 08, nội dung "đầu cá hai miệng ăn", bản ngang 2560×1440.

## 5. Người mới vào dự án đọc theo thứ tự này

1. **LH-MA-25** (file này) — hiểu mã số.
2. **LH-NEO-00** + bảng giới tính/xưng hô đầu LH-SCRIPT-26 — biết 12 nhân vật, ai nam ai nữ, gọi nhau thế nào, giọng nào.
3. **LH-SCRIPT-26** — kịch bản chính mới nhất đủ 94 cảnh theo mẫu LH-24 + nghe **LH-MP3-26** (mẫu cảnh 01–08).
4. **LH-SCRIPT-24** — mẫu cảnh 01–08 owner đã duyệt; **LH-SCRIPT-19** — bản chính cũ đã bị thay, chỉ đọc khi truy vết.
5. Khi cần truy vết: LH-DIFF (bản mới sửa gì), LH-QC (kiểm tra độc lập), LH-RA-22 (lỗi từ nối/ý đồ), LH-LOG (nhật ký gen giọng).

## 6. Quy tắc đặt mã cho file mới từ nay

- File mới thuộc dự án Lão Hạc: đặt `LH-<LOẠI>-<số tiếp theo>-<mô tả ngắn không dấu>-<YYYYMMDD>.<đuôi file>`.
- Số lấy tiếp dãy đang chạy (sau LH-SCRIPT-26 là 27...), không tái dùng số cũ, không nhảy số tùy tiện; SCRIPT và MP3 của cùng một đợt dùng chung một số.
- Bản thử chưa duyệt: thêm `-TEST` ngay sau số. Khi owner duyệt và thành bản chính thì bỏ TEST ở bản phát hành, ghi rõ trong file là thay thế mã test nào.
- Đầu mỗi file ghi một dòng: mã của file, mã bản trước nó thay thế/kế thừa, trạng thái (test/chờ duyệt/đã khóa/đã bị thay), để người khác không cần hỏi.

