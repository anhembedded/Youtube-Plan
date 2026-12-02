# EPIC-028F — Có số RAM theo từng pha khi dựng `VP-022_en --quality preview`

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Low — chạy lệnh theo thứ tự, ghi số.
**Readiness:** Ready — DoR-1..7 đủ.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)); EPIC-025C đo đỉnh RAM toàn máy 87,8 % (lạnh), 85,8 % (ấm) nhưng không theo pha.
**Risk:** 🟢 — chỉ đo; đầu ra nằm trong `build/` (Git bỏ qua).
**Size:** S — hai lần dựng khoảng 5 phút.
**Epic:** [EPIC-028](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Để quyết có giảm RAM hay không (và ở đâu), cần biết pha nào giữ đỉnh: pha chuyển động (Remotion, Chromium), dựng khung (nhiều tiến trình Python), hay mã hóa (ffmpeg). `video-build` in thời gian từng pha (`VK-95`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết pha nào dùng nhiều RAM | Chỉ đo đỉnh cả lần | Quyết định sửa sau |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/produce/VP-022_en/` | dự án | Authoritative | `27711f60` |
| `Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025C_benchmark-and-review-pipeline.md` | bảng đo | Reference | 2026-11-29 |
| `tools/vidkit/docs/benchmarks/2026-11_baseline.md` | cách ghi một bản đo | Reference | 2026-11 |

### 1.4 Scope
- **In-scope:** một tệp sampler trong thư mục scratch (không vào Git); tệp kết quả `tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md`.
- **Out-of-scope:** sửa mã; dựng `final`.
- **Invariants to preserve:** không đụng tệp đầu vào hay `build-manifest.json` của `VP-022_en` (preview không ghi manifest, VK-94); mỗi số có đơn vị, ngày, máy.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Theo pha | Mỗi pha có đỉnh RAM toàn máy (GiB và %) và tổng bộ nhớ của tiến trình con (working set, private, GiB) | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Hai lần dựng (đệm lạnh, đệm ấm) có bảng theo pha. (CR-1)
- [x] 2. Tệp kết quả ghi máy (CPU, RAM, GPU), commit, lệnh, nền RAM trước khi chạy, và kết luận pha nào giữ đỉnh. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** một vòng PowerShell lấy mẫu mỗi giây, ghi CSV; dòng in của `video-build` được gắn giờ; ghép hai nguồn theo giờ.
- **Rationale:** không cần gói mới.
- **Decision / authority reference:** nguyên tắc dự án số 7 (đo, không đoán).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Máy | Đóng ứng dụng nặng; ghi RAM trống: `Get-CimInstance Win32_OperatingSystem \| Select FreePhysicalMemory, TotalVisibleMemorySize` | Nền |
| 2 | `<scratch>\ram_sampler.ps1` | Vòng `while ($true)`: mỗi giây ghi một dòng CSV `giờ (ISO, ms), RAM dùng toàn máy GiB, tổng WorkingSet64 GiB, tổng PrivateMemorySize64 GiB` của các tiến trình tên `python`, `node`, `chrome`, `chrome-headless-shell`, `ffmpeg`; `Start-Sleep -Milliseconds 1000` | Tệp CSV lớn dần |
| 3 | Dự án | Chạy sampler ở tab khác; đệm lạnh: đổi tên tạm `build/motion_cache` thành `build/motion_cache.bak`; từ gốc repo: `.\vidkit.cmd video-build Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/produce/VP-022_en --quality preview 2>&1 \| ForEach-Object { "$(Get-Date -Format o) $_" } \| Tee-Object <scratch>\cold.log` | Log có giờ |
| 4 | Dự án | Chạy lại lệnh bước 3 (đệm ấm) vào `warm.log`; sau đó xóa `build/motion_cache` mới và đổi `motion_cache.bak` về tên cũ | Hai log |
| 5 | Ghép | Với mỗi log: tìm giờ bắt đầu và kết thúc của từng pha theo dòng in (pha chuyển động, dựng khung, mã hóa, kiểm); lấy đỉnh các cột CSV trong mỗi khoảng | Bảng theo pha |
| 6 | `tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md` | Ghi theo mẫu `2026-11_baseline.md`: máy, commit, lệnh, nền, hai bảng, kết luận một câu | Có tệp |
| 7 | Repo | `python .github/scripts/check_docs.py --diff` | 0 phát hiện |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** đệm lạnh cần Remotion; nếu `tools/vidkit/remotion/node_modules` không có, chạy `npm ci` trong `tools/vidkit/remotion` (cùng phiên bản khóa ở `package-lock.json`); nếu không được thì chỉ đo đệm ấm và ghi lý do.
- **Stop conditions:** máy hết RAM và treo (RAM toàn máy > 97 % quá 30 giây): dừng lệnh dựng, ghi số tới lúc đó; dựng báo lỗi khác thiếu Remotion.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md` | Mới |
| `tools/vidkit/docs/README.md` | Một dòng liên kết tới bản đo (nếu tệp này liệt kê bản đo) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Get-Content tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md` | Hai bảng, mỗi pha có số | Đủ 2 bảng (`222,58 s` lạnh, `49,41 s` ấm); đỉnh ở pha `render and encode` (`10,64 GiB` / `69,2 %` toàn máy, `4,08 GiB` working set / `5,24 GiB` private) | Pass |
| 2 | `git status --short Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026` | Không đổi gì | Trống (0 thay đổi), `motion_cache` đã khôi phục | Pass |

- **Independent review:** Not required (số đo, không mã).

## Notes (written when done)
- Kết quả lưu tại `tools/vidkit/docs/benchmarks/2026-12_ram-by-phase.md`. Pha `render and encode` giữ đỉnh RAM ở cả hai lần dựng.
