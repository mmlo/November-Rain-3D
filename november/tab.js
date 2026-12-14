function guitarTab(t){
 const m=player,{ev,active,age}=activePart(m,t),tuning=tunings[m.kind],count=tuning.length
 const bend=bendAt(ev,age),detail=active?(ev.fret?'Casa '+ev.fret+' · dedo '+ev.finger:'Solta'):'—'
 const line1=active?noteName(ev.pitch)+' · '+(count-ev.string)+'ª':'Pausa'
 $('fingers').innerHTML='<div class="row"><span>Nota e corda</span><strong>'+line1+'</strong></div><div class="row"><span>Posição</span><strong>'+detail+'</strong></div>'
 $('liveLed').classList.toggle('lit',active)
 $('chordInfo').textContent=active?(bend>.32?'Bend +'+bend.toFixed(1).replace('.',',')+' st':'Ataque '+(m.part.indexOf(ev)+1)+' / '+m.part.length):nextCue(t)
 const [c,w,h]=canvas('roll'),head=w*.32,k=w/7,step=(h-18)/(count-1)
 for(let j=0;j<count;j++){c.fillStyle='#585150';c.fillRect(0,h-8-j*step,w,1)}
 for(const start of score.bars){c.fillStyle='#ffffff20';c.fillRect(head+(start-t)*k,0,1,h)}
 c.font='bold 11px monospace'
 for(const e of m.part){
  const x=head+(e.t-t)*k,l=e.d*k,y=h-8-e.string*step
  if(x>w||x+l<0)continue
  const color=ev===e&&active?'#fff2c4':m.kind==='lead'?'#efa85e':'#8bd1d7'
  c.strokeStyle=color;c.lineWidth=1.55;c.beginPath();c.moveTo(x,y)
  for(let u=0;u<=l;u+=2)c.lineTo(x+u,y-bendAt(e,u/k)*Math.min(5,step*.33))
  c.stroke()
  const wide=e.fret>9?15:9
  c.fillStyle='#101013';c.fillRect(x-2,y-6,wide,12);c.fillStyle=color;c.fillText(e.fret,x-1,y+4)
 }
 c.fillStyle='#101013';c.fillRect(0,0,31,h);c.fillStyle='#e2c08f'
 tuning.forEach((n,j)=>c.fillText(noteName(n).slice(0,-1),1,h-4-j*step))
 c.fillStyle='#fff7df';c.fillRect(head,0,1.5,h)
}
