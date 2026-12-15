"""Portrait proofs from meshes. Usage: python Scripts/inspection.py 5"""
from photos import *
from PIL import ImageFont
from form import raster
from expressions import deform,keys
import pickle
fontdir=Path('/usr/share/fonts/opentype/noto')
def font(size,weight='Regular'):
 return ImageFont.truetype(str(fontdir/('NotoSansCJK-'+weight+'.ttc')),size,index=2)
def verify_keys():
 g=[a for a in pickle.load(open('../rt.pkl','rb')) if a['p'][:,2].max()>410]
 names=['自然','微笑','开心','闭眼','左眨眼','右眨眼','生气','委屈','惊讶','害羞','困倦','张嘴','A','I','U','E','O','微笑与左眨眼']
 out=Image.new('RGB',(452*3,350*6),'#fbfafd')
 draw=ImageDraw.Draw(out)
 for i,k in enumerate(['Basis',*keys,'Smile + Blink.L']):
  def pose(a):
   if i==17:return deform(a,'Smile')+deform(a,'Blink.L')-a['p']
   return deform(a,k)
  raster([dict(a,p=pose(a)) for a in g],'../facial.bin')
  im=shot('../facial',0,0,282,440,186,526,0,0,0,0,.93)
  x=452*(i%3)+6;y=(i//3)*350+6
  out.paste(im,(x,y))
  draw.text((x+15,y+307),names[i],font=font(21,'Bold'),anchor='lm',fill='#4e3b62')
  draw.text((x+425,y+307),k,font=font(18),anchor='rm',fill='#886e9e')
 out.save(qa/'06-Expressions.jpg',quality=96,subsampling=0)
def ortho():
 for key in ['Basis','Smile']:
  data=[a for a in pickle.load(open('../high.pkl','rb')) if a['p'][:,2].max()>355]
  gg=[dict(a,p=deform(a,key)) for a in data]
  raster(gg,'../facial.bin')
  ims=[shot('../facial',a,e,784,880,392,614,0,0,0,0,.98) for a,e in [(0,0),(90,0),(-45,0),(45,0)]]
  sheet(ims,2,qa/('06-Head-'+key+'.png'))
verify_keys()
ortho()
