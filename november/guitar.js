function guitar(kind){
 const bass=kind==='ebass',lead=kind==='lead',count=bass?4:6
 const finish=mat(0xffffff,.225,.22),coat=mat(lead?0x581e0e:bass?0x221924:0x143234,.23,.31)
 const tex=document.createElement('canvas');tex.width=1024;tex.height=840
 const c=tex.getContext('2d'),g=c.createRadialGradient(525,425,65,510,429,497)
 const colors=lead?['#ffcd53','#fa9320','#c6440c','#5c120a','#22100c']:bass?['#883926','#652d20','#401619','#28141a','#140f18']:['#4ab9b6','#2c958f','#176972','#123539','#111823']
 colors.forEach((col,i)=>g.addColorStop(i*.25,col))
 c.fillStyle=g;c.fillRect(0,0,1024,840)
 for(let j=0;j<140;j++){
  c.beginPath();c.moveTo(j*7.9,0);c.bezierCurveTo(j*7.9+15,207,j*7.9-18,350,j*7.9,420);c.bezierCurveTo(j*7.9-18,490,j*7.9+15,635,j*7.9,840)
  c.lineWidth=3+1.3*Math.sin(j*4);c.strokeStyle=j%2?'#ffefb319':'#49170a0e';c.stroke()
 }
 for(let j=0;j<840;j++){c.fillStyle=j%2?'#1708050a':'#ffffff0a';c.fillRect(0,j,1024,1)}
 finish.map=new T.CanvasTexture(tex);finish.map.colorSpace=T.SRGBColorSpace;finish.map.repeat.set(1/7,1/5.55);finish.map.offset.set(-.135,.5)
 const shape=new T.Shape()
 shape.moveTo(1.65,.12)
 if(lead){
  shape.bezierCurveTo(1.32,1.42,2.3,2.13,3.43,1.81)
  shape.bezierCurveTo(4.23,1.56,4.46,2.62,5.9,2.54)
  shape.bezierCurveTo(8.65,2.41,8.82,-2.51,5.8,-2.56)
  shape.bezierCurveTo(4.57,-2.58,4.23,-1.6,3.43,-1.83)
  shape.bezierCurveTo(2.23,-2.14,1.77,-1.82,1.51,-1.52)
  shape.bezierCurveTo(2.64,-1.74,3.29,-.45,1.65,-.26)
 }else{
  shape.bezierCurveTo(2.45,1.82,.04,1.19,.34,1.84)
  shape.bezierCurveTo(.56,2.51,2.34,2.04,3.23,1.81)
  shape.bezierCurveTo(4.2,1.56,4.42,2.32,6.23,2.24)
  shape.bezierCurveTo(8.7,2.07,8.89,-2.52,5.62,-2.42)
  shape.bezierCurveTo(4.43,-2.5,4.05,-1.51,3.32,-1.86)
  shape.bezierCurveTo(1.08,-2.97,1.28,-1.35,1.8,-1.56)
  shape.bezierCurveTo(2.95,-1.62,3.12,-.53,1.65,-.28)
 }
 shape.closePath()
 plank(coat,shape,.63,-.56,.107)
 plank(ivory,shape,.062,.144,.074);plank(finish,shape,.071,.247,.034)
 const nut=-6.17,bridge=5.18,fret=i=>nut+(bridge-nut)*(1-2**(-i/12))
 const fretboard=mat(lead?0x321b13:0x181319,.43,.08)
 const neck=new T.Shape();neck.moveTo(nut,-.434);neck.lineTo(fret(22),-.59);neck.lineTo(fret(22),.59);neck.lineTo(nut,.434);neck.closePath()
 plank(mahogany,neck,.35,-.14,.094);plank(lead?ivory:warm,neck,.073,.268,.032);plank(fretboard,neck,.065,.355,.018)
 box(ivory,[nut,0,.458],.074,.885,.136)
 for(let j=1;j<=22;j++){
  const a=fret(j),b=fret(j-1),x=(a+b)*.5,width=.87+(a-nut)*.037
  cyl(silver,[a,0,.449],.021,width,'y')
  if([3,5,7,9,12,15,17,19,21].includes(j)){
   if(lead){
    const mark=new T.Shape(),r=(a-b)*.278
    mark.moveTo(x-r,-.207);mark.lineTo(x+r,-.302);mark.lineTo(x+r,.302);mark.lineTo(x-r,.207);mark.closePath()
    plank(ivory,mark,.006,.437,.004)
   }else for(let y of j===12?[-.195,.195]:[0])cyl(ivory,[x,y,.44],.067,.012)
  }
 }
 const head=new T.Shape()
 head.moveTo(-6.19,.434);head.lineTo(-6.61,.705);head.lineTo(-8.5,.603);head.quadraticCurveTo(-8.19,0,-8.5,-.603);head.lineTo(-6.61,-.705);head.lineTo(-6.19,-.434);head.closePath()
 plank(coat,head,.3,-.08,.061);plank(black,head,.023,.28,.032)
 for(let side of [-1,1])for(let j=0;j<count/2;j++){
  const x=-6.76-j*(bass?.97:.64)
  cyl(silver,[x,.443*side,.38],.111,.194)
  ring(gold,[x,.443*side,.45],.125,.014)
  cyl(silver,[x,.752*side,.081],.048,.355,'y')
  ball(lead?ivory:silver,[x,.975*side,.079],.187,.123,.126)
 }
 for(let s of [1,-1])stick(lightGold,[-7.98,0,.322],[-7.44,s*.157,.322],.026)
 for(const x of [2.68,4.56]){
  box(lead?ivory:black,[x,0,.396],.804,1.654,.094)
  box(black,[x,0,.455],.636,1.442,.071)
  for(const d of [1,-1]){
   box(d===1||!lead?black:ivory,[x+.145*d,0,.505],.28,1.355,.054)
   for(let i=0;i<count;i++)cyl(silver,[x+.145*d,(i-(count-1)*.5)*(bass?.296:.208),.541],.048,.033)
   for(let side of [1,-1])cyl(silver,[x+.297*d,side*.762,.449],.028,.017)
  }
 }
 box(silver,[bridge,0,.459],.23,1.49,.213)
 box(silver,[5.838,0,.46],.26,1.58,.217)
 for(const d of [-1,1])for(const x of [bridge,5.838])cyl(silver,[x,d*.731,.576],.092,.049)
 const toggle=lead?[2.91,1.325]:[4.28,-1.48]
 cyl(ivory,[...toggle,.359],.231,.05);cyl(gold,[...toggle,.41],.124,.104)
 stick(silver,[...toggle,.435],[toggle[0]-.11,toggle[1],.704],.038);ball(ivory,[toggle[0]-.11,toggle[1],.718],.071)
 for(const [x,y] of (lead?[[5.47,-1.205],[6.18,-.944],[6.03,-1.873],[6.823,-1.51]]:[[5.5,-1.17],[6.31,-1.05],[6.89,-.8]])){
  cyl(black,[x,y,.401],.24,.096);cyl(gold,[x,y,.514],.215,.187,'z',root,.17);ring(lightGold,[x,y,.612],.156,.018)
  box(ivory,[x,y+.08,.62],.024,.128,.019)
 }
 const spread=x=>(bass?.216:.137)+.081*(x-nut)/(bridge-nut),lineY=(j,x)=>((count-1)/2-j)*spread(x)
 const strings=[]
 for(let j=0;j<count;j++){
  const side=j<count/2?1:-1,peg=-6.76-(Math.min(j,count-1-j))*(bass?.97:.64),y=lineY(j,bridge)
  const m=mat(0xe1d7c8,.19,.67),radius=(bass?.026:.015)-j*.00147
  const set=stick(m,[nut,lineY(j,nut),.526],[bridge,y,.647],radius)
  const left=stick(m,[nut,lineY(j,nut),.526],[nut+.01,lineY(j,nut),.526],radius)
  stick(m,[peg,side*.443,.481],[nut,lineY(j,nut),.526],radius)
  stick(m,[bridge,y,.647],[5.84,y,.566],radius)
  box(silver,[bridge,y,.604],.156,.149,.094)
  strings.push({set,left,m})
 }
 const palm=group()
 ball(iron,[0,-1.234,-.162],.996,.576,.401,palm)
 ball(blue,[0,-1.284,.079],.909,.528,.242,palm)
 stick(iron,[-.3,-1.5,-.18],[-2.21,-4,-1.28],.376,palm)
 stick(gold,[-.35,-1.58,-.217],[-.524,-1.78,-.313],.414,palm)
 finger(palm,ivory,1.16)([-.5,-1,0],[-.44,.52,-.113],-.397)
 const fingers=Array.from({length:4},()=>finger(root,ivory,.935))
 const picking=group()
 ball(iron,[.5,1.02,1.04],.714,.684,.444,picking)
 ball(blue,[.54,1.11,1.245],.628,.631,.317,picking)
 stick(iron,[.82,1.33,1],[2.681,3.844,.482],.409,picking)
 stick(gold,[.94,1.511,.965],[1.14,1.788,.913],.43,picking)
 for(let j=0;j<4;j++)finger(picking,ivory,.963)([.138+j*.305,.785,1],[j*.344,.062+j*.117,.903],.315)
 finger(picking,ivory,1.17)([.06,1.08,1.05],[-.056,.127,1.153],.14)
 const pick=new T.Shape()
 pick.moveTo(-.19,.202);pick.quadraticCurveTo(0,.36,.196,.17);pick.lineTo(.026,-.19);pick.closePath()
 plank(lead?gold:red,pick,.028,0,.022,picking).position.z=.743
 const info={shots:[['Geral',-.12,-.4,1,-.18,0,0],['Dedilhado',-.18,-.5,2.36,-1,0,.52],['Palheta',.31,.31,2.45,3.59,0,.61],['Cordas',1.12,-.27,1.55,1.08,0,.37]],span:19.36,height:9.85,
 animate(t,{ev,idx,active,age}){
  const j=ev.string,f=ev.fret,prev=ev.m.part[Math.max(0,idx-1)],blend=smooth((age+.048)/.078)
  const xFor=a=>fret(a.fret)-Math.min(.123,(fret(a.fret)-fret(Math.max(0,a.fret-1)))*.41)
  const x=xFor(prev)*(1-blend)+xFor(ev)*blend
  const down=active?smooth((age+.021)/.049)*smooth((ev.d-age)/.062):0
  const bend=bendAt(ev,age),dy=(j>=count/2?-.127:.127)*bend*down
  const y=lineY(j,x)+dy,z=.527+.121*(x-nut)/(bridge-nut)
  const center=x+(.5*3-ev.finger+1)*.319+(f?0:.71)
  palm.position.x=center;info.shots[1][4]=center
  fingers.forEach((fn,i)=>{
   const q=i-1.5,k=f&&ev.finger===i+1?down:0
   fn([center+.361*q,-1.169,.089],[center+.319*q,y,z+.097+.507*(1-k)],.834)
  })
  strings.forEach(({m,set,left},i)=>{
   const p=i===j?x:0,b=i===j?dy:0
   const hit=[p,lineY(i,p)+b,.526+.121*(p-nut)/(bridge-nut)]
   left([nut,lineY(i,nut),.526],hit);set(hit,[bridge,lineY(i,bridge),.647])
   m.emissive.setHex(0xffa23b);m.emissiveIntensity=i===j?down*1.9:0
  })
  const sweep=age<0?-.24:.195*Math.sin(age*22)*Math.exp(-age*6)
  picking.position.set(3.73+.19*Math.sin(t*2.3),lineY(j,3.76)+sweep,.12*(1-down))
 }}
 return info
}
