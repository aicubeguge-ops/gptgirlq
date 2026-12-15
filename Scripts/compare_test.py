from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,os
os.chdir(Path(__file__).resolve().parents[1])
url=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8137/Viewer/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 for name,w,h in [('Wide',1280,840),('Narrow',390,815)]:
  page=b.new_page(viewport={'width':w,'height':h})
  errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
  page.goto(url+'compare.html?files=1')
  assert page.evaluate("document.body.scrollWidth<=innerWidth")
  if w<600:page.click('[data-angle="1"]')
  if w>600:page.click('[data-angle="2"]')
  r=page.locator('input').bounding_box()
  page.mouse.click(r['x']+.4*r['width'],r['y']+.5*r['height'])
  assert .36<float(page.input_value('input'))/1000<.43
  assert page.locator('#model').get_attribute('href').endswith('files=1')
  page.screenshot(path='QA/Stage-Reviews/06-Compare-'+name+'.png')
  print(name,errors)
  assert not errors
  page.close()
 b.close()
