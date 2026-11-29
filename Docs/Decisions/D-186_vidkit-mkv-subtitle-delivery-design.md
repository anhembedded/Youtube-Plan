# D-186 — Vidkit giao MKV: chính sách suy từ khung hình, track phụ đề ghép lúc mã hóa, kiểm bằng probe và trích track

**Scope:** Project (`tools/vidkit`, thực thi ở [TASK-021](../../Tasks/backlog/TASK-021_vidkit-mkv-subtitle-implementation.md))
**Date:** 2026-11-29
**Status:** Proposed — chờ rà độc lập (D-070) trước khi thực thi
**Decided by:** Trợ lý, trong phạm vi [D-185](D-185_mkv-master-and-format-specific-subtitles.md) đã được owner duyệt.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🔵 Proposed | an option awaiting a decision |
| 🟢 Owner decision | decided by the owner; quoted, then translated |
| 🤖 Assistant decision | inside approved scope, decided and recorded by the assistant, reported to the owner |
| ❓ Open | blocks the named phase until answered |

## 1. Context

Chính sách ở [WORKFLOW08](../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md#delivery-container-and-subtitle-policy). ✅ Hiện trạng mã (đọc ngày 2026-11-29, commit `1f70d3df`):

| Điểm trong mã (`tools/vidkit/vidkit/`) | Hiện nay | Thiếu so với D-185 |
| :--- | :--- | :--- |
| `media` `FfmpegCommandBuilder.build` | H.264, AAC, `+faststart`, không track phụ đề | MKV, track, cờ default và forced |
| `media` `FfmpegRemuxer.command` (dùng cho `--audio-only`) | Chỉ map hình và tiếng, `-shortest` | Mất track |
| `project` `video_build_cli`, `video_make_cli` | Tên ra `<name><suffix>.mp4`; chép SRT ra cạnh video | Tên `.mkv`; SRT giao chưa cắt theo độ dài video |
| `project` `video_scene_cli` | Clip cảnh `.mp4` có tiếng | Phụ đề của đoạn, dời mốc về 0 |
| `project` `StandardFxDemoSuite`, `StandardClipBuilder`; `render` benchmark | `.mp4` | `.mkv`, không có lời |
| `ProjectSceneBuilder._frame_layers` | Cảnh `subtitles: true` (mặc định) luôn in chữ lên hình | Long không in; áp cho cả `video-frame` và `video-storyboard` |
| `ProbeFactsChecker`, `FfprobeProbe`, `FfmpegInfoProbe` | Cỡ, fps, độ dài, một hình, một tiếng | Không thấy container và track phụ đề |
| `StandardMakeCommand` → `to_review_options` | Không truyền SRT cho bước rà | Không có dòng kiểm phụ đề |
| `JsonBuildManifest.write` | Không ghi cách giao phụ đề | Không có bằng chứng phạm vi QC |
| Ngoài vidkit: `check_docs.py` mục 7d, `prepublish.py` | Chỉ tìm `final/*.mp4`, `build/*.mp4` | Bỏ sót bản `.mkv` |

✅ Phép thử ngày 2026-11-29, ffmpeg 9.0.2 trên Windows, tệp tổng hợp 2 giây:

| Thử | Kết quả | Hệ quả thiết kế |
| :--- | :--- | :--- |
| Cue kết thúc ở 3,5 s, video 2 s, có `-t 2` | Độ dài container thành 3,500 s | Cắt cue theo độ dài video trước khi ghép |
| Remux sao chép track, tiếng mới, `-shortest` | Mất cue thứ hai | Không dùng `-shortest`; đọc SRT mới, dùng `-t` |
| Cue đã cắt, ghép mới và remux với tiếng 3 s | 2,023 s cả hai (dung sai một khung ở 30 fps: 0,033 s) | Giữ phép kiểm độ dài hiện có |
| `-default_mode passthrough`, `-disposition:s:0 0` hoặc `default` | ffprobe đọc đúng 0 và 1 | Ghi rõ hai cờ này |
| `-default_mode infer` | Track bị đặt default=1 | Không dựa vào mặc định của muxer |
| `language=vie`, tiêu đề và chữ có dấu | ffprobe đọc đúng; trích SRT ra giữ nguyên dấu | Kiểm bằng probe và trích track |

## 2. Options

| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Ghép track ngay trong lệnh mã hóa | Một lần ghi tệp; không đổi hợp đồng `Encoder` | Mỗi clip cảnh cần một encoder riêng | Phép thử §1 |
| B. Mã hóa như cũ rồi remux thêm track | Ít sửa bộ mã hóa | Hai lần ghi, có tệp dở dang | Mã `FfmpegRemuxer` |
| C. Khai `format` trong `project.json` | Rõ chữ | Trùng với `composition`, có thể mâu thuẫn | 20 dự án đều 1080×1920 hoặc 1920×1080 (đếm 2026-11-29) |

## 3. Decision

🤖 Chọn A, và suy định dạng từ `composition` (bỏ C).

| Quy tắc | Nội dung |
| :--- | :--- |
| Định dạng | `width > height`: Long. `height > width`: Short. Bằng nhau: lỗi khi dựng |
| Không lời | `project.json` thêm `"delivery": {"speech": false}` (mặc định `true`). Khi `false`: không in, không track, không SRT giao, ghi `N/A — no speech`; `inputs.subtitles` vẫn dùng làm khung thời gian |
| In lên hình | Short theo khóa cảnh `subtitles`; Long không bao giờ in. Chữ nguồn, ngày, nhãn minh họa giữ nguyên |
| Track | Một track SubRip UTF-8. `en` → `eng`, "English"; `vi` → `vie`, "Tiếng Việt"; ngôn ngữ khác: lỗi. Long `default`, Short `0`; không bao giờ `forced`. Short vẫn có đủ cue kể cả cảnh tắt in |
| SRT giao | `<name><suffix>.srt`: bỏ cue bắt đầu sau khi video hết, cắt cue cuối theo độ dài, giữ ngắt dòng; cùng nội dung với track |
| Clip cảnh | Cue giao thoa với đoạn, cắt và dời về 0; đoạn không có cue thì không track và báo rõ |
| Đầu ra | Mọi video của công cụ là `.mkv` (dựng, preview, draft, cảnh, demo, skeleton, benchmark); bỏ `+faststart`; codec và hồ sơ chất lượng không đổi |
| `--audio-only` | Cần `.mkv` đã có. Mốc cue (ms) của track cũ phải trùng SRT mới, nếu không thì yêu cầu dựng lại; Short còn phải trùng chữ (chữ đã in vào hình); Long được thay chữ |
| Bản cũ | `.mp4` đã nghiệm thu giữ nguyên, không đổi tên |

Kiểm sau dựng, tách khỏi kiểm giọng:

| Dòng | Kiểm | Kết quả có thể |
| :--- | :--- | :--- |
| DL-1 | Container thực là Matroska | PASS / FLAG |
| DL-2 | Số track, `subrip`, ngôn ngữ, default, forced đúng định dạng; không lời: 0 track | PASS / FLAG |
| DL-3 | Track trích ra trùng SRT giao (mốc và chữ) | PASS / FLAG |
| DL-4 | Mở bằng trình phát: Long tắt và bật được; Short không hiện chữ đôi, chữ in đọc được | REVIEW |
| VO-1 | Giọng và bản trộn so với kịch bản đã duyệt: công cụ không kiểm; không có ASR được duyệt | REVIEW (không lời: INFO N/A) |

Manifest (schema 1, chỉ thêm khóa) ghi `output.container`, `output.subtitle` (`speech`, `burned`, `default`, `language`, `srt_sha256_12`). DL-3 so SRT với track, **không** chứng minh giọng đọc đúng; VO-1 chỉ đóng bằng bản ghi nghe của người rà (take, hash, người rà, sai lệch, kết luận).

## 3a. Kiểm điều kiện quyết định của trợ lý

| Điều kiện | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | Hai bảng ở §1; trình phát chưa thử, để DL-4 |
| 2 One source of truth | ✅ | Chính sách ở WORKFLOW08, đây chỉ là cách làm |
| 6 Smallest end-to-end first | ✅ | Không công cụ mới, không bản dẫn xuất nền tảng |
| 8 Human gates never bypassed (không thuộc việc cần owner duyệt) | ✅ | Đăng video và duyệt bản dựng không đổi |
| 12 Remake, never copy | not touched, because chỉ đổi đóng gói | — |
| Reversible; no money, account, publishing or third-party material | ✅ | Hoàn lại bằng git |

## 4. Consequences

Hợp đồng thực thi ở TASK-021. Video Long dựng mới sẽ khác hình so với bản cũ (không còn chữ in). Nền tảng có nhận MKV và hiển thị track hay không chưa được kiểm: phải xác minh ở bước đăng, bản dẫn xuất là việc riêng.

## 5. Open questions

| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| — | Không có câu hỏi mở chặn thiết kế | — | — |
