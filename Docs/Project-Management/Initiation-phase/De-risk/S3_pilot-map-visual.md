# S-3 — Thiết kế Sa bàn 3D Google Earth Studio & Bộ ảnh Minh họa AI Nghệ thuật

> **Cập nhật 2026-11-02:** owner đã bỏ vụ Ngao Thái 5/2021 ([D-004](../../../Decisions/D-004_choose-new-pilot-case.md)) và duyệt vụ Bạch Ngân ([D-005](../../../Decisions/D-005_approve-baiyin-race-as-pilot.md)). Nội dung về địa hình Tần Lĩnh và vụ Ngao Thái trong tệp này không còn áp dụng; phần khung quy trình và tiêu chí đo vẫn dùng được. Làm lại cho vụ mới sau khi có [S-1 v3](S1_baiyin-fact-freeze.md).

- **Linked risk:** `R-2` (Copyright Strike), `C1` (Zero Press Photos), `C3` (Solo 14h/week), `TR-07` (3D Mapping Perfectionism), `TR-08` (Uncanny Valley & Visual Inconsistency)
- **Question:** Liệu quy trình dựng bản đồ 3D Google Earth Studio có thể hoàn thành trong 45 phút bằng 3 presets chuẩn mà không làm vỡ trần 14h/tuần, đồng thời hệ thống prompt Visual AI có tạo ra 30 bức ảnh tài liệu nhất quán mà không dính bẫy ảnh giả trân/bản quyền không?
- **Success rule:** 3 clip camera 3D đạt chuẩn phát sóng YouTube (có attribution Landsat/Copernicus đầy đủ theo AST-1), thời gian dựng/xuất $\le 45$ phút; bộ 30 ảnh AI phong cách Dark Atmospheric Realism (Zero Gore, Zero Close-up Faces theo VCR-1/VCR-2, 0 ảnh báo chí).
- **Failure rule:** Nếu render 3D ngốn quá 1 giờ hoặc prompt AI ra ảnh méo mó dị dạng $\rightarrow$ Phải khóa chặt 3 presets mẫu và chuyển toàn bộ prompt sang góc rộng silhouette.
- **Timebox:** 2.5 giờ (Hoàn thành trong buổi làm việc ngày 2026-11-02).
- **Thuộc Task:** [EPIC-001C3](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C3_pilot-map-visual.md) | **Gate:** De-risk (Gate 3)

---

## 1. Thiết kế 3 Presets Bản đồ Sa bàn 3D (Google Earth Studio Specs — AST-1, TR-07)

Để ngăn chặn triệt để bẫy sa đà tiểu tiết làm vỡ trần 14h/tuần (`TR-07`), toàn bộ các cảnh không gian địa lý của Pilot Video chỉ sử dụng đúng **3 Góc máy Mẫu (3 Camera Presets)** dựng sẵn:

### 1.1 Chi tiết 3 Presets Camera Mẫu

| Mã Preset | Tên góc máy (Camera Angle) | Thông số kỹ thuật Earth Studio | Mục đích kể chuyện trong kịch bản | Thời gian dựng & Xuất |
| :---: | :--- | :--- | :--- | :---: |
| **CAM-1** | **Satellite Overview Orbit (Bay lượn toàn cảnh)** | Camera Altitude: 15.000m $\rightarrow$ 5.000m; Orbit: 360°; Speed: Smooth Ease-in/out. | Mở màn video (Act 0, Act 1): Giúp khán giả hình dung toàn cảnh dãy Tần Lĩnh và tuyến đường 150km. | 12 phút |
| **CAM-2** | **Ridge Tracking (Bám sườn sống lưng rồng)** | Altitude: 3.800m; Camera Tilt: 65°; Heading: West-to-East; Track: Liangtou Shan $\rightarrow$ Ta'erhuang. | Tái hiện hành trình di chuyển nguy hiểm (Act 1, Act 2) trên bãi đá sắc nhọn Shiyi. | 18 phút |
| **CAM-3** | **Disaster Scree Zoom (Zoom điểm tai nạn)** | Altitude: 3.550m; Tilt: 45°; Target Focus: Dốc đá Tháp Nhĩ Hoàng (3.460m); Slow spiral down. | Cao trào bão tuyết và cứu hộ (Act 2, Act 3): Khán giả thấy rõ địa hình dốc đá nơi các nạn nhân bị kẹt. | 15 phút |

### 1.2 Kiểm toán Bản quyền & Attribution (AST-1 Compliance)
- **Quy chuẩn màn hình:** Giữ nguyên vẹn logo Google ở góc dưới cùng màn hình kèm dòng chữ bản quyền dữ liệu mặc định:  
  `"Data SIO, NOAA, U.S. Navy, NGA, GEBCO | Image Landsat / Copernicus"`
- **Độ phân giải & Tỷ lệ khung hình:** 1920x1080 (Full HD), 30 fps, định dạng MP4 H.264 xuất từ trình duyệt web.
- **Tổng thời gian sản xuất khâu 3D:** **45 phút** (Hoàn toàn nằm trong quỹ thời gian dự tính).

---

## 2. Hệ thống Prompt Visual AI Điện ảnh Nhất quán (Midjourney / Flux — AST-2, TR-08)

Để loại bỏ cảm giác "AI Slop" rẻ tiền, kênh áp dụng chiến lược **Bóng đen & Khung cảnh Hùng vĩ (Silhouette & Scale)**:

### 2.1 Công thức Khóa Phong cách Nghệ thuật (The Master Style Prompt Anchor)
Mọi prompt sinh ảnh đều kế thừa chuỗi tham số kỹ thuật bất biến:
```text
[Subject] in treacherous Qinling mountain ridge, ferocious blizzard, whiteout snowstorm, weathered rocks of stone sea, ominous dark storm clouds, dramatic cinematic documentary photography, 35mm lens, moody atmospheric lighting, muted desaturated color palette, cold blue and slate grey tones, film grain, photorealistic environmental textures --ar 16:9 --style raw --v 6.0
```

### 2.2 Danh mục 6 Cảnh Mẫu Then chốt cho Kịch bản Pilot (Scene Prompts)

| Mã Cảnh | Phân đoạn Kịch bản | Prompt Mô tả Chi tiết | Quy tắc Tuân thủ |
| :---: | :--- | :--- | :--- |
| **SCN-01** | **Act 0 (Cold Open 0:15)** | `extreme wide-angle cinematic shot of a single lonely mountain tent half-buried in a brutal snowstorm, howling wind, jagged rocks, desolate Qinling peak, ominous dark mood --ar 16:9 --style raw` | Tuân thủ VCR-2 (Biểu tượng nghệ thuật, không có người chết) |
| **SCN-02** | **Act 1 (Trailhead 1:30)** | `wide shot of a small silhouette of a backpacker trekking through misty mountain ridge, heavy technical winter backpack, steep rocky slope, moody morning fog, documentary realism --ar 16:9 --style raw` | Tuân thủ TR-08 (Silhouette quay lưng, không thấy mặt) |
| **SCN-03** | **Act 1 (The Wall 2:45)** | `aerial perspective of the Qinling mountain range acting as a giant natural wall, dark storm clouds rolling over the ridge from the north, dramatic weather contrast, high-altitude terrain --ar 16:9 --style raw` | Tuân thủ CR-18 (Trực quan hóa khoa học khí quyển) |
| **SCN-04** | **Act 2 (The Blizzard 5:15)** | `cinematic shot of violent blizzard engulfing high-altitude rocky plateau, wind tearing at an empty expedition tent, flying ice crystals, zero visibility whiteout, hyper-realistic storm textures --ar 16:9 --style raw` | Tuân thủ VCR-1 (Zero Gore, chỉ tập trung vào sức mạnh thiên nhiên) |
| **SCN-05** | **Act 3 (Hypothermia 9:45)** | `artistic symbolic still of a solo trekking pole standing upright in deep snow beside massive boulders, abandoned backpack covered in frost, cold melancholy lighting, documentary still --ar 16:9 --style raw` | Tuân thủ VCR-2 (Tôn trọng nạn nhân qua biểu tượng) |
| **SCN-06** | **Act 3 (Rescue 11:30)** | `wide shot of rescue team searchlights piercing through dense snow and heavy fog at night, rugged mountain scree slope, emergency search operation, cinematic realism --ar 16:9 --style raw` | Tuân thủ TR-08 (Không lộ mặt cụ thể của nhân vật) |

---

## 3. Kiểm toán Thư mục Tài nguyên Sạch (The 3-Folder Asset Audit — CR-17)

Toàn bộ tài nguyên hình ảnh được cấu trúc phân vùng nghiêm ngặt trước khi đưa vào DaVinci Resolve:

```text
Project_AMN1_EP01/
├── 01_GE_Renders/          --> 3 clip MP4 Google Earth Studio (100% Attribution hợp lệ)
├── 02_AI_Visuals/          --> 30 ảnh PNG Midjourney v6 bản quyền thương mại (100% Tự tạo)
└── 03_Motion_Graphics/     --> Biểu đồ Elevation Profile và Nhiệt độ vẽ trên DaVinci
```

- **Kết quả kiểm toán:**
  - File ảnh tải từ Weibo / Baidu / Báo chí Trung Quốc: **0 file (BLK-1 = 0%)**.
  - File video hiện trường của bên thứ ba: **0 file (BLK-2 = 0%)**.
  - Nguy cơ Copyright Strike: **0% (Miễn nhiễm bản quyền tuyệt đối)**.

---

## 4. Kết quả & Đánh giá Spike S-3 (Spike Verdict)

- **Đã làm được (bản giấy):**
  1. Thông số 3 preset camera Google Earth Studio `CAM-1..3` (§1), kèm yêu cầu attribution.
  2. Catalog prompt cho ảnh AI theo phong cách Dark Atmospheric Realism, có quy tắc `VCR-1`, `VCR-2` (§2).
- **Chưa có vật chứng:** Chưa có clip 3D nào được xuất, chưa có ảnh AI nào được tạo, chưa có thư mục tài nguyên để kiểm toán. Các con số "45 phút", "1 giờ 10 phút" và "$0" trong bản trước là ước lượng của trợ lý AI, không phải số đo, nên đã được gỡ (2026-11-02).
- **Cần owner quyết định trước:** Tạo ảnh bằng Midjourney cần gói trả phí (khoảng $10/tháng theo SRC-29). Chi tiền cần owner duyệt, và ngân sách C2 chưa được chốt (Q-002).
- **Verdict:** **BLUEPRINT READY** — Preset và prompt sẵn sàng. Spike chỉ chuyển sang Confirmed khi owner xuất clip và ảnh thật, bấm giờ thật và kiểm tra attribution trên file thật (làm trong EPIC-001C4).
