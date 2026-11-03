# Lời nhắc để tạo slide trên claude.ai (gói Pro)

Dùng khi muốn tạo slide thay hoặc thêm cho [đồ họa dữ liệu](README.md). Mở một cuộc trò chuyện mới trên claude.ai, dán toàn bộ khối bên dưới. Kiểm từng con số với bảng dữ kiện [S-1 v3](../../Project-Management/Initiation-phase/De-risk/S1_baiyin-fact-freeze.md) trước khi dùng; mọi số trong lời nhắc đã lấy từ đó.

```text
Create a 16:9 slide deck (10 slides) for a documentary video about the 2021 Yellow River Stone Forest 100 km mountain race in Gansu, China. The deck will be screen-recorded behind a voiceover, so each slide must be readable in 5 seconds and work on its own.

HARD RULES
- Use ONLY the facts and numbers given below. Do not add, round, estimate or "improve" any fact. If a slide seems to need a number I did not give, write "TBD" instead of inventing one.
- No photographs, no stock images, no logos, no maps copied from anywhere, no people, no names of any person. Draw everything from shapes, lines and text.
- Plain, respectful tone. Never write "died", "dead", "killed" or "body". Where needed use "did not survive". No dramatic effects, no emojis.
- Text in English. At most 25 words per slide apart from the data itself.
- Every slide ends with a small footer: "Source: official investigation report, Gansu provincial joint investigation team, 2021".

STYLE
- Background #0e1116, text #ececec, secondary text #8b949e, one accent #e5484d used only for the single most important item on a slide. Clean sans-serif (Inter or similar). Large numbers, generous space, no decoration.
- Where data shows a sequence or a comparison, draw it as a simple chart or timeline, to scale where I say so. Reveal items one at a time (click-by-click), not all at once.

SLIDES AND DATA
1. Title: "Three Warnings, One Checkpoint". Subtitle: "The Gansu mountain race, 22 May 2021".
2. The warnings (the evening before, 21 May): 16:49 special weather bulletin from the county weather station to the organisers. 21:50 wind warning from the city weather station. 22:16 wind warning from the county weather station. Both warnings were blue, the lowest of four levels.
3. The route as an altitude chart (to scale on distance, straight lines between points; add the note "Lines join checkpoint altitudes; terrain between points is not shown"). Points as km / metres: Start 0 / 1595; CP1 13 / 1589; CP2 24 / 1347; CP3 32.5 / 2230; CP4 38 / 1932; Supply 45 / 2285; CP5 54.5 / 1852; CP6 62.4 / 1679; CP7 75.5 / 1861; CP8 82.5 / 1886; Finish 96.07 / 1358. Highlight the section CP2 to CP3: +883 m in 8.5 km, and label CP3 "No supply point".
4. What each checkpoint had. Table: point, volunteers, medical staff, ambulance, supply point. CP1: 8, 3, 1, yes. CP2: 7, 3, 1, yes. CP3: 2, 0, 0, NONE (highlight). CP4: 5, 3, 1, yes. Supply: 4, 3, 1, yes. CP5: 5, 3, 1, yes. CP6: 8, 3, 1, yes. CP7: 7, 3, 1, yes. Note: CP8 and CP9 not given in the report.
5. The weather between CP2 and CP3, around noon: felt temperature -5 to -3 C (wind and rain on wet skin); average wind force 6 to 7, gusts force 8 to 9; heaviest rain 11:00 to 12:00; 3 to 5 mm in total on the CP2 to CP4 stretch. Footnote: the report says this did not reach the standard of an extreme weather event, but had a major impact on this race.
6. Timeline of 22 May, 09:00 to 16:30, to scale: 09:00 start; 10:30 rain begins; 11:50 first GPS call for help, no answer (accent); 12:17 organisers receive calls; 12:30 photo of ten people huddled together; 12:56 emergency line call; 14:10 many runners quit, no order to stop the race (accent); 15:10 a resident reports two runners down; 15:34 firefighters dispatched; 16:23 helicopter requested.
7. The 14 km: 131 runners were between CP2 and CP4 at noon. That stretch is 14 km long, with a highest point of 2230 m. Between 14:27 and 16:18 only four runners passed CP3.
8. The search (steps, not to scale): 16:50 military helicopter requested, weather does not allow it to fly. 17:00 county party secretary and nine villagers search; three runners found about 1 km from CP3. 19:00 139 people safe, 33 out of contact. 21:26 four found near CP3, three did not survive, one injured. 22:20 on-site command post set up. 01:30 (23 May) four more found between CP2 and CP3. About 06:00 army helicopter arrives, 12 sorties. 09:10 last missing runner found. 12:00 rescue declared over.
9. What the report found. Direct causes: warm clothing not required; CP3 had only two staff, no medical staff, no rescue equipment, no supply point; poor communication; weak emergency planning; warnings received but not acted on; calls for help and mass withdrawals did not lead to a decision to stop the race in time. Deeper causes: a rushed plan copied from elsewhere; weak supervision after an earlier approval step was dropped; volunteer rescue teams called up by verbal agreement; stretches with weak or no phone signal and no radio relay.
10. The numbers: 172 started, 151 safe or brought back, 21 did not survive, 8 injured. Then four questions for the viewer: Is warm and waterproof gear required, or only suggested? What is the highest point on the course, and what is there? Who is at that point, and how do they call for help? Who has the power to stop the event, and what makes them do it?

Before you build, list any fact in my text that you think is uncertain. After you build, give me a table of every number on every slide next to the number I gave you, so I can check them.
```

**Cách dùng:** sau khi có bản nháp, dán bảng đối chiếu số mà Claude trả về cho mình kiểm; xuất bản trình chiếu sang PDF hoặc .pptx rồi dựng vào timeline.
**Giới hạn:** slide do Claude tạo là sản phẩm của công cụ, bạn nên mở và xem từng slide trước khi dùng; không có gì ngăn Claude vẫn thêm chi tiết ngoài dữ liệu, nên bước đối chiếu là bắt buộc.
