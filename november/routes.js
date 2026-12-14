const tunings={lead:[39,44,49,54,58,63],rhythm:[39,44,49,54,58,63],ebass:[27,32,37,42]}
function bendAt(e,t){
 if(!e.curve)return 0
 const f=Math.max(0,t*20),i=Math.min(Math.floor(f),e.curve.length-1)
 return e.curve[i]+(e.curve[Math.min(i+1,e.curve.length-1)]-e.curve[i])*(f-i)
}
function fretNote(e){
 const tuning=tunings[e.m.kind],prev=e.m.part.at(-2)
 const aim=e.m.kind==='lead'?12:4
 const options=tuning.map((n,i)=>{
  const fret=e.pitch-n
  return {fret,string:i,cost:fret<0||fret>22?1000:Math.abs(fret-aim)*.62+(prev?.fret!==undefined?Math.abs(fret-prev.fret)*.66+Math.abs(i-prev.string)*.53:0)}
 }).sort((a,b)=>a.cost-b.cost)
 Object.assign(e,options[0])
 e.finger=e.fret?Math.min(4,Math.max(1,e.fret-aim+2)):0
}
const divisions={violin:3,cello:2,horn:2},counters={}
for(const [kind,pitch,t,d,v,curve] of score.events){
 const desk=groups[kind],split=divisions[kind]||1
 const slot=counters[kind]||0;counters[kind]=(slot+1)%split
 desk.forEach((m,j)=>{
  if(kind==='drum'?[36,38,42,47,49][j]!==pitch:j%split!==slot)return
  const lag=m.k===0||m.k===1||m.k===2?.009*(1+Math.cos(m.id*3+t*7)):0
  const e={m,pitch,t:t+lag,d,v,gain:kind==='drum'?1:Math.sqrt(split/desk.length),curve}
  m.part.push(e);voices.push(e);if(tunings[kind])fretNote(e)
 })
}
