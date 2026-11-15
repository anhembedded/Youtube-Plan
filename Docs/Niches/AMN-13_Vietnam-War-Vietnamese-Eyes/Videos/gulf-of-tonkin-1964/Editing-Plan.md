# AMN-13 Gulf of Tonkin: kế hoạch biên tập nhịp (chương, nghỉ, nhạc)

| | |
|---|---|
| Version | 0.1 (2026-11-15) |
| Status | **Bản nháp để owner duyệt**; mọi con số là giá trị thử, chưa nghe thử trên giọng thật |
| Dựa trên | [Storyboard-0.3.md](Storyboard-0.3.md) (hình, âm thanh, nhạc theo cảnh), [vi/S2_script_vi.md](vi/S2_script_vi.md) 0.11, [Kit-script_vi.md](Kit-script_vi.md) (có dấu nhịp), [D-105](../../../../Decisions/D-105_vidkit-pacing-marks-and-report.md), lệnh `video-pacing` |
| Next step | Owner đọc mục 1 và 2, nói điều nào nghe không đúng ý; thu giọng thử SC-4 (cảnh nhiều dữ kiện nhất), chạy `video-pacing`, nghe lại theo mục 5 |

## 1. Cách nghĩ ngắn gọn (dành cho người không làm biên tập)
Video 18 phút là **sáu chương**, mỗi chương là một cảnh SC-1 đến SC-6. Người xem chịu được lời dẫn dài nếu **cứ khoảng 20 đến 30 giây có một chỗ thở** và **mỗi chương có hình dáng riêng**: mở (đưa vào), thân (kể), đóng (đặt lại nhịp trước chương sau). Có bốn công cụ của người biên tập:
- **Nghỉ:** im giọng đọc. Ngắn (thở), vừa (chuyển ý), dài (chuyển cảnh nhỏ), lặng (cả giọng, hình lẫn nhạc dừng, để người xem tự nghĩ).
- **Nhạc:** vào ở đầu chương, thở theo giọng, tắt ở chỗ cần lặng.
- **Hình:** đổi ảnh đúng lúc nghỉ, giữ nguyên hình qua chỗ lặng.
- **Đổi nhịp:** chỗ sự kiện dồn dập thì câu ngắn và ít nghỉ, chỗ nặng dữ kiện thì chậm, nghỉ nhiều.

Các chỗ này đã được **đánh dấu trong kịch bản** ([Kit-script_vi.md](Kit-script_vi.md), 22 dấu) bằng `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]`; bạn chỉ cần thu giọng theo đó. Lệnh `video-pacing` sẽ đo xem bạn đọc có đúng dấu không.

## 2. Bảng nghỉ (số giây là giá trị thử)
| Loại | Dấu | Khoảng (giây) | Khi nào |
|---|---|---|---|
| Ngắn | `[nghỉ ngắn]` | 0,3 đến 0,8 | Sau câu ngắn gây nhịp ("Tàu 333.", "Một người giữa biển khơi."), để người nghe kịp thấy hình |
| Vừa | `[nghỉ vừa]` | 0,8 đến 1,6 | Sau câu kết thúc bằng dấu hai chấm; sau một ý quan trọng (tiếng nổ, số liệu) |
| Dài | `[nghỉ dài]` | 1,6 đến 3,5 | Chuyển ý lớn trong chương ("Trứng chọi đá.", "Không kịp.", "Hai tường trình.", "Lệnh xuất kích được ban ra.") |
| Lặng | `[lặng]` | 2,5 đến 8 | Chỗ cả giọng, nhạc và nền ngừng: sau "Hai thủy thủ hy sinh.", trước câu hỏi cuối SC-5. Chỉ dùng ít (khoảng 3 lần cả video) để còn sức nặng |
| Giữa chương | tự động | 0,85 (mặc định); nên 1,5 đến 2,5 | Khoảng nghỉ giữa SC-n và SC-(n+1) do kit đặt khi ghép giọng (`voice.plan.scene_gap`); chưa có dấu riêng cho từng chương |

Giới hạn khác của gói ngách: **không có đoạn nói liền quá 25 giây** mà thiếu một hơi thở từ 0,8 giây (`PACE-RUN`).

## 3. Hình dáng từng chương
| Chương | Vai trò | Nhạc (xem Storyboard mục 6) | Nghỉ và nhịp | Mục tiêu hơi thở |
|---|---|---|---|---|
| SC-1 Mở | Đưa người xem vào biển, ba tàu, hai người; kết bằng câu hook | `BGM-08` vào ở "Tàu 333", tắt ở "Hai ngày sau" | Chậm, nhiều nghỉ ngắn quanh ba cái tên; hook kết bằng **lặng** (do khoảng nghỉ giữa chương, nên đặt `scene_gap` dài cho SC-1 → SC-2) | 4 đến 6 hơi thở mỗi phút |
| SC-2 Ngày 2/8 | Hai ký ức đặt cạnh nhau: lời ông Bột, rồi hồ sơ Mỹ | `BGM-09` đoạn trận (dâng dần tới "Không kịp"), `BGM-08` ở hồ sơ Mỹ | Đoạn trận câu ngắn, dồn dập, ít nghỉ rồi **lặng** sau "Hai thủy thủ hy sinh"; đoạn hồ sơ chậm hơn, nghỉ vừa giữa các dữ kiện | 4 đến 6 |
| SC-3 Đêm 4/8 | Không chắc chắn, không có ảnh | **Không nhạc**, chỉ nền biển, radar | Nghỉ ngắn và vừa, giọng thấp và đều; không nghỉ dài (để người xem không nghe như tin chắc) | 5 đến 7 |
| SC-4 Washington | Nặng dữ kiện (hai bản dịch, hai bên tranh luận) | `BGM-10` rất nhỏ, chỉ từ cuối cảnh | **Nhiều nghỉ nhất**: vừa sau mỗi ý, dài ở "Hai chiếc tàu. Hay hai con người." và "Lệnh xuất kích"; đây là chương dễ mệt tai nhất, nên thu thử đầu tiên | 7 đến 9 |
| SC-5 Ngày 5/8 | Chiến tranh vào bờ; ông Cát; nghị quyết | `BGM-08` đoạn Sông Gianh, tắt trước câu hỏi cuối | Có tiếng nổ nên nhịp nhanh hơn ở đầu; chậm lại ở ông Cát; **lặng** trước câu hỏi cuối | 5 đến 7 |
| SC-6 Kết | Hai cách nhớ; câu cuối | `BGM-11` nở dần, tắt trong 4 giây cuối | Nghỉ dài sau "Và chiến tranh đã mở rộng"; câu cuối đọc chậm nhất video | 4 đến 6 |

## 4. Nhạc thở (cách bạn làm trong giai đoạn này)
vidkit hiện đặt nhạc một mức cố định dưới giọng (28 dB) và mờ vào ra theo cảnh. **Chưa có** nhạc tự hạ khi nói và nở ra trong chỗ nghỉ dài; việc này nằm trong đề xuất bước 3 (ducking) và làm sau khi có giọng thật. Hiện bạn chỉ cần: nhạc vào ở đầu chương đã dặn, và nhạc tắt ở những chỗ `[lặng]`.

## 5. Cách đánh giá (bạn không cần rành biên tập)
Sau khi thu giọng một cảnh và chạy `video-subtitles`, chạy `video-pacing` rồi **nghe cảnh một lần, nhắm mắt**, trả lời năm câu:
1. Có chỗ nào **hụt hơi** không (người nghe muốn thở mà giọng chưa nghỉ)? Máy báo `PACE-RUN`.
2. Có chỗ nào **nghỉ lâu quá** làm mất mạch? Máy báo `PACE-LONG`.
3. Những chỗ `[lặng]` có **thật sự lặng** và người nghe có kịp nghĩ không? (Chỉ tai bạn trả lời được.)
4. Cuối chương có **chỗ đóng** (giọng chậm lại, nhạc nhỏ đi) trước khi chương sau bắt đầu không?
5. Sang chương mới có **cảm giác bắt đầu lại** (nghỉ giữa chương đủ dài, nhạc đổi) không?

Bảng số của `video-pacing` cho từng cảnh: số hơi thở mỗi phút (đối chiếu mục tiêu ở mục 3), đoạn nói liền dài nhất, các dòng `FLAG`. Nếu đạt số mà tai vẫn thấy chưa ổn, **tai thắng**: sửa dấu nhịp hoặc số giây trong `pack.json`, không sửa câu để cho đạt số.

## 6. Việc kế
| Việc | Ai | Ghi chú |
|---|---|---|
| Duyệt hình dáng chương và bảng nghỉ (mục 2, 3) | owner | nói điều nào nghe không đúng ý |
| Thu giọng thử SC-4, chạy `video-pacing`, nghe theo mục 5 | owner, rồi trợ lý chỉnh dấu | thu theo từng đoạn, nghỉ đúng dấu |
| Khoảng nghỉ riêng cho từng chương, nhạc tự hạ khi nói, cắt hình ở chỗ nghỉ | trợ lý, sau khi có giọng thật | đề xuất 3 và 4 |
