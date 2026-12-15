import bpy,numpy as np
from hands import finger
from mathutils import Vector
from collections import defaultdict
def V(x):return Vector(x)/400
tail=np.array([[0,20,278],[-1,64,249],[-5,102,187],[-19,122,144],[-36,141,104],[-67,157,77],[-103,171,58],[-145,187,48],[-183,203,52],[-213,224,62],[-231,246,82],[-234,250,126],[-205,211,159]])
def make_rig(scene):
 data=bpy.data.armatures.new('Luna • Deform');r=bpy.data.objects.new('Dragon.Rig',data);scene.collection.objects.link(r)
 bpy.context.view_layer.objects.active=r;r.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
 def bone(name,a,b,parent='',ctrl=False):
  o=data.edit_bones.new(name);o.head=V(a);o.tail=V(b);o.use_deform=not ctrl
  if parent:o.parent=data.edit_bones[parent]
  return o
 bone('Root',[0,0,0],[0,0,65]);bone('Pelvis',[0,0,251],[0,0,308],'Root')
 bone('Spine',[0,0,308],[0,-4,414],'Pelvis');bone('Neck',[0,-4,414],[0,-5,468],'Spine')
 bone('Head',[0,-5,468],[0,-5,670],'Neck')
 bone('Mane',[0,55,600],[0,120,367],'Spine')
 bone('Mane.End',[0,120,367],[0,148,224],'Mane')
 bone('Ahoge',[-10,-63,708],[-12,-54,787],'Head')
 bone('Pendant',[139,-23,556],[139,-30,454],'Head')
 bone('Skirt',[0,-33,307],[0,-88,126],'Pelvis')
 for i in range(12):bone('Tail.%02d'%i,tail[i],tail[i+1],'Pelvis' if not i else 'Tail.%02d'%(i-1))
 for s,h in [(1,'.L'),(-1,'.R')]:
  bone('Ear'+h,[103*s,0,494],[165*s,62,523],'Head')
  bone('Eye'+h,[50*s,-68,517],[50*s,-100,517],'Head')
  bone('Lock'+h,[95*s,-78,600],[107*s,-93,459],'Head')
  bone('Wing'+h,[32*s,16,380],[133*s,20,416],'Spine')
  bone('WingTip'+h,[133*s,20,416],[264*s,184,234],'Wing'+h)
  bone('Train'+h,[54*s,-10,309],[135*s,30,20],'Pelvis')
  bone('Tassel'+h,[53*s,-60,308],[55*s,-81,215],'Pelvis')
  bone('Arm'+h,[44*s,-3,410],[80*s,-7,343],'Spine')
  wrist=[114*s,-33,293]
  bone('Elbow'+h,[80*s,-7,343],wrist,'Arm'+h);bone('Hand'+h,wrist,[133*s,-44,271],'Elbow'+h)
  for i in range(5):
   k=finger(i,s);name='Finger%d'%i
   bone(name+h,k[1][:3],k[2][:3],'Hand'+h)
   bone(name+'Tip'+h,k[2][:3],k[-1][:3],name+h)
  bone('Leg'+h,[29*s,1,272],[33*s,-6,171],'Pelvis')
  ankle=[30*s,0,36];bone('Knee'+h,[33*s,-6,171],ankle,'Leg'+h)
  bone('Foot'+h,ankle,[30*s,-46,17],'Knee'+h)
  for name,pos in [('Wrist',wrist),('Ankle',ankle)]:
   bone('IK.'+name+h,pos,np.array(pos)+[0,-32,0],'Root',True)
 bpy.ops.object.mode_set(mode='POSE')
 deform=data.collections.new('Deform • FK');ctrl=data.collections.new('IK • Targets')
 for b in data.bones:
  (deform if b.use_deform else ctrl).assign(b)
  if not b.use_deform:b.color.palette='THEME03'
 for h in ['.L','.R']:
  for n,target in [('Elbow','Wrist'),('Knee','Ankle')]:
   c=r.pose.bones[n+h].constraints.new('IK');c.target=r;c.subtarget='IK.'+target+h;c.chain_count=2;c.use_stretch=False;c.influence=0;c.name='IK 0 = FK • 1 = IK'
 bpy.ops.object.mode_set(mode='OBJECT');r.select_set(False);data.display_type='STICK';r.show_in_front=False
 return r
def weights(g):
 p=g['p'];b=g['bone'];z=p[:,2];h=b[-2:];x=abs(p[:,0]);one=np.ones(len(p));clip=lambda a:np.clip(a,0,1)
 def blend(b1,b2,w):return {b1:1-w,b2:w}
 if b=='Tail':
  # project to the closest centerline segment
  d=np.full(len(p),1.e9);j=np.zeros(len(p))
  for i,(a,c) in enumerate(zip(tail[:-1],tail[1:])):
   v=c-a;t=clip((p-a)@v/v.dot(v));r=np.sum((p-a-t[:,None]*v)**2,axis=1)
   j=np.where(r<d,t+i,j);d=np.minimum(r,d)
  return {'Tail.%02d'%i:clip(1-abs(np.clip(j-.5,0,11)-i)) for i in range(12)}
 if b.startswith('Finger'):
  k=finger(int(b[6]),1);base,mid=k[1][2],k[2][2]
  u=clip((base+4-z)/6);v=clip((mid+2.5-z)/5)
  return {'Hand'+h:1-u,b:u-v,b[:-2]+'Tip'+h:v}
 if b.startswith('Arm'):return blend(b,'Elbow'+h,clip((361-z)/36))
 if b.startswith('Leg'):
  v=clip((194-z)/46);u=clip((62-z)/29)
  return {b:1-v,'Knee'+h:v-u,'Foot'+h:u}
 if b.startswith('Wing'):return blend(b,'WingTip'+h,clip((x-112)/48))
 if b=='Neck':return blend('Neck','Head',clip((z-436)/29))
 if b=='Mane':
  u=clip((563-z)/110);u=u*u*(3-2*u);v=clip((394-z)/131)
  return {'Head':1-u,'Mane':u-v,'Mane.End':v}

 if b.startswith('Lock'):return blend('Head',b,clip((585-z)/101))
 if b=='Spine':return blend('Pelvis','Spine',clip((z-298)/65))
 if b.startswith('Train') or b=='Skirt':
  # Drape sections follow the overskirt near the knee instead of cutting through it.
  t=clip((308-z)/111)
  if b=='Skirt':return blend('Pelvis',b,t)
  u=clip((60-p[:,1])/68)*clip((z-34)/68)*.9
  return {'Pelvis':1-t,'Skirt':u*t,b:(1-u)*t}
 return {b:one}
def assign(o,parts,r):
 offset=0;sets=defaultdict(lambda:defaultdict(list))
 for g in parts:
  values=weights(g)
  assert np.allclose(sum(values.values()),1)
  # Quantise to a thousandth without letting the total drift on three-bone blends.
  raw=np.array(list(values.values()))
  units=np.rint(raw*1000).astype(int)
  units[raw.argmax(axis=0),np.arange(raw.shape[1])]+=1000-units.sum(axis=0)
  assert units.min()>=0 and np.all(units.sum(axis=0)==1000)
  for b,quantised in zip(values,units):
   assert b in r.data.bones,b
   for i,q in enumerate(quantised):
    if q:sets[b][q].append(offset+i)
  offset+=len(g['p'])
 for b,ww in sets.items():
  vg=o.vertex_groups.new(name=b)
  for q,ids in ww.items():vg.add([int(i) for i in ids],q/1000,'REPLACE')
 o.parent=r;mod=o.modifiers.new('Deform','ARMATURE');mod.object=r
