from grid import *
from solo import melody
from pathlib import Path
import json,struct
out=Path(__file__).parent
duration=len(np.memmap('.analysis/nov.raw',dtype='f',mode='r'))/24000
bars=[*first[::8],423.31,*last[::8],514.86,517.66,520.99,524.06,527.17,530.46,534,537.6,541.5]
bars=[round(float(i),3) for i in bars]
sections=[[0,'Ambientação'],[19.56,'Piano e cordas'],[64.09,'Verso 1'],[114.02,'Refrão'],[138.69,'Verso 2'],[200.56,'Ponte'],[225.22,'Interlúdio'],[250.65,'Solo I'],[301.03,'Retomada'],[327,'Solo II'],[352.71,'Verso final'],[395.03,'Crescendo'],[418.82,'Transição'],[427.38,'Coda'],[445,'Solo final'],[520.99,'Encerramento'],[541.5,'Cauda de áudio']]
namesMap={'E':(40,0),'D#m':(39,1),'C#m':(37,1),'B':(35,0),'F#':(42,0),'G#m':(44,1),'G':(43,0),'A':(45,0),'Bm':(35,1),'D':(38,0),'Em':(40,1),'F#m':(42,1)}
def harm(i):
 a=['E','C#m','B','B'];b=['C#m','F#','B','B']
 if i<14:return 'E D#m C#m B E C#m B B E D#m C#m B B B'.split()[i]
 for j,end,pattern in [(14,30,a),(30,38,b),(38,50,a),(50,58,b),(58,66,['E','F#']),(66,75,['D#m/E','B','D#m/E','C#m','D#m/E','B','D#m/E','F#','F#']),(75,83,a),(83,91,b),(91,100,['E','F#','E','F#','E','F#','E','F#','F#']),(100,116,a),(116,122,b),(122,130,['B','G#m/F#','E','F#']),(130,132,['B']),(132,139,['G/A','Bm']),(139,165,['Bm/F#m','Em/D','G/A','Bm','Bm']),(165,167,['Em/D','G/A'])]:
  if i<end:return pattern[(i-j)%len(pattern)]
 return 'Bm'
labels=[harm(i) for i in range(len(bars)-1)]
events=[]
def add(f,n,t,d,vel,*more):
 events.append([f,int(n),round(float(t),3),round(float(d),3),int(np.clip(vel,12,116)),*more])
def maxattack(t,r=.052):
 j=int(t*100);k=round(r*100);return (j-k+np.argmax(v[j-k:j+k+1]))/100
def snap(n,l):return (n-l)%12+l
def measured(a,b,notes):
 y=s[int(20*a):int(20*b)].mean(0)
 return max(notes,key=lambda n:y[round(freq(n)*8192/12000)-2:round(freq(n)*8192/12000)+3].max())
for i,label in enumerate(labels):
 a,b=bars[i:i+2];beat=(b-a)/4
 q=label.split('/')
 power=np.mean(bands[int(a*100):int(b*100)]**2)**.5
 vel=np.clip(119+34*np.log10(power+.00001),38,104)
 for j in range(2):
  root,minor=namesMap[q[j%len(q)]]
  t=a+beat*2*j;dur=beat*2
  interval=3 if minor else 4
  notes=[root,root+interval,root+7]
  chord=sorted(snap(n,58) for n in notes)
  upper=measured(t,t+dur,[snap(n,62) for n in notes])
  low=min((n for n in chord if n<upper),default=upper-5)
  if upper-low>8:low=chord[1]
  if low==upper:low=upper-4
  # Three piano notes per attack, spread between the two hands.
  for n in [root+ (12 if root<42 else 0),low,upper]:add('piano',n,t,dur*.93,vel+(8 if n==upper else -2))
  for n in chord:add('violin',n+12,t,dur*.978,vel-13)
  for n in [root+12,root+interval+12]:add('cello',n,t,dur*.98,vel-12)
  add('bass',root-12 if root>=40 else root,t,dur*.97,vel-16)
  if i>=4 and i<130:add('flute',upper+12,t,dur*.93,vel-25)
  if 26<=i<130 or 140<=i<167:
   for n in [root+7,root+12]:add('horn',n,t,dur*.95,vel-24)
  if (i>=13 and i<130) or 132<=i<167:
   for k in range(2):
    u=t+k*beat
    n=root if k==0 else measured(u,u+beat,[root,root+7,root+12])
    add('ebass',snap(n,27),maxattack(u),beat*.91,vel+9)
   for k in ([0,2,3] if i>=66 else [0,3]):
    add('rhythm',snap(root,39),maxattack(t+k*beat/2),beat*(.86 if k==0 else .42),vel-9)
   add('drum',36,maxattack(t),.43,vel+8)
   add('drum',38,maxattack(t+beat),.36,vel+8)
   for k in range(4):add('drum',42,maxattack(t+k*beat/2),.145,vel-14+(k%2)*6)
   if j==0 and (i%4==2 or i in (75,100,139)):add('drum',49,maxattack(t),1.6,vel)
   if j==1 and i%4==1:
    for k in [1.5,1.75]:add('drum',47,t+k*beat,.15,vel)
for a,b in [(250.65,300.83),(327,352.66),(445,520.86)]:
 for t,n,d,curve in melody(a,b):
  add('lead',n,t,d,88+8*(d>.45),curve)
events.sort(key=lambda e:e[2])
rms=np.sqrt(np.mean(bands[:len(bands)//5*5].reshape(-1,25)**2,1))
rms=np.round(20*np.log10(rms+1e-8),1).astype(float).round(1).tolist()
data=dict(bars=bars,chords=labels,sections=sections,events=events,rms=rms,duration=duration)
(out/'score.json').write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
report=dict(faixa='November Rain · Guns N’ Roses',duracao=duration,metodo='Grade métrica por ataques e autocorrelação, com ajustes por seção. Harmonia estimada por baixo e cromas. Guitarra solo estimada por rastreamento dos harmônicos a cada 25 ms. Demais partes rearranjadas. Sem separação de fontes ou transcrição vocal.',secoes=sections,compassos=[dict(numero=i+1,tempo=t,fim=bars[i+1],bpm=round(240/(bars[i+1]-t),2),acorde=labels[i]) for i,t in enumerate(bars[:-1])],partes='Instrumento, nota MIDI, início (s), duração (s), velocidade e, para guitarra solo, desvios de altura em semitons a cada 50 ms.',eventos=events)
(out/'November-Rain.json').write_text(json.dumps(report,ensure_ascii=False))
# MIDI tempo map and continuous pitch bends
def var(v):
 b=[v&127];v>>=7
 while v:b.insert(0,128|v&127);v>>=7
 return bytes(b)
def txt(k,text):
 b=text.encode();return bytes([255,k])+var(len(b))+b
def track(data):
 b=bytearray();last=0
 for tick,e in sorted(data):
  b+=var(tick-last)+e;last=tick
 b+=b'\x00\xff\x2f\x00';return b'MTrk'+struct.pack('>I',len(b))+b
def tick(t):
 if t<bars[0]:return round(t*6*1920/bars[0])
 i=min(len(labels)-1,int(np.searchsorted(bars,t,'right'))-1)
 return round((i+6+(t-bars[i])/(bars[i+1]-bars[i]))*1920)
def tempo(d):return b'\xff\x51\x03'+round(d*250000).to_bytes(3,'big')
parts=[('piano',0),('lead',30),('rhythm',29),('ebass',33),('violin',48),('cello',42),('bass',43),('horn',60),('flute',73),('drum',0)]
meta=[(0,txt(3,'November Rain / Astra')),(0,tempo(bars[0]/6)),(0,b'\xff\x58\x04\x04\x02\x18\x08')]
for i,t in enumerate(bars[:-1]):meta.extend([(tick(t),tempo(bars[i+1]-t)),(tick(t),txt(6,labels[i]))])
seq=b'MThd'+struct.pack('>IHHH',6,1,len(parts)+1,480)+track(meta)
for ch,(kind,pg) in enumerate(parts):
 notes=[(0,txt(3,kind)),(0,bytes([192+ch,pg]))]
 for f,n,t,d,vel,*extra in events:
  if f!=kind:continue
  notes.extend([(tick(t),bytes([144+ch,n,vel])),(tick(t+d),bytes([128+ch,n,0]))])
  if extra:
   for j,val in enumerate(extra[0]):
    bend=min(16383,int(8192+val*4096));notes.append((tick(t+j*.05),bytes([224+ch,bend&127,bend>>7])))
 seq+=track(notes)
(out/'November-Rain.mid').write_bytes(seq)
print(len(events),len(labels),bars[-18:],duration,[(f,sum(e[0]==f for e in events)) for f,_ in parts])
