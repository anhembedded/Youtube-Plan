# Gói Xuất bản (Publish-Pack) — The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`, `AMN-13`)

| Thuộc tính | Giá trị | Ghi chú kiểm soát |
| :--- | :--- | :--- |
| **Video ID** | `VP-014_en` | Tập 1 bản dài 16:9 tiếng Anh (*Where They Stood: Vietnam War*), 506.73 s (8:26.73), AI voice (`D-141`, `D-142`) |
| **Kịch bản & Nghiên cứu** | [05_SCRIPT.md](long/en/05_SCRIPT.md) · [Episode-Research-Notes.md](long/en/publish/Episode-Research-Notes.md) | Đối chiếu sổ nguồn [02_SOURCE_DOSSIER.md](02_SOURCE_DOSSIER.md) · gói chi tiết tiếng Anh ở [long/en/publish/Publish-Pack.md](long/en/publish/Publish-Pack.md) |
| **File video (`.mp4`)** | `produce/VP-014_en/build/strategic-hamlet-program-1962-1963.mp4` | 1920×1080 (16:9), 30 fps, H.264/AAC, −14.7 LUFS, −1.6 dBTP (`D-056`); `203,354,599` bytes · `sha256_12: 7d72e0c72aa2` (**Đã khóa phiên bản**) |
| **File phụ đề (`.srt`)** | `produce/VP-014_en/build/strategic-hamlet-program-1962-1963_CC_youtube.srt` | 147 cue khớp từng từ (bên cạnh phụ đề cháy cứng 1 lớp trong MP4, `AX-10`) |
| **Thumbnail (16:9)** | Đủ **3 mẫu A/B/C Test & Compare** + mặc định [photo-set/thumbnail_16x9.jpg](photo-set/thumbnail_16x9.jpg) (`long/en/publish/Publish-Pack.md` §5) | Tham khảo video thực tế YouTube (`Real Time History`, `Johnny Harris`, `Our History`, `PBS`) + kế thừa `gulf-of-tonkin-1964/photo-set/`; rõ chữ cỡ nhỏ (`AX-1`, `SRC-204`), trống góc phải dưới |
| **Quy tắc an toàn AX** | Tránh che giao diện di động & ranh giới End Screen | Thẻ Nguồn Chọn lọc (`8:07–8:17`) tách khỏi YouTube End Screen (`8:17–8:26.73`); Title ≤ 60 ký tự (`AX-1`, `AX-7`); Caption dòng 1 ≤ 90 ký tự (`AX-1`, `AX-8`, `D-029`); Pinned comment 2 đoạn (`AX-9`, `AX-8`) |
| **Trạng thái đăng & Quyền** | 🟢 **Đã duyệt HG-3** ([08_FINAL_QC.md](long/en/08_FINAL_QC.md)) · Sẵn sàng đăng tải Private → Phone Check → Public | Owner duyệt dùng `VA-06..10` (`SRC-453`, 3/3/1962); trợ lý không tự đăng tải |

**Phạm vi phát hành:** Video dài 16:9 trên YouTube (`§1`). Các biến thể ngắn 9:16 (`short/en`, `short/vi`) chưa mở; mục `§2` bên dưới chuẩn hóa khối chia sẻ/giới thiệu trên Facebook theo kiểm tra `check_docs.py` nếu owner cắt đoạn giới thiệu sau khi tập 1 được duyệt phát hành.

---

## 1. YouTube Long-Form (`YouTube Studio > Upload videos`)

### 1.1. Title Candidates (≤ 60 ký tự, `AX-1`, `AX-7`)
```text
The Strategic Hamlet Program (1962–1963)
```
```text
Why Building a Hamlet Didn't Make It Secure (1962–63)
```

### 1.2. YouTube Description (`AX-8`, `D-033`, bản copy-paste chính ở [long/en/publish/Publish-Pack.md](long/en/publish/Publish-Pack.md))
```text
Why did South Vietnam reorganize rural communities into strategic hamlets? This documentary examines the program’s objectives, design, implementation and early results through contemporary documents and historical research.

Image: archival photographs pending NARA Use Restriction(s) check (VA-06 / VA-09 or fallback VA-04 diagrams), U.S. Gov Public Domain scan (Pentagon Papers IV.B.2), and channel schematics/Natural Earth maps.
Script: independent historical research by Where They Stood: Vietnam War; full notes in Episode Research Notes.
Narration: recorded with an AI voice.

Sources:
- Republic of Vietnam Decree 11-TTP (3 Feb 1962) & Third Tactical Zone Instruction (16 Mar 1962).
- J. C. Donnell & G. C. Hickey, RAND RM-3208-ARPA (1962).
- Maxwell D. Taylor memo (17 Nov 1962, FRUS II, doc. 319); Theodore Heavner letter (19 Mar 1962, FRUS II, doc. 116).
- U.S. Embassy Saigon Telegram 1122 (7 Dec 1963, FRUS IV, doc. 352) & Michael Forrestal memo (11 Dec 1963, FRUS IV, doc. 360).
- U.S. Dept. of Defense, The Pentagon Papers, Part IV.B.2, Summary & Analysis, p. i.
```

### 1.4. Thiết lập YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Audience** | **No, it's not made for kids** |
| **Altered content** | **No** (tư liệu lịch sử, bản đồ phẳng và sơ đồ giải thích; giọng AI khai báo trong mô tả) |
| **Subtitles** | Tải `produce/VP-014_en/build/strategic-hamlet-program-1962-1963_CC_youtube.srt` (`AX-10`) nếu muốn bật CC rời |
| **End Screen** | `08:17–08:26` (`496.7–506.7 s`), đặt ô Series Playlist / Episode 2 và Subscribe ở nửa phải đã chừa sẵn |

### 1.5. Pinned Comment trên YouTube (`AX-9`, `AX-8`, `D-053`)
```text
When a government builds physical defenses and administrative offices in a village, what evidence actually shows whether the people inside became more secure?

Sources: Decree 11-TTP (3 Feb 1962, FRUS II doc. 46 / Phạm Đức Thuận 2017 App. 12); Third Tactical Zone Instruction (16 Mar 1962); Donnell & Hickey, RAND RM-3208-ARPA (1962); Maxwell D. Taylor Memo (17 Nov 1962, FRUS II doc. 319); U.S. Embassy Saigon Telegram 1122 & Forrestal Memo (Dec 1963, FRUS IV docs. 352, 360); Pentagon Papers IV.B.2 (p. i). Episode Research Notes are linked in the description.
```

---

## 2. Facebook Page / Teaser Companion (mẫu đối chiếu `AX-1`, `AX-8`, `D-029`, `D-031`)

### 2.1. Caption (Dòng 1 ≤ 90 ký tự [`AX-1`, `D-029`]; nguồn sau một dòng trống [`AX-8`])
```text
A fence and ditch could be counted from outside — security took very different evidence.

Image: archival photographs pending NARA Use Restriction(s) review (or VA-04 explanatory diagrams), Pentagon Papers Part IV.B.2 (Public Domain), and Natural Earth schematics. Research & editorial: Where They Stood: Vietnam War. Narration: AI voice. #VietnamWar #History #StrategicHamlet
```

### 2.3. Pinned Comment (Đoạn 1 câu hỏi `AX-9` + Đoạn 2 nguồn `AX-8`)
```text
When a government builds physical defenses and administrative offices in a village, what evidence actually shows whether the people inside became more secure?

Sources: Republic of Vietnam Decree 11-TTP (3 Feb 1962); Donnell & Hickey, RAND RM-3208-ARPA (1962); FRUS II docs. 116 & 319; FRUS IV docs. 352 & 360; Pentagon Papers IV.B.2, Summary & Analysis, p. i.
```
