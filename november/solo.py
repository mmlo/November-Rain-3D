from look import *
from scipy.ndimage import gaussian_filter1d
def melody(start,end):
 # harmonic salience, favour echoes shared between channels
 la=round(start*40);lb=round(end*40)
 y=mid[la:lb];w=sd[la:lb]
 ratio=(y+.0002)/(y+.37*w+.0002)
 pitches=np.arange(60,87.01,.2)
 hz=freq(pitches)
 freqs=hz*4096/12000
 sal=0; baseline=gaussian_filter1d(y,26,axis=0)
 for j in range(1,8):
  ind=np.round(freqs*j).astype(int)
  valid=ind<1098;ii=ind.clip(max=1097)
  u=np.maximum.reduce([y[:,ii+d]*ratio[:,ii+d] for d in [-1,0,1]])
  sal+=(np.log1p(410*u*(j**.5))+np.log1p(u/(baseline[:,ii]+.001))*.55)*valid/np.sqrt(j)/np.clip(3200/hz,2,6)**.36
 sal=gaussian_filter1d(sal,.8,axis=0)
 score=sal-sal.mean(axis=1,keepdims=True)
 score+=np.where(pitches<68,-.98,0)
 interval=np.abs(pitches[:,None]-pitches[None,:])
 pen=np.minimum(4.9+interval*.1,interval*1.4)
 prev=np.zeros_like(score,dtype=int)
 dp=score[0]
 for i in range(1,len(score)):
  q=dp[:,None]-pen;prev[i]=np.argmax(q,axis=0);dp=q.max(axis=0)+score[i]
 path=[np.argmax(dp)]
 for i in range(len(score)-1,0,-1):path.append(prev[i,path[-1]])
 line=pitches[path[::-1]]
 # split at pitch jumps, or after a prolonged change
 events=[];a=0
 for i in range(1,len(line)+1):
  if i==len(line) or abs(line[i]-line[i-1])>.92 or abs(line[i]-line[a])>2.25 or i-a>96:
   if i-a>=4:
    values=line[a:i]
    pitch0=int(np.rint(np.percentile(values,15)))
    bends=np.round(np.clip(values-pitch0,-.8,2),2)
    events.append([round((a+la)/40,3),pitch0,round((i-a)/40,3),bends[::2].tolist()])
   a=i
 return events
if __name__=='__main__':
 for a,b in [(251,276),(327,353),(444,466),(480,492)]:
  z=melody(a,b)
  print(a,len(z),' '.join(f'{t}{note(n)}' for t,n,d,v in z if d>.23))
