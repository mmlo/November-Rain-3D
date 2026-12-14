import numpy as np
from scipy.signal import find_peaks,correlate
d=np.load('.analysis/nov.npz')
globals().update(d)
names='C C# D Eb E F Gb G Ab A Bb B'.split()
def note(i):return names[i%12]+str(i//12-1)
def freq(i):return 440*2**((i-69)/12)
def pitch(f):return 69+12*np.log2(f/440)
def peaks(a,lo,hi,df=12000/8192):
 p=find_peaks(a)[0];p=p[(p*df>=lo)&(p*df<hi)]
 return p[np.argsort(-a[p])]
def show(t,dt=2):
 y=s[round(t*20):round((t+dt)*20)].mean(0)
 return ' '.join(note(round(pitch(k*12000/8192))) for l,h in [(30,155),(155,1250)] for k in peaks(y,l,h)[:3])
if __name__=='__main__':
 for t in range(0,557,10):
  v=flux[t*100:t*100+1300];v-=v.mean();c=correlate(v,v)[len(v)-1:]
  p=find_peaks(c)[0];p=p[(p>28)&(p<185)]
  print(t,*np.rint(20*np.log10(bands[t*100:t*100+1000].mean(0)+1e-8)).astype(int),p[np.argsort(-c[p])[:3]],show(t,3))
