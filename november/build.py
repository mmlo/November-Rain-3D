import base64
from pathlib import Path
folder=Path(__file__).parent
s=Path('astra/index.html').read_text()
def read(f):return (folder/f).read_text()
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def span(a,b,t):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+t+s[j:]
def uri(p,mime):
 return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
sub('Astra • Time','Astra • November Rain')
sub('Inception &nbsp; / &nbsp; Hans Zimmer','Guns N’ Roses &nbsp; / &nbsp; 1991')
sub('Inception &nbsp; / &nbsp; 2010','Use Your Illusion I &nbsp; / &nbsp; 1991')
sub('Hans Zimmer','Guns N’ Roses')
sub('Time · Guns','November Rain · Guns')
sub('>Time<','>November Rain<')
sub('em Time.', 'em November Rain.')
sub('Voltar a Time','Voltar a November Rain')
sub('Astra-Time.json','Astra-Analise.json')
sub('>Ao vivo<','>Original<')
sub('>Orquestra<','>Palco<')
sub("['Cordas','Madeiras','Metais','Percussão','Piano']","['Cordas','Madeiras','Metais','Bateria','Piano','Banda']")
sub("'#b8a1e0']","'#b8a1e0','#f2955c']")
sub('>Tema<','>Solo I<');sub('>Clímax<','>Solo II<');sub('>Coda<','>Final<')
sub('≈ 63 BPM · 4/4','<span id="bpm"></span> · 4/4')
sub("const levels=[0,0,0,0,0]","const levels=[0,0,0,0,0,0]")
span('const score={','let original=null','const score='+read('score.json')+'\n')
sub("length:278*8000","length:Math.round(score.duration*8000)")
sub('score.rms[Math.floor(j/400)]/20','(score.rms[Math.floor(j/400)]??-100)/20')
sub("score.chords[bar%8]","score.chords[bar]")
sub("+'/72'", "+'/'+score.chords.length")
sub("function showMode(){","""function bpm(t){
 const i=position(t)[0]
 return i<0?'—':Math.round(240/(score.bars[i+1]-score.bars[i]))+' BPM'
}
function showMode(){""")
sub("$('measure').textContent=bar", "$('bpm').textContent=bpm(t);$('measure').textContent=bar")
span(' for(let i=0;i<5;i++){\n let v=0',' if(!$(\'panel\').hidden)',""" for(let i=0;i<6;i++)levels[i]=mapped?(roster.some(m=>m.k===i&&currentNote(m,t))?.84:0):energy[[2,3,1,0,4,2][i]]**2
""")
sub("i<4?'drum':i<10","i<5?'drum':i<10")
sub('const roster=band.filter',"""for(const [kind,x] of [['lead',145],['rhythm',-180],['ebass',-340]])band.push({kind,x,z:2,k:5,id:band.length})
const roster=band.filter""")
sub("partNames={violin","partNames={lead:'Guitarra solo',rhythm:'Guitarra base',ebass:'Baixo elétrico',violin")
span('const fit={','for(const m of roster){','const fit={}\n')
span('function assign(m,pitch','voices.sort(',read('routes.js')+'\n')
sub('m.title=partNames[m.kind]+', 'm.title=tuningsLabel(m)||partNames[m.kind]+')
sub('const desk=groups[m.kind]??=[];', 'const desk=groups[m.kind]??=[];')
sub('const fit={}', "function tuningsLabel(m){return m.k===5?partNames[m.kind]:''}\nconst fit={}")
sub('if(m.k<3){','if(m.k<3||m.k===5){')
sub("if(kind==='piano'){\n  // Damped", """if(tunings[kind]){
  const bass=kind==='ebass',lead=kind==='lead',power=lead?3.3:bass?1.05:1.97
  const cycle=Float32Array.from({length:4096},(_,i)=>{
   const phase=i*tau/4096
   let y=0
   for(let h=1;h<=(bass?8:14)&&h*freq<9400;h++)y+=Math.sin(h*phase)*Math.sin(h*.79)/(h**(bass?1.42:1.1))
   if(kind==='rhythm')y+=Math.sin(phase*1)*.11
   return Math.tanh(power*y)*.74
  })
  let p=0,last=0
  for(let j=0;j<len;j++){
   const t=j/sr;p+=4096*freq/sr*(1+.007*Math.exp(-t*50))
   const value=cycle[Math.floor(p)&4095]*Math.exp(-t*(bass?1.86:lead?.53:2.25))+(Math.random()-.5)*.12*Math.exp(-t*91)
   last+=(value-last)*(bass?.18:.67);out[j]=last
  }
 }else if(kind==='piano'){
  // Damped""")
sub('out[j]=n===49?', 'out[j]=n===38?((Math.random()-.5)*1.45+.45*Math.sin(185*tau*t))*Math.exp(-t*13):n===42?(Math.random()-.5)*.85*Math.exp(-t*29):n===49?')
sub('*(m.k>=3?.52+', '*(m.k===3||m.k===4?.52+')
sub('[.026,.022,.023,.19,.195][m.k]',"[.019,.017,.016,.169,.162,m.kind==='lead'?.168:m.kind==='rhythm'?.071:.142][m.k]")
sub('p?.004:m.k===3?.003','p?.004:m.k===5?.008:m.k===3?.003')
sub('s.connect(g).connect(m.vol);',"""if(e.curve){
   for(let j=0;j<e.curve.length;j++){
    const delay=(j*.05-age)/rate
    if(delay<0)continue
    s.detune.linearRampToValueAtTime(100*e.curve[j],when+delay)
   }
  }
  s.connect(g).connect(m.vol);""")
sub('end-(p?.08:Math.min(.38,e.d*.31))/rate','end-(p?.08:m.k===5?.04:Math.min(.38,e.d*.31))/rate')
sub("m.kind==='piano'||m.kind==='drum'?1.55:6","m.k>=3?1.6:6")
sub("focusSeat===m?m.kind==='piano'?1.7:6","focusSeat===m?m.k>=3?1.7:6")
sub("if(m.kind!=='piano')","if(m.kind!=='piano')") if False else None
sub("const tall=kind==='bass'||kind==='drum'","const tall=kind==='bass'||kind==='drum'||m.k===5")
sub("if(kind==='violin'){\n let u=", """if(m.k===5){
  const e=currentNote(m,t),color=kind==='lead'?'#dc7722':kind==='rhythm'?'#2c797a':'#7a381e'
  path('#e4ad60',2,-14,-66,11,-39)
  oval(-8,-39,15,13,color,-.3);oval(5,-43,11,11,color,-.3)
  path('#281815',6,0,-41,51,-65);path('#cfb999',1,0,-41,53,-65)
  oval(53,-66,6,3,'#56301b',-.37)
  arm(-11,-65,-21,-48,-4,-41+4*s)
  const hand=e?45-e.fret*1.34:32
  arm(13,-62,17,-43,hand,-41-.48*hand)
  g.restore();return
 }
 if(kind==='violin'){
 let u=""")
sub("const instruments={violin:","const instruments={lead:'Guitarra solo',rhythm:'Guitarra base',ebass:'Baixo elétrico',violin:")
sub('let player=groups.violin[0]', 'let player=groups.lead[0]')
sub("36:'Bumbo',47:'Tom'", "36:'Bumbo',38:'Caixa',42:'Chimbal',47:'Tom'")
sub("function instrumentInfo(t){",read('tab.js')+"\nfunction instrumentInfo(t){\n if(tunings[player.kind])return guitarTab(t)")
sub("+'  ·  ≈ 63 BPM'", "+'  ·  '+bpm(t)")
sub("player.kind==='piano'?'Os números", "player.k===5?'Afinação meio tom abaixo. Casas e dedos estimados. Toque em Geral para ver a mão esquerda ou a palheta.':player.kind==='piano'?'Os números")
sub("disabled=m.kind==='piano'","disabled=groups[m.kind].length===1")
sub("partName(m)+(stringTuning[m.kind]?", "partName(m)+(m.k===5?' / TAB':stringTuning[m.kind]?")
sub("if(!playing&&!currentNote(m,pos()))cue()", "if(!playing&&!currentNote(m,pos())){const e=m.part.find(e=>e.t>pos())||m.part[0];seek(e.t+.04)}")
sub("function strings(kind){",read('guitar.js')+'\n function strings(kind){')
sub("const obj=stringTuning[id]?", "const obj=tunings[id]?guitar(id):stringTuning[id]?")
sub("const cym=n===49,tom=n===47,r=cym?3.82:tom?2.92:3.56,depth=tom?2.91:3.85","const cym=n===49||n===42,tom=n===47,r=cym?(n===42?2.92:3.82):tom?2.92:3.56,depth=n===38?1.36:tom?2.91:3.85")
sub('const shell=mat(0x903417', 'const shell=mat(n===38?0xb4a897:0x903417')
sub("const profile=[[.08,.49]","if(n===42)cyl(gold,[0,0,-.163],r,.099);const profile=[[.08,.49]")
sub("for(let i=0;i<23;i++)ring", "for(let i=0;i<(n===42?15:23);i++)ring")
sub("const piano=groups.piano[0],chordList=score.bars.slice(0,-1).map(a=>piano.part.filter(e=>Math.abs(e.t-a)<.04))","""const piano=groups.piano[0],attacks=piano.part.filter(e=>e.pitch<55).map(e=>e.t),chordList=attacks.map(a=>piano.part.filter(e=>Math.abs(e.t-a)<.04))""")
sub("Math.min(71,i+1),a=smooth((t-score.bars[next]+.79)/.67)","Math.min(attacks.length-1,i+1),a=smooth((t-attacks[next]+.35)/.27)")
sub("let i=Math.max(0,score.bars.findIndex(v=>v>t+.065)-1);if(t>276)i=71", "let i=Math.max(0,attacks.findLastIndex(v=>v<=t+.065))")
sub("'≈ 63 BPM  ·  '+(i+1)+' / 72'","bpm(t)+'  ·  '+(i+1)+' / '+attacks.length")
sub('14/$','14/$') if False else None
sub("e.clientX)*14/$('roll')","e.clientX)*(player.k===5?7:14)/$('roll')")
span('for(const [k,i] of Object.entries({theme:', '</script></html>',"""for(const [k,t] of Object.entries({theme:250.65,tutti:327,coda:445}))$(k).onclick=()=>{
 selectPlayer(groups.lead[0]);seek(t+.015)
}
switchTo('arr');selectPlayer(player);offset=252.42;select(-1);requestAnimationFrame(frame)
""")
sub('</style>',"""#caption h2{font-size:clamp(22px,3vw,44px);letter-spacing:-1.4px}h1{font-size:clamp(31px,4.8vw,70px)}
#pickers select{font-size:12px}
#groups button{padding:9px 12px}
@media(max-width:690px){#groups{flex-wrap:wrap;justify-content:center;max-width:97%;border-radius:16px}#groups button{padding:6px;font-size:10px}#seat{bottom:calc(4% + 80px)}#caption h2{font-size:22px;letter-spacing:-.6px}#caption small{font-size:7px}#angles button{padding:5px;font-size:10px}}
</style>""")
sub("for(let j=0;j<curve.length;j+=8)curve[j]=10**((score.rms[Math.floor(j/400)]??-100)/20)","for(let j=0;j<curve.length;j+=400)curve.fill(10**((score.rms[j/400]??-100)/20),j,j+400)")
sub("offset=252.42;select(-1)", "offset=250.70;select(-1)")
sub("duration=264,offset", "duration=556.861,offset")
sub("const hintnever=0","") if False else None
sub('<div id="take">', """<div id="pedals"><label>Distorção <output></output><input type="range" min="0" max="100" id="drive" value="25"></label><label>Eco <output></output><input type="range" min="0" max="65" id="echo" value="16"></label></div><div id="take">""")
sub('m.brightness=0;m.level=100;m.touch=50','m.brightness=0;m.level=100;m.touch=50;m.drive=m.kind==="lead"?25:8;m.echo=m.kind==="lead"?16:5')
sub("m.vol.connect(m.eq).connect(pan).connect(comp);pan.connect(reverb)","""m.vol.connect(m.eq)
  if(m.k===5){
   m.dist=ctx.createWaveShaper();m.dist.oversample='2x'
   m.dry=ctx.createGain();m.wet=ctx.createGain()
   m.dist.curve=Float32Array.from({length:8193},(_,i)=>Math.tanh((i/4096-1)*10)*.179)
   m.eq.connect(m.dry).connect(pan);m.eq.connect(m.dist).connect(m.wet).connect(pan)
   const delay=ctx.createDelay();delay.delayTime.value=.318
   m.delay=ctx.createGain();const repeat=ctx.createGain();repeat.gain.value=.295
   pan.connect(delay).connect(m.delay).connect(comp);delay.connect(repeat).connect(delay)
  }else m.eq.connect(pan)
  pan.connect(comp);pan.connect(reverb)""")
sub("for(const m of roster)m.eq.gain.setTargetAtTime(m.brightness,ctx.currentTime,.016)","""for(const m of roster){
  m.eq.gain.setTargetAtTime(m.brightness,ctx.currentTime,.016)
  if(m.dist){
   m.dry.gain.setTargetAtTime(1-m.drive/100,ctx.currentTime,.025)
   m.wet.gain.setTargetAtTime(m.drive/100,ctx.currentTime,.025)
   m.delay.gain.setTargetAtTime(m.echo/100,ctx.currentTime,.025)
  }
 }""")
sub("$('member').disabled=groups[m.kind].length===1","""$('member').hidden=groups[m.kind].length===1
 $('pedals').hidden=m.k!==5
 for(const item of ['drive','echo']){
  $(item).value=m[item];$(item).previousElementSibling.textContent=m[item]+'%'
 }""")
sub("for(const id of ['tone','force','touch','hall'])", "for(const id of ['tone','force','touch','hall','drive','echo'])")
sub("if(id==='force')player.level=+input.value","if(id==='force')player.level=+input.value; if(id==='drive'||id==='echo')player[id]=+input.value")
sub("s.detune.value=p?0:5*Math.sin(m.id*3.3+e.t)","s.detune.value=e.curve?100*bendAt(e,age):p?0:5*Math.sin(m.id*3.3+e.t)")
sub("for(let j=0;j<e.curve.length;j++){","s.detune.setValueAtTime(100*bendAt(e,age),when);for(let j=0;j<e.curve.length;j++){")
sub("m.kind==='lead'?.168:m.kind==='rhythm'?.071:.142","m.kind==='lead'?.212:m.kind==='rhythm'?.071:.142")
sub("const power=score.rms", "const power=score.rms")
sub('</style>',"""#pedals{display:flex;gap:20px}#pedals label{flex:1;min-width:0;margin-top:0}
#rack #pickers select{font-size:13px}
#rollLabel{white-space:nowrap}
@media(max-width:840px){#labMixer{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) auto;gap:0 12px}
#labMixer #pedals{grid-row:2;grid-column:1/5;gap:16px}
#labMixer label{margin:3px 0 6px}#labMixer input{margin-top:7px}#rack:has(#pedals:not([hidden])){height:182px}
#take{grid-column:5;grid-row:1 / span 2;display:flex;flex-direction:column}
#labMixer:has(#pedals:not([hidden])) #take button{padding:6px;font-size:11px}
#labMixer:has(#pedals[hidden]) #take{flex-direction:row}#guide{bottom:1%}
#caption h2{font-size:19px}
}
@media(max-height:750px){#rack{padding-top:10px}#labMixer label{margin:4px 0 9px}#hint{font-size:11px}}
</style>""")
for ext,typ in [('mid','audio/midi'),('json','application/json')]:
 fn='November-Rain.'+ext
 sub('href="Time.'+ext+'" download','href="'+uri(folder/fn,typ)+'" download="'+fn+'"')
sub("fetch('time.mp3')","fetch('"+uri(Path('assets/November-Rain.mp3'),'audio/mpeg')+"')")
Path('Astra-November-Rain-3D.html').write_text(s)
