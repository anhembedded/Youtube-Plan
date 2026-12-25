# EPIC-055 — Tracking

- **Epic:** [EPIC-055](README.md)
- **Status:** 🟡 In progress (1/6)
- **Target completion:** Chưa chốt ngày. Gantt minh họa thứ tự phụ thuộc.

## 1. Schedule

```mermaid
gantt
    title EPIC-055 - Vidkit Cinematic Clean Redesign
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Gates
    Contracts locked       :milestone, g1, after a, 0d
    Refactor verified      :milestone, g2, after e, 0d
    Pattern review done    :milestone, g3, after f, 0d
    section Work
    EPIC-055A contracts    :a, 2026-12-26, 1d
    EPIC-055B plate-cache  :b, after a, 2d
    EPIC-055C camera-state :c, after a b, 2d
    EPIC-055D particles    :d, after a b, 2d
    EPIC-055E audio-2pass  :e, after a, 2d
    EPIC-055F pattern-rev  :f, after b c d e, 1d
```

## 2. Task matrix

| Id | Kết quả | Phụ thuộc | Trạng thái | Bằng chứng |
| :--- | :--- | :--- | :--- | :--- |
| EPIC-055A | [Chốt thiết kế 4 hợp đồng](completed/EPIC-055A_redesign-contracts.md) | — | Done | [`Contracts.md`](../../../Docs/Evidence/EPIC-055/Contracts.md) (đã rà độc lập & vá) |
| EPIC-055B | [`PlateCache` / `sample_rgba()`](incomplete/EPIC-055B_plate-cache-rgba-sampler.md) | A | Blocked | Chưa thực thi |
| EPIC-055C | [`CameraState(t)` thống nhất](incomplete/EPIC-055C_unified-camera-state.md) | A, B | Blocked | Chưa thực thi |
| EPIC-055D | [1 đường hạt & halation 1/4 res](incomplete/EPIC-055D_particle-pipeline-quarter-halation.md) | A, B | Blocked | Chưa thực thi |
| EPIC-055E | [Audio 2-pass linear & `DialogueQC`](incomplete/EPIC-055E_audio-twopass-dialogue-qc.md) | A | Blocked | Chưa thực thi |
| EPIC-055F | [Đánh giá code change & design pattern cuối epic](incomplete/EPIC-055F_redesign-pattern-review.md) | B, C, D, E | Blocked | Chưa thực thi |

## 3. Log

| Ngày | Mục | Kết quả |
| :--- | :--- | :--- |
| 2026-12-25 | Scaffold | Lập `EPIC-055` từ đánh giá hậu `EPIC-054`, áp dụng rule mới (luôn có task cuối đánh giá redesign/design pattern: `EPIC-055F`). |
| 2026-12-25 | `EPIC-055A` Done (`1/6`) | Chốt [Contracts.md](../../../Docs/Evidence/EPIC-055/Contracts.md) sau 1 lượt rà độc lập bắt 6 bẫy kiến trúc (`PURE fx`, `DATA_ALLOWLIST`, `399/400` dòng, `tuple`, `192 kHz alimiter`, `_voice-norm.wav`). |
