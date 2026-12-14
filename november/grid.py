from rhythm import *
def grid(a,b,step):
 t=np.arange(len(v))/100
 period=np.interp(t,[19,65,80,155,212,235,267,305,347,400,419,428,454,482,512,515],[40,40,38.5,38.5,38.5,37.3,38,38.5,37.9,37.1,37.5,33.55,33,32.7,33,34])
 beat=np.zeros(len(t))-1e8;prev=np.zeros(len(t),int)
 start=round(a*100);end=round(b*100)
 beat[start]=0
 for i in range(start+1,end+1):
  j=np.arange(i-45,i-26)
  c=beat[j]-1.3*(i-j-period[i])**2
  beat[i]=np.max(c)+min(v[i],16)*.9
  prev[i]=j[np.argmax(c)]
 path=[end]
 while path[-1]!=start:path.append(prev[path[-1]])
 return np.array(path[::-1])/100
first=grid(19.56,418.82,40);last=grid(427.38,514.19,33)
if __name__=='__main__':
 for sec in [first,last]:
  print(len(sec),len(sec)/8)
  for i in range(0,len(sec)-1,8):
   t=sec[i]
   print(i//8,t,*[show(k,.7).split()[0] for k in sec[i:i+8:2]],show(t,2)[10:])
