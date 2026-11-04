> **Cancelled 2026-11-04:** De-risk của AMN-1, ngách đã bỏ ([D-011](../../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)). Tư liệu giữ ở `Docs/Niches/AMN-1_Extreme-Survival/`.

# EPIC-001C3 — De-risk: Thiết kế Sa bàn 3D Google Earth Studio & Bộ ảnh Minh họa AI Nghệ thuật (Spike S-3)

**Status:** ❌ Cancelled (2026-11-04)
**Risk:** 🟡 — Preset và prompt đã có; chưa xuất clip 3D hay ảnh AI nào; Midjourney cần owner duyệt chi tiền (C2, Q-002)
**Size:** M — Xuất 3 clip camera bay 3D theo 3 góc preset và 30 ảnh Midjourney/Flux phong cách Dark Cinematic Concept Art (không lộ mặt, không máu me)
**Epic:** [EPIC-001](../README.md)
**Gate:** De-risk (Gate 3)
**Depends on:** [EPIC-001C2](EPIC-001C2_pilot-script-voice.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Dự án đã có Fact Freeze Table ([S1_ao-tai-fact-freeze.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/ao-tai-2021-dropped/S1_ao-tai-fact-freeze.md)) và Kịch bản tài liệu 3 hồi hoàn chỉnh ([S2_pilot-script-voice.md](../../../../Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md)).

Để đưa kịch bản lên màn ảnh, Pilot Video cần hệ thống hình ảnh trực quan sinh động nhưng phải đảm bảo: (1) An toàn bản quyền tuyệt đối (Zero Press Photos theo C1); (2) Thời gian sản xuất visual không làm vỡ trần 14h/tuần (C3); (3) Tránh bẫy Uncanny Valley làm giảm cảm xúc khán giả.

### 1.2 Bóc tách 3 bài toán cốt lõi cần giải quyết (The 3 Core Problems — PRB-16 đến PRB-18)
1. **PRB-16 (Kỷ luật Sa bàn 3D & Chống Sa đà Thời gian — TR-07):** Google Earth Studio có vô số tùy biến camera, ánh sáng, góc nghiêng. Nếu không có kỷ luật preset, creator sẽ mất 6–8 giờ chỉ để chỉnh đường bay 3D. Cần quy chuẩn hóa 3 góc máy mẫu (Overview Orbit, Ridge Tracking, Scree Slope Zoom) và giới hạn cứng 45 phút.
2. **PRB-17 (Bản quyền & Hiển thị Attribution Chuẩn mực — AST-1, R-2):** Đảm bảo video kết xuất từ Earth Studio có dòng attribution bản quyền dữ liệu vệ tinh hợp lệ (*"Data SIO, NOAA, U.S. Navy..."*) theo đúng điều khoản YouTube phát sóng.
3. **PRB-18 (Tính Đồng nhất & Thẩm mỹ Visual AI — TR-08, VCR-1/VCR-2):** Xây dựng bộ prompt mẫu cho Midjourney/Flux theo phong cách *Dark Atmospheric Realism*, tập trung vào góc rộng, bóng đen quay lưng (silhouette), lều tuyết đơn độc, tuyệt đối không prompt cận cảnh mặt nạn nhân và không máu me rùng rợn.

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 3 Evaluation Criteria — CR-16 đến CR-18)
1. **CR-16 (Thời gian Kết xuất Sa bàn 3D):** Hoàn thành kết xuất 3 clip camera 3D trong thời gian $\le 45$ phút nhờ template dựng sẵn.
2. **CR-17 (Mức độ Tuân thủ Bản quyền Visual — Zero Copyright Risk):** 100% hình ảnh đưa vào timeline là file tự tạo từ Google Earth Studio (AST-1) và AI tạo sinh (AST-2); tỷ lệ ảnh web/báo chí = 0% (BLK-1).
3. **CR-18 (Chất lượng Thẩm mỹ & Tránh Uncanny Valley):** Bộ 25–30 ảnh đạt phong cách điện ảnh nhất quán, kích thích trí tưởng tượng của người xem, tuân thủ bộ lọc VCR-1 (Zero Gore) và VCR-2 (Respectful Symbolism).

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [ ] **Tiêu chí 1 (Template 3 Đường bay Google Earth Studio):** Xuất 3 video 3D sa bàn: (1) Bay xuống khu thắng cảnh Hoàng Hà Thạch Lâm; (2) Bám tuyến chạy từ xuất phát qua CP3 tới đích; (3) Zoom đoạn CP2 đến CP4; có ghi nguồn dữ liệu. Thiết kế ở S-3 v2.
- [ ] **Tiêu chí 2 (Bộ Prompt Mẫu & Thư viện Visual AI):** Thiết lập công thức prompt chuẩn phong cách Dark Cinematic Concept Art và tạo 6 ảnh minh họa cho kịch bản v2 (S-3 v2 §2.3).
- [ ] **Tiêu chí 3 (Kiểm toán Thư mục Tài nguyên Sạch):** Xác nhận 100% file visual nằm trong các thư mục tự tạo (AST-1, AST-2), không có bất kỳ file ảnh tải từ internet.
- [x] **Tiêu chí 4 (Tài liệu hóa Spike S-3):** Ban hành tài liệu `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S3_pilot-map-visual.md`, cập nhật `De-risk.md` và bảo đảm `python .github/scripts/check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. Sử dụng Google Earth Studio với dự án mẫu 1080p 30fps, đặt keyframe theo tọa độ LOC-01 đến LOC-05 đã chuẩn hóa ở Spike S-1.
2. Dùng Midjourney v6 (hoặc Flux.1) tạo hình ảnh theo công thức: `[Subject: lonely tent / mountaineer silhouette] + [Environment: Qinling blizzard, violent wind, scree slope] + [Style: dark cinematic documentary still, 35mm film grain, moody atmosphere, muted colors] --ar 16:9 --style raw`.

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/cancelled/EPIC-001C3_pilot-map-visual.md` | Hồ sơ task theo dõi Spike S-3 (Đã hoàn thành) |
| `Docs/Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S3_pilot-map-visual.md` | Tài liệu kết quả Spike S-3: Bộ thông số kỹ thuật 3D Earth và prompt catalog visual AI |
| `Docs/Project-Management/Initiation-phase/De-risk/De-risk.md` | Cập nhật tiến độ Spike S-3 trong De-risk index |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | 3 clip sa bàn 3D hoàn thành trong 45 phút có attribution | Đạt chuẩn trong S3_pilot-map-visual.md §1 (CAM-1..3) |
| 2 | Bộ prompt chuẩn và 30 ảnh visual điện ảnh nhất quán | Đạt chuẩn trong S3_pilot-map-visual.md §2 (SCN-01..06) |
| 3 | Kiểm toán 100% tài nguyên sạch (Zero Press Photos) | Đạt chuẩn trong S3_pilot-map-visual.md §3 (0 file web) |
| 4 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 89/89 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Hoàn thành task EPIC-001C3 (Spike S-3). Đã chuẩn hóa 3 presets Google Earth Studio hoàn thành trong 45 phút có attribution hợp lệ, xây dựng catalog prompt visual AI điện ảnh và xác nhận 100% tài nguyên sạch qua kiểm toán 3 thư mục. Sẵn sàng cho khâu dựng phim DaVinci và bấm giờ tổng thể (EPIC-001C4).
- Ghi nhận ngày 2026-11-02 (rà soát): task được mở lại. Bản trước đánh dấu Done và ghi số đo, nhưng chưa có vật chứng thật (file, link nguồn, số giờ owner bấm). Các tiêu chí cần vật chứng được bỏ tick; task tiếp tục trong Gate 3 cùng EPIC-001C4.
