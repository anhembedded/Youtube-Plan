# Clarify — the project charter (Hiến chương dự án)

## At a glance
| Mục | Nội dung |
| :--- | :--- |
| Problem | Owner muốn có thu nhập từ làm content, bắt đầu từ số 0. Xây một kênh YouTube video dài mất nhiều tháng mới biết đúng hay sai; owner cần bằng chứng sớm rằng một ngách có khán giả (P5). Ngách, ngôn ngữ và công cụ chưa chốt (P2). |
| Objective | Giai đoạn 1: một ngách qua kiểm chứng bằng video ngắn trên nhiều nền tảng (O5). Giai đoạn 2: kênh YouTube được bật kiếm tiền (O1), sản xuất bằng quy trình lặp lại (O2). |
| Not done | Re-upload hoặc chỉnh sơ sài video của người khác; dùng VPN hay đăng ký ở nước khác để vào chương trình kiếm tiền; video dài, podcast và nguồn thu khác trước khi có tiền ở giai đoạn 2 (§4); lưu video trong repository. |
| Limits | Remake, không copy (C1); owner duyệt mọi việc mức C (C7); quy định nền tảng (C5); owner sống ở Việt Nam nên chỉ YouTube đã xác nhận trả tiền theo lượt xem (C8); 14 giờ/tuần (C3); ngân sách và deadline do owner quyết (C2, C4). |
| Done when | AC6 (một ngách qua kiểm chứng), AC1 (YouTube Partner Program nhóm doanh thu quảng cáo), AC3 (quy trình lặp lại) và AC4 (lựa chọn cốt lõi có decision record) (§6.1). |
| Waiting for | Owner chọn ngách (G1) sau khi các ứng viên được chấm lại. |
| Next | Discover: thêm tiêu chí video ngắn vào Niche-Criteria và chấm lại ứng viên; đọc chính sách AI và nguyên bản của TikTok, Meta (G8, C5). Sau đó De-risk: video thử đầu tiên. |

| Trường | Giá trị |
| :--- | :--- |
| Version | 2.10 (2026-11-10): G8 bỏ TikTok (D-046) · 2.9 (2026-11-10): C1 thêm ngoại lệ bài giải thích kỹ thuật (D-041) · 2.8 (2026-11-04): C2 ghi khoản thuê dựng (D-021) · 2.7 (2026-11-04): C5 d ghi câu trả lời Q-009 (D-018) · 2.6 (2026-11-04): A10 chuyển về Discover của AMN-8 (giả định của một ngách nằm ở tài liệu của ngách, D-016); 2.5: C1 thêm ngoại lệ ảnh CC0 của bảo tàng (D-014); 2.4, 2.3: C5 a thêm điều kiện Shorts hằng tháng; 2.2: C5 e, f từ trang chính thức của TikTok và Meta; 2.1 owner duyệt; 2.0 kiểm chứng ngách bằng video ngắn trước, tiền từ YouTube, video dài sau ([D-012](../../../Decisions/D-012_validate-niche-with-short-video-first.md)); bỏ nội dung riêng của AMN-1 |
| Origin | Owner, ngày 2026-10-29: *"I want to make money by creating a youtube channel, the content i want to post is AI story copy from some social media on China."* Tinh chỉnh cùng ngày: kịch bản riêng, AI voice, không copy (lựa chọn "(c)"). Ngày 2026-11-04: *"Tui cần 1 prove cho thành công ở mảng content này"*, YouTube làm sau khi có nguồn tiền (SRC-116). |

**Revision history (Lịch sử sửa đổi)**

| Version | Ngày | Tác giả | Mô tả |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-10-29 | Assistant, cho owner | Bản thảo đầu tiên từ các câu trả lời của owner; ghi nhận Q-001 đến Q-009 |
| 0.2 | 2026-10-29 | Assistant, cho owner | Cập nhật 2 vòng phản hồi của owner: cơ chế đồng thuận đối tác (C7), ngân sách/thời gian/deadline để ngỏ (C2–C4), mục tiêu kết thúc dự án là bật kiếm tiền + quy trình lặp lại (rút AC2), cần dịch thuật (A4), channel mới hoàn toàn (DL1, A5) |
| 0.3 | 2026-10-30 | Assistant, cho owner | Bổ sung thực tế owner chưa rõ thuật toán YouTube (P3, G7); dẫn nguồn Fact từ source register và ghi nhận Assumption log |
| 0.4 | 2026-10-30 | Assistant, cho owner | Kiểm tra quy định YouTube chính thức (SRC-3 đến SRC-9): C5 thành Fact; làm sắc nét A1, A2, A5; mở Q-011 hỏi về hạng kiếm tiền |
| 0.5 | 2026-11-02 | Assistant, cho owner | Cập nhật dự án solo owner: loại bỏ partner; cập nhật C7 (owner tự duyệt); đóng Q-010; cập nhật A3, A4, A5 và §7 |
| 1.0 | 2026-11-02 | Assistant, cho owner | Owner chính thức phê duyệt (Gate 1 passed) |
| 1.1 | 2026-11-02 | Assistant, cho owner | Đóng Q-011: xác nhận chọn hạng chia sẻ doanh thu quảng cáo (ad-revenue tier) cho AC1 |
| 1.2 | 2026-11-02 | Assistant, cho owner | Bổ sung phân tích so sánh 2 chiến lược ứng viên trong §2.1 và §4 (Chiến lược 1: Original Remake Asset vs Chiến lược 2: Disposable Churn & Burn) |
| 1.3 | 2026-11-02 | Assistant, cho owner | Bản ngữ hóa toàn bộ sang tiếng Việt kết hợp English terminology chuẩn xác |
| 1.4 | 2026-11-02 | Assistant, cho owner | Ghi nhận quyết định D-002 chốt G1, G2, G3, G5 (ngách AMN-1 Extreme Survival & Uncharted Disasters, tiếng Anh Global Tier 1); tái định nghĩa giả định A1, A2, A4 theo đặc thù hồ sơ tai nạn thực tế |
| 1.5 | 2026-11-02 | Assistant, cho owner | Owner chốt C3 = 14 giờ/tuần (SRC-31), đóng Q-003. Ngân sách C2 và deadline C4 vẫn để owner quyết định |
| 1.6 | 2026-11-02 | Assistant, cho owner | A4 chuyển False: bảng dữ kiện do LLM lập cho pilot mâu thuẫn với báo chí 2021 (De-risk S-1 §6). Scope và tiêu chí nghiệm thu không đổi |
| 1.7 | 2026-11-03 | Assistant, cho owner | Rà soát Gate 2: A2, A4, A5 và G2 gắn nhãn Assumption cho số liệu dựa trên nguồn chưa kiểm chứng (SRC-24 ⚠️); gỡ diễn đạt tuyệt đối |
| 1.8 | 2026-11-03 | Assistant, cho owner | Owner duyệt thêm động cơ MV-4 (bài học cho khán giả): P4, O4, AC5, A6 và cập nhật DL2. Điều kiện nghiệm thu dự án (AC1, AC3, AC4) không đổi |
| 2.0 | 2026-11-04 | Assistant, cho owner | Đổi phạm vi theo [D-012](../../../Decisions/D-012_validate-niche-with-short-video-first.md): thêm P5, O5, DL4, AC6, C8, G8, G9; viết lại At a glance, P1, P3, P4, O1, O3, DL1, §4, G1 đến G7, C5, AC4, §7; A1, A2, A3, A5, A7 rút lại (gắn với AMN-1 đã bỏ); thêm A8, A9; đóng Q-005 (Việt Nam). Cần owner duyệt lại |
| 2.1 | 2026-11-04 | Assistant, cho owner | Owner duyệt bản 2.0 (Gate 1 duyệt lại), *"duyệt"* |
| 2.2 | 2026-11-04 | Assistant, cho owner | C5 e, f viết lại từ trang chính thức (SRC-120 đến SRC-123); A8 thêm phần đã biết. Scope và tiêu chí nghiệm thu không đổi |
| 2.3 | 2026-11-04 | Assistant, cho owner | C5 a thêm điều kiện chia doanh thu Shorts hằng tháng (SRC-139) và lịch thanh toán (SRC-140). Scope và tiêu chí nghiệm thu không đổi |
| 2.4 | 2026-11-04 | Assistant, cho owner | Thêm A10 từ Discover của AMN-8. Scope và tiêu chí nghiệm thu không đổi |
| 2.5 | 2026-11-04 | Assistant, cho owner | C1: ngoại lệ ảnh hiện vật CC0 hoặc miền công cộng, owner duyệt (D-014). |
| 2.6 | 2026-11-04 | Assistant, cho owner | A10 chuyển về Discover của AMN-8 theo D-016. Scope và tiêu chí nghiệm thu không đổi |
| 2.7 | 2026-11-04 | Assistant, cho owner | C5 d ghi câu trả lời Q-009 của owner (D-018). Scope và tiêu chí nghiệm thu không đổi |
| 2.8 | 2026-11-04 | Assistant, cho owner | C2 ghi khoản thuê dựng của owner (D-021). Scope và tiêu chí nghiệm thu không đổi |

**Cách đọc tài liệu này:** Mỗi phát biểu đều là **Fact** (kèm nguồn dẫn), **Assumption** (kèm phương pháp kiểm chứng) hoặc **Open question** (kèm người giải quyết). Mục `TODO` không có phase sẽ do owner quyết định ngay trong Clarify. Mục `TODO → Discover phase`, `→ De-risk phase` hoặc `→ Plan phase` sẽ được giải quyết ở giai đoạn tương ứng. Các chỉ số ví dụ (*e.g.*) chỉ mang tính minh họa cho đến khi owner chốt. **The owner** là `Nathan Tran` ([Stakeholders](../../Stakeholders.md)). Fact dẫn nguồn bằng mã (SRC-n) từ [Source register](../../../README.md#7-source-register); mỗi Assumption đều nằm trong [Assumption log](../../../README.md#6-assumption-log).

---

## 1. Problem

### 1.1 Background
Owner muốn khởi tạo kênh content mới để tạo nguồn thu nhập, bắt đầu từ số 0, làm một mình (Fact, SRC-1). Ý tưởng ban đầu là các câu chuyện từ mạng xã hội Trung Quốc, viết lại bằng kịch bản riêng và đọc bằng AI voice (Fact, SRC-1); ngách cụ thể nay đang chọn lại ([D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md), [Sổ ngách](../../../Niches/README.md)). Ngày 2026-11-04 owner thấy xây kênh YouTube video dài mất quá lâu và muốn bằng chứng thành công sớm hơn, cân nhắc TikTok trước (Fact, SRC-116). Owner sống ở Việt Nam (Fact, SRC-116). Owner không đọc tiếng Trung (Fact, SRC-1). Repository này chỉ quản lý kế hoạch, quyết định, nghiên cứu và theo dõi; không lưu video (Fact, SRC-1). Cách tổ chức công việc: [PRO-001](../../../../Tasks/proposal/PRO-001.md).

### 1.2 Pains
| ID | Nỗi đau (Pain) | Bằng chứng (Evidence) |
| :--- | :--- | :--- |
| P1 | Owner chưa có thu nhập từ làm content và muốn tạo dòng tiền từ đó. | Fact, SRC-1, SRC-116 |
| P2 | Owner chưa chốt ngách, ngôn ngữ, đối tượng khán giả hay công cụ, nên chưa có nội dung cụ thể để sản xuất. | Fact, SRC-1; ngách mở lại (D-011) |
| P3 | Owner chưa nắm cơ chế tăng trưởng trên các nền tảng: tín hiệu nào khiến video được đề xuất và công thức thành công của một video là gì. | Fact, SRC-2 |
| P4 | Nếu video chỉ kể lại diễn biến, khán giả có thể không có lý do xem hết hoặc quay lại; việc khán giả muốn rút ra bài học áp dụng được là giả định (A6). | Assumption, A6; [System Thinking §2.4](../Discover/Frameworks/System-Thinking.md) (MV-3, MV-4) |
| P5 | Xây kênh YouTube video dài mất nhiều tháng mới biết một ngách đúng hay sai; owner cần bằng chứng sớm rằng ngách có khán giả trước khi đầu tư dài. | Fact, SRC-116 |

## 2. Objectives

### 2.1 Requirement versus solution
Yêu cầu cốt lõi là **chứng minh sớm một ngách có khán giả, rồi biến nó thành một kênh được bật kiếm tiền với quy trình sản xuất lặp lại (Fact, SRC-1, SRC-116)**. Cách kiểm chứng (video ngắn, nền tảng nào, chỉ số nào) là giải pháp, nằm ở [D-012](../../../Decisions/D-012_validate-niche-with-short-video-first.md) và [Chiến lược kiểm chứng](../Discover/Frameworks/Validation-Strategy.md), dùng chung cho mọi ngách.

Hai mô hình vận hành đã được so sánh:
- **Strategy 1: Original Remake Asset.** Source story chỉ là ý tưởng; kịch bản nguyên bản, AI voice, hình ảnh tự làm (C1). Đây là mô hình của dự án.
- **Strategy 2: Disposable Churn & Burn.** Tải lại video ngắn có sẵn, đổi nhẹ, lồng tiếng AI, đăng dồn rồi bỏ kênh. Bị loại bởi C1 và chính sách Reused Content, Inauthentic Content (C5 b, c); phân tích: [Strategy 1 và 2](../Discover/Research/Strategy-Original-vs-Churn-and-Burn.md).

### 2.2 Objectives
| ID | Mục tiêu (Outcome) | Đo lường và Chỉ tiêu | Giải quyết |
| :--- | :--- | :--- | :--- |
| O5 | Giai đoạn 1: một ngách được chứng minh có khán giả lặp lại, trước khi đầu tư video dài. | KPI-1 đến KPI-7 của [Chiến lược kiểm chứng §4](../Discover/Frameworks/Validation-Strategy.md), đọc theo trung vị một loạt video. Chỉ tiêu e.g.: một loạt 20 video trong 6–8 tuần qua quy tắc §5; ngưỡng chính thức `TODO → Plan phase` (G9). | P5, P2, P3 |
| O1 | Giai đoạn 2: kênh được bật kiếm tiền. | Trạng thái kiếm tiền. Chỉ tiêu: YouTube Partner Program nhóm doanh thu quảng cáo (Fact, SRC-1: "Bật kiếm tiền + lặp lại", Q-011), nền tảng duy nhất đã xác nhận trả tiền theo lượt xem cho owner ở Việt Nam (SRC-114). Đà tới ngưỡng theo dõi bằng KPI-8. Deadline: `TODO` — owner (Q-008). | P1, P3 |
| O2 | Video được sản xuất bằng một quy trình lặp lại, phù hợp thời gian và ngân sách của owner. | Số giờ và chi phí mỗi video (KPI-7). Chỉ tiêu: nằm trong C2 và C3; giá trị đo `TODO → De-risk phase` (video thử). | P1 |
| O3 | Ngách, ngôn ngữ, định dạng, công cụ và nền tảng được chọn bằng dữ liệu thật, không phỏng đoán. | Số vùng chưa rõ G1 đến G4 và G8 được chốt bằng decision record. Chỉ tiêu: 5/5 trước khi sản xuất hàng loạt. | P2 |
| O4 | Mỗi video cho khán giả điều họ có thể rút ra và áp dụng (MV-4), ngoài việc thỏa mãn tò mò (MV-3). | Phần "bài học" của kịch bản đạt mục kiểm tra trong checklist (AC5). Chỉ tiêu e.g.: mọi video xuất bản; mức chính thức `TODO → Plan phase`. Hiệu quả đo bằng bình luận và giữ chân, `TODO → De-risk phase` | P4 |

Doanh thu sau khi bật kiếm tiền được theo dõi trong giai đoạn ongoing operation; không phải mục tiêu đo của dự án này (Fact, SRC-1).

## 3. Deliverables
| ID | Deliverable | Mục tiêu phục vụ |
| :--- | :--- | :--- |
| DL1 | Một kênh YouTube mới (Shorts trước) được duyệt vào Partner Program, cùng các tài khoản nền tảng dùng để kiểm chứng (e.g. TikTok, Facebook; G8). Tạo mỗi tài khoản cần owner duyệt (C7). | O1, O5 |
| DL2 | Quy trình sản xuất bằng văn bản (nguồn → script → voice → hình → dựng → đăng) kèm checklist cho từng video, có mục kiểm tra phần "bài học" (AC5). | O2, O4 |
| DL3 | Các decision record cho ngách, ngôn ngữ và khán giả, định dạng, công cụ, nền tảng. | O3 |
| DL4 | Kết quả mỗi loạt thử: số liệu từng video (`Videos/<topic>-<year>/Results.md` của ngách) và quyết định giữ, chỉnh hoặc bỏ ngách theo [Chiến lược kiểm chứng §5](../Discover/Frameworks/Validation-Strategy.md). | O5 |

## 4. Scope and grey areas
**In scope (Thuộc phạm vi dự án):**
- Chọn ngách, ngôn ngữ, khán giả, định dạng, công cụ và nền tảng bằng dữ liệu kiểm chứng.
- Giai đoạn 1: chạy loạt thử video ngắn cho từng ngách theo [Chiến lược kiểm chứng](../Discover/Frameworks/Validation-Strategy.md); đổi ngách thì chạy lại, khung không đổi.
- Giai đoạn 2: xuất bản đều trên YouTube cho đến khi được duyệt vào Partner Program.
- Thiết lập quy trình sản xuất và quản lý dự án trong repository này.

**Out of scope (Ngoài phạm vi dự án):**
- Re-upload, dịch thô hoặc chỉnh sơ sài video của người khác (C1; Strategy 2).
- Dùng VPN, địa chỉ hoặc tài khoản ở nước khác để vào chương trình kiếm tiền không mở cho Việt Nam (C8).
- Video dài, podcast và nguồn thu khác trước khi xong giai đoạn 2. Sau đó mỗi việc là một quyết định riêng của owner (D-012).
- Lưu video, âm thanh hay project dựng phim trong repository này (C6).
- Mở rộng doanh thu sau khi đã bật kiếm tiền (ongoing operation).

| ID | Vùng chưa rõ (Grey area) | Các ứng viên xem xét | Phương án giải quyết |
| :--- | :--- | :--- | :--- |
| G1 | Ngách (story genre). Mở lại 2026-11-03 ([D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)) | Ứng viên ở [Sổ ngách](../../../Niches/README.md) và [So sánh ứng viên](../Discover/Research/Candidate-Comparison-2026-11.md) | `TODO → Discover phase`: chấm theo [Niche-Criteria](../Discover/Frameworks/Niche-Criteria.md) (thêm tiêu chí video ngắn); owner chọn; rồi kiểm chứng bằng loạt thử (O5) |
| G2 | Ngôn ngữ video và khán giả | Tiếng Anh (giữ tạm theo D-002, D-011; giọng đã mua, D-006), tiếng Việt | `TODO → Discover phase`: quyết cùng ngách; C8 không giới hạn ngôn ngữ khán giả trên YouTube |
| G3 | Định dạng video | Đổi 2026-11-04 ([D-012](../../../Decisions/D-012_validate-niche-with-short-video-first.md)): video dọc 1–3 phút cho giai đoạn 1; video dài sau giai đoạn 2 | ✅ Hướng chốt bởi D-012; độ dài cụ thể `TODO → De-risk phase` |
| G4 | Công cụ viết script, tạo voice, tạo hình và dựng | ElevenLabs đã mua (D-006); phần còn lại theo ngách ([AI-Tools-Benchmark](../Discover/Research/AI-Tools-Benchmark.md)) | `TODO → Discover phase, then De-risk phase` |
| G5 | Nguồn câu chuyện (source) | Tùy ngách; ghi trong `Niche.md` của từng ngách | `TODO → Discover phase` (theo ngách được chọn) |
| G6 | Nguồn thu nhập | Giai đoạn 2: doanh thu quảng cáo YouTube (SRC-114). Sau đó: tài trợ, affiliate, nền tảng khác khi trang chính thức xác nhận cho Việt Nam | ✅ Thứ tự chốt bởi D-012; nguồn thu sau giai đoạn 2 `TODO → Plan phase` |
| G7 | Cơ chế tăng trưởng: tín hiệu đề xuất của từng nền tảng và rào cản chính | Giữ chân 30 giây đầu của video dài (SRC-56, [Growth-Signals](../Discover/Research/Growth-Signals.md)); tỷ lệ ở lại và xem hết của video ngắn (KPI-1, KPI-2) | `TODO → Discover phase, then De-risk phase`: đo trên video thật |
| G8 | Nền tảng dùng để kiểm chứng | YouTube Shorts, Facebook Reels; TikTok bỏ ngày 2026-11-10 ([D-046](../../../Decisions/D-046_drop-tiktok-from-validation.md)); ban đầu TikTok, YouTube Shorts, Facebook Reels ([Nền tảng và kiếm tiền](../Discover/Research/Platforms-and-Monetization-2026-11.md)) | `TODO → Discover phase`: đọc chính sách AI và nguyên bản của TikTok, Meta; `TODO → De-risk phase`: đo giờ đăng thêm và tác động của đăng chéo (A8) |
| G9 | Ngưỡng của KPI-1 đến KPI-7 và độ lớn một loạt thử | Ví dụ ở [Chiến lược kiểm chứng §4](../Discover/Frameworks/Validation-Strategy.md); không nguồn nào công bố ngưỡng chuẩn | `TODO → Plan phase`: owner chốt |

## 5. Constraints and assumptions

### 5.1 Constraints
| ID | Ràng buộc (Constraint) | Nguồn dẫn | Ảnh hưởng tới |
| :--- | :--- | :--- | :--- |
| C1 | **Remake, không bao giờ copy.** Source story chỉ dùng làm ý tưởng cốt truyện. Script là nguyên bản 100%, giọng đọc là AI voice, và footage, hình ảnh, giọng đọc, âm nhạc, text của nguồn gốc tuyệt đối không được tái sử dụng. Nguồn gốc của mọi câu chuyện đều được lưu trữ nhật ký. **Ngoại lệ ([D-014](../../../Decisions/D-014_allow-cc0-museum-images.md)):** ảnh hiện vật có giấy phép CC0 hoặc miền công cộng trên trang chính thức của bảo tàng được dùng làm hình, đọc giấy phép từng ảnh và ghi nguồn.  **Ngoại lệ thứ hai ([D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md), AMN-11):** bài giải thích kỹ thuật dựa trên khái niệm không cần câu chuyện nguồn; được dùng tình huống kỹ thuật tự dựng, mô hình mô phỏng có ghi giả định, code tự viết, nghiên cứu điển hình công khai có nguồn; tình huống ghép từ kiểu lỗi phổ biến không được trình bày như sự kiện có thật | Fact, SRC-1 (lựa chọn "(c)"); ngoại lệ SRC-143, SRC-264 | O2, DL2, G5, R-17, Q-009 |
| C2 | Ngân sách công cụ hàng tháng: Chưa thiết lập. Owner sẽ chốt con số; mỗi khoản chi do owner quyết từng lần (C7). Đã chi: gói giọng (D-006); thuê dựng 100.000 đồng cho một video tới 3 phút (D-021). | SRC-1: "Chưa quyết định" (Q-002). Owner quyết định muộn nhất tại Plan gate. | O2, G4, R-4, R-19, AC3 |
| C3 | Quỹ thời gian hàng tuần của owner: **35 giờ/tuần** (`5 tiếng/ngày × 7 ngày`) là **tổng công suất khai báo cho toàn bộ các kênh đang chạy** — không phải định mức cam kết riêng cho một ngách. Video thử đo số giờ thực tế mỗi video (`KPI-7`) để kiểm chứng tải bền vững theo từng kênh. | Fact, [SRC-510](../../../README.md#7-source-register), [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md) *(cập nhật từ mức `14 giờ/tuần` cũ của `SRC-31`)* | O2, O5, A9, R-3 |
| C4 | Deadline hoàn thành dự án: Chưa thiết lập. Mỗi gate có time-box hoặc stop rule riêng ([Approach §5](../Approach.md#5-gates-and-exit-criteria)). | SRC-1: "Chưa quyết định" (Q-008). Owner quyết định muộn nhất tại Plan gate. | O1, AC1 |
| C5 | Quy định của các nền tảng: ngưỡng kiếm tiền, nội dung tái sử dụng, nội dung không trung thực, nội dung nguyên bản và khai báo AI. Chi tiết bên dưới bảng. | Fact, SRC-3 đến SRC-6 (2026-10-30), SRC-113, SRC-114 (2026-11-04) | O1, O5, DL1, G8, R-17, R-6, R-7, R-11, R-13, Q-009, Q-011 |
| C6 | Repository này chỉ lưu trữ tài liệu quản lý dự án; không lưu file video. | Fact, SRC-1 | DL2 |
| C7 | **The owner phê duyệt.** Owner phê duyệt mọi gate và mọi quyết định chi tiền, khởi tạo tài khoản, xuất bản, sử dụng tư liệu bên ngoài, hoặc thay đổi scope, nghiệm thu, ngân sách, deadline. | Fact, SRC-1, cập nhật 2026-11-02: solo project | §7, AC1, C2, DL1 |
| C8 | **Owner sống ở Việt Nam.** Chương trình kiếm tiền của một nền tảng chỉ tính khi trang chính thức xác nhận mở cho người sống ở Việt Nam: tại 2026-11-04 YouTube có (SRC-114); TikTok Creator Rewards (SRC-113) và Spotify Partner Program (SRC-115) không. Không lách bằng VPN hay đăng ký ở nước khác. | Fact, SRC-116 (đóng Q-005) | O1, G6, G8, DL1, R-11 |

**Chi tiết quy định C5** (rà soát lại ở mỗi gate):
- **a. Ngưỡng YouTube:** hiện cần 1.000 subscribers kèm 4.000 qualified watch hours trong 12 tháng, hoặc 1.000 subscribers kèm 10M qualified Shorts views trong 90 ngày (Fact, SRC-3). Channel nộp đơn lần đầu từ **2027-02-01** cần **8.000 watch hours trong 365 ngày hoặc 20M Shorts views trong 90 ngày** (Fact, SRC-4). Nhóm thấp hơn (500 sub, 3 video trong 90 ngày, 3.000 watch hours hoặc 3M Shorts views) chỉ mở Fan Funding và Shopping, không có doanh thu quảng cáo (Fact, SRC-9). Xét duyệt khoảng 1 tháng (Fact, SRC-3). Doanh thu Shorts là một quỹ riêng, người làm giữ 45% phần được chia; từ 2027-02-01, mỗi tháng chỉ được chia khi kênh có ít nhất 10 triệu lượt xem Shorts hợp lệ trong 90 ngày trước đó (Fact, SRC-139). Thu nhập chốt đầu tháng sau và trả từ ngày 21 đến 26 (Fact, SRC-140).
- **b. Reused content (YouTube):** không được kiếm tiền: nội dung lấy lại từ YouTube hoặc nền tảng khác không có biên tập, bình luận sáng tạo đáng kể, gồm *"nội dung chỉ đơn thuần đọc lại tài liệu mà bạn không tự sáng tạo ra"* và *"video ngắn tổng hợp từ các mạng xã hội khác"*, *"ngay cả khi bạn đã có sự cho phép của tác giả gốc"* (Fact, SRC-5). Một video tự làm đăng lên nhiều nền tảng không phải là lấy lại nội dung của người khác; việc nền tảng có giảm phân phối video đăng chéo hay không là A8.
- **c. Inauthentic content (YouTube):** không được kiếm tiền: nội dung lặp lại hoặc sản xuất hàng loạt, gồm *"nội dung tạo bằng AI từ các template chung chung hoặc thiếu tính độc đáo, tạo ấn tượng về việc sản xuất hàng loạt"* (Fact, SRC-5).
- **d. Khai báo AI (YouTube):** nội dung AI mô phỏng hiện thực phải khai báo khi upload; nội dung hoạt họa, kỳ ảo hoặc AI hỗ trợ viết script, thumbnail, tiêu đề không cần; cố tình không khai báo nhiều lần có thể bị đình chỉ khỏi YPP (Fact, SRC-6). Cách dự án khai báo (owner, Q-009, [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md)): không lộ mặt; ghi "Narration: AI voice" trong mô tả; tích ô khai báo của YouTube chỉ khi video có hình AI trông như thật.
- **e. TikTok:** Creator Rewards chỉ mở ở 8 nước, cần 18 tuổi, 10.000 follower, 100.000 lượt xem trong 30 ngày, video trên 1 phút, nội dung nguyên bản (Fact, SRC-113). Phải khai báo nội dung AI cho thấy người hoặc cảnh trông như thật; không cần khai báo giọng đọc TTS chung không phải giọng nhận ra được của một người nổi tiếng, hay hình phong cách nghệ thuật (Fact, SRC-120). Nội dung không nguyên bản, gồm video có watermark hoặc logo của người khác, có thể bị loại khỏi For You (Fact, SRC-121).
- **f. Meta (Facebook, Instagram):** tài khoản dùng lại nội dung của người khác nhiều lần mất quyền kiếm tiền một thời gian và bị giảm phân phối; Meta khuyên tránh watermark bên thứ ba, nội dung lộ rõ là tái chế từ app khác và video quá ngắn ít giá trị (Fact, SRC-122, áp dụng cho Facebook). Nhãn "AI info" được gắn khi Meta phát hiện tín hiệu AI hoặc người đăng tự khai báo (Fact, SRC-123). Điều kiện kiếm tiền cho Việt Nam: chưa có trang chính thức (SRC-117 là blog, Assumption), `TODO → Discover phase`: kiểm trong trang quản lý kiếm tiền khi có tài khoản.

### 5.2 Assumptions
| ID | Giả định (Assumption) | Phương pháp kiểm chứng | Trạng thái |
| :--- | :--- | :--- | :--- |
| A1 | *Rút lại 2026-11-04:* giả định về video tài liệu sinh tồn của AMN-1 (ngách đã bỏ, D-011). Câu hỏi chung "video có bị coi là đọc lại tài liệu hay nội dung template không" kiểm cho từng ngách theo C5 b, c và [YouTube-Policies-Compliance](../Discover/Frameworks/YouTube-Policies-Compliance.md). | — | Retired |
| A2 | *Rút lại 2026-11-04:* giả định bản quyền riêng của các vụ tai nạn AMN-1. Quy tắc chung vẫn là C1 và SRC-54 (bản quyền không bảo hộ dữ kiện, chỉ bảo hộ cách diễn đạt). | — | Retired |
| A3 | *Rút lại 2026-11-04:* giả định giờ làm video 15–20 phút của AMN-1. Thay bằng A9 cho video ngắn. | — | Retired |
| A4 | Quy trình dịch và trích dữ kiện bằng LLM giữ được độ chính xác về số liệu, địa danh và trình tự thời gian mà không cần người đối chiếu nguồn. | De-risk S-1 §6 | **False** (2026-11-02): mọi dữ kiện sự vụ phải có nguồn kèm link do người đối chiếu |
| A5 | *Rút lại 2026-11-04:* giả định AMN-1 đạt ngưỡng YouTube nhờ video 15–20 phút. Đà tới ngưỡng nay đo bằng KPI-8. | — | Retired |
| A6 | Khán giả của ngách muốn rút ra bài học áp dụng được (MV-4) ngoài việc thỏa mãn tò mò, và điều này tăng thời gian xem hoặc khả năng quay lại. | De-risk: bình luận và giữ chân của video thử (SRC-56, KPI-2, KPI-3) | Open |
| A7 | *Rút lại 2026-11-04:* giả định vị trí các điểm trên tuyến của pilot Bạch Ngân (AMN-1). | — | Retired |
| A8 | Một video dọc tự làm đăng cùng lúc lên TikTok, YouTube Shorts và Facebook Reels không bị giảm phân phối hoặc bị coi là không nguyên bản, và mỗi nền tảng thêm không quá e.g. 15 phút công. | Đã đọc chính sách (C5 e, f): video tự làm không phải nội dung không nguyên bản, nhưng file đăng phải sạch, không có logo hay watermark của nền tảng khác (SRC-121, SRC-122). Còn lại: De-risk đo giờ và phân phối trên video thử | Open |
| A9 | Tín hiệu khán giả của video ngắn (KPI-1 đến KPI-6) dự báo được việc kênh YouTube đạt ngưỡng kiếm tiền, và thời lượng sản xuất nằm trong phần phân bổ bền vững từ tổng công suất `35 giờ/tuần` toàn bộ các kênh (`C3`, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)). | De-risk: giờ làm video thử (KPI-7); giai đoạn 1: so KPI-1 đến KPI-6 với KPI-8 sau mỗi loạt | Open |

## 6. Acceptance

### 6.1 Acceptance criteria
Dự án được nghiệm thu khi đạt đồng thời AC6, AC1, AC3 và AC4 (Fact, SRC-1: "Bật kiếm tiền + quy trình lặp lại"; SRC-116: cần bằng chứng sớm).

| ID | Tiêu chí (Criterion) | Chỉ số đo lường (Metric) | Chỉ tiêu (Target) | Phương pháp đo |
| :--- | :--- | :--- | :--- | :--- |
| AC6 | Một ngách qua kiểm chứng (giai đoạn 1). | KPI-1 đến KPI-7 của một loạt thử | Qua quy tắc [Chiến lược kiểm chứng §5](../Discover/Frameworks/Validation-Strategy.md); ngưỡng e.g. ở §4 của khung, chính thức `TODO → Plan phase` (G9) | Thẻ phân tích của từng nền tảng; bảng `Results.md` (DL4) |
| AC1 | Kênh được bật kiếm tiền (giai đoạn 2). | Trạng thái Partner Program | YouTube nhóm chia sẻ doanh thu quảng cáo (ngưỡng ở C5 a; Q-011). Deadline: `TODO` — owner (Q-008) | YouTube Studio |
| AC2 | *Rút lại từ v0.2:* Chỉ tiêu doanh thu. Doanh thu được theo dõi trong giai đoạn ongoing operation (§2.2). | — | — | — |
| AC3 | Video có thể sản xuất trọn vẹn end-to-end với quy trình lặp lại bằng văn bản, nằm trong các hạn mức. | Số giờ và chi phí mỗi video (KPI-7); workflow và checklist (DL2) | Nằm trong hạn mức C2 và C3 | Nhật ký sản xuất của video thử và các video sau |
| AC4 | Các lựa chọn cốt lõi được quyết định bằng dữ liệu thật. | G1 đến G4 và G8 chốt bằng decision record được duyệt | Đạt 5/5 mục | [Nhật ký quyết định](../../../README.md#4-decision-log) |
| AC5 | Mỗi video có phần bài học để khán giả rút ra và áp dụng (MV-4). Tiêu chí chất lượng cho từng video, không nằm trong điều kiện nghiệm thu dự án. | Mục "bài học" trong checklist của từng video (DL2) | e.g. ít nhất một phần kết nêu điều người xem có thể tự hỏi hoặc làm; `TODO → Plan phase` | Owner kiểm kịch bản trước khi xuất bản; hiệu quả đo sau khi đăng |

**Truy vết (Trace):** P5 → O5 → DL4 → AC6. P1, P3 → O1 → DL1 → AC1. P1 → O2 → DL2 → AC3. P2 → O3 → DL3 → AC4. P4 → O4 → DL2 → AC5.

## 7. Approval
Bản 2.0 đổi phạm vi và tiêu chí nghiệm thu (D-012); owner đã duyệt lại Gate 1 ngày 2026-11-04. Đây chưa phải quyết định chọn ngách, ngôn ngữ hay công cụ. The owner phê duyệt (C7).

| Tên | Vai trò | Quyết định | Ngày |
| :--- | :--- | :--- | :--- |
| The owner (`Nathan Tran`) | Chủ sở hữu dự án | Approved bản 1.0 | 2026-11-02 |
| The owner (`Nathan Tran`) | Chủ sở hữu dự án | Approved bản 2.0 | 2026-11-04 |
| The owner (`Nathan Tran`) | Chủ sở hữu dự án | Approved cập nhật `C3` (`35 giờ/tuần` tổng các kênh, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)) | 2026-11-27 |

**Next:** Sau khi owner duyệt, Discover: thêm tiêu chí video ngắn vào [Niche-Criteria](../Discover/Frameworks/Niche-Criteria.md), chấm lại ứng viên, owner chọn ngách (G1); đọc chính sách TikTok và Meta (G8, C5 e, f). Sau đó De-risk: video thử đầu tiên đo KPI-7 và A8.
