from look import *
from scipy.ndimage import gaussian_filter1d as gf
def onsets(x):
 a=np.maximum(x-gf(x,7),0);return gf(a,1)/(gf(a,180)+1e-4)
v=onsets(flux)+.8*onsets(bands[:-1,0])+.6*onsets(bands[:-1,4])
if __name__=='__main__':
 for t in [15,25,45,75,90,115,220,400,410,420,430,510,520]:
  p=find_peaks(v[t*100:t*100+1000],distance=23)[0]
  print(t,' '.join(str(round(t+k/100,2)) for k in sorted(p[np.argsort(-v[t*100+p])[:15]])))
 for t in list(range(14,70))+list(range(410,462))+list(range(517,545)):
  a=s[t*20:(t+1)*20].mean(0)
  print(t,round(20*np.log10(np.max(a))),show(t,1))
