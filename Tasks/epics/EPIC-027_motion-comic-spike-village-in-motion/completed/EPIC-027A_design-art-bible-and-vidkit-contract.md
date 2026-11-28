# EPIC-027A — Kiểm hợp đồng `vidkit`, lập `Art Bible v0.1` và khóa đặc tả bộ Asset cho `SPIKE-01`

**Status:** ✅ Done (2026-11-29)
**Task type:** Design
**Reasoning demand:** High — Cần chốt: (1) cách `SPIKE-01` chạy sạch trên cầu nối `PRO-009` (`D-171`) sẵn có mà không đẻ timeline/theme thứ hai; (2) hợp đồng `24 fps` vs `30 fps` và đường chạy ambience/SFX không lời thoại trong `vidkit`; (3) chuẩn hóa `Art Bible v0.1` + lược đồ metadata (`alpha`, `anchor`, `pivot`) trên cơ sở 11 ảnh seed của Owner.
**Readiness:** Ready — Đủ bài toán từ đề xuất `SPIKE-01`, 11 ảnh seed đã lưu tại `Research/Spike-01_Village-in-Motion/assets/seed/` và nền tảng `tools/vidkit/remotion/` sẵn có.
**Source:** Owner chat ngày `2026-11-29` (*"Tui cần bạn tạo epic cho tui thử pike vấn đề đó. tui cho vài assert luôn nè, có thể gen thêm"*).
**Risk:** 🟡 — Nếu bỏ qua kiểm hợp đồng `fps`/âm thanh của `vidkit` trước khi sinh ảnh, có thể phải sửa lại timing và asset về sau.
**Size:** M — Kiểm tra hợp đồng `vidkit`, viết `Art Bible v0.1` + `spike-spec.md`, và nâng `EPIC-027B` lên `Ready`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [D-097](../../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md), [D-153](../../../../Docs/Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md).

---

## 1. Context and problem

### 1.1 Context
Để thử nghiệm Motion Comic lập trình bằng code cho kênh tiếng Việt `AMN-13 VI — Hồ Sơ Bằng Tranh` (`@HoSoBangTranh`) qua đoạn phim `30s` `SPIKE-01 — A Village in Motion`, Owner đã cung cấp sẵn `11` ảnh seed ([assets/seed/README.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/README.md)). Tuy nhiên:
1. Hạ tầng Remotion (`tools/vidkit/remotion/`, `VK-91`, `VK-92`) và `Three.js` (`D-174`) **đã có sẵn** trong `vidkit` — cần đối chiếu rõ phần dùng lại so với phần viết mới cho `SPIKE-01`.
2. `JsonProjectLoader` luôn đòi `inputs` (`script`, `voice`, `subtitles`, `images`, `sounds`) và pipeline `AMN-13` chuẩn đang chạy ở `30 fps`, trong khi đề xuất Spike thử nghiệm `24 fps` và cảnh 30s thiên về ambience/SFX không lời thoại.
3. Trong 11 ảnh seed mới có nền sạch (`seed_02`), cây (`seed_11`), nhà (`seed_04`), 2 dáng đơn (`seed_06/08`) và xe Jeep `3/4` (`seed_10`) — cần khóa rõ **Art Bible v0.1** và danh sách asset còn thiếu (`WalkCycle`, bánh xe tách rời, tiền cảnh, khói/đèn dầu, mây chiều) trước khi gen hàng loạt ở `EPIC-027B`.

### 1.2 Core problems (`PRB-1..PRB-3`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không có bảng đối chiếu hợp đồng `vidkit` cho `24 fps` và cảnh không lời thoại | `video-build` mặc định kiểm khớp `voice` + `subtitles`; hầu hết clip/niche pack chạy `30 fps` | `EPIC-027D`, `vidkit` |
| PRB-2 | Chưa có Art Bible `v0.1` hợp nhất cho `16:9` Motion Comic (bảng màu, tỉ lệ, ánh sáng theo cảnh) | `Channel-vi/Visual-Style-and-Workflow.md` mới viết cho tranh tĩnh `9:16` | Độ đồng bộ `SPIKE-01` |
| PRB-3 | Asset rời hiện thiếu chuỗi bước đi, bánh xe tách rời và chuẩn Alpha/Anchor metadata | 11 ảnh seed là JPEG nền sáng/trắng hoặc Master Scene tổng hợp | `EPIC-027B`, `EPIC-027C` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/README.md` | Danh mục & kiểm toán 11 ảnh seed | Reference | Tạo `2026-11-29` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/Visual-Style-and-Workflow.md` | Style Bible *Ligne-Claire* `v1.0` (`#L1-L52`) | Authoritative | `D-153` (`2026-11-24`) |
| `Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md` | Cầu nối `PRO-009` & `tools/vidkit/remotion/` (`#L1-L43`) | Authoritative | Accepted `2026-11-28` |
| `tools/vidkit/docs/SPEC.md` | `VK-91`, `VK-92` (`#L150-L152`) | Authoritative | `v0.5` |
| `tools/vidkit/vidkit/project/impl/json_project_loader.py` | Ràng buộc `project.json` (`#L15-L65`) | Reference | Hiện hành |

### 1.4 Scope
- **In-scope:** Rà mã nguồn `vidkit` (`tools/vidkit/remotion/`, `json_project_loader.py`, `ffmpeg_encoder.py`, `project_audio_planner.py`) để chốt phương án `fps` (`24` vs `30`) & đường chạy ambience/SFX trên `vidkit`; soạn `Art Bible v0.1` cho `SPIKE-01` (dựa trên bảng màu thử nghiệm `#252820`, `#606747`, `#d7c29c`, `#967351`, `#69838a`, `#a35740` + 11 ảnh seed); chốt bảng kịch bản 3 đoạn `0–8s`, `8–20s`, `20–30s` + tùy chọn clip VFX `5s` + danh sách asset thiếu & schema JSON metadata (`alpha`, `anchor`, `pivot`); nâng `EPIC-027B` lên `Ready`.
- **Out-of-scope:** Sinh thêm ảnh hoặc viết code animation Remotion (thuộc `EPIC-027B`, `EPIC-027D`).
- **Invariants to preserve:** Không dựng timeline/theme thứ hai ngoài `vidkit`; không sửa quy trình 8 tầng hiện có; gắn nhãn rõ bối cảnh minh họa tổng hợp (không đại diện sự kiện lịch sử thật, `D-097`, `CH-16`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chốt được đường chạy `vidkit` sạch cho `SPIKE-01` | Có kết luận kiểm chứng từ mã nguồn `vidkit` cho `fps` và scene không thoại | PRB-1 |
| CR-2 | Khóa `Art Bible v0.1` + kiểm toán 11 seed + spec asset | Rõ màu, nét, ánh sáng 3 mốc (`0–8s`, `8–20s`, `20–30s`) và bảng thiếu/cần gen cho `B` | PRB-2, PRB-3 |
| CR-3 | `EPIC-027B` đạt `Readiness: Ready` | Vượt `check_docs.py` `DoR-1..7` với 0 lỗi | PRB-1..PRB-3 |

## 3. Acceptance criteria
- [x] 1. Tài liệu kiểm tra trạng thái `PRO-009` / `vidkit` chốt phương án `fps` (`24` hay `30`) và cách phối âm thanh không lời thoại đúng hợp đồng `vidkit` (`O2`, `AC3`, `D-171`).
- [x] 2. Hoàn tất `Art Bible v0.1` + đặc tả 3 cảnh `SPIKE-01` (`0–8s`, `8–20s`, `20–30s`, tùy chọn `5s` VFX) + schema chuẩn hóa PNG Alpha/Anchor cho `11` ảnh seed và các phần cần dẫn xuất thêm (`C1`, `R-14`, `D-097`).
- [x] 3. Điền đủ `DoR-1..7` và nâng `EPIC-027B` lên `Readiness: Ready`, vượt `check_docs.py` (`AC3`, `C3`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Lập hồ sơ thiết kế gọn ngay trong `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/`:
  - `01_VIDKIT_AND_PRO009_STATUS.md`: kết quả đọc kiểm trực tiếp `tools/vidkit/` (`composition.fps`, `silent/SFX` cue contract, `remotion` `components.json`, trạng thái `EPIC-024`/`025`).
  - `02_ART_BIBLE_V01.md`: hợp nhất quy chuẩn *Ligne-Claire* `Channel-vi` với 6 màu chuẩn (`#252820`, `#606747`, `#d7c29c`, `#967351`, `#69838a`, `#a35740`), quy tắc 3 dải sáng (`0–8s` ban ngày dịu, `8–20s` sinh hoạt ngoài trời, `20–30s` hoàng hôn/đèn dầu ấm trên nền lạnh), và định nghĩa schema JSON `assets_manifest.json` (`anchor_foot`, `pivot`, `z_layer`, `alpha_verified`).
  - `03_SPIKE01_SHOT_AND_ASSET_PLAN.md`: phân rã đúng 3 phân đoạn `0–8s` / `8–20s` / `20–30s` + đối chiếu từng ảnh trong `11` file `seed/` (tận dụng được file nào, file nào cần tách alpha hay gen dẫn xuất lại theo nguyên tắc *Master Scene First*).
- **Decision / authority reference:** [D-097](../../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md), [D-153](../../../../Docs/Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/` (`project/`, `audio/`, `media/`) & `remotion/` | Đọc kiểm hợp đồng `fps` (`24` vs `30`) & hỗ trợ audio ambience/SFX khi không có voice dài | Ghi rõ kết luận khả thi tại `01_VIDKIT_AND_PRO009_STATUS.md` |
| 2 | `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/` | Viết `02_ART_BIBLE_V01.md` và `03_SPIKE01_SHOT_AND_ASSET_PLAN.md` map thẳng với 11 file `seed/` | Khóa danh sách asset cần chuẩn hóa & gen thêm cho `EPIC-027B` |
| 3 | `EPIC-027B` (`incomplete/EPIC-027B_*.md`) & `TRACKING.md` | Điền trọn `DoR-1..7` cho `B`, chuyển `Readiness: Ready` | `check_docs.py` xanh, sẵn sàng chạy `B` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `vidkit` hiện đòi chỉnh sửa lớn chỉ để chạy `24 fps` (trong khi `30 fps` chạy sẵn không sửa lõi), chốt chạy Spike ở `30 fps` cho Remotion trước (hoặc chỉ đổi `composition.fps: 24` nếu mọi test `vidkit` xác nhận hỗ trợ nguyên bản).
- **Stop conditions:** Dừng báo Owner nếu phát hiện yêu cầu Spike đòi phá vỡ hợp đồng kiến trúc `vidkit` (`VK-43..50`) hoặc phải đưa cảnh chiến sự/dữ liệu lịch sử chưa xác minh vào Spike.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/01..03*.md` | Báo cáo trạng thái `PRO-009`/`vidkit`, `Art Bible v0.1` & kế hoạch asset `SPIKE-01` |
| `Tasks/epics/EPIC-027_.../incomplete/EPIC-027B_*.md` | Mở khóa `Readiness: Ready` cho `EPIC-027B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu [01_VIDKIT_AND_PRO009_STATUS.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/01_VIDKIT_AND_PRO009_STATUS.md) với mã nguồn `tools/vidkit/` (`json_project_loader.py#L59`, `ffmpeg_command_builder.py#L42-L50`, `probe_facts_checker.py#L29-L30`, `motion_bridge.py#L204`, `word_scene_aligner.py#L63-L66`, `scene_file_reader.py#L108,122`) | Chốt rõ `24 fps` chạy nguyên bản không sửa lõi & cấu hình `subtitles: false` + `voice_mean_db: -16.0` | Đọc kiểm trực tiếp mã nguồn ngày `2026-11-29`, ghi đủ số dòng tại `01_VIDKIT_AND_PRO009_STATUS.md` | Pass |
| 2 | Kiểm [02_ART_BIBLE_V01.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/02_ART_BIBLE_V01.md) & [03_SPIKE01_SHOT_AND_ASSET_PLAN.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/03_SPIKE01_SHOT_AND_ASSET_PLAN.md) đối chiếu `11` ảnh `seed/` | Khóa đủ bảng màu `#252820..#a35740`, 3 dải sáng, schema `assets_manifest.json` & danh mục cần gen thêm (`WalkCycle`, xe tách bánh, foreground, khói/đèn dầu) | Hoàn tất cả 2 tài liệu ngày `2026-11-29` | Pass |
| 3 | Chạy `python .github/scripts/status_page.py` & `python .github/scripts/check_docs.py --diff --skip-tests` | `EPIC-027B` đạt `Readiness: Ready`, exit 0 | Chạy kiểm định cuối task cùng bản chuyển sang `completed/` | Pass |

- **Independent review:** Không cần rà riêng cho bước thiết kế này; Owner trực tiếp duyệt ở cổng ghép tĩnh `EPIC-027C` trước khi animation.

## Notes (written when done)
Hoàn tất `EPIC-027A`: đã chứng minh từ mã nguồn `vidkit` rằng `composition.fps: 24`, `"subtitles": false` và `"voice_mean_db"` chạy nguyên bản không cần vá Python lõi; khóa `Art Bible v0.1` + kế hoạch `SPIKE-01`; và nâng [EPIC-027B](../incomplete/EPIC-027B_generate-and-normalize-spike-assets.md) lên `Ready`.
