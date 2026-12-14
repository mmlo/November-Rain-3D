from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox','--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':1366,'height':865})
 a.set_default_timeout(16000);a.context.set_offline(True)
 errors=[]
 def err(e):
  if len(errors)<3: print('error',str(e)[:250],e.stack[:250],flush=True)
  errors.append(e)
 a.on('pageerror',err)
 a.on('console',lambda e: print(e.text[:190]) if e.type=='error' else None)
 a.set_content(Path('Astra-November-Rain-3D.html').read_text())
 ev=a.evaluate
 a.wait_for_timeout(1050)
 if errors:raise errors[0]
 print(ev('[typeof renderKeys,mode,roster.length,voices.length,roster.filter(m=>!m.part.length).map(m=>m.title),duration,original?.[0].duration,player.title,chordList.filter(l=>l.length!==3).length]'),flush=True)
 ev("document.getElementById('drive').value=31;document.getElementById('drive').oninput()");print(ev('[player.drive,peaks.filter(x=>x>.05).length]'));a.screenshot(path='/tmp/rain.jpg',quality=93)
 ev("document.getElementById('angle').click();seek(329.5)")
 a.wait_for_timeout(450);a.screenshot(path='/tmp/tab.jpg')
 ev("document.getElementById('home').click();document.getElementById('pianoSolo').click();document.getElementById('play').click()")
 a.wait_for_timeout(1000);print(ev('[player.title,isolated,pos(),Math.max(...bins),player.vol.gain.value]'),flush=True)
 ev("document.getElementById('play').click();document.getElementById('original').click()")
 print(ev('[mode,pos(),duration]'),flush=True)
 for name in ['piano','rhythm','ebass','drum','violin','lead']:
  print(name,ev(f"""()=>{{selectPlayer(groups.{name}[0]);seek(player.part[0].t+.16);return [player.title,player.part.length,player.part[0].pitch]}}"""),flush=True)
  a.wait_for_timeout(400)
  if errors:break
  a.screenshot(path='/tmp/rain-'+name+'.jpg',quality=88)
 if errors:raise errors[0]
 ev("document.getElementById('concert').click();seek(345)")
 a.wait_for_timeout(400);a.screenshot(path='/tmp/rain-stage.jpg')
 ev("document.getElementById('keys').click();document.getElementById('arrangement').click();document.getElementById('coda').click()")
 a.set_viewport_size({'width':390,'height':844});a.wait_for_timeout(600);a.screenshot(path='/tmp/rain-mobile.jpg')
 print(ev('[mode,player.title,pos(),currentNote(player,pos())?.fret,score.bars.length]'),flush=True)
 b.close()
 assert not errors
