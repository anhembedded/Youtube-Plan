# LH-JA-260 + LH-EN-261 — README render vidkit tren PC owner qua Antigravity

Trang thai that: goi san sang (script/shotlist/prompt/cast/checklist), CHUA render, CHUA gen hinh/giong full, CHUA gui mailbox tu may Muse (khong truy cap duoc PC/mailbox tu day). Khong chiem chuot/ban phim, khong gui mat khau/token. Antigravity da co token/tai khoan khac/tab hom qua — tu dung phien do, khong xin credential trong chat.

## 0. Lay du lieu
```powershell
cd D:\GitHub\Youtube-Plan
git pull origin main
git log --oneline -3
```
- Rule chuan: PR #97 https://github.com/anhembedded/Youtube-Plan/pull/97 (da merge; SHORT-FUNNEL-01 muc 12-14: bien the khac that, khong che mat, dai render PC vidkit qua mailbox). Doc muc luc rule + rule lien quan truoc khi lam, ghi log da doc.
- Goi nay: tai tu Drive (link trong INBOX/MANIFEST neu da upload; neu ghi CHUA UPLOAD thi cho parent/owner chuyen file, khong tu bia link). Kiem SHA-256 theo MANIFEST.md truoc khi dung.
- Moi ngon ngu 62 canh/248 shot/248 VO, uoc tinh 51,7 phut (shot 12,5s tb); thoi luong chot theo TTS that.

## 1. Gen giong + hinh (truoc render)
```powershell
pip install edge-tts
cd <goi>\ja-260; python gen_voice.py --sample   # nghe mau, owner duyet
python gen_voice.py                              # full sau duyet mau
cd ..\en-261; python gen_voice.py --sample; python gen_voice.py
```
- Hinh: gen neo mau duyet truoc, roi 248 hinh ngang 2560x1440 + 248 doc 1440x2560 theo SHOTLIST-PROMPT.csv (doc thiet ke lai full-frame, khong crop ngang), inset rieng theo cot inset_prompt. QC khong che mat moi shot.
- Nhac tu tao theo NEO-CAST-AM-THANH.md, chim duoi giong, ~-14 LUFS.

## 2. Tao project vidkit (timeline.json — duong hien tai cua vidkit)
```powershell
cd D:\GitHub\Youtube-Plan
.\vidkit.cmd video-doctor --repo .
# sao chep examples/sample-video lam khung project moi rieng cho tung ngon ngu/huong, khong ghi de project cu
# dung timeline.json tu script.json + voice-manifest.json (duration that) + hinh/inset/nhac; karaoke vung tren
.\vidkit.cmd video-check <project>
.\vidkit.cmd video-frame <project> --scene SC-1 --sheet
.\vidkit.cmd video-sound <project>
```
Luu y: vidkit hien tai dung `timeline.json` (scenes.json da bo, D-213); neu ban tren PC khac, chay `.\vidkit.cmd --help` + doc `tools\vidkit\docs\USAGE.md`/`TUTORIAL.md` va bao khac biet, khong goi render tuong duong la vidkit.

## 3. Render ngang truoc, doc sau (test truoc full)
```powershell
.\vidkit.cmd video-build <project-ngang> --quality sample
.\vidkit.cmd video-make <project-ngang>     # 1920x1080, 30fps, H.264 High/yuv420p, AAC 48kHz
.\vidkit.cmd video-make <project-doc>       # 1080x1920 rieng, sau khi ngang QC pass
```
Output: `build/` trong project + `build-manifest.json` canh project.json. Dat ten `LH-JA-260-VIDEO-NGANG-FINAL.mp4` / `LH-JA-260-VIDEO-DOC-FINAL.mp4` (tuong tu 261), khong nen, final lon chia phan danh so + rejoin neu can gui.

## 4. QC sau render (bat buoc truoc bao xong)
```powershell
.\vidkit.cmd video-review <file.mp4> --project <project>
ffmpeg -v error -i <file.mp4> -f null -                 # decode scan sach
ffprobe -show_streams -show_format <file.mp4>            # codec/pix_fmt/duration
ffmpeg -i <file.mp4> -af loudnorm=print_format=json -f null -   # LUFS/true peak ~-14 / <=-1 dBTP
```
Trich frame dau/giua/cao trao/cuoi/credits + frame luc inset hien; ra khong che mat/Cậu Vàng, karaoke khong dung, nhan vat duoc nhac co mat, khong lap cau, khop mau duyet. Checklist 7 cong tick kem bang chung, muc chua dat de trong ghi ly do. Khong dang khi chua owner duyet.

## 5. Mailbox MUSE-ANTIGRAVITY
- Ghi `D:\GitHub\Youtube-Plan\MUSE-ANTIGRAVITY\STATUS-LH-JA-EN-260-261.md`: buoc dang lam, %/so shot xong, loi neu co, duong dan output.
- Xong ghi `OUTBOX-LH-JA-EN-260-261.md`: link/duong dan MP4 ngang+doc, log lenh vidkit, ket qua QC decode/LUFS/frame, checklist, diem con thieu. Khong push GitHub/Drive/dang video khi chua owner duyet.
- Neu thieu file/quyen truy cap Drive/GitHub: dung, ghi ro ten file/quyen thieu vao STATUS, khong tu thay ban khac, khong xin mat khau/token.

Drive zip goi: https://drive.google.com/file/d/1rJjaNJV9GutJxKT5u-ExDGCkDUifZ9cc/view?usp=drivesdk — SHA-256 b1550f783afb823b58c97ac7ebb79408d5079306eb620b383bc6734f798ab9a3.
