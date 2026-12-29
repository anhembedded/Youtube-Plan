# LH-EN-261 — Neo nhan vat + cast giong + am thanh/karaoke

## Neo (gen truoc, duyet mau 1 sheet roi moi gen shot; chi goc/bieu cam/vat pham script dung)
- Lao Hac (~70t): gay, rau bac ngan, ao ba ba nau va, chan tran; bieu cam: cuoi hien / khoc / dau / quy xin loi. Pill nhan duoi chan, khong duong ke/mui ten, khong de mat.
- Cậu Vàng: cho vang trung binh, tai cup, vong co day thung; tu the: ngoi nhin len / nam ke chan / ngoai lai khi bi dan di.
- Ong giao (~40t, nguoi ke): ao dai den, kinh tron, so tay. Binh Tu (~35t): gay, non la day ra sau, can cau. Vo ong giao (~38t): khan den, ao nau.
- Neo boi canh: leu la xiêu + vuon nho + cong lang + cho que + phong ong giao; moi trang thai (sang/dem/mua) 1 neo.
- Prompt neo mau: "character anchor sheet, compact cells, full body + face close-up + expressions used in script only, label pill under feet, plain background, consistent face/wardrobe, no lines, no arrows, no text overlap" + mo ta tung nhan vat tren. Style: warm amber/deep-green painterly realism (khac nhau 2 ngon ngu chong reused).
- Hinh mo dau thu hut: shot SC01-1 mat lao khoc rat lon + mat Cậu Vàng nhin len, tuong phan cao, khong chu che mat. Thumbnail rieng, khong dung anchor sheet lam thumbnail.
- Rule khong che mat (PR #97 muc 13): inset/karaoke/header/badge khong de mat/than/Cậu Vàng; inset vao vung trong that tung shot, 1.4-2.8s, tat truoc punchline; QC moi shot, 1 shot FAIL sua toan ban.

## Cast TTS tieng Anh (edge-tts; moi nhan vat 1 giong, tuoi/nhip theo vai)
| Vai | Voice | Rate | Pitch |
|---|---|---|---|
| ke (teacher/narrator, ~40) | en-US-AriaNeural | -8% | +0Hz |
| lao (Old Hac, ~70) | en-US-GuyNeural | -16% | -25Hz |
| binh (Binh Tu, ~35) | en-US-GuyNeural | +4% | +10Hz |
| vo (teacher's wife, ~38) | en-US-JennyNeural | -4% | -5Hz |
| buyer (dog buyer, if split) | en-US-ChristopherNeural | -6% | -5Hz |
- Gen: `python gen_voice.py` trong thu muc nay (venv `~/workspace/.venv-jatts` o may Muse; tren PC cai `pip install edge-tts`). Script doc `LH-EN-261-script.json`, ghi `voice/VO-001.mp3...` + `voice-manifest.json` (duration ffprobe that).
- LUU Y THAT: edge-tts o may Muse 2026-12-29 loi SSL toi speech.platform.bing.com (WRONG_VERSION_NUMBER) nen CHUA gen duoc MP3 o day; PC owner/Antigravity gen + nghe mau hook/giua/cao trao truoc khi gen toan tap, owner duyet mau moi render full.
- Timing: khoa hinh/inset/karaoke theo duration that tung VO; shot 10-15s muc tieu, VO dai hon thi tach shot, khong keo hinh, khong tang toc toan bai. Chuan hoa loudness tung line, noi khong click, thi tham nghe ro.

## Nhac / thiet ke am thanh / stinger (tu tao, chim duoi giong)
- Nen: dan tranh/sao tre toi gian tu tao (AI-gen theo thiet ke nay, khai nguon goc trung thuc), volume lop nhac ~0.60 tuong doi mau 154, sidechain duck duoi giong, toan file ~-14 LUFS, true peak <= -1 dBTP.
- Phase hook/intro/daily: nhac am, stinger hai nhe (go mo + dan gay) dung punchline. Sau ban Cậu Vàng: giam stinger, nhac mong. Phase death: cat hai/stinger, chi tieng mua/gio + dan don not thua. Ending: nhac am tro lai nhe.
- SFX theo script: cho sua xa, ga keu (canh ca kho), mua tren mai la, cho, but viet so tay. Khong dung nhac ban quyen nguoi khac.

## Karaoke
- Mot dong, vung tren duoi header, nen den bo hep, highlight tu dang doc theo onset that (forced-align neu co; chua align thi ghi ro gioi han), khong o day, khong che mat/inset. Mau chu theo nhan vat co dinh theo ten vai.
