# Opening · Prompt ElevenLabs cho giọng và tiếng động

Bản dựng hiện có tiếng bước chân, ping điện thoại và bàn phím đã dùng trước đây. Âm vải, tiếng chạm phụ kiện, tiếng nhấn hero và hai tiếng xịt hiện là âm dựng tạm. Sau khi có take, căn điểm bắt đầu theo hành động và waveform. Mốc dưới đây tính theo timeline bản 42.815 s.

## Giọng Gemma · Text to Dialogue

Dùng **Jessica – Playful, Bright, Warm** như các câu Gemma đã thu cho Pilot. Mỗi đoạn xuất thành file riêng. Nhập nguyên block tiếng Anh tương ứng. Canh giọng như Gemma lẩm bẩm với chính mình trong phòng và giữ khoảng nghỉ giữa các câu. Lưu trong `assets/audio/lines/`.

### Gemma ra khỏi phòng · khoảng 3.30 s

File `OPEN_GEMMA_01_weekend.mp3` · Khoảng 1.5–2.2 s, có thể nối qua đầu ô thử đồ.

```text
[bright, talking to herself] Okay, weekend. Let's do this.
```

### Gemma tìm được bộ đồ · khoảng 8.00 s

File `OPEN_GEMMA_02_thats_me.mp3` · Khoảng 1.3–1.8 s. Vào sau khi ô thứ ba đã lộ.

```text
[small delighted smile] Oh, that's so me.
```

### Gemma cười sau gag nước hoa · khoảng 18.90 s

File `OPEN_GEMMA_03_perfume_laugh.mp3` · Khoảng 0.9–1.4 s. Đặt sau khoảng im và trước hero.

```text
[short genuine chuckle, amused at herself] Okay, that's enough.
```

## Tiếng động · Sound Effects

Gen từng âm riêng ở chế độ Sound Effects. Các prompt cần âm khô, đầu tiếng rõ, đuôi ngắn, không nhạc và không tiếng người. Lưu file trong `assets/audio/sfx/`. Chọn 1 take cho mỗi dòng.

| File | Mốc đặt thử | Thời lượng | Prompt tiếng Anh |
| --- | --- | --- | --- |
| `opening-city-atmosphere.mp3` | 0.00 s, phố | 3–4 s | Quiet neighborhood street at golden hour, very distant soft traffic and a light rustle of leaves, no distinct voices, no horns, close foreground quiet, natural stereo ambience, no music. |
| `opening-bathroom-door.mp3` | 3.00 s, cửa | 0.6–0.9 s | One close, light interior wooden bathroom door opens briskly, a small latch click and a short realistic hinge movement, gentle apartment acoustics, no slam, no footsteps, no music. |
| `opening-hanger-lift.mp3` | 4.65 s, ô thử đồ đầu | 0.4–0.6 s | A single clothes hanger lifts off a bedroom wardrobe rail, a subtle hook clink and one small rustle from a shirt, close dry Foley, no music. |
| `VA-122_opening-outfit-toss.mp3` | 6.25 s, ô bỏ đồ | 0.5–0.7 s | Light cotton clothes toss through the air and fall onto a soft bed, one quiet fabric swish with a small soft fabric landing, close dry Foley, no music. |
| `VA-123_opening-glasses-click.mp3` | 10.15 s, chỉnh kính | 0.3–0.5 s | A tiny crisp plastic sunglasses temple clicks once as the glasses are nudged into place, intimate close detail, dry, no speech or music. |
| `opening-star-tap.mp3` | 11.43 s, chạm sao má | 0.2–0.4 s | One barely audible soft fingertip pat against skin, dry and close, warm texture, no room echo and no music. |
| `opening-lipstick-bag.mp3` | 12.86 s, son vào túi | 0.4–0.6 s | One lipstick tube lightly taps the inside of a small lined shoulder bag, a tiny hard click followed by fabric settling, close dry Foley, no zipper and no music. |
| `VA-126_opening-bag-strap.mp3` | 14.09 s, dây túi | 0.6–0.8 s | A short gentle pull on a laminated handbag strap caught against a wooden drawer knob, slight leather and fabric friction then a small release, intimate dry Foley, no music. |
| `opening-perfume-first.mp3` | 15.82 s, lần xịt đầu | 0.25–0.4 s | One short fine-mist perfume atomizer press, subtle fingertip click and delicate air hiss, close dry bedroom Foley, no music. |
| `opening-perfume-second.mp3` | 16.65 s, lỡ xịt lần hai | 0.45–0.6 s | One stronger fine-mist perfume atomizer press using the same type of bottle, longer air hiss and slightly louder than a light test spritz, close dry bedroom Foley, no music. |

Giữ đoạn 17.45–18.75 s yên sau hai lần xịt. Tiếng cười dùng take Jessica ở trên để nhất quán giọng Gemma.
