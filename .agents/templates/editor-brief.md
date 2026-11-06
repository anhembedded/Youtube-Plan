---
description: The format of the hand-off package for an outsourced video editor (Docs/Niches/<niche>/Videos/<topic>-<year>/Editor-Brief.md), one per video (D-021). Written in the editor's language, self-contained: the editor never needs the project documents. The shot table is generated from the script by .github/scripts/editor_brief.py between the SHOTS markers; never edit it by hand. Copy it, fill every brace, delete this front matter and instructional comments. No names, phone numbers, emails or payment details of the editor in the repository (document rules 16).
---

# Gói giao việc dựng — {video title}

| | |
| :--- | :--- |
| Video | {niche ID}, video {nn}; kịch bản {link to S-n} bản {version} |
| Giao ngày | {YYYY-MM-DD}; hạn nhận bản đầu {YYYY-MM-DD} |
| Giá | {price, owner decision D-nnn}; gồm {e.g. 1} lần sửa |
| Trạng thái | {Chưa gửi / Đã gửi / Đã nhận bản đầu / Nghiệm thu đạt} |

## 1. Việc cần làm
{One paragraph: what the video is, for which platforms, the tone.}

## 2. Giao cho người dựng
<!-- Exactly the VA-n IDs of the script's section 7, one row each; the guard fails on a missing or extra ID. -->
| Mã | File | Là gì | Giấy phép, ghi nguồn |
| :--- | :--- | :--- | :--- |
| VA-01 | `images/VA-01_{short-name}.jpg` | {…} | {licence; attribution line that must appear} |

## 3. Bảng cảnh
<!-- Generated from the script's section 2 by .github/scripts/editor_brief.py; do not edit by hand. -->
<!-- BEGIN SHOTS -->
<!-- END SHOTS -->

## 4. Thông số
{Frame stated as orientation plus width × height (e.g. vertical 9:16, width 1080, height 1920), how to place any image whose orientation differs from the frame, frame rate, codec, file name, subtitles, font sizes, safe zone, loudness, colours.}

### 4a. Kiểu chữ, màu và hiệu ứng
<!-- The house style (D-026); keep the values of the last accepted video unless the owner changes the style for the whole batch. It must match .agents/skills/produce-video/scripts/render_lib.py. Video 01 values: title Be Vietnam Pro Bold 90 px (down to 72 for one line, max 2 lines), white, 2 px outline #141414, shadow (3, 4) blur 6, centre y 400, fade 0.3 s; subtitle Regular 48 px, bottom y 1460 (inside the 660 px bottom zone by design, D-029: one-line post descriptions, phone preview), max 2 lines, about 44 characters, hard cut; the focal point of every camera box at y 860 (FOCUS_Y), never text on the face of a sacred figure (protected boxes, checked on every frame: CS-007); title in the upper band (centre y 400), or the lower band (centre y 1240) when the frame puts the face in the upper band; photo credit Regular 30 px, top right (right edge x 960, top y 250); accent #DEB45A; dark background #12161A; eased moves, straight cuts, no built-in transitions; "→" drawn as a shape. -->
| Kiểu | Font, cỡ | Màu | Vị trí | Hiệu ứng |
| :--- | :--- | :--- | :--- | :--- |
| Chữ tiêu đề cảnh | {…} | {…} | {…} | {…} |
| Phụ đề | {…} | {…} | {…} | {…} |

### 4b. Từng cảnh
<!-- One row per SC with its sample edit VA-nn. -->
| Cảnh | Mẫu | Hình và chuyển động | Chữ |
| :--- | :--- | :--- | :--- |
| SC-1 ({n} giây) | VA-{nn} | {…} | {…} |

## 5. Không được làm
{Only the assets of section 2; no music, stock, templates, AI images, logos, watermarks, transitions with brand marks; no posting or reusing the video.}

## 6. Giao lại
{Final file, project file, subtitle file; one file for every platform.}

## 7. Quyền
{Rights to the edited video belong to the owner on payment; the editor does not reuse or publish it; the editor confirms no asset outside section 2 was added.}

## 8. Nghiệm thu (owner hoặc trợ lý kiểm trước khi trả tiền)
| # | Kiểm | Theo |
| :-: | :--- | :--- |
| 1 | {…} | {PB-n} |

## 9. Ghi lại sau khi nhận
{Price paid, hours waited, revisions: written in Results.md (KPI-7).}
