# INBOX -> Antigravity (PC owner): render vidkit video dai Lao Hac Nhat 260 + Anh 261

Chao Antigravity — day la goi day du ngu canh de tai khoan khac khong thieu thong tin. Owner da co token/phien cua ban tren PC (tab hom qua); khong can va khong duoc gui mat khau/token qua chat/mailbox. Lam o nen, khong chiem chuot/ban phim cua owner.

## Viec can lam
Render vidkit 2 video dai build moi: LH-JA-260 (tieng Nhat, kenh 世界の童話 @SekaiNoDowaJP) va LH-EN-261 (tieng Anh, World of Fairy Tales — ten da duyet, kenh CHUA tao, khong bia URL). Moi ban 62 canh/248 shot/248 VO, uoc tinh 51,7 phut, ngang truoc doc sau, test mau duyet truoc full, khong dang khi chua owner duyet.

## Ngu canh chuan (doc truoc khi lam)
- Repo: anhembedded/Youtube-Plan, `git pull origin main` lay moi nhat. Rule: PR #97 https://github.com/anhembedded/Youtube-Plan/pull/97 (da merge) — bien the ngon ngu khac that khong copy-paste, KHONG CHE MAT (overlay khong de mat/than/chu the, QC moi shot), video dai render PC bang vidkit qua mailbox kem link Git/Drive. Doc muc luc rule goc + rule lien quan, ghi log.
- Ban VI dai da public la chuan chat luong tham chieu (khong clone file/timeline/hinh): https://youtu.be/XesaPeUbPao
- Goi nay gom: README-VIDKIT-ANTIGRAVITY.md (lenh tung buoc), ja-260/ + en-261/ (kich ban song song Viet, shotlist prompt ngang/doc/inset CSV, script.json, neo/cast/am thanh, publish setup, checklist 7 cong, gen_voice.py), MANIFEST.md (SHA-256).
- Khac biet chong reused: JA mo bang ban Cậu Vàng ke theo so tay ong giao, palette indigo/ochre; EN mo bang goi tien/giay vuon (flashforward) ke theo so sach lang, palette amber/green, thu tu canh/camera khac. Khong dung lai hinh/giong/hook ban VI hay cua nhau.
- Hai tinh huong dau/giua, giam sau ban Cậu Vàng, cat han bi cuoi; doan cam dong 7 nhip; inset chat lieu trong truyen (giay do/muc tau/tre), khong neon/modern; karaoke 1 dong vung tren; nhac tu tao chim duoi giong ~-14 LUFS; H.264 High/yuv420p 30fps AAC 48kHz.
- Giong edge-tts cast tung vai trong NEO-CAST-AM-THANH.md + gen_voice.py. May Muse gen loi SSL nen chua co MP3 — ban gen mau tren PC, cho owner duyet mau roi gen full, khoa timing theo duration that.

## Kiem quyen truy cap + ACK (lam truoc tien)
1. Xac nhan pull duoc main moi nhat + doc duoc PR #97/rule; tai duoc goi tu Drive link trong MANIFEST (neu ghi CHUA UPLOAD thi bao thieu file, cho owner chuyen).
2. Ghi ACK vao `D:\GitHub\Youtube-Plan\MUSE-ANTIGRAVITY\STATUS-LH-JA-EN-260-261.md`: da nhan INBOX, commit main dang dung, file nao thieu/quyen nao thieu, buoc tiep theo.
3. Cap nhat STATUS theo moc; xong ghi OUTBOX-LH-JA-EN-260-261.md (duong dan MP4, log vidkit, QC decode/LUFS/frame, checklist, diem thieu). Khong dang/push khi chua owner duyet.

## Link goi Drive (da upload 2026-12-29)
- Zip goi: https://drive.google.com/file/d/1rJjaNJV9GutJxKT5u-ExDGCkDUifZ9cc/view?usp=drivesdk (135.684 bytes, SHA-256 b1550f783afb823b58c97ac7ebb79408d5079306eb620b383bc6734f798ab9a3, nam trong cay Lao Hac Drive). Tai zip, kiem SHA-256, giai nen, doc README-VIDKIT-ANTIGRAVITY.md. Ban zip la ban truoc khi chen link nay vao INBOX; noi dung con lai giong nhau.
