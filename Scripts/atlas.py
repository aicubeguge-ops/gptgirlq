import pickle,sys,os,numpy as np
from pathlib import Path
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
def pack(g,N):
 def dimensions(a):
  x,y,z=np.ptp(a['p'],axis=0)
  d=6+np.sqrt(x*x+y*y+z*z)
  if a['mat']==7:d*=3
  if a['name'].startswith(('Face.','Iris')):d*=1.8
  if a['name'].startswith(('Train','Skirt')):d*=.53
  if a['name'].startswith('Hair.'):d*=.72
  if a['name'].startswith('Tail.Scale'):d*=1.48
  return 12+int(d**.88)
 sizes=np.array(list(map(dimensions,g)))
 k=N/np.linalg.norm(sizes)
 while True:
  rects={};x=y=hi=0
  for i in np.argsort(-sizes):
   w=max(12,round(k*sizes[i]))
   if x+w>N:x=0;y+=hi;hi=0
   rects[i]=(x,y,w);hi=max(hi,w);x+=w
  if y+hi<=N:return rects
  k*=.975
def generate(which,N):
 g=pickle.load(open('../'+which+'.pkl','rb'));atlas=pack(g,N)
 dst=Path('Textures')/('4K' if N==4096 else '2K')
 base=np.zeros((N,N,3),np.uint8);orm=np.full_like(base,[255,157,0]);norm=np.full_like(base,[128,128,255])
 for i,a in enumerate(g):
  h,w,closed=a['hw'];c=a['c'][:h*w].reshape(h,w,3)
  if closed:c=np.concatenate([c,c[:,:1]],axis=1)
  x,y,size=atlas[i];pad=3 if N==2048 else 5
  inner=size-2*pad;u=np.linspace(0,1,inner)[None,:];v=u.T;mat=a['mat']
  co=np.array(Image.fromarray(np.uint8(np.clip(c,0,255))).resize((inner,inner),Image.Resampling.BICUBIC)).astype(float)
  ao=1-.045*np.cos(np.pi*v)**10+.0*u
  if mat in (1,7):ao[:]=1
  if mat==2:
   ao-=.122*(1-v)**2
   co+=3.1*np.sin(u*59+np.sin(v*4))[...,None]
  r=[.53,.67,.39,.41,.26,.19,.36,.72][mat]
  m=[.03,0,.06,.07,.68,.26,.09,0][mat]
  height=np.zeros_like(ao)
  if mat==0:height=.004*np.cos(u*94)*np.sin(v*100)
  if mat==2:
   height=.019*np.cos(60*u+v*7)+.005*np.cos(124*u-3*v)
   co+=(2.7*np.sin(92*u+3*v)+1.25*np.cos(201*u+v*7))[...,None]
  if a['name']=='Tail.Belly':
   height=.11*np.sin(np.pi*v)+.03*np.cos(2*np.pi*u)
   ao-=.09*(v**6+(1-v)**6)
  if mat==3:
   height=.009*np.sin(u*53+v*5)*np.sin(v*8)+.012*np.sin(12*u+v*1.5)
   ao-=.09*(np.cos(2*np.pi*u)**12)
  if a['name']=='Tail.Scale':
   height=.193*np.sin(u*np.pi)*np.sin(v*2.65)+.019*np.cos(u*20)
   ao-=.19*np.cos(u*np.pi)**8+.08*(1-v)
  dv,du=np.gradient(height*inner/5)
  normal=np.dstack([-du,-dv,np.ones_like(dv)])
  normal/=np.linalg.norm(normal,axis=-1)[...,None]
  for target,src in [(base,co),(norm,127.5*(normal+1)),(orm,np.dstack((ao,ao*0+r,ao*0+m))*255)]:
   target[y:y+size,x:x+size]=np.pad(np.clip(np.rint(src),0,255).astype(np.uint8),((pad,pad),(pad,pad),(0,0)),mode='edge')
  a['tile']=((x+pad+.5)/N,1-(y+pad+.5)/N,(inner-1)/N)
 for tex,k in [(base,'BaseColor'),(norm,'Normal'),(orm,'ORM')]:
  Image.fromarray(tex).save(dst/(k+'.png'))
 pickle.dump(g,open('../'+which+'-uv.pkl','wb'),protocol=4)
for k,n in [('rt',2048),('high',4096)]:generate(k,n)
