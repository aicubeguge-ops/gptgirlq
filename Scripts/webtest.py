from playwright.sync_api import sync_playwright
import sys,os,json
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
q=Path('QA/Stage-Reviews')
log={}
url=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8137/Viewer/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage'])
 log['browser']=b.version
 for touch in [False,True]:
  pg=b.new_page(viewport={'width':410,'height':820} if touch else {'width':1360,'height':950},is_mobile=touch,has_touch=touch)
  pg.set_default_timeout(145000)
  errors=[];pg.on('pageerror',lambda err:errors.append(str(err)));pg.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
  pg.goto(url);pg.wait_for_function('Number(document.body.dataset.loaded)>0',timeout=145000)
  def grab(name):
   pg.wait_for_timeout(550);pg.screenshot(path=q/('06-Web-'+name+'.png'))
  if touch:
   pg.locator('#portrait').tap();grab('Portrait-Touch');pg.locator('#portrait').tap()
   pg.locator('[data-angle="42"]').tap();pg.select_option('#expr','Joy');grab('Touch')
   cd=pg.context.new_cdp_session(pg)
   for event,pts in [('touchStart',[(139,354),(240,406)]),('touchMove',[(117,312),(291,444)]),('touchEnd',[])]:
    cd.send('Input.dispatchTouchEvent',dict(type=event,touchPoints=[dict(x=x,y=y,id=i) for i,(x,y) in enumerate(pts)]))
   grab('Pinch')
  else:
   grab('Front')
   pg.click('#wing');pg.wait_for_function("document.body.dataset.fold==='1'")
   grab('Fold')
   pg.click('[data-angle="180"]');grab('Fold-Back')
   pg.click('#reset');pg.wait_for_function("document.body.dataset.fold==='0'")
   assert pg.inner_text('#wing')=='收翼'
   pg.click('#portrait');grab('Portrait')
   pg.click('[data-angle="90"]');grab('Profile')
   pg.click('[data-angle="42"]');pg.select_option('#expr','Blink.L');grab('Wink')
   pg.click('#reset')
   assert pg.get_attribute('#portrait','aria-pressed')=='false'
   pg.click('[data-angle="180"]');grab('Back')
   pg.click('[data-angle="42"]');pg.select_option('#expr','Smile');grab('Smile')
   pg.mouse.move(710,440);pg.mouse.down();pg.mouse.move(566,472,steps=4);pg.mouse.up()
   pg.mouse.wheel(0,-455);grab('Orbit')
   pg.click('#reset');assert pg.input_value('#expr')=='Neutral'
   for op in pg.locator('#expr option').all():pg.select_option('#expr',op.get_attribute('value'))
   pg.click('#auto');pg.wait_for_timeout(610);pg.click('#reset')
  assert not errors,errors
  log[str(touch)]=dict(actors=pg.get_attribute('body','data-loaded'),errors=errors)
  pg.close()
 b.close()
Path('QA/Browser.json').write_text(json.dumps(log,indent=2))
print(log)
