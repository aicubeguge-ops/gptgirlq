import numpy as np
from portrait import facey,bed
keys=['Smile','Joy','Blink','Blink.L','Blink.R','Angry','Sad','Surprise','Shy','Sleepy','Open','A','I','U','E','O']
def deform(g,key):
 p=g['p'].copy();tag=g['expr']
 if not tag:return p
 x,y,z=p.T
 if tag in ('mouth','enamel','tongue'):
  shapes={'Smile':(9,.77,3.1),'Joy':(12.4,6,3),'Angry':(6.8,.85,-3),'Sad':(7.5,.83,-3.1),'Surprise':(4.8,5.8,0),'Shy':(5.8,.6,1),'Sleepy':(3.4,.82,0),'Open':(8.2,6.8,.4),'A':(9,7.7,.55),'I':(12,2.1,1),'U':(3.8,3,0),'E':(10.4,3.8,1),'O':(5.4,6.6,0)}
  if key not in shapes:return p
  w,h,b=shapes[key]
  u=x/2.56;v=(z-474.07+1.14*u*u)/.73
  x[:]=u*w;z[:]=474.07+u*u*b+v*h-.26*h+.13
  if tag=='mouth':
   y[:]=facey(x,z)-1.02-.17*(1-u*u-v*v)+min(1,h/4)*.30*(1-u*u-v*v)
  elif h>=1.9 and (tag=='tongue' or key in ('Joy','Open','A','I','E')):
   y[:]=facey(x,z)-1.41-.29*(1-u*u)
  else:y[:]=facey(x,z)+.75
  return p
 before=bed(x,z)
 if tag.startswith('brow'):
  u=(abs(x)-48)/30
  z+=dict(Angry=u*12-10,Sad=-u*9,Shy=-u*6,Surprise=6,Joy=3,Sleepy=-5).get(key,0)
 elif tag.startswith('blush'):
  if key=='Shy':z[:]=486+(z-486)*2.1
 else:
  close=1.0 if key in ('Blink','Blink'+tag[-2:],'Joy') else {'Sleepy':.45,'Shy':.19,'Angry':.16,'Sad':.12,'Surprise':-.11}.get(key,0)
  u=(abs(x)-53)/32
  curve=514+(1-u*u)*(6 if key=='Joy' else -3)+1.6*u
  if tag.startswith('lash'):curve+=(z-534)*.29
  if tag.startswith('fold'):curve+=7+(z-539)*.4
  dz=(curve-z)*close
  if close==1 and tag.startswith(('eye','spark')):y+=7
  if key=='Angry':dz+=u*8-3
  if key=='Sad':dz-=u*6
  if key=='Smile':dz+=1.4*np.exp(-((z-495)/8)**2)
  z+=dz
 y+=bed(x,z)-before
 return p
