# D-213 — Chấp nhận PRO-013: `vidkit` dựng từ `timeline.json`, gỡ `scenes.json` sau Pilot 01, dựng lại bản dài EN trước

**Scope:** Project (`tools/vidkit/`), [EPIC-041](../../Tasks/epics/EPIC-041_vidkit-timeline-json/README.md)
**Date:** 2026-12-04
**Status:** Accepted
**Decided by:** Owner, chat 2026-12-04, sau khi được hỏi ba điểm của [PRO-013](../../Tasks/proposal/PRO-013.md) §5 kèm khuyến nghị: *"ok, làm tiếp việc mình đang plan"* (đồng ý, làm tiếp việc đang lên kế hoạch). Hiểu là chấp nhận cả ba khuyến nghị; owner sửa được bằng một quyết định mới.
**Answers:** [PRO-013](../../Tasks/proposal/PRO-013.md) §5

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | decided by the owner; quoted, then translated |

## 1. Context
[D-211](D-211_vidkit-timeline-source-of-truth.md) chốt timeline là gốc thời gian; [D-212](D-212_voice-split-per-line-for-all-niches.md) chốt mỗi câu một tệp. PRO-013 §5 còn ba điểm: cách làm, lúc gỡ đường cũ, video đầu tiên.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| OPT-A giữ nguyên | Không tốn công | Không giải quyết PRB-1..3 của PRO-013 | PRO-013 §3 |
| OPT-B `timeline.json` riêng của kênh, biên dịch xuống bộ vẽ hiện có | Một gốc thời gian, dùng lại lint, mix, hiệu ứng | Đổi đường nhập ở `project`, đặt âm thanh ở `audio` | PRO-013 §3 |
| OPT-C OpenTimelineIO | Chuẩn công nghiệp | Gói ngoài; không có lớp `comic-*`, lint của kênh | PRO-013 §3 |

## 3. Decision
🟢 1. **OPT-B**, hình dạng tệp ở PRO-013 §2.2 là điểm khởi đầu của thiết kế. 2. **Gỡ đường `scenes.json`** khỏi `main` sau khi Pilot 01 dựng được bằng timeline; gắn nhãn git cho phiên bản cuối còn đường cũ. 3. **Video đầu tiên:** dựng lại bản dài EN của Pilot 01 và so với `pilot01_long_4phase_v1.mkv`.

## 4. Consequences
- Mở [EPIC-041](../../Tasks/epics/EPIC-041_vidkit-timeline-json/README.md) (task A..G của PRO-013 §4). Không tốn tiền, không gói mới.
- Ảnh hưởng: EPIC-038 (Pilot 01 dựng bằng timeline), D-196 và D-209 (đường `scenes.json` được gỡ ở bước G), `C3`.
