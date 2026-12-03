# vidkit — Thiết kế mô-đun `audio`

**Trạng thái:** v0.2 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009S; một lượt rà soát cùng loại mô hình (D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc của mô-đun:** mọi thứ về giọng đọc và phụ đề: đọc SRT và bảng lời của kịch bản, gióng câu với cảnh (EPIC-009R), **tách câu, khớp câu với khoảng nghỉ của giọng, chia phụ đề, ghi SRT** và **làm lại phụ đề khi cũ hơn giọng hay kịch bản** (VK-24); **cắt giọng theo câu rồi nối lại với khoảng nghỉ chọn được** (VK-21, VK-22); **đặt mức nhạc nền dưới giọng** (VK-23).
- **Không làm:** chạy ffmpeg (cổng do `audio` khai báo, `media` cài); trộn nhiều nguồn thành một track (`SoundMixer` ở `core`, `media` cài); luật riêng của kênh (mức nền, danh sách chữ viết tắt, khoảng nghỉ): tham số (D-076).
- **Phụ thuộc:** `core` (`SoundCue`, `VidkitError`) và thư viện chuẩn (`wave`, `array`). `media` nhập `audio` để cài các cổng (D-072); `audio` không nhập `media`.
- **Yêu cầu phục vụ:** VK-10 (gióng), VK-21, VK-22, VK-23 (phần nhạc nền và mức), VK-24, VK-42; D-076.
- **Giới hạn:** gióng câu dựa vào khoảng nghỉ của giọng (`silencedetect`), không phải nhận dạng giọng: một giọng đọc liền không nghỉ thì lỗi "thiếu khoảng nghỉ"; số khoảng nghỉ đúng chưa chứng minh câu khớp, nên có ghi chú "nghe lại" khi độ dài lệch quá 40 % so với số chữ; kiểu phụ đề tô sáng từng từ mới chừa chỗ (VK-24, mốc S); cắt giọng làm trong bộ nhớ nên giọng rất dài (nhiều giờ) chưa tối ưu; tên các câu viết tắt tiếng Anh là mặc định, ngôn ngữ khác truyền danh sách riêng.
- **Xong khi:** mọi hợp đồng có test bốn tầng; phụ đề làm lại từ giọng và kịch bản video 07 giống tệp đã duyệt (đã đo: 29 trên 29 cue, lệch 0,000 s).
- **Chờ:** rà soát độc lập chung của nhóm S và T; owner xem ở EPIC-009L.
- **Tiếp theo:** nối đo mức tệp tiếng động tự động vào dựng video thay bảng tay (EPIC-009U); phụ đề tô từng từ khi có người dùng.

## 1. Trách nhiệm và ranh giới
| Thuộc `audio` | Không thuộc `audio`, nhận bởi |
| :--- | :--- |
| Tách lời của một cảnh thành câu (danh sách viết tắt là tham số) | Danh sách viết tắt của từng ngôn ngữ: gói ngách (EPIC-009V) |
| Khớp từng cuối câu với một khoảng nghỉ của giọng (quy hoạch động) | Tìm khoảng nghỉ (`silencedetect`): `media` (`FfmpegPauseDetector`) |
| Chia câu thành phụ đề không quá 44 ký tự, gộp phụ đề dưới 0,8 giây | Ngưỡng ký tự mỗi giây của kênh: tham số |
| Cắt giọng theo câu bằng cách cắt mẫu, nối với khoảng nghỉ theo kế hoạch | Giải mã mp3 thành WAV: `media` (`FfmpegAudioDecoder`) |
| Tính độ lợi của nhạc nền dưới giọng và chặn mức ngoài khoảng | Đo mức trung bình tệp: `media` (`FfmpegLevelMeter`); trộn: `FfmpegSoundMixer` |

## 2. Sơ đồ
```mermaid
classDiagram
  class VoiceTimeline { <<abstract>> spans(scenes, voice) }
  class SentenceSplitter { <<abstract>> split(text) }
  class SentenceTimer { <<abstract>> time(sentences, pauses) }
  class PauseDetector { <<abstract>> pauses(path, noise_db, min_seconds) }
  class CaptionSplitter { <<abstract>> split(sentence, start, end) }
  class SubtitleMaker { <<abstract>> make(scenes, voice) }
  class VoiceRetimer { <<abstract>> retime(scenes, voice, plan, out) }
  class AudioDecoder { <<abstract>> decode(source, out) }
  class BedPlanner { <<abstract>> cue(path, voice_mean_db, file_mean_db, below_db) }
  VoiceTimeline <|-- PauseVoiceTimeline
  SentenceSplitter <|-- AbbreviationSentenceSplitter
  SentenceTimer <|-- PauseSentenceTimer
  CaptionSplitter <|-- CharShareCaptionSplitter
  SubtitleMaker <|-- VoiceSubtitleMaker
  VoiceRetimer <|-- WavVoiceRetimer
  BedPlanner <|-- BelowVoiceBedPlanner
  PauseVoiceTimeline o-- SentenceSplitter
  PauseVoiceTimeline o-- SentenceTimer
  PauseVoiceTimeline o-- PauseDetector
  VoiceSubtitleMaker o-- VoiceTimeline
  VoiceSubtitleMaker o-- CaptionSplitter
  WavVoiceRetimer o-- VoiceTimeline
  WavVoiceRetimer o-- AudioDecoder
```

```mermaid
flowchart LR
  S["script.md: lời từng cảnh"] --> SP["tách câu"]
  V["voice.mp3"] --> PD["tìm khoảng nghỉ (media)"]
  SP --> M["khớp cuối câu với khoảng nghỉ"]
  PD --> M
  M --> SP2["SentenceSpan: cảnh, câu, giây, khoảng nghỉ bên trong"]
  SP2 --> CAP["chia phụ đề → SRT (SrtWriter)"]
  SP2 --> CUT["cắt mẫu từng câu + nối khoảng nghỉ của kế hoạch → WAV"]
  F["cũ hơn giọng hay kịch bản?"] -.->|làm lại| CAP
```

## 3. Hợp đồng công khai
| Tên | Ký hiệu | Hợp đồng | Lỗi |
| :--- | :--- | :--- | :--- |
| `SrtReader`, `SrtWriter` | `read(path)`, `write(cues, path)` | đọc và ghi SRT; mili giây là phân số (`,5` là 0,5 giây); ghi đánh số từ 1, dấu xuống dòng Unix | `AudioError` nêu tệp |
| `MarkdownScriptVoiceReader` | `read(script)` | bảng lời theo cảnh; `\|` là một dấu gạch đứng; thẻ `[`micro-push`]` bỏ, dính chữ thì chữ giữ nguyên. Khi mục kịch bản không có hàng bảng nào, đọc kiểu mục con: mỗi cảnh là `### SC-n …` và dòng `- **Lời đọc:** …` (tên dòng là tham số `voice_label`; dòng nối tiếp được ghép bằng một dấu cách). `MarkdownPauseMarkReader` đọc cùng hai kiểu | `AudioError` |
| `WordSceneAligner` | `align`, `time_of` | cảnh bắt đầu ở giây từ đầu tiên của nó được đọc; lệch chữ, cảnh không lời, tên cảnh trùng: lỗi nêu cảnh và giây | `AudioError` |
| `AbbreviationSentenceSplitter(abbreviations)` | `split(text)` | câu kết thúc ở `.`, `?`, `!` trước chữ hoa, chữ số hay nháy; dấu nháy đóng sau chấm luôn kết thúc; viết tắt và chữ cái đầu tên không kết thúc; không mất chữ | — |
| `PauseSentenceTimer(spread, longest, reward)` | `time(sentences, pauses)` | câu đầu bắt đầu sau im lặng đầu tệp, câu cuối kết thúc ở im lặng cuối; mỗi cuối câu khác là khoảng nghỉ gần nhất chỗ số chữ dự đoán, ưu tiên nghỉ dài, thứ tự tăng (quy hoạch động, như `make_srt.py`) | `AudioError` khi ít khoảng nghỉ hơn số câu trừ một, hay dưới hai câu |
| `PauseVoiceTimeline` | `spans(scenes, voice)` | gộp tách câu, tìm khoảng nghỉ (ngưỡng −35 dB, 0,18 giây là của công cụ cũ) và khớp | `AudioError` nêu tệp giọng |
| `CharShareCaptionSplitter` | `split(sentence, start, end, pauses=())` | phụ đề tối đa 44 ký tự, đóng sớm ở dấu câu khi đã đủ 20; phụ đề chiếu dưới 0,8 giây thì gộp hay cân lại; chia giờ theo số ký tự **trên phần giọng đang nói** (khoảng nghỉ bên trong câu không tính), ranh giới rơi vào hay gần khoảng nghỉ (`reach` 0,4 giây, `punctuation_reach` 1 giây sau dấu câu) dời tới lúc giọng nói lại (VK-61); hai cạnh cách nhau ít nhất 0,2 giây (`APART`); phủ trọn câu, không hở, đủ chữ | — |
| `VoiceSubtitleMaker` | `make(scenes, voice)` | `SubtitleDraft(cues, notes)`; ghi chú "nghe lại" khi câu dài lệch quá 40 % so với số chữ, hay phụ đề đọc quá 20 ký tự mỗi giây (TX-1) | `AudioError` |
| `MtimeFreshness` | `is_stale(output, inputs)` | đúng khi thiếu tệp ra hoặc có đầu vào mới hơn; hai thời điểm bằng nhau là còn mới | `AudioError` khi thiếu đầu vào |
| `WavVoiceRetimer(timeline, decoder)` | `retime(scenes, voice, plan, out)` | giải mã một lần ra WAV đơn kênh 16 bit, mỗi đoạn là một lát mẫu nên **không đoạn nào câm** (VK-22); đoạn bắt đầu trước câu 0,04 giây, kết thúc sau 0,05 giây, không quá giữa khoảng nghỉ chung, mờ vào 12 ms ra 20 ms; chỉ các khoảng lặng do `PausePlan` đặt; `drop` bỏ câu theo số thứ tự; không chạm tệp vào | `AudioError` |
| `ClipVoiceTimeline(splitter, timer, detector, windows, …, scene_timers)` (cổng `VoiceTimeline`) | `spans(scenes, voice)`: như `PauseVoiceTimeline` nhưng từng cảnh một, chỉ khớp câu với các khoảng nghỉ trong chỗ clip của cảnh (`windows`); cảnh một câu chạy từ tiếng đầu tới tiếng cuối; `scene_timers` đổi bộ khớp cho một cảnh | `AudioError` nêu tệp giọng và cảnh |
| `LongestPauseSentenceTimer()` (cổng `SentenceTimer`) | `time(sentences, pauses)`: `n − 1` khoảng nghỉ dài nhất là chỗ kết câu, không tính độ dài chữ | `AudioError` khi thiếu khoảng nghỉ hay chỉ một câu |
| `WavSceneVoiceJoiner(decoder)` (cổng `SceneVoiceJoiner`) | `windows(clips, plan)`: chỗ (đầu, cuối) của từng clip trong tệp `join` ghi; `join(clips, plan, out)`: ghép clip giọng của từng cảnh nguyên vẹn thành một WAV đơn kênh, đầu `lead`, giữa cảnh `scene_gap`, trước cảnh cuối `before_last`, cuối `end`; lệnh `video-join-voice` (VK-54) | `AudioError` nêu clip khi không đơn kênh 16 bit, khác tần số, hay danh sách rỗng |
| `PausePlan` | giá trị | khoảng nghỉ trong cảnh 0,45, giữa cảnh 0,85, trước cảnh cuối 1,1, đầu 0,15, cuối 0,4 giây (mặc định của công cụ cũ); số âm bị từ chối | `ValueError` |
| `PauseMark`, `PacingRules`, `PacingFinding`, `SceneStats`, `PacingReport` (VK-65, `models/pacing.py`); `PauseMarkReader` và `MarkdownPauseMarkReader(heading, name_pattern, column)`; `PacingAnalyst` và `CuePacingAnalyst` | `read(script)` trả các dấu nhịp (loại, cảnh, số chữ đứng trước, không đếm thẻ khác); `analyse(texts, marks, cues, rules)` trả bảng từng cảnh và các phát hiện theo thứ tự giây | dấu ở cuối một cue so với khoảng hở tới cue sau; dấu giữa cue là `PACE-MARK`; đoạn nói liền là các cue có khoảng hở nhỏ hơn `run_break`; hơi thở là khoảng hở từ `run_break` trở lên trong một cảnh | `ValueError` với loại lạ; `AudioError` khi kịch bản không có bảng cảnh |
| `EstimatedSubtitleReader(voices, marks, script, lang, rules, rate=None)` (cổng `SubtitleReader`, D-180, VK-101) | `read(path)` | ước lượng `Cue` từ số âm tiết và dấu nhịp trong `script` theo `PacingRules` (`syllables_per_second`, `lead`, `scene_gap`; sàn 0,8 s) khi chưa có giọng | `AudioError` |
| `BelowVoiceBedPlanner(lowest, highest)` | `cue(path, voice_mean_db, file_mean_db, below_db)` | độ lợi = mức giọng − `below_db` − mức tệp, vòng lặp, từ 0 giây; `below_db` ngoài 26 đến 30 (CH-11, tham số) bị từ chối | `AudioError` nêu tệp |
| Cổng `PauseDetector`, `AudioDecoder`, `LevelMeter` | | do `media` cài (`FfmpegPauseDetector`, `FfmpegAudioDecoder`, `FfmpegLevelMeter`) | `MediaError` nêu tệp |
| Cổng `TrackCutter` (VK-59) | `cut(source, start, seconds, out)` | cắt một đoạn của tệp tiếng ra WAV, tệp nguồn không đổi | do `media` cài (`FfmpegTrackCutter`) |

## 4. Phụ thuộc
`core` qua gói gốc và thư viện chuẩn. Cổng do `audio` khai báo; `media` nhập `audio` để cài (D-072). Chỉ `project` nối các lớp lại (`voice_cli.py`: lệnh `video-subtitles` và `video-retime`).

## 5. Hành vi chính
1. **Phụ đề từ giọng và kịch bản, không nhận dạng giọng.** Lời lấy từ kịch bản (giọng đọc nguyên văn); chỉ giờ lấy từ âm thanh. Cuối mỗi câu là một khoảng nghỉ của giọng (VK-24). Hạn chế: nếu giọng đọc sai chữ hay bỏ câu, số khoảng nghỉ vẫn có thể đủ; chỉ có ghi chú "nghe lại" khi độ dài lệch, nên người nghe vẫn là chốt cuối (TX-1, quy tắc phụ đề trong `review-video`).
2. **Làm lại khi cũ.** `video-subtitles` so thời điểm sửa của tệp SRT với giọng và kịch bản; cũ hơn thì làm lại, mới hơn thì không đụng tới (không ghi đè phụ đề người đã duyệt); có ghi chú thì không ghi tệp cho tới khi có `--accept`.
3. **Cắt bằng mẫu, không bằng seek đầu ra.** Lỗi đầu của `retime_voice.py` (đoạn sau câm) đến từ cắt bằng seek đầu ra; cắt lát mẫu trong bộ nhớ loại cả loại lỗi này, và test đo mức RMS của từng câu trong tệp mới (VK-22).
4. **Nhạc nền dưới giọng.** Độ lợi tính từ mức trung bình đo của giọng và của tệp, nên nền nằm đúng chỗ dù tệp to hay nhỏ; vòng lặp (`SoundCue.loop`) để nền ngắn hơn video vẫn phát tới hết.

## 6. Lỗi
Mọi lỗi là `AudioError` (con của `VidkitError`) nêu tệp, cảnh, giây và cách sửa; lỗi đo từ `media` là `MediaError` nêu tệp.

## 7. Kế hoạch test
| Tầng | Ca |
| :--- | :--- |
| Đơn vị | tách câu (chữ viết tắt, nháy đóng, chữ cái đầu, danh sách là tham số, không mất chữ); chia phụ đề (phủ liền, đủ chữ, ngắt ở dấu câu, gộp phụ đề ngắn); quy hoạch động (đúng khoảng nghỉ, ít khoảng nghỉ, không có im lặng đầu cuối); độ lợi nhạc nền và ranh giới 26, 30 |
| Mô-đun | gióng với bộ phát hiện giả (ngưỡng hỏi đúng, lỗi nêu tệp giọng); ghi chú nghe lại; cắt và nối trên tiếng sin tổng hợp: độ dài mới, mức RMS từng câu, bỏ câu, `before_last`, WAV hai kênh bị từ chối |
| Tích hợp | ffmpeg thật: khoảng nghỉ và độ dài, giải mã mp3, mức trung bình theo độ lợi, cắt rồi làm lại phụ đề, nhạc nền vòng lặp đo ra 28 dB dưới giọng |
| Hồi quy | phụ đề làm lại cho video 07 giống tệp đã duyệt (đo tay ở EPIC-009S, 29 trên 29 cue); mili giây SRT, `\|` trong ô và thẻ dính chữ (lỗi rà soát EPIC-009R) |

## 8. Phủ yêu cầu
| Yêu cầu | Ca |
| :--- | :--- |
| VK-21 | `TestRetimer`: độ dài, bỏ câu, khoảng nghỉ trước cảnh cuối; tích hợp cắt qua ffmpeg |
| VK-22 | `test_no_piece_is_silent_after_cutting_and_each_keeps_its_own_level` |
| VK-23 | `TestMusicBed`, `TestMusicBedMix` (nền 28 dB dưới giọng trong bản trộn), `TestSoundMixerLoudness` (−14 LUFS), tiếng động theo `SFX-nn` ở bộ dựng video |
| VK-54 | `TestSceneVoiceJoiner`, `TestJoinVoiceCommand` |
| VK-25 | `TestClipAndSpeed` (`tests/unit/media/test_sound_mixer.py`), `TestClipAndSpeedMix` (cắt đoạn, tốc độ, độ lợi qua ffmpeg thật) |
| VK-24 | `TestTimelineAndSubtitles`, `TestPauseTimer`, `TestCaptions`, tích hợp cắt rồi làm lại phụ đề, `MtimeFreshness` |

## 9. Chuyển từ mã hiện nay
| Mã cũ | Nay | Ghi chú |
| :--- | :--- | :--- |
| `make_srt.py` (`pauses`, quy hoạch động, `subs`) | `PauseSentenceTimer`, `CharShareCaptionSplitter`, `VoiceSubtitleMaker`, `video-subtitles` | cùng thuật toán và số; giờ chạy với video 07 giống hệt tệp cũ |
| `retime_voice.py` | `WavVoiceRetimer`, `video-retime` | cắt mẫu thay cho ffmpeg theo từng đoạn; ra WAV (không mp3) |
| `render_lib.sentences`, `render_lib.subs` | `AbbreviationSentenceSplitter`, `CharShareCaptionSplitter` | danh sách viết tắt thành tham số |
| `mix_sfx`, `LOUD_*` | `SoundMixer` + `Loudness` (`core`, `media`), `BelowVoiceBedPlanner` | |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Đo mức tệp tiếng động tự động trong dựng video (thay bảng `sound_levels` viết tay) | EPIC-009U | cổng `LevelMeter` và `FfmpegLevelMeter` đã có |
| Ra mp3 thay vì WAV cho giọng đã cắt | khi cần | WAV đủ cho trộn; mã hóa nằm ở bước dựng |
| Phụ đề tô sáng từng từ (VK-24, mốc S) | khi có người dùng | cần thời gian từng từ, nên cần nhận dạng giọng hay căn chỉnh cưỡng bức: một công cụ mới, owner quyết |
| Cắt giọng rất dài | khi đo thấy chậm | hiện đọc cả tệp vào bộ nhớ |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Agent mới, cùng loại mô hình, ngữ cảnh riêng; 18 đột biến | 1 chặn, 9 cần sửa, 7 nhỏ; đã sửa chặn và cần sửa (xem EPIC-009S, Notes): `no.` viết thường, đầu ra trùng đầu vào, độ dài tệp từ phần đầu, tệp im lặng, nhiều test yếu | Một lượt, cùng loại mô hình |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn; 1 cần sửa: cue 0 giây khi hai ranh giới cùng dời tới một khoảng nghỉ (VK-61, tái hiện 35% ca ngẫu nhiên); 1 nhỏ: test chia theo phần giọng yếu | Đã sửa: các cạnh cách nhau ít nhất 0,2 giây, test hồi quy, test kiểm thời điểm cụ thể; phụ đề video 06 không đổi; xem EPIC-009W, Notes |

## 12. Cue giao (VK-103)

`CueClipper` / `DeliveryCueClipper`: sắp theo giờ, bỏ cue ngoài đoạn, kẹp và dời về 0, bỏ cue dài 0 ms, giữ ngắt dòng, từ chối mã đánh dấu mà `ffmpeg` sẽ đổi. `SrtWriter.write(..., keep_lines=True)` ghi SRT giao; `video-subtitles` ghi như cũ.
