# vidkit — Thiết kế mô-đun `media`

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009O nhóm 2; chưa qua rà soát độc lập (gộp với nhóm M, N, O, D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** [CONTRACTS](../CONTRACTS.md).

## At a glance
- **Việc của mô-đun:** chỗ duy nhất chạy `ffmpeg` và `ffprobe` (AD-4): mã hóa khung RGB thành video theo hồ sơ chất lượng (`FfmpegEncoder`, `EncodeProfile`, `FfmpegCommandBuilder`) và đo thông tin tệp (`FfprobeProbe`, `FfmpegInfoProbe`, `FallbackProbe`).
- **Không làm:** quyết định dựng khung nào hay chọn hồ sơ nào (`render`, `project`); kiểm kết quả (`qa`); xử lý âm thanh (`audio`).
- **Phụ thuộc:** `core` (qua gói gốc), `render` (nhập `Encoder` để cài đặt), `qa` (nhập `MediaProbe` để cài đặt); thư viện chuẩn. Chỉ `project` nhập `media` (gốc ghép nối).
- **Yêu cầu phục vụ:** VK-03, VK-32 (phần mức chất lượng), VK-34, VK-42, VK-51, VK-91, VK-92; theo D-028, D-067, D-072, D-073, D-171.
- **Giới hạn:** chưa có tiến độ từng bước và dựng song song (VK-32 phần còn lại, thuộc `render`); mỗi tệp tối đa 400 dòng, mỗi hàm 40 dòng.
- **Xong khi:** mọi hợp đồng có test bốn tầng; đường dẫn Windows và Linux cùng đúng (VK-34), owner chạy lại trên Windows ở EPIC-009L.
- **Chờ:** rà soát độc lập chung của M, N, O; owner xem ở EPIC-009L.
- **Tiếp theo:** `render` (EPIC-009O nhóm 3).

## 1. Trách nhiệm và ranh giới
| Thuộc `media` | Không thuộc `media`, nhận bởi |
| :--- | :--- |
| Dựng dòng lệnh ffmpeg (`CommandBuilder`), chạy, ống `rawvideo`, xóa tệp dở khi lỗi | Quyết định hồ sơ, đếm khung, báo tiến độ: `render` |
| Đo luồng, kích thước, fps, thời lượng (`ffprobe`, lùi về `ffmpeg -i`) | So số đo với khai báo, `Finding`: `qa` |
| `EncodeProfile` (crf, trần bit rate, preset) | Đo âm lượng, trộn tiếng: `audio` |
| `MediaError`, `ToolNotFound` | Lỗi khác: mô-đun đó |

## 2. Sơ đồ
```mermaid
classDiagram
  class Encoder { <<abstract, render>> encode(frames, composition, audio, out) }
  class MediaProbe { <<abstract, qa>> facts(path) }
  class CommandBuilder { <<abstract>> build(executable, composition, audio, out, profile) }
  class FootageSource { <<abstract, core>> open(path, start, seconds, fps) }
  class FootageClip { <<abstract, core>> frame(index) layout_boxes() }
  class MotionRenderer { <<abstract, core>> render_sequence() render_still() }
  class MotionCache { <<abstract, core>> resolve_sequence() resolve_still() prune() }
  FootageSource <|-- FfmpegFootageSource
  FootageClip <|-- SequenceFootageClip
  FootageClip <|-- LazyMotionFootageClip
  MotionCache <|-- ContentAddressedMotionCache
  MotionRenderer <|-- RemotionMotionRenderer
  ContentAddressedMotionCache --> MotionRenderer
  LazyMotionFootageClip --> MotionCache
  FfmpegFootageSource --> SequenceFootageClip
  Encoder <|-- FfmpegEncoder
  CommandBuilder <|-- FfmpegCommandBuilder
  FfmpegEncoder --> CommandBuilder
  FfmpegEncoder --> EncodeProfile
  MediaProbe <|-- FfprobeProbe
  MediaProbe <|-- FfmpegInfoProbe
  MediaProbe <|-- FallbackProbe
  FallbackProbe o-- FfprobeProbe
  FallbackProbe o-- FfmpegInfoProbe
```

```mermaid
flowchart LR
  F["khung RGB (render)"] --> E["FfmpegEncoder.encode"]
  E --> W{"ffmpeg trên PATH?"}
  W -- không --> T["ToolNotFound"]
  W -- có --> B["CommandBuilder.build"]
  B --> P["Popen: stdin = ống rawvideo"]
  P --> O["tệp .mkv"]
  P -- ffmpeg lỗi hoặc nguồn khung lỗi --> D["xóa tệp dở, ném lỗi"]
```

## 3. Hợp đồng công khai
### 3.1. Kiểu dữ liệu
| Tên | Gồm | Đơn vị | Bất biến, lỗi |
| :--- | :--- | :--- | :--- |
| `EncodeProfile` | `name`, `crf`, `maxrate_kbps`, `preset`, `level` (4.1), `audio_kbps` (128), `keyframe_seconds` (2,0) | crf 0..51, kbit/s, giây | `ValueError` khi ngoài khoảng; khoảng cách khóa hình tính theo fps (`-g` = giây × fps, không còn 60 cứng, D-076); `sample()` = crf 23, 1700 kbit/s, preset medium; `final()` = crf 18, 3200 kbit/s, preset slow (đúng `QUALITY` cũ, riêng preset của `sample` là `medium` thay vì `slow`, một khác biệt chủ ý để bản nháp nhanh; chưa đo) |
| `MediaError`, `ToolNotFound` | lớp con của `VidkitError` | — | `ToolNotFound` là lỗi riêng "thiếu công cụ" để `FallbackProbe` bắt được |

### 3.2. Cổng do `media` khai báo và lớp cài đặt
| Tên | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| `CommandBuilder` (cổng) | `build(executable, composition, audio, out, profile) -> list[str]` | thuần, không gọi công cụ; `executable` đầu, đầu vào `rawvideo` rgb24 theo `composition` trên stdin, `out` cuối; **đường dẫn viết bằng `/`** trên mọi hệ điều hành (VK-34) | — |
| `EncoderChooser` (cổng) | `choose(preference: str) -> str` | nhận `auto`, `cpu`, `nvenc`, `amf`, `qsv`, trả tên codec ffmpeg hoạt động được (EPIC-014D, D-116) | `ValueError`, `MediaError` |
| `ProbingEncoderChooser(ffmpeg)` | `choose` | `cpu` trả `libx264`; `auto` thử mã hóa thật một khung hình nhỏ với các codec phần cứng (`nvenc`, `amf`, `qsv`) theo thứ tự, nếu được thì chọn, không được thì an toàn lùi về `libx264` (không bao giờ lỗi); chỉ định rõ codec phần cứng không chạy được thì báo `MediaError` kèm cách sửa (`--encoder auto` hoặc `--encoder cpu`); kết quả thử đệm trong thể hiện (EPIC-014D) | `MediaError` |
| `FfmpegCommandBuilder(codec="libx264")` | `build` | `codec` chọn `libx264` hoặc bộ mã hóa phần cứng (`h264_nvenc`, `h264_amf`, `h264_qsv`); H.264 high ở mức của hồ sơ, yuv420p, BT.709 dải tv, khóa hình mỗi 60 khung, tắt khóa theo cảnh, `-maxrate` và `-bufsize` gấp đôi theo hồ sơ, `+faststart`; khi có `audio`: AAC theo hồ sơ (mặc định 128 kbit/s), **cắt ở độ dài video (`-t`), không bao giờ ở độ dài âm thanh**: âm thanh ngắn hơn không làm video ngắn đi (rà soát độc lập 2026-11-12 tìm ra `-shortest` cắt im lặng video 3 s còn 1 s) | `ValueError` khi codec lạ |
| `FfmpegCommandBuilder(codec, subtitle, zones=())` (VK-182) | `build` | `zones` là các hình chữ nhật `(x, y, rộng, cao)` điểm ảnh của khung; mỗi cái thành một `drawbox=...:color=red@0.28:t=fill` đặt **trước** `scale` trong `-vf` (vẽ trên khung `rgb24`), để bản nháp `--safe-zone` hiện dải nền tảng che; không có vùng thì bộ lọc y như cũ; chiều rộng hay cao `<= 0` là `ValueError` | `ValueError` |
| `FfmpegEncoder(ffmpeg, profile, builder)` | `encode(frames, composition, audio, out)` | `profile` mặc định `sample()`; tìm `ffmpeg` trên PATH; mọi khung vào ống; **lỗi nguồn khung được ném lại nguyên và không để tệp dở; ffmpeg trả mã khác 0 thì xóa tệp và ném `MediaError` nêu tệp** | `ToolNotFound`, `MediaError` |
| `FfmpegSoundMixer(ffmpeg, rate)` | `mix(cues, seconds, out, loudness=None) -> Path` | cổng `SoundMixer` của `core`; mỗi cue một đầu vào, trễ tới điểm bắt đầu, chỉnh độ lợi, cộng không chuẩn hóa, đệm im lặng và cắt đúng `seconds`; WAV 48 kHz stereo. **Có `Loudness(lufs, true_peak_db)` (kiểu giá trị của `core`, mức của kênh nằm trong dữ liệu dự án, D-076) thì thêm đúng một bộ lọc `loudnorm` sau bước trộn, một lượt**; đo bằng `ebur128` trong test tích hợp: −14 LUFS ± 1,5, đỉnh không quá −1,5 dBTP. Đây chưa phải toàn bộ VK-23 (nhạc nền dưới giọng, mã `SFX-nn`) | `ToolNotFound`, `MediaError` |
| `FfmpegMeter` (cài `MediaMeter` của `qa`) | `levels`, `black`, `freeze`, `silence`, `luma` | một lượt ffmpeg mỗi câu hỏi: `ebur128`, `blackdetect`, `freezedetect`, `silencedetect`, `signalstats`; ngưỡng do bên gọi đưa vào; **`levels` đo một lần mỗi tệp** (khóa theo đường dẫn, kích thước, thời điểm sửa) nên `video-make` không chạy lại `ebur128` khi ghi bản kê (EPIC-014B) | `ToolNotFound`, `MediaError` nêu tệp |
| `FfmpegFrameGrabber` (cài `FrameGrabber`) | `grab(path, second, width)`, `grab_many(path, seconds, width)` | một khung PNG qua ống, không tệp tạm; `grab_many` chạy nhiều lượt `ffmpeg` ngắn cùng lúc (tối đa `WORKERS`), giữ thứ tự, cùng điểm ảnh với `grab`; một lượt `select` qua cả tệp đã thử, cùng điểm ảnh nhưng chậm hơn vì giải mã hết video (EPIC-014B) | `MediaError` nêu tệp và giây |
| `FfmpegFootageSource(cache, ffmpeg)` (cài `FootageSource`), `SequenceFootageClip(files, size, fps, rgba, layout_boxes)` (cài `FootageClip`) (VK-63, VK-91) | `open(path, start, seconds, fps)`; `frame(index)`, `layout_boxes()` | với tệp video: một lần gọi ffmpeg cắt JPEG vào `cache` kèm `done.txt`; với thư mục chuỗi PNG cầu nối: kiểm `bridge-manifest.json` (`000000.png`...), giữ nguyên alpha thẳng `RGBA` khi `alpha == "straight_rgba"` và trả `layout_boxes` mà không cần gọi ffmpeg | `MediaError` nêu tệp và cách sửa; `ToolNotFound` khi thiếu ffmpeg |
| `ContentAddressedMotionCache(cache_dir, renderer)` (cài `MotionCache`), `RemotionMotionRenderer(remotion_root)` (cài `MotionRenderer`) (VK-91, VK-92) | `resolve_sequence`, `prune`; `component_version`, `render_sequence`, `render_still` | băm `sha256` trên giản đồ, phiên bản component, props, token `pack.json`, độ phân giải, `fps` và băm tài nguyên cục bộ; ghi thư mục nguyên tử qua `os.replace`, dọn đệm LRU qua `prune`; `RemotionMotionRenderer` gọi `tools/vidkit/remotion/scripts/render_bridge.mjs` qua Node.js ngoại tuyến | `MediaError`, `ToolNotFound` |
| `FfmpegSoundMixer.fit(cue)` (VK-64) | trả đoạn bộ lọc cắt cue theo `seconds` rồi mờ vào ra | thứ tự trong chuỗi mỗi cue: định dạng, cắt `clip`, `atempo`, nối vòng, **`atrim=duration` và `afade`**, `volume`, `adelay`; cue không có `seconds` không thêm gì | — |
| `FfmpegPauseDetector`, `FfmpegAudioDecoder`, `FfmpegLevelMeter` (cài cổng của `audio`) | `pauses`, `decode`, `mean_db` | `silencedetect` kèm độ dài tệp; WAV đơn kênh 16 bit; `volumedetect`; `mean_db` đệm theo đường dẫn, kích thước, thời điểm sửa, không đệm lỗi (EPIC-014B) | `ToolNotFound`, `MediaError` nêu tệp |
| `FfmpegTrackCutter` (cài cổng `TrackCutter` của `audio`, VK-59) | `cut` | `ffmpeg -ss -t` ra WAV 16 bit | `MediaError` khi điểm đầu âm hay độ dài không dương |
| `FfprobeProbe`, `FfmpegInfoProbe`, `FallbackProbe` | `facts(path)` | CONTRACTS §5.3: `MediaFacts` đo từ tệp; **fps đọc từ `r_frame_rate`, trừ khi nó gấp từ 1,5 lần `avg_frame_rate` hợp lệ thì lấy trung bình** (tệp Matroska 1 khung/s báo `2/1`, VK-179; một clip đầu vào có tốc độ khung biến thiên với khoảng trống dài cũng có thể rơi vào quy tắc này và báo trung bình); `FallbackProbe` chỉ lùi khi nhận `ToolNotFound` (VK-51) | `MediaError` nêu tệp |

## 4. Phụ thuộc
Nhập `core` qua gói gốc (`Composition`, `MediaFacts`, `VidkitError`), `render` (`Encoder`), `qa` (`MediaProbe`) và thư viện chuẩn. `FfmpegEncoder` nhận `CommandBuilder` và `EncodeProfile` qua hàm khởi tạo (mặc định tạo `FfmpegCommandBuilder` cùng mô-đun). Tìm công cụ trên PATH (`shutil.which`) nằm ở bộ mã hóa, không ở bộ dựng lệnh, để bộ dựng lệnh thuần.

## 5. Hành vi và thuật toán
1. **Ống `rawvideo` (D-073).** Khung đi từ trình sinh khung vào stdin của ffmpeg, không tệp tạm. **Đo 2026-11-12 (Linux, ffmpeg 6.1.1, khung 1080 × 1920 giống hệt nhau, 90 khung):** mã hóa trọn vẹn `sample` 0,87 s và `final` 0,91 s, trong đó `Image.tobytes` của 90 khung đã tốn 0,43 s. Kết luận: ống không phải nút cổ chai, thời gian sẽ do việc dựng khung quyết định. **Giới hạn của số đo:** khung giống hệt nên x264 gần như không phải làm việc; số thật với nội dung thật chỉ có khi dựng video 07 (EPIC-009R); một máy, một lần chạy.
2. **Hai mức chất lượng (VK-32, phần chất lượng).** `sample` để duyệt nhanh, `final` để giao. Trần bit rate giữ tệp dưới 50 MiB (D-028) cho video tới khoảng hai phút (ghi chú của mã cũ, chưa đo lại).
3. **Âm thanh ngắn hơn video.** Encoder không biết độ dài âm thanh và không im lặng cắt video: video luôn đủ độ dài khai báo, âm thanh dừng sớm; kiểm âm thanh có đủ độ dài là việc của quy tắc kiểm định (`qa`, `AU-*`). Nếu ffmpeg vẫn dừng đọc khung giữa chừng (ống bị đóng) mà thoát mã 0, encoder xóa tệp và báo `MediaError` nêu số khung đã nhận.
4. **Lỗi sạch.** Trình sinh khung ném lỗi: kill ffmpeg, đóng ống, xóa tệp, ném lại lỗi gốc. ffmpeg lỗi: xóa tệp, `MediaError` nêu tệp. `BrokenPipeError` được bỏ qua để lỗi thật của ffmpeg (stderr) là thứ báo lên.
5. **Đo tệp (VK-51).** Như CONTRACTS §5.3: `ffprobe` trước, thiếu công cụ thì đọc banner của `ffmpeg -i`.

## 6. Lỗi
| Điều kiện | Lỗi | Nêu |
| :--- | :--- | :--- |
| Không thấy `ffmpeg` hay `ffprobe` | `ToolNotFound` | cách cài |
| ffmpeg trả mã khác 0, đầu ra đo được không có luồng hình, tệp không đọc được | `MediaError` | tệp, cách sửa |
| Hồ sơ ngoài khoảng | `ValueError` | lỗi lập trình |

## 7. Kế hoạch test
| Tầng | Ca kiểm | Yêu cầu |
| :--- | :--- | :--- |
| Unit | `test_command_describes_the_channel_format`, `test_quality_profiles_set_crf_and_bit_rate_cap`, `test_audio_adds_one_input_and_the_aac_stream_only_when_given`, `test_paths_are_written_with_forward_slashes`, `test_profile_rejects_nonsense` (đã có) | VK-03, VK-32, VK-34 |
| Module | `test_banner_of_a_real_clip_is_parsed`, `test_banner_without_a_video_stream_is_a_media_error_naming_the_file`, `test_fallback_used_only_when_the_tool_is_missing` (đã có) | VK-51 |
| Integration | `test_real_encoder_failure_is_a_media_error_naming_the_file`, `test_failing_frame_source_leaves_no_half_written_file`, `test_ffprobe_errors_become_media_errors_naming_the_file`, `test_both_profiles_give_a_clip_of_the_composition_with_the_cap_respected`, `test_wrong_sized_frames_are_reported_not_hung` (đã có) | VK-03, VK-32, VK-42, VK-51 |
| Contract (VK-47) | `test_every_encoder_writes_the_file_and_leaves_none_on_failure` (tầng tích hợp vì cần ffmpeg; tự tìm mọi cài đặt thật của `Encoder`, hiện chỉ `FfmpegEncoder`) (đã có) | VK-47 |

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng | Test |
| :--- | :--- | :--- |
| VK-03 | 3.2 `CommandBuilder` | `test_command_describes_the_channel_format`, `test_both_profiles_give_a_clip_of_the_composition_with_the_cap_respected` |
| VK-32 (phần chất lượng) | 3.1 `EncodeProfile` | `test_quality_profiles_set_crf_and_bit_rate_cap`; **tiến độ và dựng song song: chưa có, thuộc `render`** |
| VK-34 | 3.2 | `test_paths_are_written_with_forward_slashes` (trên Linux; Windows chưa chạy) |
| VK-42 | 3.2 `FfmpegEncoder` | các ca tích hợp ở mục 7 |
| VK-51 | 3.2 `FallbackProbe` | ba ca module ở mục 7 |
| VK-91, VK-92 | `ContentAddressedMotionCache`, `LazyMotionFootageClip`, `RemotionMotionRenderer` | `test_motion_cache_and_sequence.py` (module), `test_remotion_historical_map.py` (tích hợp) |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `media` | Giữ, tránh |
| :--- | :--- | :--- |
| `QUALITY`, `encode` | `EncodeProfile`, `FfmpegEncoder` | crf, trần bit rate, `-level 4.1`, `-sc_threshold 0`, `-bufsize`; giữ giới hạn 50 MiB (kiểm ở `qa` hoặc `project`, không ở bộ mã hóa) |
| `-threads 2` khi chạy tiến trình con | chưa có; thuộc `render` khi dựng song song | — |
| `ffmpeg`/`ffprobe` gọi rải rác | `FfmpegEncoder`, `FfprobeProbe` | Một chỗ sửa lỗi đường dẫn |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Preset `medium` của `sample` có đủ nhanh và đủ giống `final` để duyệt | EPIC-009R | đo với nội dung thật |
| Số đo ống với nội dung thật và với dựng song song | EPIC-009R | số hiện tại chỉ từ khung giống hệt |
| Kiểm 50 MiB nằm ở đâu | EPIC-009T hoặc 009U | `qa` hay `project` |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| — | chưa có | — | gộp với rà soát chung của M, N, O (D-070) |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn; test đoạn cắt tiếng chỉ kiểm độ dài | Đã sửa: test nội dung đoạn cắt (cắt từ đúng giây) ở tầng module và tầng integration; xem EPIC-009W, Notes |
| 2026-11-15 | Rà soát độc lập EPIC-014D (D-070, D-116): đa phần cứng mã hóa (NVENC/AMF/QSV) và dò tìm 1 khung | 0 chặn, 1 cần sửa (đường lùi CPU khi thiếu GPU trên Linux/CI); đã bổ sung `ProbingEncoderChooser` tự động lùi về `libx264` | Đạt; test tích hợp và test hợp đồng phủ đầy đủ |
| 2026-11-28 | Rà soát độc lập PRO-009 Phase 1A (`D-171`, `VK-91`, `VK-92`, 2 lượt, ngữ cảnh độc lập): cầu nối PNG Sequence RGBA, `ContentAddressedMotionCache`, `LazyMotionFootageClip`, `RemotionMotionRenderer`, `HistoricalMap` & bản dựng `AMN-8 SC-2` | Lượt 1: 6 chặn, 6 cần sửa, 4 nhỏ (đồng bộ hợp đồng cầu nối, tách `core`/`media`/`project`, atomic lock & `resolve_still()`, kiểm đè phụ đề `subtitles`, dùng token `pack.json`). Lượt 2: 0 chặn, 3 cần sửa (`[NF-1]` hàm Remotion `> 40` dòng, `[NF-2]` hai màu shadow/divider trong `MapLegendCard`, `[NF-3]` đồng bộ đếm dòng `note` giữa Python/MJS), 4 nhỏ (`[M-3]` bọc lỗi kiểu số, `[M-4]` thuật ngữ `PRO-009`/`media.md`) — đã sửa toàn bộ `[NF-1]..[NF-3]`, `[M-3]`, `[M-4]` | Đạt (0 chặn); `check_docs.py` (296 unit, 644 module, 44 integration), `tsc`, `VP-022_en --lint-only` và kiểm tra thị giác `1080p`/`360p` `EN/VI/RGBA` đều xanh |

## 12. Đệm chuyển động và backend GL (VK-95, VK-96, [D-176](../../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md))
- `ContentAddressedMotionCache` không tự dọn khi dựng; `prune(max_entries, max_bytes, pinned)` do `project` gọi sau pha chuyển động.
- `RemotionMotionRenderer(root, node_executable, gl)`: `render_settings()` vào khóa đệm; lỗi dựng là `MediaError`.
- `FallbackMotionCache(primary, fallback, reporter)`: `primary` lỗi dựng (không phải thiếu công cụ) thì hỏi `fallback` cùng thư mục, khóa khác.
- `prune` không xóa chuỗi được ghim hay chuỗi dùng trong `keep_recent_seconds` (mặc định 3600).
- `LazyMotionFootageClip.prepare()` dựng cả chuỗi và giữ danh sách khung. `EncodeProfile.preview()`.

## 13. Matroska và track phụ đề (VK-103, [D-186](../../../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md))

`FfmpegCommandBuilder(codec, subtitle)` và `FfmpegRemuxer` dùng chung `stream_args`: map rõ, `-c:s srt`, ngôn ngữ, tên, ba cờ `-disposition`, `-default_mode passthrough`, cắt bằng `-t`, không `-shortest`, không `-movflags`. `FfprobeProbe` và `FfmpegInfoProbe` đọc container, track phụ đề, và độ dài từ thẻ `DURATION` của luồng hình (container còn tính đuôi tiếng AAC). `FfmpegSubtitleExtractor` cài cổng `SubtitleExtractor` của `qa`.

## 14. Kho đoạn cảnh ffv1 (VK-147, VK-148, [D-205](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md))
`Ffv1SegmentStore` cài `SegmentStore` của `render`: mỗi cảnh một tệp `<khóa>.mkv` không mất dữ liệu; ghi qua ffmpeg ở dạng `.part` rồi đổi tên, đọc lại thành byte RGB thô, `delete` xóa đoạn hỏng, `read` cập nhật thời điểm dùng, `prune` bỏ tệp lâu không dùng nhất trước, `clear` xóa hết. `LocalFileFingerprintReader` cài cổng fingerprint của `scene`, băm nội dung tệp và cây thư mục có thứ tự ổn định. Test: `tests/integration/test_scene_cache.py` và `tests/module/media/test_local_file_fingerprint_reader.py`.

### Voice sidechain

`FfmpegSoundMixer` cộng tín hiệu của mọi cue voice vào một sidechain, kéo dài bằng im lặng tới cuối bản mix và chia cho từng cue BGM. Các cue voice vẫn đi nguyên vào bản mix. Trường hợp nhiều giọng và nhiều nền được kiểm trong `TestMusicDucking`.
