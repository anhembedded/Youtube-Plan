# EPIC-006 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** e.g. 2 tuần (time-box ở README); không có deadline dự án ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-006 - De-risk hien vat bao tang
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    EPIC-006A S-1 danh sách hiện vật     :done, a, 2026-11-04, 1d
    EPIC-006B S-2 kịch bản video thử     :done, b, 2026-11-04, 1d
    EPIC-006C Owner Q-009 và tài khoản   :active, c, 2026-11-04, 3d
    EPIC-006D S-3 giọng, dựng thuê, nghiệm thu :d, after c, 4d
    EPIC-006E S-4 đăng và đọc số liệu    :e, after d, 7d
    EPIC-006F Kết luận Gate 3            :f, after e, 1d
    EPIC-006G Discover tên kênh          :done, g, 2026-11-04, 1d
    EPIC-006H Discover hình kênh         :done, h, 2026-11-04, 1d
    EPIC-006I Discover thông số YouTube  :done, i, 2026-11-04, 1d
    Owner duyet Gate 3 AMN-8             :milestone, m1, after f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-006A](completed/EPIC-006A_s1-object-shortlist.md) | S-1 | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-006B](completed/EPIC-006B_s2-pilot-script.md) | S-2 | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-006C](incomplete/EPIC-006C_owner-limits-accounts.md) | Owner | `main` | 🟡 | 🟡 In progress | — |
| [EPIC-006D](incomplete/EPIC-006D_s3-produce-measure.md) | S-3 | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-006E](incomplete/EPIC-006E_s4-publish-read.md) | S-4 | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-006F](incomplete/EPIC-006F_gate3-verdict.md) | Gate 3 của AMN-8 | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-006G](completed/EPIC-006G_channel-name-discover.md) | Tên kênh | `main` | 🟢 | ✅ Done | 2026-11-04 |
| [EPIC-006H](completed/EPIC-006H_channel-art-discover.md) | Hình kênh | `main` | 🟢 | ✅ Done | 2026-11-04 |
| [EPIC-006I](completed/EPIC-006I_youtube-settings-discover.md) | Thông số YouTube | `main` | 🟡 | ✅ Done | 2026-11-04 |
| [EPIC-006N](incomplete/EPIC-006N_pilot-06-crowned-buddha-altarpiece.md) | Video 06: Khám thờ Phật (`1942.149`) | `main` | 🟡 | 🟡 In progress | — |
| [EPIC-006O](incomplete/EPIC-006O_pilot-07-tang-harpist.md) | Video 07: Nữ nhạc công đàn hạc (`1931.450`) | `main` | 🟡 | 🟡 In progress | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-04 | Scaffold | Epic tạo theo D-017; 6 task con. |
| 2026-11-04 | EPIC-006A | Done: 20 hiện vật CC0 của Cleveland, nguồn gốc trước 1970; A11 Holds; mạch Việt Nam mỏng (AMN-8 DS-10). Tiếp: EPIC-006B. |
| 2026-11-04 | EPIC-006B | Brief và kịch bản bản 3; kiểm độc lập lần 3 đạt; chờ owner duyệt. |
| 2026-11-04 | EPIC-006B | Done: owner duyệt kịch bản bản 4, font, Q-009 (D-018). Tiếp: EPIC-006C (tên kênh, tài khoản), phần mềm dựng, EPIC-006D. |
| 2026-11-04 | EPIC-006G | Done: đề xuất Objects of Asia, dự phòng Read the Object; tài khoản riêng cho ngách. Owner chọn dựng bằng Premiere Pro (D-019). |
| 2026-11-04 | EPIC-006H | Done: đề xuất ảnh đại diện tượng gấu thời Hán (CC0), ảnh bìa nháp. |
| 2026-11-04 | EPIC-006I | Done: thông số YouTube Studio (nước cư trú Vietnam, not made for kids, không bật lồng tiếng tự động, mặc định Private, mô tả mẫu). |
| 2026-11-04 | EPIC-006D | Owner thuê người dựng 100.000 đồng mỗi video (D-021); thêm gói giao việc Editor-Brief và 10 mục nghiệm thu; R-19. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Q-009: giới hạn của owner | EPIC-006E | The owner (D-018) | ✅ Closed |
| Tên kênh, cách dùng tài khoản | EPIC-006C | The owner, theo [đề xuất](../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Channel-Name.md) | 🟡 Open |
| Phần mềm dựng (G4) | EPIC-006D | The owner: Premiere Pro (D-019) | ✅ Closed |
| Tài khoản ba nền tảng | EPIC-006E | The owner | 🟡 Open |
