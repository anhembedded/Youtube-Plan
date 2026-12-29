# LH-JA-260 — Checklist QC 7 cong (tick kem bang chung; chua lam de trong ghi ly do)
- [x] Cong 1 Brief: build moi tieng Nhat, goc ke rieng, bam Nam Cao, hook/CTA, hai giam sau ban cho cat bi cuoi. Bang chung: LH-JA-260-KICH-BAN-SONG-SONG.md.
- [x] Cong 2 Script: 62 canh/248 shot/248 VO, shot 10-15s muc tieu, uoc tinh 51,7 phut, Viet song song tung canh, doan cam dong 7 nhip. Gioi han: loi dan phu la pool bien the (unique 115/248) — bat buoc nghe QC mau + doc lai truoc gen full, sua cau lap neu nghe nham. Quet tu nhay cam: chet/an ba chi ham y, khong mo ta bao luc chi tiet.
- [ ] Cong 3 Neo/inset: CHUA gen hinh (goi prompt san trong SHOTLIST-PROMPT.csv 248 dong ngang 2560x1440 + doc + inset). Duyet neo mau -> gen -> QC khong che mat moi shot.
- [ ] Cong 4 Voice: CHUA gen MP3 (edge-tts may Muse loi SSL 2026-12-29). PC gen mau hook/giua/cao trao -> owner duyet -> gen full -> do duration that.
- [ ] Cong 5 Test: chua render. Test ~30s ngang+doc + 5 phut dau truoc full.
- [ ] Cong 6 QC doc lap >=2 vong: chua. Gom decode scan, frame dau/giua/cao trao/cuoi/credits, LUFS/true peak, karaoke khong dung, inset khong che mat, nhan vat duoc nhac co mat, khong lap cau, khop mau duyet.
- [ ] Cong 7 Final/dang/dong goi: chua. Final ngang truoc doc sau, H.264 High/yuv420p, 30fps, AAC 48kHz; publish setup o LH-JA-260-PUBLISH-SETUP.md; chi dang sau owner duyet.
