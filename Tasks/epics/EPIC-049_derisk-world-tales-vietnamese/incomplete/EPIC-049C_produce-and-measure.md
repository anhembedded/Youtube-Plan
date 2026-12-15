# EPIC-049C — Dựng, đăng và đo video thử của AMN-16

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** Medium
**Readiness:** Blocked — chờ owner chọn giọng và công cụ, nhạc, phông chữ, nhìn khung hình, kênh và việc đăng
**Source:** [D-223](../../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)
**Risk:** 🔴
**Size:** M
**Epic:** [EPIC-049](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-049B](../completed/EPIC-049B_pilot-brief-and-script.md)

---

## 1. Context and problem
Kịch bản [S1](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/S1_aladdin-hanna-diyab.md) đã được owner duyệt (2026-12-15). Dựng bằng `vidkit` (hướng dẫn `tools/vidkit/docs/USAGE.md`), đăng Shorts và Reels sau khi owner duyệt, đo `KPI-1..KPI-7`, RPM thật, trạng thái nhãn.

### 1.1 Plan (thứ tự; mỗi bước chờ owner được đánh dấu)
1. **Máy:** `video-doctor` ngày 2026-12-15: 10 PASS hoặc INFO và 1 FLAG, `ENV-3` thiếu `libraqm`, nên chữ tiếng Việt có thể dựng khác và khung chuẩn có thể lỗi trên Windows; cần sửa hoặc owner chấp nhận.
2. **Dự án:** sao chép dự án mẫu thành `produce/VP-035_vi/` trong thư mục video; viết `timeline.json` từ S1 §2 (9 cảnh, 5 hình); cần một gói ngách `pack.json` cho AMN-16 (diện mạo: nền tối, chữ trắng, không dáng thiếu nhi).
3. **Cổng xem khung (D-119):** xuất khung từng cảnh, **owner duyệt bố cục** trước khi dựng.
4. **Giọng:** owner tạo giọng ở công cụ đã duyệt ([D-006](../../../../Docs/Decisions/D-006_use-elevenlabs-starter-for-pilot.md)), một tệp cho mỗi câu thoại ([D-055](../../../../Docs/Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md) nếu có); chưa có giọng tiếng Việt đã chọn.
5. **Dựng:** `video-build --lint-only`, rồi `video-make`; đọc các hàng `FLAG` và `REVIEW`; xem contact sheet.
6. **Owner xem trên điện thoại;** đăng là việc của owner; khai nhãn theo [Pilot-Brief §4](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Pilot-Brief.md).
7. **Đo:** bấm giờ (`KPI-7`); sau khi đăng, đọc `KPI-1` đến `KPI-6` và trạng thái nhãn ở YouTube Studio; ghi `A45` đến `A50`.

### 1.2 Cần owner quyết (chưa làm gì trong số này)
- Giọng đọc tiếng Việt và thiết lập; nhạc (hoặc không nhạc); phông chữ (đề xuất Be Vietnam Pro đã có trong repo, chưa kiểm giấy phép cho video này).
- ~~Có sửa `ENV-3` (libraqm) hay chấp nhận kết quả hiện tại.~~ Owner chọn sửa: đã cài `libraqm` 0.11.0 ngày 2026-12-15 (TASK-027).
- Kênh đăng và tài khoản (chưa có kênh cho AMN-16); quyết định đăng và thời điểm.

## 3. Acceptance criteria
- [ ] 1. (`C7`) Video dựng xong, owner duyệt trước khi đăng.
- [ ] 2. (`KPI-1` đến `KPI-7`, `A48`, `A50`) Số đo ghi lại bằng số thật.
- [ ] 3. (`A45`, `A46`, `A47`) Trạng thái nhãn, kết quả xét duyệt và RPM thật ghi lại; mỗi giả định kiểm hoặc bác.
- [ ] 4. `check_docs.py` đạt 0 lỗi.

## Resume
- **Last verified:** 2026-12-15: mở task sau khi owner duyệt kịch bản; `video-doctor`: `ENV-3` FLAG (thiếu libraqm); chưa tạo dự án, chưa có giọng. Số dự án đề xuất `VP-035_vi` (VP-034 là số lớn nhất đang dùng, chưa kiểm hết các ngách).
- **Unchecked criteria:** 1 đến 4.
- **Đề xuất (2026-12-15):** [Voice-Music-Font-Proposal](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Voice-Music-Font-Proposal.md): giọng `Trung` (baseline AMN-8 VI), nhạc `BGM-02` hoặc không nhạc, phông Be Vietnam Pro; chờ owner nghe và chọn.
- **Quyết định (2026-12-15):** [D-224](../../../../Docs/Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md): giọng `Trung`, không nhạc, Be Vietnam Pro. Danh sách 22 câu để tạo giọng: [Voice-Lines.md](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Voice-Lines.md).
- **Bố cục thử (2026-12-15):** đã tạo `pack.json`, dự án `VP-035_vi` (9 ảnh, 10 thẻ chữ, 22 câu thoại), giọng thử từ thư viện trên máy owner (chỉ xem bố cục, không đăng; tệp `voice/` và `build/` không đưa vào git). `video-check` đủ, `video-timeline` 41 đoạn 0 lỗi, `video-build --lint-only` 0 lỗi; dài 88,1 s với giọng thử. Khung xem thử thấy: chữ mở đầu nhỏ, nguồn ảnh ở đỉnh nhỏ và chồng hoa văn ở tranh Coster, tranh al-Jazari có sọc trắng ở mép (cần cắt), ảnh Aleppo tối, Coster/Lucas mờ do phóng to.
- **Sửa bố cục (2026-12-15):** chữ mở đầu lớn hơn, chia 3 dòng; dòng nguồn ảnh rút gọn; tranh al-Jazari cắt chỉ còn trang hình (hết sọc trắng). Còn lại: ảnh Aleppo tối, Coster/Lucas mờ do phóng to, trang Lucas trắng gắt, `ENV-3` chưa quyết.
- **Bố cục duyệt (2026-12-15):** owner duyệt bố cục (cổng xem khung D-119), với giọng thử.
- **Bản dựng (2026-12-15):** owner chỉ dùng giọng có sẵn trên máy ("tự lấy đi"), không tạo giọng `Trung`. `video-make --quality sample` dựng `build/aladdin-hanna-diyab-2026.mkv` (88,1 s, 17,6 MB, không đưa vào git) bằng giọng `giongHaiNgoai`; `final` cần OpenCV, chưa cài. Các mục DL-5, VO-1 chờ người xem và nghe.
- **Giọng chốt (2026-12-15):** [D-225](../../../../Docs/Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md): owner tự nhân bản `giongHaiNgoai`, xác nhận dùng được (chưa lưu mẫu gốc).
- **Video duyệt (2026-12-15):** owner duyệt bản dựng `VP-035_vi` (`final`, 88,1 s); đã lập [Publish-Pack](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Publish-Pack.md) và commit `build-manifest.json`.
- **Hình đổi (2026-12-15):** owner thấy hình chưa phù hợp, chọn AI vẽ tái hiện ([D-226](../../../../Docs/Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md)), tự tạo 8 hình bằng công cụ ngoài (công cụ chưa báo). Đã dựng lại với 8 hình AI (`VA-28` đến `VA-35`) và 3 ảnh thật (`VA-05`, `VA-02`, `VA-04`), không hình nào lặp. Hai hình `IL-7` (Versailles) và `IL-8` (sân nhà Aleppo) cắt từ ô 512×384 của tờ ghép, đặt giữa nền mờ, nên mềm; owner có thể tạo lại ở khổ 9:16.
- **Blocker:** owner xác nhận điều khoản của công cụ tạo ảnh đã dùng (Open question) và duyệt bản dựng mới; kênh đăng chưa có; `ENV-3` chưa quyết.
- **R-48 (2026-12-15):** bản ghi lý do khai nhãn viết lại theo từng yếu tố của YouTube cho bản B ([Pilot-Brief §4](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Pilot-Brief.md)); thêm các bước kiểm nhãn trước và sau khi tải vào [Publish-Pack §2b](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Publish-Pack.md). R-48 vẫn `Open`: chỉ giảm được, chưa loại bỏ được; kết quả thật chỉ có sau khi tải.
- **ENV-3 (2026-12-15):** `libraqm` đã cài, `video-doctor` hết `FLAG`. Bản dựng owner đã duyệt được dựng khi chưa có `libraqm`, nên chữ tiếng Việt trên thẻ có thể xếp khác khi dựng lại; đã dựng lại ngày 2026-12-15 theo lời owner (88,1 s, -13,9 LUFS, mã băm `6e0c6fff83a5`, bản đã duyệt cũ `214a839a2a7e`). So từng khung: chữ trong thẻ giống nhau; phụ đề đốt vào hình lệch vài điểm ảnh ở mọi câu do kerning, và chỉ đổi cách ngắt dòng ở câu L5 (20,0 đến 22,25 s: "ông gặp một thanh niên khoảng / hai mươi tuổi từ Aleppo."). Owner chọn bản B `VP-036_vi` (hình chuyển động, chữ trơn theo AMN-8, chat 2026-12-15) thay cho bản này; xem [Versions](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Versions.md). **Bản có libraqm của VP-035 không dùng nữa**; bản đã duyệt cũ không còn trong thư mục `build/` (chỉ còn bản sao ở thư mục tạm của phiên, không nằm trong Git).
- **Next action:** owner xem `build/aladdin-hanna-diyab-2026.mkv` và duyệt (hoặc tạo lại IL-7, IL-8 khổ dọc); sau đó chọn kênh, đăng Private, đo KPI.
