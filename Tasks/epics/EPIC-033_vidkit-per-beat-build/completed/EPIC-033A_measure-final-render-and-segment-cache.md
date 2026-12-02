# EPIC-033A — Có số đo để quyết có làm đệm khung theo beat: thời gian vẽ khung 1080p và kích thước, tốc độ của một đoạn đệm không suy hao

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Low — chạy lệnh theo thứ tự và ghi số.
**Readiness:** Ready — DoR-1..7 đủ.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢 — chỉ đo; đầu ra nằm trong `build/` và thư mục scratch.
**Size:** M — một lần dựng final khoảng 10 đến 30 phút (⚠️ ước lượng).
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
[D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 chỉ cho làm phần 2 (đệm khung) khi số đo đạt. EPIC-028F đo bản preview (vẽ khung và mã hóa 29,3 s); bản final 1080p chưa có số.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết đệm khung tiết kiệm được bao nhiêu và tốn bao nhiêu đĩa | Chưa đo bản final, chưa thử mã hóa không suy hao | D-188 §3.6 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.2 (lệnh ffmpeg), §3.6 (ngưỡng) | Authoritative | Accepted |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/produce/VP-022_en/` | dự án | Authoritative | `bf8938bc` |
| `tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md` | cách ghi một bản đo | Reference | EPIC-028F |
| `tools/vidkit/docs/USAGE.md` §2 | `video-bench`, `video-frame` | Reference | `bf8938bc` |

### 1.4 Scope
- **In-scope:** tệp kết quả `tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md`; kết luận đạt hay không đạt §3.6 ghi vào README của epic.
- **Out-of-scope:** sửa mã.
- **Invariants to preserve:** không đổi tệp đầu vào của `VP-022_en`; mỗi số có đơn vị, ngày, máy; số ước lượng ghi là ước lượng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ số | Có thời gian từng pha của bản final khi đệm chuyển động ấm; thời gian vẽ khung (không mã hóa); kích thước, thời gian ghi và đọc một đoạn không suy hao; kiểm đúng byte | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Bảng pha của `video-build --quality final` (đệm chuyển động ấm) của `VP-022_en`. (CR-1)
- [x] 2. Thời gian vẽ khung riêng (ms mỗi khung từ `video-bench`, nhân số khung). (CR-1)
- [x] 3. Một đoạn 300 khung 1080 × 1920 mã hóa bằng lệnh D-188 §3.2: kích thước, thời gian ghi, thời gian đọc, và đọc lại **đúng byte**. (CR-1)
- [x] 4. Kết luận đạt hay không đạt từng ngưỡng D-188 §3.6, ghi vào tệp kết quả và Notes của epic. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** đo trên máy owner bằng lệnh có sẵn; thử đoạn đệm bằng script Python ngắn ở thư mục scratch.
- **Rationale:** cần số thật trước khi viết mã (nguyên tắc dự án số 3 và 7).
- **Decision / authority reference:** D-188 §3.6.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Máy | Ghi CPU, RAM, GPU, phiên bản ffmpeg (`ffmpeg -version` dòng đầu) và có `libx264rgb` không (`ffmpeg -hide_banner -encoders` có dòng `libx264rgb`) | Thông tin máy |
| 2 | `VP-022_en` | Từ gốc repo chạy một lần `.\vidkit.cmd video-build <dự án> --quality final` để làm ấm đệm (nếu đệm đã ấm thì bỏ qua), rồi chạy lần nữa và lưu log: `... 2>&1 \| Tee-Object <scratch>\final.log` | Log có giờ từng pha |
| 3 | `video-bench` | `.\vidkit.cmd video-bench <dự án> --profile-only --every-k 30 --format json --json-out <scratch>\bench.json` | ms mỗi khung trên một tiến trình |
| 4 | Đoạn thử | Script `<scratch>\segment_test.py`: dựng 300 khung bằng `video-frame` không được (chậm); thay vào đó lấy 300 khung liên tiếp của một cảnh từ MP4 final vừa dựng (`ffmpeg -ss <giây giữa một cảnh> -i <mp4> -frames:v 300 -f rawvideo -pix_fmt rgb24 -`) làm byte nguồn; mã hóa bằng đúng lệnh D-188 §3.2 vào `<scratch>\seg.nut`, đo thời gian; đọc lại bằng `ffmpeg -i seg.nut -fps_mode passthrough -f rawvideo -pix_fmt rgb24 -`, đo thời gian, đếm khung (phải là 300) và so byte với nguồn | Kích thước, thời gian, `identical` true/false |
| 5 | Tính | Số khung cả video × kích thước trung bình một khung đoạn = ước lượng đệm cả video (ghi là ⚠️ ước lượng); tiết kiệm khi sửa một beat ≈ vẽ khung × (1 − 1/số beat) − thời gian đọc đoạn (ghi là ước lượng) | Hai số ước lượng |
| 6 | `tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md` | Ghi theo mẫu `2026-12_ram-by-phase.md`: máy, commit, lệnh, bảng pha, bench, đoạn thử, ước lượng, kết luận §3.6 | Có tệp |
| 7 | `Tasks/epics/EPIC-033_vidkit-per-beat-build/README.md` | Thêm một dòng Notes: "Cổng §3.6: đạt / không đạt (<số>)" | Có dòng |
| 8 | Repo | `python .github/scripts/status_page.py`; `python .github/scripts/check_docs.py` | 0 phát hiện |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** ffmpeg không có `libx264rgb`: thử `-c:v ffv1 -pix_fmt bgr0` thay thế, ghi rõ trong tệp kết quả. Dựng final hỏng vì thiếu Remotion: chạy `npm ci` trong `tools/vidkit/remotion`.
- **Stop conditions:** đọc lại đoạn không đúng byte với cả `libx264rgb` và `ffv1` (thiết kế sai, báo Planner); máy hết RAM.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md` | Mới |
| `Tasks/epics/EPIC-033_vidkit-per-beat-build/README.md` | Dòng kết luận cổng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Get-Content tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md` | Bảng pha final | Bảng pha trong tệp số đo §1 | Pass |
| 2 | Cùng lệnh: `Get-Content tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md` | Có ms mỗi khung | §1: 48,5 ms một tiến trình; 24 ms mỗi khung trong lần dựng | Pass |
| 3 | `python <scratch>\segment_test.py` | In `identical: True`, kích thước, thời gian | §2: `identical: true`, 300/300 khung ở ba cảnh | Pass |
| 4 | `Select-String -Path Tasks/epics/EPIC-033_vidkit-per-beat-build/README.md -Pattern "Cổng"` | Có dòng kết luận | README epic, mục Notes | Pass |

- **Independent review:** Not required (số đo, không mã).

## Notes (written when done)
- Số đo: [2026-12_final-render-and-segment-cache.md](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md). Cổng D-188 §3.6: **không đạt** ở điều kiện tiết kiệm (ước lượng 38 đến 45 %, ngưỡng 50 %); ba điều kiện còn lại đạt.
- Khác với bước 4 của kế hoạch: đoạn thử lấy khung **vẽ thật** từ ba cảnh thay vì giải mã từ MP4 đã nén (khung nén làm sai kích thước đệm); thêm một phép đo đường dùng đệm (giải mã rồi mã hóa).
