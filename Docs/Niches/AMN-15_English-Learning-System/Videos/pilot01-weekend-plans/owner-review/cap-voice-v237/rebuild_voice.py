import numpy as np, subprocess, json, sys
from pathlib import Path
from argparse import ArgumentParser

review=Path(__file__).resolve().parent
root=review.parents[1]
parser=ArgumentParser(description="Replace Cap dialogue with the three chosen ElevenLabs takes.")
parser.add_argument("source",type=Path)
parser.add_argument("output",type=Path)
args=parser.parse_args()
film=args.source.resolve()
delivery=args.output.resolve()
cases=[
 ("usual-comic", "final-pacing/FP03.mp3","your-usual",84.7),
 ("end-up-comic","final-pacing/FP08.mp3","end-up",87),
 ("usual-replay","final-pacing/FP03.mp3","your-usual",579.3),
 ("end-up-replay","final-pacing/FP08.mp3","end-up",581.6),
 ("see-you","v224-outro/OUT-05-C_cap_see-you.mp3","see-you",766.3),
]
def read_media(path, rate, channels, start=None, duration=None):
 seek=[] if start is None else ["-ss",str(start)]
 end=[] if duration is None else ["-t",str(duration)]
 data=subprocess.check_output(["ffmpeg","-v","error",*seek,"-i",str(path),*end,"-map","0:a:0","-ac",str(channels),"-ar",str(rate),"-f","f32le","-"])
 return np.frombuffer(data,np.float32).reshape(-1,channels)
def correlate(search, reference):
 n=len(search)+len(reference)-1
 nfft=1<<(n-1).bit_length()
 corr=np.fft.irfft(np.fft.rfft(search,nfft)*np.fft.rfft(reference[::-1],nfft),nfft)[len(reference)-1:len(search)]
 energy=np.concatenate(([0.],np.cumsum(search.astype(float)**2)))
 denominator=np.sqrt((energy[len(reference):]-energy[:-len(reference)])*np.sum(reference.astype(float)**2))
 score=corr/np.maximum(denominator,1e-9)
 offset=int(np.argmax(score))
 return offset,float(score[offset])
def find(asset, center, rate):
 start=max(0,center-4)
 x=read_media(root/"assets/audio/lines"/asset,rate,1)[:,0]
 y=read_media(film,rate,1,start,12)[:,0]
 k,r=correlate(y,x)
 return start+k/rate,r

def rms(x):
 return float(np.sqrt(np.mean(np.square(x,dtype=np.float64))))
def onset(x, rate):
 hop=rate//100
 energy=np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1,hop)**2,axis=1))
 return int(np.flatnonzero(energy>max(energy)*.035)[0])*hop
def run():
 rate=48000
 delivery.mkdir(parents=True,exist_ok=True)
 pcm=delivery/"review-mix-v237.f32"
 subprocess.run(["ffmpeg","-v","error","-y","-i",film,"-map","0:a:0","-ac","2","-ar",str(rate),"-f","f32le",pcm],check=True)
 mix=np.memmap(pcm,dtype="float32",mode="r+").reshape(-1,2)
 results=[]
 for label,asset,variant,center in cases:
  rough,_=find(asset,center,12000)
  old=read_media(root/"assets/audio/lines"/asset,rate,1)[:,0]
  search_start=round(rough*rate)-6000
  local=mix[search_start:search_start+len(old)+12000]
  shift,confidence=correlate(local.mean(axis=1),old)
  print(label, rough, confidence, shift, flush=True)
  assert confidence>.94,(label,confidence)
  start=search_start+shift
  n=len(old)
  original=mix[start:start+n].copy()
  # Estimate the original mono take's transfer into both stereo channels.
  padding=16
  basis=np.lib.stride_tricks.sliding_window_view(np.pad(old,padding),2*padding+1).astype(np.float64)
  normal=basis.T@basis
  normal.flat[::len(normal)+1]+=normal.trace()*1e-7
  coefficients=np.linalg.solve(normal,basis.T@original)
  component=(basis@coefficients).astype(np.float32)
  residual=original-component
  remaining=rms(residual)/rms(original)
  assert remaining<.3,(label,remaining)
  fresh=read_media(review/f"{variant}-B.mp3",rate,1)[:,0].copy()
  new_start=start+onset(old,rate)-onset(fresh,rate)
  gain=rms(component)/rms(fresh)
  panning=np.sqrt(np.mean(component**2,axis=0))
  panning/=rms(panning)
  fade=rate//200
  fresh[:fade]*=np.linspace(0,1,fade)
  fresh[-fade:]*=np.linspace(1,0,fade)
  mix[start:start+n]=residual
  mix[new_start:new_start+len(fresh)]+=fresh[:,None]*(gain*panning[None,:])
  peak=float(np.max(np.abs(mix[min(start,new_start):max(start+n,new_start+len(fresh))])))
  assert peak < 1.0
  result={"cue":label,"old_start":round(start/rate,5),"new_start":round(new_start/rate,5),"new_end":round((new_start+len(fresh))/rate,5),"old_match":round(confidence,5),"residual_rms_fraction":round(remaining,5),"peak":round(peak,5)}
  results.append(result)
  print(result,flush=True)
 mix.flush()
 pending=delivery/"pilot01-v237-1080p-review.pending.mp4"
 subprocess.run(["ffmpeg","-v","error","-n","-i",film,"-f","f32le","-ar",str(rate),"-ac","2","-i",pcm,"-map","0:v:0","-map","1:a:0","-map_chapters","0","-map_metadata","0","-metadata","title=Weekend Plans - 1080p review v2.37","-c:v","copy","-c:a","aac","-b:a","192k","-t","775.5","-movflags","+faststart",pending],check=True)
 (delivery/"v237-voice-mix.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
 run()
