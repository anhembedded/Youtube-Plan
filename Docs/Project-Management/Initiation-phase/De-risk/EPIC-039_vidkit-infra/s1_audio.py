"""EPIC-039C: read the loudness of a WAV with the standard library and with numpy (CR-1). Usage: python3 s1_audio.py <file.wav>"""
import array,statistics,sys,time,wave
import numpy as np
w=sys.argv[1]
def med(f,n=5):
    f(); t=[]
    for _ in range(n):
        s=time.perf_counter(); f(); t.append((time.perf_counter()-s)*1000)
    return round(statistics.median(t),1)
def stdlib():
    with wave.open(w) as f: d=f.readframes(f.getnframes())
    a=array.array('h'); a.frombytes(d); return sum(abs(x) for x in a)/len(a)
def npy():
    with wave.open(w) as f: d=f.readframes(f.getnframes())
    return np.abs(np.frombuffer(d,dtype='<i2')).mean()
print("stdlib_ms",med(stdlib),"numpy_ms",med(npy))
