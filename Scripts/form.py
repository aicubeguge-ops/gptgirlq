"""Design coordinates: X right, Y depth, Z up. 400 units = 1 m."""
import numpy as np, sys, os,pickle, math
from math import sin,cos,pi
from pathlib import Path
from scipy.interpolate import CubicSpline,PchipInterpolator
from collections import defaultdict
from numpy import sin as S, cos as C
root=Path(__file__).resolve().parents[1]
os.chdir(root)
stage=int(sys.argv[1]); high='high' in sys.argv
out=Path('../'+('high' if high else 'rt'))
np.random.seed(7419)
def n(x):return max(2,round(x*(2.92 if high else 1)))
def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1.e-9)
def rgb(c):
 if isinstance(c,str):return np.array(list(bytes.fromhex(c)),float)
 return np.array(c,float)
def spline(k,t):
 k=np.asarray(k);return CubicSpline(np.linspace(0,1,len(k)),k,bc_type='natural')(t)
def interp(k,t):return np.interp(t,np.linspace(0,1,len(k)),k)
def xyz(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),-1)
def ring(N):return np.arange(N)[None,:]*2*pi/N
def axis(N):return np.linspace(0,1,N+1)[:,None]
def sat(a):return np.clip(a,0,1)
def colmix(c,d,t):return rgb(c)+(rgb(d)-rgb(c))*np.asarray(t)[...,None]
groups=[]; morphs={}
skin='ffebe3';ice='f7f0ff';hair='f8f2ff';silk='fdf7ff';lilac='dabcf6';lace='f7eaff';trim='b398d1';silver='bba9d1';ink='452744';iris='b287eb'
def add(name,p,c,mat=0,bone='Spine',closed=True,cap=False,flip=False,expr='',uv=None):
 h,w=p.shape[:2];ind=np.arange(h*w).reshape(h,w);l=ind[:-1,:] if closed else ind[:-1,:-1];r=(l//w)*w+(l+1)%w
 f=np.stack((l,r,r+w,l+w),-1).reshape(-1,4)
 pos=p.reshape(-1,3);co=np.broadcast_to(rgb(c),p.shape).reshape(-1,3).copy()
 if uv is None:uv=np.stack(np.meshgrid(np.arange(w)/(w if closed else w-1),np.linspace(.004,.996,h)),-1)
 uv=uv.reshape(-1,2);caps=[]
 if cap:
  if cap=='blade':
   # Bridge each opposing pair at the proximal and distal edges.
   for id in (0,-1):
    ends=ind[id] if id<0 else ind[id][::-1]
    quads=[[ends[k],ends[k+1],ends[-k-2],ends[-k-1]] for k in range(w//2-1)]
    f=np.vstack((f,np.array(quads)))
  for id,row in ([(0,ind[0][::-1]),(-1,ind[-1])] if cap==True else [(0,ind[0][::-1])] if cap=='pole' else []):
   mid=len(pos);pos=np.vstack([pos,p[id].mean(0)]);co=np.vstack([co,co[row].mean(0)]);uv=np.vstack([uv,[.5,.004 if id==0 else .996]])
   caps.extend((i,j,mid) for i,j in zip(row,np.roll(row,-1)))
 caps=np.array(caps,int).reshape(-1,3)
 if flip:f=f[:,::-1];caps=caps[:,::-1]
 groups.append(dict(hw=(h,w,closed),name=name,p=pos,c=co,f=f,cap=caps,uv=uv,mat=mat,bone=bone,expr=expr))
 return groups[-1]
def pathgrid(k,D,N,plane=None,twist=0,flute=None,faceted=False):
 t=axis(D);kv=spline(k,t[:,0]);mid=kv[:,:3];a=np.maximum(.018,kv[:,3:4]);b=np.maximum(.018,kv[:,4:5]) if kv.shape[1]>=5 else a
 tang=unit(np.gradient(mid,axis=0))
 if plane is None:
  u=np.eye(3)[np.argmin(abs(tang[0]))];arr=[]
  for v in tang:
   u=unit(u-u.dot(v)*v);arr.append(u)
  u=np.array(arr)
 else:u=unit(np.cross(plane,tang))
 v=np.cross(tang,u)
 ph=ring(N);ang=twist*t if np.isscalar(twist) else interp(twist,t)
 A=C(ph)*a;B=S(ph)*b
 if flute:
  mult=flute(t,ph);A=A*mult;B=B*mult
 p=mid[:,None,:]+u[:,None,:]*(A*C(ang)-B*S(ang))[...,None]+v[:,None,:]*(A*S(ang)+B*C(ang))[...,None]
 return p,t,ph
def tube(name,k,c,mat=0,bone='Spine',d=None,w=8,plane=None,twist=0,flute=None,expr='',cap=True):
 p,t,ph=pathgrid(k,n(d or max(3,(len(k)-1)*2)),n(w),plane,twist,flute)
 if callable(c):c=c(t,ph,p)
 return add(name,p,c,mat,bone,cap=cap,expr=expr)
def bead(name,center,r,c,mat=0,bone='Spine',d=6,w=10,expr=''):
 t=axis(n(d))*3.111-1.555;a=ring(n(w))
 p=xyz(C(t)*S(a),-C(t)*C(a),S(t))*r+center
 return add(name,p,c,mat,bone,cap=True,expr=expr)
def loft(name,k,c,mat=0,bone='Spine',d=12,w=20,mod=None,cap=True):
 # keys z rx ry yc [xc]
 t=axis(n(d));a=ring(n(w));v=spline(k,t[:,0]).T[:,:,None];z,x,y,b=v[:4];o=v[4] if len(v)>4 else 0
 p=xyz(o+x*S(a),b-y*C(a),z)
 if mod:p=mod(t,a,p)
 if callable(c):c=c(t,a,p)
 return add(name,p,c,mat,bone,cap=cap,flip=z[0]>z[-1])
def pipe(name,k,r,c,mat=0,bone='Spine',d=None,w=6,expr=''):
 return tube(name,[list(p)+[r] for p in k],c,mat,bone,d,w,expr=expr)
def side(s):return '.L' if s>0 else '.R'
def mirror(k,s,offset=(0,0,0)):
 a=np.array(k,float);a[:,0]*=s;a[:,:3]+=offset;return a.tolist()
from portrait import facey,bed,smooth_profile
def skinmesh():
 # More rings along the chin and nose. Reserve samples for the narrow jaw turn.
 t=axis(242 if high else 55)
 z=PchipInterpolator([0,.145,.49,.71,.89,1],[450,462,512,558,643,694])(t)
 a=ring(288 if high else 84)
 w,d,o,b=smooth_profile(z);x=w*S(a)
 p=xyz(x,np.where(C(a)>=0,facey(x,z),o-np.maximum(1,w)*C(a)),z)
 cheek=np.exp(-((abs(x)-63)/25.6)**2-((z-486)/14.7)**2)*sat(C(a)*2)
 rosy=colmix('fff5f3','ffb2ba',cheek*.425)
 warm=np.exp(-((abs(x)-48)/50)**2-((z-547)/14)**2)
 add('Face.Porcelain',p,colmix(rosy,'ffcec6',warm*.20),1,'Head',cap=True)
def blank():
 bead('Block.Hair',(0,13,593) if stage==1 else (0,36,621),(145,137,137) if stage==1 else (139,109,108),hair,2,'Head',18,36)
 loft('Block.Mane',[[211,86,48,74],[297,174,71,68],[410,160,70,58],[560,137,110,35]],ice,2,'Head')
 for s in [-1,1]:
  stub=side(s)
  tube('Block.Horn'+stub,mirror([[99,0,627,27],[134,0,674,26],[104,10,737,17],[122,25,787,.3]],s),ice,6,'Head')
  if stage==1:tube('Block.Fringe'+stub,mirror([[8,-73,697,12,8],[61,-100,659,42,19],[101,-95,570,27,25],[94,-91,497,18,16],[66,-106,478,.1,.1]],s),hair,2,'Head',plane=(0,1,0))
  tube('Block.Wing'+stub,mirror([[43,36,379,9,9],[122,52,399,28,13],[210,52,340,45,12],[264,55,237,.2,.2]],s),'d4bbec',3,'Spine',plane=(0,1,0))
 tube('Block.Cowlick',[[0,-47,703,8],[-39,-42,759,9],[0,-39,792,7],[39,-41,772,5],[33,-48,756,.1]],hair,2,'Head')
def core():
 loft('Neck',[[399,21,21,-3],[444,17,18,-5],[480,20,21,-8]],skin,1,'Neck',6,14)
 loft('Shoulders',[[331,37,30,-7],[393,42,32,-7],[418,50,25,-5],[429,20,17,-4]],skin,1,'Spine',9,20)
 for s in [-1,1]:
  h=side(s)
  tube('Arm'+h,mirror([[42,-3,409,14],[55,-5,399,15.4],[80,-7,343,11.7],[100,-20,305,10],[117,-35,283,9]],s),skin,1,'Arm'+h,10,10)
  loft('Leg'+h,[[26,13,14,0,s*30],[68,17,17,0,s*32],[126,19,18,-2,s*33],[171,21.3,21.2,-6,s*33],[270,24,24,1,s*29]],skin,1,'Leg'+h,17,12)
  loft('Slipper'+h,[[4,22,35,-18,s*30],[8,24,38,-19,s*30],[23,23,37,-19,s*30],[32,18,27,-11,s*30],[41,14,17,0,s*30]],silk,0,'Foot'+h,8,18,lambda t,a,p:p+xyz(0,0,6.8*sat((p[...,1]+24)/26)**1.38*(1-t)**2))
  def arch(t,a,p):
   x,y,z=np.moveaxis(p,-1,0)
   z+=7.2*sat((y+24)/26)**1.38
   return xyz(x,y,z)
  loft('Sole'+h,[[.15,21,34,-18,s*30],[2,24,37,-18,s*30],[5,24,37,-18,s*30],[7,23,36,-18,s*30]],trim,4,'Foot'+h,4,18,arch)
  from hands import finger
  tube('Palm'+h,mirror([[113,-33,294,9,9],[121,-40,284,13,9],[129,-44,278,13.7,7.8],[132,-45,274,10,5],[132,-46,272,6,3]],s),skin,1,'Hand'+h,8,12,(0,1,0))
  for j in range(5):
   tube('Finger%d'%j+h,finger(j,s),lambda t,a,p:colmix('ffebe3','ffd0cc',sat(t**2)*.57),1,'Finger%d'%j+h,9,7)
 if stage<4:
  loft('Block.Dress',[[112,104,88,1],[205,86,74,-1],[303,53,44,-4],[350,40,35,-8],[392,45,34,-8],[420,28,21,-5]],silk,0,'Spine',16,34)
  loft('Block.Train',[[5,170,101,52],[94,145,95,40],[202,97,72,25],[297,56,42,5]],lilac,0,'Spine',10,32,lambda t,a,p:p+xyz(0,0,139*sat(C(a)*1.5)*(1-t)**2))
  for s in [-1,1]:
   tube('Block.Sleeve'+side(s),mirror([[62,-7,390,17],[80,-10,345,25],[98,-24,307,30]],s),ice,0,'Arm'+side(s))
tailkeys=[[0,20,278,23],[-1,64,249,29],[-5,102,187,39],[-36,141,104,45],[-103,171,58,38],[-183,203,52,29],[-231,246,82,23],[-234,250,126,14],[-205,211,159,.3]]
def dump():
 print(len(groups),'parts',sum(len(g['f'])*2+len(g['cap']) for g in groups),'triangles')
 with open(str(out)+'.pkl','wb') as fp:pickle.dump(groups,fp,protocol=4)
 raster(groups,str(out)+'.bin')
def raster(groups,path):
 arr=[];f=[];offset=0
 for g in groups:
  p=g['p'];q=g['f'];tr=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]],g['cap']]);a,b,c=p[tr].transpose(1,0,2)
  nn=unit(np.cross(b-a,c-a));nv=np.zeros_like(p)
  for i in tr.T:np.add.at(nv,i,nn)
  arr.append(np.c_[p,unit(nv),np.clip(g['c'],0,255),(8 if g['name'].startswith(('Palm','Finger','Arm')) else g['mat'])*np.ones(len(p))]);f.append(tr+offset);offset+=len(p)
 with open(path,'wb') as fp:
  verts=np.vstack(arr);faces=np.vstack(f);assert np.isfinite(verts).all()
  np.array([len(verts),len(faces)],'i').tofile(fp);verts.astype('f').tofile(fp);faces.astype('i').tofile(fp)
if __name__=='__main__':
 core();skinmesh()
 if stage<3:blank();tube('Tail',tailkeys,ice,6,'Tail',23,12)
 if stage>=2:exec(Path('Scripts/face.py').read_text())
 if stage>=3:exec(Path('Scripts/dragon.py').read_text())
 if stage>=4:exec(Path('Scripts/dress.py').read_text())
 dump()
