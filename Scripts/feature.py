"""Three close camera views, plus the intermediate states of the blink and smile."""
from photos import *
from form import raster
from expressions import deform
from PIL import ImageFont
import numpy as np,pickle
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
def text(n):return ImageFont.truetype(font,n,index=2)
g=pickle.load(open('../rt.pkl','rb'))
g=[a for a in g if a['p'][:,2].max()>424]
sheetimg=Image.new('RGB',(1920,852),'#fbf9ff')
d=ImageDraw.Draw(sheetimg)
for j,key in enumerate(['Blink','Joy']):
 for i,t in enumerate([0,.25,.5,.75,1]):
  gg=[dict(a,p=a['p']+(deform(a,key)-a['p'])*t) for a in g]
  raster(gg,'../progressive.bin')
  im=shot('../progressive',0,0,332,382,197,515,0,-35,0,0,.95,aa=2)
  x=i*384;y=j*426
  sheetimg.paste(im,(x+1,y+3));d.text((x+193,y+375),('眨眼' if not j else '开心')+'   /   '+str(round(t*100))+'%',font=text(24),fill='#5c4774',anchor='mm')
sheetimg.save(qa/'06-Inbetweens.jpg',quality=95,subsampling=0)
board=Image.new('RGB',(1920,808),'#fbf9ff');d=ImageDraw.Draw(board)
for i,(label,angle,el,x,y,z,size) in enumerate([('虹膜与睫毛',7,1,53,-92,518,104),('旋结与流苏',30,1,136,-34,553,187),('裙边与刺绣',-16,1,-25,-84,154,150)]):
 im=shot('../high',angle,el,671,628,size,z,x,y,0,0,.64,aa=2)
 board.paste(im,(6+640*i,5));d.text((30+640*i,735),'0'+str(i+1)+'    /    '+label,font=text(30),fill='#594670',anchor='lm')
board.save('Renders/Features.jpg',quality=96,subsampling=0)
