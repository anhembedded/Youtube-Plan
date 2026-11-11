# EPIC-006 — De-risk ngách Câu chuyện một hiện vật bảo tàng (AMN-8): video thử đầu tiên

- **Status:** 🟡 In progress
- **Origin:** Gate 2 của AMN-8 (owner, 2026-11-04); [D-017](../../../Docs/Decisions/D-017_amn8-derisk-first-amn9-later.md): AMN-8 vào De-risk trước
- **North star:** [Discover AMN-8 §8b](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Discover.md) (giả định rủi ro nhất A10 đến A12); [Chiến lược kiểm chứng §1a, §3](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md); Approach §5 (Gate 3)
- **Phases:** Charter: skipped — Clarify và Gate 2 cho phạm vi · Discover: skipped — đã có ([Discover AMN-8](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Discover.md)) · De-risk: written — spike S-1 đến S-4 nằm ở thư mục ngách (`Docs/Niches/AMN-8_Museum-Object-Stories/`) · Decisions: chưa có
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** chưa có
- **Dependencies:** Q-009 (owner) trước khi đăng; tài khoản do owner tạo (D-016)
- **Time-box:** e.g. 2 tuần cho video thử đầu tiên. **Stop rule:** kịch bản không qua tự kiểm C5 b sau hai bản thì báo owner trước khi làm tiếp.

---

## 1. Decisions already made
1. Góc SL-02: hiện vật châu Á, có mạch Việt Nam và Đông Nam Á; kiểm nguồn gốc từng hiện vật (Gate 2).
2. Ảnh CC0 hoặc miền công cộng của bảo tàng được dùng ([D-014](../../../Docs/Decisions/D-014_allow-cc0-museum-images.md)).
3. Ai làm bước nào: trợ lý viết kịch bản, chọn hình, viết lời và hướng dẫn dựng; owner tạo tài khoản, chạy công cụ trả tiền, dựng, đăng ([D-016](../../../Docs/Decisions/D-016_owner-queue-follow-recommendations.md)).

## 2. Goals — measurable
| Metric | Today (2026-11-04) | When the epic is done |
| :--- | :-: | :-: |
| Hiện vật có giấy phép và nguồn gốc đã kiểm (A11) | 0 | e.g. 20 |
| Video thử đã đăng trên ba nền tảng | 0 | 1 |
| Giờ làm mỗi khâu đo thật (KPI-7) | Chưa đo | Có, do owner ghi |
| Giả định rủi ro nhất có kết luận | 0 / 3 | A10, A11 kết luận; A12 có tín hiệu |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-006A](completed/EPIC-006A_s1-object-shortlist.md) | S-1: danh sách 20 hiện vật châu Á cho một loạt thử: giấy phép từng ảnh, nguồn gốc, đa dạng loại vật (kiểm A11) | None | 🔴 | ✅ Done |
| [EPIC-006B](completed/EPIC-006B_s2-pilot-script.md) | S-2: video thử đầu tiên: dữ kiện có nguồn, kịch bản, lời đọc, danh sách hình, hướng dẫn dựng; tự kiểm theo C5 b (A10, R-14) | EPIC-006A | 🔴 | ✅ Done |
| [EPIC-006C](incomplete/EPIC-006C_owner-limits-accounts.md) | Owner: trả lời Q-009 (lộ mặt, khai báo AI); tạo tài khoản YouTube, TikTok, Facebook cho ngách | None | 🟡 | 🟡 In progress |
| [EPIC-006D](incomplete/EPIC-006D_s3-produce-measure.md) | S-3: tạo giọng, giao dựng thuê ngoài, nghiệm thu, ghi giờ và chi phí (KPI-7, R-18, R-19; D-021) | EPIC-006B, C | 🔴 | 🔵 Planned |
| [EPIC-006E](incomplete/EPIC-006E_s4-publish-read.md) | S-4: đăng lên ba nền tảng; sau e.g. 7 ngày ghi KPI-1 đến KPI-4 và các biến gây nhiễu | EPIC-006D | 🔴 | 🟡 In progress |
| [EPIC-006F](incomplete/EPIC-006F_gate3-verdict.md) | Gate 3 của AMN-8: kết luận A10, A11 (A12 chỉ có tín hiệu, kết luận ở loạt thử); cập nhật R-14 đến R-18 và mọi mã dựa trên chúng; kiểm tra độc lập; owner duyệt | EPIC-006A đến E, J | 🟡 | 🔵 Planned |
| [EPIC-006G](completed/EPIC-006G_channel-name-discover.md) | Discover tên kênh cho loạt thử; đề xuất cho owner | None | 🟢 | ✅ Done |
| [EPIC-006H](completed/EPIC-006H_channel-art-discover.md) | Discover hình của kênh; bản nháp và đề xuất cho owner | EPIC-006G | 🟢 | ✅ Done |
| [EPIC-006I](completed/EPIC-006I_youtube-settings-discover.md) | Discover thông số kênh YouTube; đề xuất cho owner | EPIC-006G | 🟡 | ✅ Done |
| [EPIC-006J](incomplete/EPIC-006J_pilot-02-timed.md) | Video thử 02: làm theo quy trình đã viết, ghi giờ từng khâu (KPI-7); đăng sau khi đọc số liệu video 01 ([D-032](../../../Docs/Decisions/D-032_amn8-second-pilot-timed.md)) | EPIC-006A | 🔴 | 🟡 In progress |

| [EPIC-006K](incomplete/EPIC-006K_vietnamese-track-pilot.md) | Video tiếng Việt đầu tiên: bản tiếng Việt của một video, đo giờ biên, đăng TikTok ([D-048](../../../Docs/Decisions/D-048_amn8-vietnamese-track-tiktok.md)) | video nguồn | 🟡 | 🟡 In progress |
| [EPIC-006L](incomplete/EPIC-006L_pilot-04-hokusai-red-fuji.md) | Video thử 04: Hokusai "Phú Sĩ đỏ", nhóm có lời mời tương tác ([D-050](../../../Docs/Decisions/D-050_amn8-video04-hokusai-red-fuji.md)) | EPIC-006A | 🟡 | 🟡 In progress |
| [EPIC-006M](incomplete/EPIC-006M_pilot-05-duc-pho-tunnel.md) | Video thử 05: "Một cái hầm ở Đức Phổ", tư liệu lưu trữ, nhóm không lời mời ([D-052](../../../Docs/Decisions/D-052_amn8-video05-duc-pho-tunnel.md)) | D-051 | 🟠 | 🟡 In progress |
| [EPIC-006O](incomplete/EPIC-006O_pilot-07-tang-harpist.md) | Video thử 07: nữ nhạc công đàn hạc thời Đường ([D-059](../../../Docs/Decisions/D-059_amn8-video07-tang-harpist.md)) | D-059 | 🟡 | 🟡 In progress |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk (Gate 3 của AMN-8) | Approach §5, Gate 3 | Tệp spike và `Results.md` trong thư mục ngách; owner duyệt ở `Docs/README.md` §3 |

## 5. Out of scope
Loạt thử 20 video (Implement, sau Plan); AMN-9 (D-017); chọn ngách (G1).

## Notes (newest first)
- **2026-11-11** — Thêm EPIC-006O theo D-058, đổi sang đàn hạc Đường theo D-059 (video 07).
- **2026-11-11** — Thêm EPIC-006M theo D-052 (video 05, hướng 3).
- **2026-11-10** — Thêm EPIC-006L theo D-050 (video 04).
- **2026-11-10** — Thêm EPIC-006K theo D-048 (bản tiếng Việt, TikTok).
- **2026-11-07** — Thêm EPIC-006J theo D-032.
- **2026-11-04** — Lập epic theo D-017.
