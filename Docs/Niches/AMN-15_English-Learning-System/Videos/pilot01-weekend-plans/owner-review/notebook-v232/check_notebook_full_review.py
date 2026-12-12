from pathlib import Path
import json,subprocess,sys
import cv2
import numpy as np
from PIL import Image,ImageDraw,ImageFont

p=Path(sys.argv[1])
version="v233" if "--illustrated" in sys.argv else "v232"
d=p/f'owner-review/notebook-{version}'
replay=p/'owner-review/comic-story-replay'
target=replay/f'pilot01-{version}-notebook-full-review.mp4'
base=replay/'pilot01-v231-two-viewings.mp4'
note=d/f'notebook-{version}-voiced-cues.mp4'
measure=d/'full-review-measurements.json'
proof=json.loads(measure.read_text(encoding='utf-8'))
caps={path:cv2.VideoCapture(str(path)) for path in (target,base,note)}
font=ImageFont.truetype('Resources/Fonts/NunitoSans-Variable.ttf',14)

def frame(path,t):
    cap=caps[path]
    fps=cap.get(cv2.CAP_PROP_FPS)
    cap.set(cv2.CAP_PROP_POS_FRAMES,round(t*fps))
    ok,img=cap.read()
    assert ok,(path.name,t)
    return img
def shrunk(img):
    return cv2.resize(img,(100,56),interpolation=cv2.INTER_AREA).astype(np.float32)
def build_board(name,samples):
    sheet=Image.new('RGB',(1056,156*((len(samples)+3)//4)),'#2d2330')
    d=ImageDraw.Draw(sheet)
    for i,(at,label) in enumerate(samples):
        x=i%4*264
        y=i//4*156
        image=cv2.cvtColor(cv2.resize(frame(target,at),(256,144),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
        sheet.paste(Image.fromarray(image),(x,y))
        d.text((x+2,y+140),f'{int(at)//60:02d}:{at%60:04.1f}  {label}',font=font,fill='#fef1db')
    sheet.save(measure.parent/name,quality=91)

before,after=[c['start'] for c in proof['chapters'][1:3]]
old_end=310.0
offset=after-old_end
samples=[]
for at in [1.2,8.7,26.8,27.5,40.5,65.8,110.2,166.9,221.6,225.6,310.2,340.7,385.5,418.8,451.8,488.4,552.6,640.1,655.0,690.7,705.3]:
    expected=at
    actual=at if at<before else at+offset
    samples.append((actual,base,expected))
nb=json.loads((d/'voiced-measurements.json').read_text(encoding='utf-8'))
pages=[(before+1.2,"Notebook intro")]
for row in nb['draft_note_intervals']:
    times=[(row['start']+.60,'Story'),(row['pickup_cues'][0]['start']+.40,'Example 1'),
           (row['pickup_cues'][-2]['start']+.48,'Example 2'),(row['pickup_cues'][-1]['start']+.90,'Usage')]
    for t,label in times:
        pages.append((before+t,label))
        samples.append((before+t,note,t))
errors=[]
for at,src,t in samples:
    err=float(np.abs(shrunk(frame(target,at))-shrunk(frame(src,t))).mean())
    assert err<12,(at,src.name,t,err)
    errors.append(err)

joins=[(0.5,'Opening')]
for ch in proof['chapters'][1:]:
    t=ch['start']
    joins.extend([(t-.35,'Outgoing'),(t+.35,ch['name'][:20])])
joins.extend([(proof['replay_story_at']-.3,'Replay lead'),(proof['replay_story_at']+.3,'Story without bubble'),
              (proof['chapters'][-1]['end']-1,'End Screen')])
build_board('full-review-chapter-boundaries.jpg',joins)
build_board('full-review-notebook-five-notes.jpg',pages)

def pcm(path,start,duration=.62):
    args=['ffmpeg','-v','error','-ss',f'{start:.6f}','-i',str(path),'-t',str(duration),
          '-map','0:a:0','-ar','16000','-ac','1','-f','f32le','-']
    return np.frombuffer(subprocess.check_output(args),np.float32)
audio_marks=[(6.55,base,6.55),(64.5,base,64.5),(after+.3,base,310.3),
             (before+38.6,note,38.6),(before+68,note,68),(before+148.1,note,148.1),
             (offset+410.5,base,410.5),(offset+450.3,base,450.3)]
audio_results=[]
for at,src,t in audio_marks:
    expected=pcm(src,t)
    measured=pcm(target,at-.012,.644)
    candidates=[np.corrcoef(measured[i:i+len(expected)],expected)[0,1]
                for i in range(0,len(measured)-len(expected)+1,8)]
    best=max((value,i) for i,value in enumerate(candidates) if np.isfinite(value))
    assert best[0]>.80,(at,src.name,best)
    audio_results.append({'start':at,'correlation':round(float(best[0]),4),'offset_ms':round(best[1]*.5-12,1)})
proof['timing_photo_matches']={'sample_count':len(errors),'max_mean_pixel_difference':round(max(errors),2)}
proof['timing_audio_matches']=audio_results
measure.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(proof['timing_photo_matches'],audio_results)
