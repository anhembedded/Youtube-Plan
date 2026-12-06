# vidkit — Thiết kế mô-đun `niche` và gói ngách

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009V; chưa qua rà soát độc lập (D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** D-076, D-077, D-082.

## At a glance
- **Việc:** tách mọi thứ riêng của một ngách khỏi lõi. Hai nửa: **mô-đun `niche`** giữ năm tình huống mẫu (hiện vật đơn, so sánh, bản đồ có đường đi, ảnh tư liệu, mốc thời gian; VK-37); **gói ngách** (`pack.json` trong thư mục ngách, đọc bởi `project`) là dữ liệu của ngách: diện mạo, font, các quy tắc lint bật và ngưỡng, ngưỡng kiểm video, kiểu phụ đề, mẫu kịch bản, khoảng nghỉ của giọng, độ lớn, nối cảnh, trần tệp ảnh, chính sách bản đồ (VK-36, VK-17).
- **Không làm:** dựng, đo, trộn (các mô-đun khác); quyết định nội dung của ngách (người viết gói).
- **Phụ đề:** gói và dự án chọn kiểu phụ đề tô từng từ (`subtitles.highlight`, VK-24, D-082).
- **Hai ngôn ngữ một dòng thời gian (VK-38):** dự án tiếng Việt trỏ `inputs.scenes` vào tệp cảnh của dự án tiếng Anh; chữ khác nhau nằm trong `{"$lang": {...}}` và bảng `phrases` của từng ngôn ngữ; độ dài cảnh theo giọng của ngôn ngữ đó.
- **Phụ thuộc:** `niche` nhập `core`, `scene`, `fx`; gói ngách sống ở `project` (gốc ghép nối) vì tham chiếu mô hình của `qa` và `audio`.
- **Yêu cầu phục vụ:** VK-17, VK-36, VK-37, VK-38; D-076, D-077.
- **Giới hạn:** gói là một tệp JSON lên một thư mục ngách, chưa có kế thừa giữa các gói; chính sách bản đồ kiểm tên lớp và tên địa danh một bản đồ **khai báo** (`"map": {...}` trong mục lớp), chưa kiểm ảnh bản đồ (người viết cảnh khai điều bản đồ vẽ, và gói bắt buộc khai báo cho hiệu ứng có bản đồ qua `map.declare_for`, nên quên khai báo là lỗi `MAP-UNDECLARED`); luật "ranh giới tỉnh chỉ vẽ với tỉnh khác của Việt Nam" cần dữ liệu địa lý nên chưa kiểm; bảng `phrases` của ngôn ngữ thứ hai phải khớp từng cụm trong lời của cảnh đó (không khớp thì lỗi nêu cảnh); tình huống mẫu dựng cảnh 3 giây bằng đúng hiệu ứng của danh mục, chưa có thẻ chữ riêng.
- **Xong khi:** gói AMN-8 tái hiện số đã nằm trong mã; một gói thứ hai khác quy tắc dựng cùng cảnh mà không sửa lõi; năm tình huống có test và dựng ra video ngắn; VP-001 và VP-002 dựng bằng một lệnh.
- **Chờ:** rà soát độc lập (D-070); owner xem ở EPIC-009L.
- **Tiếp theo:** thêm ngách thứ hai thật khi có (chỉ một thư mục và một `pack.json`).

## 1. Trách nhiệm và ranh giới
| Thuộc gói ngách (dữ liệu) | Thuộc lõi hay mô-đun khác |
| :--- | :--- |
| Màu, font, vùng an toàn, kích thước tham chiếu | Cách vẽ: `core`, `fx` |
| Quy tắc lint nào bật và ngưỡng (hình đứng, sàn sáng, dòng nguồn, chồng chữ) | Cơ chế quy tắc: `qa` |
| Ngưỡng kiểm video (−14 LUFS, đỉnh, khoảng lặng...), bước tờ ghép | Đo: `qa`, `media` |
| Kiểu phụ đề, giới hạn một phụ đề, tô từng từ | Vẽ phụ đề: `fx`; chia: `audio` |
| Mẫu kịch bản (tiêu đề bảng, tên cảnh, cột lời, chữ đánh dấu hàng bỏ), chữ viết tắt, khoảng nghỉ của giọng | Đọc kịch bản và cắt giọng: `audio` |
| Trần tệp ảnh, độ lớn đích, nối cảnh, mức nhạc nền, tiêu điểm camera, chính sách bản đồ | Nạp ảnh, trộn, dựng: các mô-đun khác |

## 2. Sơ đồ
```mermaid
flowchart LR
  P["project.json: niche = AMN-8"] --> L["JsonNichePackLoader: Docs/Niches/AMN-8_.../pack.json"]
  L --> K["NichePack: theme, lint, review, subtitles, script, voice, join, assets, map, loudness"]
  K --> C["compose_video: ngữ cảnh, quy tắc lint, trần ảnh, camera"]
  K --> V["voice_cli: khoảng nghỉ, viết tắt, phụ đề"]
  K --> R["video-review, video-make: ngưỡng kiểm, tờ ghép"]
  K --> M["trình dựng: nối cảnh, độ lớn, phụ đề, kiểm bản đồ"]
```

```mermaid
classDiagram
  class UseCase { <<abstract, niche>> build(request) Scene }
  class NichePackLoader { <<abstract, project>> load(niche) NichePack }
  class MapChecker { <<abstract, project>> check(config, scene) }
  UseCase <|-- SingleObjectUseCase
  UseCase <|-- ComparisonUseCase
  UseCase <|-- MapJourneyUseCase
  UseCase <|-- ArchivePhotoUseCase
  UseCase <|-- TimelineUseCase
  NichePackLoader <|-- JsonNichePackLoader
  MapChecker <|-- PolicyMapChecker
  PolicyMapChecker ..> MapPolicy
  JsonNichePackLoader ..> NichePack
```

## 3. Hợp đồng công khai
| Tên | Hợp đồng | Lỗi |
| :--- | :--- | :--- |
| `NichePack` và các mục (`LintSettings`, `SubtitleStyle`, `ScriptTemplate`, `VoiceSettings`, `JoinSettings`, `AssetSettings`, `MapPolicy`) | giá trị bất biến; mỗi mục có mặc định, nên gói chỉ ghi điều ngách quyết; quy tắc lint mặc định là **tắt** (lõi không có ý kiến, D-076) | `ValueError` ở hàm tạo |
| `JsonNichePackLoader(repo_root)` | `load(niche)`: kiểm **kiểu và miền** của từng giá trị (chuỗi thay cho danh sách, số thay cho chữ, bool thay cho số, giới hạn không dương, mẫu regex hỏng hay có lặp lồng lặp đều là lỗi nêu khóa); tìm `Docs/Niches/<niche>/pack.json` hay `<niche>_*/pack.json` (tên đứng trước dấu gạch dưới, không khớp tiền tố khác); giản đồ 1; khóa không ai đọc là lỗi (gõ sai không được để quy tắc tắt âm thầm); `comment` để ghi nguồn của từng số | `VidkitError` nêu tệp và khóa |
| `PolicyMapChecker(policy)` | `check({"layers": [...], "names": [...]}, scene)`: mỗi lớp cấm và mỗi tên cấm một phát hiện (không phân biệt hoa thường); `declare_for` liệt kê hiệu ứng bắt buộc khai báo bản đồ | `Finding` `MAP-LAYER`, `MAP-NAME`; lỗi `MAP-UNDECLARED` của trình dựng |
| `ComparisonUseCase`, `MapJourneyUseCase`, `ArchivePhotoUseCase`, `TimelineUseCase` | mỗi cái nhận yêu cầu của nó (`ComparisonRequest`...) và trả một cảnh theo cỡ của yêu cầu | `VidkitError` từ hiệu ứng khi dữ liệu sai |
| `{"$lang": {"vi": ...}}` trong tệp cảnh | thay bằng giá trị của ngôn ngữ dự án; thiếu ngôn ngữ là lỗi nêu tệp | `VidkitError` |
| `lang` và `phrases.<lang>` trong tệp cảnh | `lang` là ngôn ngữ các cụm `say` được viết; dự án ngôn ngữ khác tra cụm bằng `phrases.<ngôn ngữ>`; thiếu cụm là lỗi nêu cảnh và cụm | `VidkitError`; `AudioError` khi cụm không có trong lời của cảnh |

## 4. Phụ thuộc
`niche`: `core`, `scene`, `fx`. Gói ngách: `project` (đọc) và mọi nơi nhận một `NichePack`; không mô-đun thấp nào nhập `project`.

## 5. Hành vi chính
1. **Thêm một ngách = thêm một thư mục và một `pack.json`** (cùng thư mục `Docs/Niches/<ngách>/`); không sửa lõi. Test dựng cùng một tệp cảnh dưới hai gói khác quy tắc để chứng minh.
2. **Gói quyết, lõi thực hiện.** Lệnh dựng đọc gói qua `project.niche`; ngưỡng, tên font, trần tệp, mức đích không còn nằm trong mã (các ngoại lệ tương ứng ở `test_no_hard_assumptions.py` đã xóa).
3. **Tình huống mẫu** nhận dữ liệu thô (ảnh, hộp, điểm, chữ) và trả cảnh; chúng dùng hiệu ứng của danh mục nên đi qua cùng lint và cùng hồ sơ ngách.

## 6. Lỗi
`VidkitError` nêu tệp (và khóa, cảnh) kèm cách sửa.

## 7. Kế hoạch test
| Tầng | Ca |
| :--- | :--- |
| Mô-đun | gói (kiểu và miền từng giá trị, regex, tên ngách): mặc định, AMN-8 giữ số cũ, thiếu gói, khóa gõ sai, schema sai, JSON hỏng, hai thư mục một ngách, giá trị sai, tiền tố tên; chính sách bản đồ; trình dựng đọc nối cảnh, độ lớn, kiểu phụ đề từ gói và cảnh ghi đè; hai gói khác quy tắc lint; `$lang` và `phrases`; năm tình huống dựng được, vẽ được, qua lint |
| Tích hợp | năm tình huống mã hóa ra mp4 khớp bố cục; VP-002 dựng từ tệp cảnh của VP-001 và lint sạch; `video-make` trên VP-001 và VP-002 (chạy tay) |
| Hồi quy | (các lỗi cũ của video 07) |

## 8. Phủ yêu cầu
| Yêu cầu | Ca |
| :--- | :--- |
| VK-17 | `TestMapPolicy`, `test_a_map_the_niche_forbids_stops_the_build_naming_the_scene` |
| VK-36 | `TestPackLoader`, `test_a_second_pack_with_other_rules...`, `test_the_default_join_the_loudness...` |
| VK-37 | `TestSituations`, `TestSituationsToVideo` |
| VK-38 | `test_the_same_scene_file_serves_two_languages...`, `test_a_text_without_the_language...`, tích hợp VP-002 |

## 9. Chuyển từ mã hiện nay
| Mã cũ | Nay | Ghi chú |
| :--- | :--- | :--- |
| `STILL_SECONDS`, `LUMA_FLOOR`, `FOCUS_HEIGHT`, `NicheProfile("...", "BeVietnamPro")`, `DROPPED`, `MAX_IMAGE_BYTES`, ngưỡng nghỉ giọng, bước tờ ghép | `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json` | nguồn của từng số ghi ở khóa `comment` |
| `sc1` đến `sc8` của `segments.py` | các cảnh khai bằng dữ liệu (`scenes.json`) và năm tình huống mẫu | |
| `maps.py` (luật bản đồ D-022) | `MapPolicy` và `PolicyMapChecker` | chỉ phần luật; kit chưa vẽ bản đồ |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Kế thừa giữa các gói (một ngách dựa trên ngách khác) | khi có ngách thứ hai thật | hiện mỗi gói đứng riêng |
| Kiểm ảnh bản đồ thật (biên giới trong ảnh) và luật ranh giới tỉnh | khi kit vẽ bản đồ | cần dữ liệu địa lý |
| Chữ tiếng Việt trên hình của VP-002 (chỉ thẻ câu hỏi đã có bản Việt) | owner | các chữ khác dùng chữ Anh của bản gốc như kịch bản Việt hiện ghi |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn; 2 cần sửa: `SingleObjectUseCase` không kiểm dòng nguồn trống (VK-16), tình huống chưa có test lỗi; SAD và `niche.md` nói khác mã | Đã sửa: kiểm nguồn dùng chung (`requirements.py`), test `test_requirements.py`, SAD và docstring đồng bộ; xem EPIC-009W, Notes |

## 12. Presentation integration (`VK-172..174`, EPIC-042E)

`JsonEpisodeLearningLoader` phân biệt media paths (`image`, `audio_ref`, `default_sprite`, các hậu tố media) với chữ công khai. `Amn15PresentationBuilder` đọc các trường canonical `visual_example`, `character_note`, `before_after`, `your_turn.prompt/one_natural_reply`, `character_id/side/default_sprite`; giữ tương thích fixture cũ. Production mode bắt buộc paper surface, environment, hai sprite, ảnh note và bìa `booklet_pages.BK-01`; thiếu asset trả `VidkitError` nêu trường cần sửa.

Typography giữ artwork nền, nhóm đáp án trên giấy không đuôi, hỗ trợ xuống dòng; PL nhận các sentence cue đã đo qua binding, tô `highlight_span` và ghi đúng speaker. End Screen resolve bìa đã kiểm tồn tại, giữ CTA bên trái. Booklet `contain` giữ đủ mép artwork; project adapter nhúng RGB lossless và page tree tham chiếu đúng object. Chrome adapter chờ tải font/ảnh ở device scale 1. Không thêm port, package hoặc dependency arrow; các contract và sơ đồ hiện có không đổi.

Kiểm: hồi quy canonical text/media paths, production thiếu photo/sprite (`tests/unit/niche/`), PDF page/image/content references (`tests/module/project/test_vk174_pdf_references.py`), traceability, ảnh thật `3 fps`, PDF Poppler sáu trang. Rà độc lập ngữ cảnh riêng `2026-12-05`: PASS cho engineering preview handoff sau sửa loader, guard, cover và PDF; ear/phone/Studio không được tự chứng nhận.

`TPL-05` dùng khổ giấy theo nội dung (`max-width: 78%`) và chừa đệm `70 × 120 px` ở viewport mẫu; chữ dài tự xuống dòng. Kiểm câu ngắn, hai dòng và câu dài trên cùng artwork tại `paper-fit-review/`; font hiển thị `62 px` trong viewport mẫu (`VK-173`, Owner review 2026-12-05). Nội dung quá dài theo chiều dọc vẫn cần kiểm theo viewport thực tế.

**2026-12-05 — fit guard:** TPL-05 giới hạn nội dung/label; Chrome đo khung sau khi font sẵn, giảm font tới 36 px để tránh tràn và dừng có lỗi khi không fit. Áp dụng cả question/hold/reply. Integration test chạy Chrome thật; rà độc lập chưa xác nhận hình học screenshot riêng nên giữ task E mở. TPL-06 phrase/meaning 60/36 px, CTA TPL-08 36 px và PL listener brightness 0.96 theo Owner review.
