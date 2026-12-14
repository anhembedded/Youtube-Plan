"""Rebuild Pilot 01 v2.27 from the local v2.26 review and production sources."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REVIEW = Path(__file__).resolve().parent
PILOT = REVIEW.parents[1]
ROOT = next(path for path in PILOT.parents if (path / "tools/vidkit").is_dir())
EN = PILOT / "long/en"
ENV = PILOT / "owner-review/pacing-pass/environment-v2.15"
BASE = REVIEW / "pilot01-v226-story-master.mp4"
LEARNING = PILOT / "owner-review/directors-cut-v224/pilot01-v224-continuous-outro-voice.mp4"
MASTER = REVIEW / "pilot01-v227-story-master.mp4"
FULL = REVIEW / "pilot01-v227-two-viewings.mp4"
PROJECT = EN / "produce/VP-037_story-comic-review-fixes"
WIDTH, HEIGHT, FPS = 854, 480, 10
STORY_END = 226.5


def ffmpeg(inputs, filters, output, *, video_rate=None, audio_rate="160k", metadata=None):
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-filter_complex_threads", "2"]
    for source in inputs:
        command.extend(["-i", str(source)])
    command.extend(["-filter_complex", ";".join(filters), "-map", "[video]"])
    if filters[-1].endswith("[audio]"):
        command.extend(["-map", "[audio]", "-c:a", "aac", "-b:a", audio_rate])
    if metadata is not None:
        command.extend(["-map_metadata", str(metadata), "-map_chapters", str(metadata)])
    command.extend(["-c:v", "h264_nvenc"])
    if video_rate:
        command.extend(["-rc", "vbr", "-b:v", video_rate, "-maxrate", "550k", "-bufsize", "950k"])
    else:
        command.extend(["-cq", "18", "-b:v", "0"])
    pending = output.with_suffix(".pending.mp4")
    subprocess.run([*command, "-movflags", "+faststart", str(pending)], check=True)
    assert pending.stat().st_size < 50 * 1024**2
    pending.replace(output)


def video_part(index, start, duration, label, effect=""):
    return (
        f"[{index}:v]trim=start={start:.3f}:duration={duration:.3f},setpts=PTS-STARTPTS,"
        f"fps={FPS},scale={WIDTH}:{HEIGHT}:flags=lanczos,setsar=1,format=yuv420p{effect}[{label}]"
    )


def freeze(duration):
    return f",trim=end_frame=1,tpad=stop_mode=clone:stop_duration={duration},trim=duration={duration}"


def audio_part(index, start, duration, label, effect=""):
    return (
        f"[{index}:a]atrim=start={start:.3f}:duration={duration:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo{effect}[{label}]"
    )


def join(parts, kind, label):
    return "".join(f"[{part}]" for part in parts) + f"concat=n={len(parts)}:v={int(kind == 'v')}:a={int(kind == 'a')}[{label}]"


def phone_card(path):
    image = Image.new("RGBA", (854, 480))
    paper_path = PILOT / "assets/images/comic-bubbles/VA-833_paper-narration.png"
    with Image.open(paper_path) as paper:
        texture = paper.crop((225, 65, 942, 355)).convert("RGB").resize((370, 445), Image.Resampling.LANCZOS)
    image.paste(texture, (470, 16))
    draw = ImageDraw.Draw(image)
    draw.rectangle((471, 17, 839, 459), outline="#4b302e", width=3)
    # Printed phone inset placed on the right; the original reaction stays in the left panel.
    draw.rounded_rectangle((555, 94, 763, 390), radius=23, fill="#382837", outline="#d6b698", width=3)
    draw.rounded_rectangle((565, 107, 753, 374), radius=17, fill="#533a4f", outline="#b68493", width=2)
    draw.rectangle((574, 134, 744, 348), fill="#eddbbd")
    draw.rounded_rectangle((636, 124, 682, 128), radius=2, fill="#d7aeb5")
    ink = "#423142"
    fonts = ROOT / "Resources/Fonts"
    draw.text((659, 171), "Cap", font=ImageFont.truetype(str(fonts / "Kalam-Bold.ttf"), 36), anchor="mm", fill=ink)
    draw.ellipse((633, 221, 685, 273), fill="#456855")
    handset = [(646, 232), (652, 230), (658, 239), (654, 245), (660, 251), (667, 255),
               (673, 250), (681, 257), (677, 264), (669, 264), (656, 256), (648, 245)]
    draw.polygon(handset, fill="#faf0dc")
    draw.text((659, 307), "Call connected", font=ImageFont.truetype(str(fonts / "NunitoSans-Variable.ttf"), 20),
              anchor="mm", fill=ink)
    image.save(path)


def build_master(scratch):
    phone = scratch / "phone.png"
    phone_card(phone)
    # Changes use v2.26 story coordinates, a 2 s café entry and a 3 s longer market entrance.
    camera = ",zoompan=z='1+0.14*(1-cos(PI*on/31))/2':x='(iw-iw/zoom)*0.85':"              "y='(ih-ih/zoom)*0.23':d=1:s=854x480:fps=10"
    shots = [
        (0, 0, 32.3, ""), (0, 32.7, .4, freeze(.4)), (0, 32.7, 1.8, ""),
        (0, 34.4, 1.3, freeze(1.3)), (0, 35.8, 34.0, ""), (0, 69.8, 3.2, camera),
        (0, 73, 7.8, ""), (1, 3.7, 2, ""), (0, 80.8, 35.6, ""),
        (0, 116.9, .5, freeze(.5)), (0, 116.9, 4.6, ""),
        (0, 122.6, 1.8, freeze(1.8)), (0, 123.3, 38.6, ""),
        (0, 161.8, .1, ""), (0, 162, 3.2, ""),
        (2, 15.4, 3.4, ""), (0, 165.6, 55.9, ""),
    ]
    filters = [video_part(idx, start, duration, f"v{i}", effect) for i, (idx, start, duration, effect) in enumerate(shots)]
    filters += ["[v3][4:v]overlay=eof_action=repeat[phone]", join(
        ["phone" if i == 3 else f"v{i}" for i in range(len(shots))], "v", "video")]
    # Keep the voiced source sample ranges intact. Only the inserted, dialogue-free shots add room tone.
    ambience = ",volume=-13dB,afade=t=in:d=0.14"
    filters += [
        audio_part(0, 0, 80.8, "a0"),
        audio_part(3, 0, 2, "a1", ambience + ",afade=t=out:st=1.75:d=0.25"),
        audio_part(0, 80.8, 84.4, "a2"),
        audio_part(5, 3, 3, "a3", ambience + ",afade=t=out:st=2.75:d=0.25"),
        audio_part(0, 165.2, 56.3, "a4"),
        join(["a0", "a1", "a2", "a3", "a4"], "a", "audio"),
    ]
    ffmpeg([BASE, ENV / "ENV05-E-v215-coffee-eyeline-and-reaction.mp4",
            ENV / "ENV07-B-v215-crossing-and-entry.mp4",
            PILOT / "assets/audio/sfx/dynamic-editing/VA-318_amb2-bed.mp3", phone,
            PILOT / "assets/audio/sfx/dynamic-editing/VA-320_market-reveal-bed.mp3"], filters, MASTER)


def author_comic():
    source = EN / "timeline.story-comic-v226.json"
    timeline = json.loads(source.read_text(encoding="utf-8"))
    timeline["comment"] = "v2.27 Comic Experience. Shared story master also runs clean in Story Replay."
    timeline["clips"]["STORY"] = "../../owner-review/comic-story-replay/pilot01-v227-story-master.mp4"
    picture = timeline["tracks"][0]["clips"][0]
    picture["duration"] = STORY_END
    picture["layer"]["span"] = [0, STORY_END]
    pictures = timeline["pictures"]
    for asset in (PILOT / "assets/images/comic-bubbles").glob("*.png"):
        pictures.setdefault(asset.stem.split("_paper-")[-1], {"file": f"../../{asset.relative_to(PILOT).as_posix()}"})

    cap = {6,7,8,15,16,17,25,27,30,32,34,35,37,41,44,47,49,52,54,56,58,60,63,64,67,69,71,73}
    self_talk = {1,2,3,4,5,10,11,12,65}
    offscreen = {15,41,51,53}
    phone = {6,7,8,9}
    authored = []
    role_map = {}
    for cue in timeline["tracks"][-1]["clips"]:
        number = int(cue["id"][1:4])
        speaker = "leo" if number == 13 else ("cap" if number in cap else "gemma")
        delivery = ("self-talk" if number in self_talk else "offscreen" if number in offscreen
                    else "phone" if number in phone else "dialogue")
        layer = cue["layer"]
        layer["max_font_ratio"] = .056
        if layer.get("target_phrase"):
            layer["hold_highlight"] = True
        if delivery == "self-talk":
            layer.update(picture="whisper", text_box_ratio=[.09,.13,.91,.78], pop_seconds=.06)
        if speaker == "gemma" and delivery == "dialogue" and layer["picture"] == "oval-right" and len(layer["text"]) < 43:
            layer.update(picture="organic", text_box_ratio=[.12,.17,.88,.72])
        changes = {
            "B004": ((.028,.680,.376,.977), "Five fifty-five!\nReady to go—"),
            "B005": ((.395,.692,.598,.909), None),
            "B006a": ((.027,.066,.307,.303), "Hey Gemma,\nI'm so sorry—"),
            "B006b": ((.708,.045,.977,.291), "Something came up\nat work."),
            "B007": ((.665,.718,.974,.983), "Can we take a\nrain check on tonight?"),
            "B008": ((.692,.738,.967,.980), "Tomorrow at ten?"),
            "B009": ((.029,.732,.347,.964), "Oh... okay. Tomorrow\nat ten works."),
            "B012": ((.075,.047,.430,.294), "You know what?\nThis isn't so bad."),
            "B013": ((.487,.339,.763,.616), "Morning, Gemma!\nCap’s already inside."),
            "B014": ((.577,.730,.984,.991), "Morning! Wait—you\ngot me coffee?"),
            "B015": ((.709,.147,.981,.343), "Cap\nYour usual."),
            "B016": ((.367,.046,.610,.315), "Sorry again\nabout last night."),
            "B017": ((.355,.042,.636,.316), "So, what did you\nend up doing?"),
            "B018": ((.011,.053,.405,.359), "I ended up eating\nnoodles and watching"),
            "B019": ((.019,.054,.396,.305), "movies in my pajamas."),
            "B021": ((.326,.018,.656,.322), "And now... I’ve got\na plan for today!"),
            "B022": ((.329,.012,.653,.277), "First, the art exhibit."),
            "B023": ((.335,.012,.648,.298), "Then lunch\nat twelve thirty,"),
            "B024": ((.318,.010,.662,.320), "the bookshop\nat one fifteen, and—"),
            "B026": ((.227,.021,.699,.215), "Yep! I checked how long\nit takes to get there."),
            "B028": ((.172,.006,.728,.205), "Oh! And there’s\na little bakery nearby."),
            "B032": ((.135,.003,.357,.140), "Gemma."),
            "B033": ((.644,.003,.851,.140), "What?"),
            "B034": ((.023,.034,.401,.299), "We don't have to\nplan every minute."),
            "B036": ((.328,.013,.668,.321), "Okay, okay. But\nthe art exhibit first?"),
            "B038": ((.029,.025,.420,.287), "Here we are! See?\nRight on time."),
            "B041": ((.716,.056,.975,.260), "Cap\nLooks like it."),
            "B042": ((.634,.029,.981,.280), "But I checked\nyesterday! Ugh..."),
            "B051": ((.650,.028,.977,.203), "Gemma\nAnother coffee mug?"),
            "B052": ((.046,.207,.231,.359), "Six."),
            "B053": ((.663,.035,.978,.210), "Gemma\nExactly."),
            "B057": ((.417,.021,.735,.283), "Oh! Cap, look\nat those posters!"),
            "B059": ((.407,.015,.750,.321), "Yes! It would look\namazing in my room."),
            "B060": ((.436,.025,.720,.287), "It definitely matches\nyour room."),
            "B061": ((.442,.026,.700,.257), "Right?! I’m\ngetting it."),
            "B062": ((.604,.690,.991,.990), "We ended up finding\nsomething even better."),
            "B063": ((.724,.093,.989,.323), "Not a bad morning."),
            "B064": ((.706,.034,.981,.304), "So... what’s next\non the schedule?"),
            "B066": ((.020,.013,.319,.270), "Actually... forget\nthe schedule."),
            "B068": ((.013,.023,.308,.275), "Yeah! Let's\nplay it by ear."),
            "B070": ((.012,.025,.298,.282), "But can we get\nice cream?"),
            "B071": ((.735,.034,.987,.260), "That's not a plan?"),
            "B072": ((.022,.044,.261,.250), "It's an idea!"),
        }
        if cue["id"] in changes:
            box, wording = changes[cue["id"]]
            layer["box_ratio"] = list(box)
            if wording:
                layer["text"] = wording
        if delivery in {"phone","offscreen"}:
            layer.update(picture="narration" if delivery == "offscreen" else "restrained",
                         text_box_ratio=[.075,.12,.925,.79], pop_seconds=.05)
        if cue["id"] == "B013":
            layer.update(picture="oval-right", text_box_ratio=[.11,.14,.90,.74])
        if cue["id"] == "B028":
            layer.update(picture="restrained", text_box_ratio=[.06,.11,.94,.80])
        if cue["id"] == "B032":
            layer["picture"] = "restrained"
        if cue["id"] == "B033":
            layer.update(picture="oval-right", text_box_ratio=[.11,.15,.9,.75])
        timings = {"B006a": (35.806,37.91), "B006b": (38.48,39.60),
                   "B007": (39.94,41.32), "B008": (41.70,42.582), "B051": (167.264,168.53)}
        if cue["id"] in timings:
            cue["start"], cue["end"] = timings[cue["id"]]
        if cue["id"] == "B006b":
            layer.update(target_phrase="Something came up", target_span=[.08,.64], hold_highlight=True)
        if cue["id"] == "B007":
            layer.update(target_phrase="take a rain check", target_span=[.16,.80], hold_highlight=True)
        additions = [(cue, speaker, delivery)]
        if cue["id"] == "B051":
            second = {"id": "B051b", "start": 168.93, "end": 170.438,
                      "layer": {**layer, "box_ratio": [.610,.027,.982,.221], "text": "Gemma\nHow many do you have now?"}}
            additions.append((second, speaker, delivery))
        for item, actor, channel in additions:
            shift = (2 if item["start"] >= 80.8 else 0) + (3 if item["start"] >= 165.2 else 0)
            item["start"], item["end"] = (round(item[key] + shift, 3) for key in ("start", "end"))
            role_map[item["id"]] = {"speaker_id": actor, "delivery": channel}
            authored.append(item)

    timeline["tracks"][-1]["clips"] = authored
    (EN / "timeline.story-comic-v227.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (REVIEW / "pilot01-v227-comic-delivery.json").write_text(json.dumps(role_map, indent=2) + "\n", encoding="utf-8")
    cfg = json.loads((EN / "produce/VP-036_story-comic-restored/project.json").read_text(encoding="utf-8"))
    cfg.update(id="VP-037", name="pilot01-story-comic-v227")
    cfg["inputs"]["timeline"] = "../../timeline.story-comic-v227.json"
    PROJECT.mkdir(exist_ok=True)
    (PROJECT / "project.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    register = PILOT / "asset-register-long-en.md"
    if "| VA-841 |" not in register.read_text(encoding="utf-8"):
        with register.open("a", encoding="utf-8") as handle:
            handle.write("\n| VA-841 | `owner-review/comic-story-replay/pilot01-v227-story-master.mp4` | v2.27 story master for both viewings, derived from VA-840 with café and market entrance footage. | In-house review | 2026-12-12 |\n")


def notebook_and_outro(scratch):
    notebook = scratch / "notebook.mp4"
    outro = scratch / "outro.mp4"
    # Each approved example remains on its original art until the next note arrives.
    holds = [(235.8,238.9,234.0), (250.7,253.9,249.0), (267.5,270.7,265.5),
             (281.4,284.4,279.6), (296.1,299.3,294.0)]
    ranges = []
    cursor = 215.8
    for start, end, sample in holds:
        ranges.append((cursor, round(start-cursor, 1), ""))
        ranges.append((sample, .1, freeze(round(end-start, 1))))
        cursor = end
    video = [video_part(0, a, d, f"n{i}", effect) for i, (a, d, effect) in enumerate(ranges)]
    video.append(join([f"n{i}" for i in range(len(ranges))], "v", "video"))
    ffmpeg([LEARNING], video, notebook)
    clips = [video_part(0,485.4,17.2,"goodbye"), video_part(0,503.2,.1,"endhold",freeze(.6)),
             video_part(0,503.2,11.4,"end"), join(["goodbye","endhold","end"],"v","video")]
    ffmpeg([LEARNING], clips, outro)
    return notebook, outro


def assemble(scratch):
    notebook, outro = notebook_and_outro(scratch)
    comic = PROJECT / "build/pilot01-story-comic-v227.mkv"
    if not comic.is_file():
        raise FileNotFoundError(comic)
    v226 = REVIEW / "pilot01-v226-two-viewings.mp4"
    # title and Jessica's supplied narration already landed together in v2.26.
    # (chapter, picture source/index, picture in, audio source/index, audio in, length)
    sections = [
        ("Comic Experience", 1, 0, 2, 0, STORY_END),
        ("The Corner Notebook", 3, 0, 0, 215.8, 83.5),
        ("Comic Recall", 0, 351.6, 0, 351.6, 74.3),
        ("Your Turn", 0, 425.9, 0, 425.9, 29.3),
        ("Story Replay", 5, 408.6, 5, 408.6, 9.5),
        (None, 2, 0, 2, 0, STORY_END),
        ("Your Takeaways", 0, 455.2, 0, 455.2, 30.2),
        ("Gemma's Signature Outro", 4, 0, 0, 485.4, 29.2),
    ]
    filters = []
    chapters = []
    elapsed = 0
    for i, (name, vp, start, ap, audio_start, duration) in enumerate(sections):
        if name:
            chapters.append((name, round(elapsed*1000)))
        filters.append(video_part(vp, start, duration, f"v{i}"))
        gain = ""
        if ap == 2:
            # Local gain reduction protects both accent hits in the shared story.
            gain = ",volume='if(between(t,31.45,31.85)+between(t,57.13,57.75),0.67,1)':eval=frame"
        if i in (1, 3, 6):
            gain += f",afade=t=out:st={duration-.18:.3f}:d=0.18"
        if i in (2, 6):
            gain += ",afade=t=in:d=0.14"
        filters.append(audio_part(ap, audio_start, duration, f"a{i}", gain))
        elapsed += duration
    filters.extend([
        join([f"v{i}" for i in range(len(sections))], "v", "video"),
        join([f"a{i}" for i in range(len(sections))], "a", "mix"),
        "[mix]aresample=192000,alimiter=limit=0.66:level=0:latency=1,aresample=48000[audio]",
    ])
    meta = REVIEW / "pilot01-v227-chapters.ffmeta"
    metadata = [";FFMETADATA1", "title=Weekend Plans - Two Story Viewings (v2.27)"]
    for i, (name, start) in enumerate(chapters):
        end = chapters[i+1][1] if i+1 < len(chapters) else round(elapsed*1000)
        metadata.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={start}", f"END={end}", f"title={name}"])
    meta.write_text("\n".join(metadata) + "\n", encoding="utf-8")
    ffmpeg([LEARNING, comic, MASTER, notebook, outro, v226, meta], filters, FULL, video_rate="430k",
           audio_rate="144k", metadata=6)
    info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_chapters", "-show_format",
                                               "-show_streams", "-of", "json", str(FULL)]))
    assert abs(float(info["format"]["duration"]) - elapsed) <= .1, info["format"]["duration"]
    assert [round(float(chapter["start_time"])*1000) for chapter in info["chapters"]] == [c[1] for c in chapters]
    print(f"{FULL.name}: {elapsed:.1f} s, {FULL.stat().st_size:,} bytes")


if __name__ == "__main__":
    import argparse
    import tempfile

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("step", choices=["master", "assemble"])
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        scratch = Path(folder)
        if args.step == "master":
            build_master(scratch)
            author_comic()
        else:
            assemble(scratch)
