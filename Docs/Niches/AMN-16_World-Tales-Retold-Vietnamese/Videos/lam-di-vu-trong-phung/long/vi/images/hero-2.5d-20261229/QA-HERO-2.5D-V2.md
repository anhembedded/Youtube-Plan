# QA độc lập hero 2.5D v2 (fix bg ghost) — 2026-12-30

Phương pháp: section image-qa độc lập, không phải producer. Xem thật `contact-sheet-bg-alone-v2.jpg` + `contact-sheet-shift-v2.jpg` (bg-12/sub+10/fg+22), zoom crop full-res từ `-bg.png` vùng mặt/head + shifted composite cùng crop cho 17/17 (tối thiểu các khung rủi ro yêu cầu: SC01-KF01a, SC01-KF06a, SC02-KF01a, SC03-KF01a, SC07-KF01a, SC09-KF01a, SC13-KF12a, SC15-KF07a, SC20-KF01a, END-01/03/05/07/09). Đối chiếu `fix-bg-ghost-report.json` (subject/fg unchanged, ngoài hole diff 0). Không sửa ảnh/script/manifest.

Thang chấm: **PASS** = dùng được parallax gợi ý; **Minor** = hết ghost mặt nhưng còn vệt sương silhouette/halo khi lệch, chỉ quiet-hold/parallax nhỏ (diff bg–sub nhỏ + blur bg); **Major** = còn seam/lỗi lộ rõ ở parallax gợi ý, fix trước khi dựng mức đó.

## Kết luận tổng: ghost mặt ĐÃ HẾT 17/17 — nhưng chưa PASS sạch cho parallax lớn; 5 PASS / 10 Minor / 2 Major

- (1) Facial features/ghost mặt-thân: **hết 17/17**. Zoom bg alone vùng head không còn mắt/mũi/miệng/mặt mờ ở bất kỳ khung nào (khác hẳn vòng trước REVISE 17/17). Harmonic inpaint + texture tổng hợp đã xoá hẳn pixel mặt. Chỉ còn 2 tàn dư nhỏ ngoài mask: SC01-KF06a còn bàn tay bám khung cửa trong bg, SC01-KF01a còn ít sợi tóc xoăn ở mép dưới crop, END-05 còn cục búi tóc/trang sức tối trong bg (xem bảng).
- (2) Vệt sương silhouette/halo: **còn ở hầu hết khung**. Hole inpaint là một cột/khối sương mờ đúng hình silhouette subject (rõ nhất khi xem bg alone: SC02, SC03, SC07, SC13, END-07, END-09). Khi shifted, subject che phần lớn, nhưng mép sương lộ thành halo sáng/tối một phía quanh đầu/thân (SC02 halo sáng quanh đầu, SC13 cột sương sáng sau mặt, SC01-KF06a sương xanh sau đầu, END-07 sương hồng phải tóc). Ở full-frame + chuyển động chậm nó đọc như khói/ánh sáng hậu cảnh, không còn đọc là "người ma" — chấp nhận được ở quiet-hold, sẽ lộ là vệt nhân tạo nếu drift/push lớn hoặc dừng khung lâu để soi.
- (3) Seam/mép thẳng: 2 khung Major — SC20-KF01a và END-09 (chi tiết dưới). Các khung còn lại không thấy mép thẳng cứng; biên hole feather mềm.
- (4) Mức parallax dùng được: 5 khung PASS dùng mức gợi ý; 10 khung Minor giữ quiet-hold nhỏ (diff bg–sub ≤ ~6–8px @720p, blur bg nhẹ, tránh drift ngang dài một chiều); 2 khung Major không dựng mức gợi ý trước khi fix, quiet-hold rất nhỏ vẫn dùng tạm được vì ở lệch ~0 seam tự khớp lại.

## Bảng 17 hero

| Hero | Chấm | Ghost mặt/thân trong bg | Sương silhouette/halo khi shifted | Seam | Parallax |
|---|---|---|---|---|---|
| SC01-KF01a | Minor | Hết mặt; còn ít sợi tóc xoăn mép dưới phải crop bg | Sương đỏ hình đầu/thân trong bg; shifted halo mờ phải tay/thân | Không | Quiet-hold nhỏ |
| SC01-KF06a | Minor | Hết mặt; còn bàn tay bám khung cửa trong bg (ngoài mask) | Cột sương xanh-teal; halo sau đầu/vai phải | Không | Quiet-hold nhỏ |
| SC02-KF01a | Minor | Hết mặt | Silhouette sương sáng rất rõ bg alone; shifted halo sáng quanh đầu/thân trái–phải | Không | Quiet-hold nhỏ |
| SC03-KF01a | Minor | Hết mặt | Khối sương nâu; halo phải tóc/thân khi lệch | Không | Quiet-hold nhỏ |
| SC05-KF01a | Minor | Hết mặt (cả 2 subject) | 2 khối sương hai phía bàn; shifted halo nhẹ quanh Huyền | Không | Quiet-hold nhỏ |
| SC07-KF01a | Minor | Hết mặt | Sương xanh hình đầu/thân rõ bg alone; halo phải đầu Lưu | Không | Quiet-hold nhỏ |
| SC08-KF12a | PASS | Hết mặt | Sương tường xám rất nhạt, hoà vào tường | Không | Gợi ý được |
| SC09-KF01a | PASS | Hết mặt (cả 2 subject) | Sương vàng chủ yếu nửa dưới, vùng đầu sạch khi shifted | Không | Gợi ý được |
| SC11-KF01a | PASS | Hết mặt | Cột sương giữa cảnh núi hoà mây/sương sẵn có; shifted sạch | Không | Gợi ý được |
| SC13-KF12a | Minor | Hết mặt | Cột sương sáng vàng; halo sáng quanh mặt/thân phải | Không | Quiet-hold nhỏ |
| SC15-KF07a | PASS | Hết mặt | Sương tối hoà phố đêm, shifted gần như không lộ | Không | Gợi ý được |
| SC20-KF01a | **Major** | Hết mặt | Hole 95.7% khung — bg gần như toàn sương phẳng, mất cửa sổ/cảnh phố trong hole | **Có: dải dọc sáng + vạch tối thẳng đứng cắt qua vùng cửa sổ/đầu khi shifted** | Không dùng mức gợi ý; fix bg/seam trước |
| END-01 | Minor | Hết mặt | Sương xanh-xám hoà trời phố; halo nhẹ quanh tóc | Không | Quiet-hold nhỏ |
| END-03 | PASS | Hết mặt | Sương tối đỏ-teal hoà phố đèn lồng; shifted sạch | Không | Gợi ý được |
| END-05 | Minor | Hết mặt; còn cục búi tóc/trang sức tối trong bg, shifted nằm cạnh búi thật như búi thứ hai mờ | Sương đỏ tối hoà hậu cảnh | Không | Quiet-hold nhỏ; nên dilate mask quanh búi nếu fix thêm |
| END-07 | Minor | Hết mặt | Sương hồng lớn phải khung; halo hồng phải tóc khi lệch | Không | Quiet-hold nhỏ |
| END-09 | **Major** | Hết mặt | Cột sương xanh-vàng giữa khung, halo quanh đầu | **Có: mép ngang thẳng cắt qua lá/hậu cảnh ở tầm trên đầu khi shifted (mép layer fg)** | Không dùng mức gợi ý; fix seam fg trước, quiet-hold rất nhỏ tạm được |

## Việc còn lại (producer, nếu owner muốn parallax lớn hơn quiet-hold)

1. SC20-KF01a (Major): hole gần toàn khung nên inpaint sương không đủ — cần bg dựng lại thật (cửa sổ + phố) hoặc giảm hẳn parallax khung này; đồng thời xoá dải dọc seam.
2. END-09 (Major): sửa mép ngang layer fg (feather/extend fg hoặc giảm fg shift riêng khung này).
3. 10 khung Minor: không bắt buộc fix nếu dựng quiet-hold như trên. Muốn drift/push lớn thì cần inpaint có cấu trúc cảnh thật (diffusion) thay cột sương — đó là nâng cấp chất lượng, không còn là lỗi ghost mặt.
4. Tàn dư nhỏ nếu tiện fix một lượt: tay SC01-KF06a, sợi tóc SC01-KF01a, cục búi END-05 — dilate mask cục bộ.

Trạng thái: QA nội bộ độc lập, **chưa phải owner duyệt**. Không commit/push theo nhiệm vụ.
