# Ngách và video — mỗi ngách một thư mục, mỗi video một thư mục con

## At a glance
| | |
| :--- | :--- |
| Hai ngách đang so sánh | **AMN-1** Extreme Survival & Uncharted Disasters (đã chọn ở [D-002](../Decisions/D-002_select-amn1-extreme-survival-niche.md), đang được đo lại) và **AMN-2** Dark Asian Investigative (hạng nhì, ngách án) |
| Vì sao đo lại | Chi phí hình ảnh mỗi video và kho nguồn chưa được đo ([D-010](../Decisions/D-010_reopen-niche-choice-on-visual-cost.md), [Niche-Red-Team](../Project-Management/Initiation-phase/Discover/Niche-Red-Team.md)) |
| Mỗi ngách có | `Niche.md` (nghiên cứu ngách) và `Videos/` (mỗi video một thư mục) |
| Tài liệu so sánh hai ngách | Nằm ở thư mục cổng [Discover](../Project-Management/Initiation-phase/Discover/Discover.md): [CR-22](../Project-Management/Initiation-phase/Discover/CR-22_Visual-Cost-Test.md), [Crime-Niche-Visual-Sourcing](../Project-Management/Initiation-phase/Discover/Crime-Niche-Visual-Sourcing.md), [Niche-Red-Team](../Project-Management/Initiation-phase/Discover/Niche-Red-Team.md) |

## Các ngách
| Thư mục | Ngách | Trạng thái |
| :--- | :--- | :--- |
| [AMN-1_Extreme-Survival](AMN-1_Extreme-Survival/Niche.md) | Thảm họa và sinh tồn cực hạn ở châu Á | Được chọn ở D-002 (điểm 9,25, chủ quan); đang đo lại bằng CR-22, CR-23, CR-24 |
| [AMN-2_Dark-Asian-Investigative](AMN-2_Dark-Asian-Investigative/Niche.md) | Hồ sơ vụ án và điều tra ở châu Á | Hạng nhì (điểm 9,00, chủ quan); thử nghiệm T-B nằm ở đây |
| (chưa có thư mục) | AMN-3 Oriental Rules Horror, Zhihu Drama (tiếng Việt), MN-1, MN-2, MN-3 | Đã chấm thấp hơn hoặc bị bác ở [Discover §2.6](../Project-Management/Initiation-phase/Discover/Discover.md); tạo thư mục khi có lý do đo được |
| (chưa có thư mục) | Ngách dự phòng kiểu "án Châu Á" (DS-14) | Chưa đủ bằng chứng; xem DS-14 trong Discover |

## Quy ước thư mục
```text
Docs/Niches/<mã ngách>_<tên>/
  Niche.md                      nghiên cứu ngách
  Videos/<chủ đề>-<năm>/        mỗi video một thư mục
    Facts-and-Script.md         nguồn, bảng dữ kiện F-nn, lời đọc
    Visual-Prompts.md           bảng cảnh, lời nhắc hình, hướng dẫn dựng
    Results.md                  (sau này) số đo thật của owner
```
Hồ sơ pilot Bạch Ngân giữ tên cũ của từng tệp (S1 đến S5, Pilot-Brief, Clip-Spec) vì các tài liệu và task gọi chúng theo tên đó. Vật chứng nguồn vẫn ở [Docs/Evidence](../Evidence/README.md), mã SRC ở [sổ nguồn](../README.md); không sao chép sang thư mục video.

## Video hiện có
| Ngách | Thư mục | Video | Trạng thái |
| :--- | :--- | :--- | :--- |
| AMN-1 | [baiyin-2021](AMN-1_Extreme-Survival/Videos/baiyin-2021/Pilot-Brief.md) | Pilot 13 đến 15 phút (giải chạy Bạch Ngân) | Giọng đọc đã tạo; chờ dựng và S-4, S-5 |
| AMN-1 | [ao-tai-2021-dropped](AMN-1_Extreme-Survival/Videos/ao-tai-2021-dropped/S1_ao-tai-fact-freeze.md) | Vụ Ngao Thái (đã bỏ, D-004) | Giữ làm lịch sử |
| AMN-2 | [hugjiltu-1996-2014](AMN-2_Dark-Asian-Investigative/Videos/hugjiltu-1996-2014/Facts-and-Script.md) | Thử nghiệm T-B (2 phút) | Có dữ kiện, lời đọc, lời nhắc hình; chờ owner dựng |
