# Pattern drafting helpers
def border(name,pts,r,c,b='Spine',mat=4,close=True,w=5):
 if close:pts=np.vstack([pts,pts[0]])
 # samples already evaluated at final density
 p,t,a=pathgrid([list(v)+[r] for v in pts],len(pts)-1,n(w))
 add(name,p,c,mat,b,cap=not close)
def cloth(name,p,c,b='Spine',closed=True,flip=True,thick=1.24):
 g=add(name,p,c,0,b,closed,flip=flip)
 # solid rim turned back into garment
 d=unit(np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)))*(1 if flip else -1)
 q=p+d*thick
 add(name+'.Lining',q,'e6d6f9',0,b,closed,flip=not flip)
 for i in [-1,0]:add(name+'.Fold',np.stack([p[i],q[i]]),lace,0,b,closed,flip=(i==0)^flip)
 if not closed:
  for i in [-1,0]:add(name+'.Fold',np.stack([p[:,i],q[:,i]]),lace,0,b,False,flip=(i==-1)^flip)
def jewel(name,loc,r,b='Spine',width=.69):
 x,y,z=loc
 a=ring(8 if high else 4)+pi/2
 t=np.array([.01,.37,.84,1,.91,.08])[:,None]
 l=abs(S(a))+abs(C(a))
 p=xyz(x+r*t*S(a)*width/l,y+np.array([-.56,-.49,-.19,0,.16,.32])[:,None]*r,z+r*t*C(a)/l)
 co=np.array([rgb(s) for s in ['ffffff','f7e0ff','a781dd','78519a','c1a3ec','ecd7ff']])[:,None]
 co=co+np.array([0,1,1,.65,.1,0])[:,None,None]*(C(a*2+.48)*23-S(a+.33)*23)[...,None]
 add(name+'.Crystal',p,co,5,b,cap=True,flip=True)
 border(name+'.Mount',p[3],.078*r+.22,silver,b,4,w=4)
 if high and r>=5:
  # single triangular flash cut above the left facet
  u=axis(2);v=axis(2).T
  dx=-.17*(1-u)+.29*u+v*(1-u)*.39
  dz=.29*(1-u)-.32*u-.04*v
  add(name+'.Facet',xyz(x+r*width*dx,y-r*(.61-.18*(abs(dx)+abs(dz))),z+r*dz),'fffaff',5,b,False)
def knot(name,loc,r,b,tilt=0):
 # Six interleaved loops, with an axial wave at each crossing
 x,y,z=loc
 wide=1.365 if name=='Temple' else 1
 g=bead(name+'.Mount', (0,0,0),(r*.89*wide,r*.154,r*.89),'694d87',4,b,7,16)
 X,Y,Z=g['p'].copy().T
 g['p'][:]=xyz(x+X*cos(tilt)-(Y+r*.36)*sin(tilt),y+(Y+r*.36)*cos(tilt)+X*sin(tilt),z+Z)
 y-=r*.115
 # One continuous six-loop cord. Opposite crossing heights prevent a flat rosette.
 count=n(112 if name=='Temple' else (91 if high or name=='Waist' else 66))
 a=np.linspace(0,2*pi,count+1)[:,None];q=6*a
 X=wide*r*(.565*C(a)+.303*C(a+q));Z=r*(.565*S(a)+.303*S(a+q))
 Y=r*(.201*S(q)+.019*C(2*q))
 mid=xyz(x+X*cos(tilt)-Y*sin(tilt),y+Y*cos(tilt)+X*sin(tilt),z+Z)
 along=unit(np.roll(mid[:-1],-1,axis=0)-np.roll(mid[:-1],1,axis=0))
 along=np.concatenate([along,along[:1]])
 forward=np.array([sin(tilt),-cos(tilt),0.])
 lateral=unit(np.cross(along,forward));toward=unit(np.cross(lateral,along))
 a=ring(n(8 if high or name=='Temple' else 6))
 r0=.128*r*(1+.037*C(3*a-4*q))
 pts=mid+(r0*C(a))[...,None]*toward+(r0*S(a))[...,None]*lateral
 shade=sat(.045+.66*(1-np.maximum(0,C(a)))**1.3+.263*S(q)+.085*C(a*3+q*4))
 add(name+'.Knot',pts,colmix('fffdff','9a75bb',shade),0,b,flip=False)
 bead(name+'.Pearl',(x+.07*r*sin(tilt),y-.07*r*cos(tilt),z),r*.185,'eee3fa',4,b,4,8)
def tassel(name,x,y,z,q,b):
 pipe(name+'.String',[[x,y+19,z+10*q],[x,y,z+3*q],[x,y-2,z-10*q],[x,y-4,z-34*q]],1.4*q,silver,4,b,4,5)
 bead(name+'.Bead',(x,y-2,z-5*q),4.6*q,ice,4,b,4,7)
 jewel(name,[x,y-4,z-18*q],10.7*q,b)
 bead(name+'.Bead',(x,y-5,z-32*q),4.5*q,silver,4,b,4,7)
 k=[[x,y-5,z-33*q,3*q],[x,y-6,z-38*q,6*q],[x+q,y-7,z-58*q,7*q],[x+q,y-7,z-68*q,8*q],[x+q,y-7,z-69*q,6*q]]
 g=tube(name+'.Tassel',k,lace,0,b,10 if high else 7,16 if high else 10,flute=lambda t,a:1+.072*C(9*a+.32*t))
 if high:
  for index in range(13):
   a=2*pi*index/13
   path=[]
   for k0 in [0,.19,.47,.73,1]:
    rad=(5.2+2.63*k0)*q
    path.append([x+q*k0+rad*sin(a+.24*k0),y-6.3-k0-rad*cos(a+.24*k0),z-q*(38+(30.2+1.5*sin(4*a))*k0)])
   pipe(name+'.Filament',path,.38*q,'e2ccf4' if index%3 else 'fffaff',0,b,6,4)
 for i in [-1,0,1]:
  pipe(name+'.Thread',[[x+i*q*2,y-5*q-6,z-39*q],[x+i*q*3,y-6*q-6,z-53*q],[x+q+i*q*4,y-7*q-7,z-67*q]],.55*q,trim,4,b,4,4)
# High collar, fitted bodice, satin yoke and raised bias tape
loft('Collar',[[409,36,29,-7],[424,27,26,-7],[433,22,23,-7],[447,22,23,-7]],lace,0,'Spine',9,24)
loft('Collar.Braid',[[443,22.6,23.6,-7],[445,23,24,-7],[447,22.5,23.5,-7]],trim,4,'Spine',3,24)
bod=[[290,56,47,-7],[315,48,43,-7],[346,41,37,-8],[377,45,40,-9],[401,42,36,-9],[417,29,30,-9],[428,19,21,-8]]
loft('Bodice',bod,silk,0,'Spine',18,32)
for s in [-1,1]:
 pipe('Bodice.Princess',mirror([[37,-40,301],[28,-41,329],[27,-39,354],[31,-39,386],[28,-38,401],[17,-36,416]],s),.91,'d9beee',0,'Spine',14)
 pipe('Bodice.Yoke',mirror([[0,-48,399],[19,-43,411],[35,-27,422],[27,-6,429],[27,13,420],[24,21,398]],s),2.4,trim,4,'Spine',13)
 pipe('Bodice.Strap',mirror([[39,-28,390],[43,-23,404],[38,-15,421],[33,0,428],[35,14,409],[36,18,390]],s),2.35,lace,0,'Spine',12)
 pipe('Belt.Tape',mirror([[0,-56,286],[16,-55,289],[33,-50,298],[51,-34,309],[55,0,312],[44,29,311],[0,40,309]],s),3.7,trim,4,'Pelvis',14)
for j,(z,y,r) in enumerate([(434,-33,6),(423,-39,8),(410,-45,6),(397,-49,9),(382,-53,7),(368,-52,6),(354,-50,8)]):
 jewel('Bodice',(0,y,z),r)
pipe('Bodice.Pearl',[[0,-32,441],[0,-41,417],[0,-51,394],[0,-50,367],[0,-48,352]],1.85,trim,4,'Spine')
# Embroidered mirrored leaves and bias diamonds, projected to the fitted bodice.
def lay(x,z,raise_by=1.08):
 z0,rx,ry,cy=np.array(bod).T
 return [x,float(np.interp(z,z0,cy)-np.interp(z,z0,ry)*math.sqrt(max(0,1-(x/np.interp(z,z0,rx))**2))-raise_by),z]
for sign in (-1,1):
 for k in range(4):
  top=407-14*k
  pts=[lay(sign*x,top+z) for x,z in [(3,1),(10,-4),(14,-8),(9,-11),(3,-14)]]
  pipe('Bodice.Lily',pts,.83,'b88ede',0,'Spine',7,4)
  leaf=[lay(sign*x,top+z,1.14) for x,z in [(10,-4),(12,-1),(16,0),(15,-3),(14,-8)]]
  pipe('Bodice.Foil',leaf,.63,'d1ace2',4,'Spine',6,4)
 for k in range(3):
  j=9+7*k
  z=420-.56*j
  pts=np.asarray([lay(sign*x,zz,1.4) for x,zz in [(j-3,z),(j,z+4),(j+3,z),(j,z-4)]])
  border('Bodice.Fret',pts,.85,trim,'Spine',0,True,4)
 for x in (16,23):
  pts=[lay(sign*(x+u),z) for u,z in [(7,303),(0,313),(-2,326),(0,337),(2,342)]]
  pipe('Bodice.Vine',pts,.63,'cfb4e8',0,'Spine',8,4)
# pleated high-low skirt
def gown(t,a):
 wave=S(9*a+t*1.5)+.48*C(14*a-t*1.3)
 r=1+(.014+.059*t**1.7)*wave
 return xyz((50+54*t**1.18)*S(a)*r,-6-(44+54*t**1.06)*C(a)*r,311-t*(201-8*C(a)+8*S(3*a+.34)+7*S(a))+t**2*4*wave)
# Back-open overskirt. The fitted undertrain covers the opening beneath the tail.
t=axis(n(16 if high else 14));a=axis(n(62 if high else 47)).T*4.02-2.01
p=gown(t,a);cloth('Skirt.Ivory',p,colmix(silk,'d8bff6',sat(.03+.23*t*(-S(a*9+1.5*t)))), 'Skirt',False)
for v,r,c in [(1,1.45,trim),(.956,1.25,'c6a3eb'),(.925,.86,'d3b4ed')]:
 p=gown(np.array([[v]]),a)[0];p[:,:2]*=1.017;border('Skirt.Welt',p,r,c,'Skirt',close=False)
for j in range(-10,11):
 a0=j*.13;u=np.array([a0-.05,a0,a0+.05,a0,a0-.05]);v=np.array([.91,.87 if j%2==0 else .89,.91,.944,.91])
 p=gown(v,u);p[:,:2]*=1.026;border('Skirt.Lattice',p,1,'cfaced','Skirt',0,False,4)
 if j%2==0:bead('Skirt.Seed',p[1],1.91,lilac,4,'Skirt',3,5)
# Picot arches along the visible front hem. Each crest sits on the curved dress.
for j in range(-10,10):
 u=np.linspace(0,1,n(6)+1)
 q=gown(.949+.014*S(pi*u),.13*(u+j));q[:,:2]*=1.024
 border('Skirt.Picot',q,.76,'bda2dc','Skirt',0,False,4)
# Four separate spiral flounces, parted for the tail
for s in (-1,1):
 h=side(s);b='Train'+h
 for j in range(2):
  t=axis(n(26 if high else 14));u=axis(n(41 if high else 24)).T
  # The back slit opens only at the actual tail exit. Hem returns to overlap.
  gap=(.94+.05*j)*sat((.57-t)/.31)+.13*sat((.73-t)/.27)
  a=.81+j*.44+u*(pi+.027-.81-j*.44-gap)
  a=a+.052*S(7*pi*t+u*3+j*.7)*(1-u)**2
  waves=S(12*a+2.9*t+j*1.4)+.32*C(18*a-3.4*t)
  f=(t**.71)*(.073*waves+.055*S(7*pi*t+j)*(1-u)**3)
  rx=(57+112*t**.91-36*j*t)*(1+f)
  ry=(51+88*t-32*j*t)*(1+f)
  z=311-(311-j*35)*t+4*S(a*9+t)*t-(1-u)*t*S(4*pi*t+j)*8+8*t
  z+=np.maximum(0,2-z)
  p=xyz(rx*S(a)*s,7+30*t-ry*C(a)+s*u**5*2.75,z)
  # stagger the two linings
  # Ease forward under the caudal arc, retaining generous ease at the side seams.
  p[:,:,1]+=1*j
  def outside(p,d):
   x,y,z=np.moveaxis(p,-1,0)
   f=sat((316-z)/196)
   radial=(1.13+sat((z-283)/26)*.04)/(np.sqrt((x/(50+54*f**1.18))**2+((y+6)/(44+54*f**1.06))**2)+1e-6)
   rad=1+np.maximum(0,radial-1)*sat((z-72)/27)
   return xyz(x*rad,(y+6)*rad-6,z)
  p=outside(p,0)
  x,y,z=np.moveaxis(p,-1,0)
  under=np.interp(z,[0,58,111,148,193,225,260,316],[104,83,65,53,41,31,22,23])
  clearance=under+.00275*(x+12)**2-8*j+3.6*C(12*a+2*t)
  y[:]=y-np.logaddexp(0,(y-clearance)*.18)/.18
  x+=s*22*sat((y+2)/20)*sat((z-114)/50)*sat((300-z)/59)
  y+=u**4*(s*1.9)
  p=xyz(x,y,z)
  cloth('Train.Layer%d'%j+h,p,colmix('fef8ff','c8a5eb',sat(.23-.22*waves+.16*j)),b,False,s>0)
  for pts in [p[:,0],p[-1]]:
   border('Train.Piping'+h,pts,1.75,trim,b,0,False)
  # Ruffle strip lies in front of the opening, with a rolled edge
  # Draft from the stitched edge to the free spiral. An integrated bias
  # curve leads the ridge into the valley. Widen the outermost scallop at the foot.
  edge=p[:,0];v=axis(n(10 if high else 6)).T;tt=axis(n(64 if high else 45))
  basep=spline(edge,tt)
  phase=2*pi*(3.46*tt+.11*v+.35*j)+.26-.42*C(2*pi*tt)
  wave=S(phase);slide=C(phase)
  width=(11+13*tt**.79)*(1+.3*j)
  free_x=48+44*tt**.86+j*(15+26*tt)+width*(wave*.83+.24*slide-.12*C(phase*2))
  free_y=-59-48*tt+j*15+(10+12*tt)*slide-7*wave
  free_z=304-(292-6*j)*tt+(16+6*tt)*slide-5.1*wave-3.45*S(phase*2)
  free_z=np.maximum(free_z,2.8)
  outward=xyz(s*free_x,free_y,free_z)
  p=basep*(1-v[...,None])+outward*v[...,None]
  p[:,:,0]+=s*S(pi*v)*(6.5*wave+3)
  p[:,:,1]-=S(pi*v)*(9-3*slide)
  p[:,:,2]+=S(pi*v)*6*slide
  p[:,:,2]=np.maximum(2.4,p[:,:,2])
  p=outside(p,1)
  color=colmix('fffaff','cfa3ef',sat(.12-.082*slide+.17*wave+.21*(1-v)**2))
  cloth('Train.Flounce'+h,p,color,b,False,s<0,.87)
  border('Train.Roll'+h,p[:,-1],1.17,'b597da',b,0,False,5)
  if high:
   for idx in [-3,-5]:
    border('Train.Bias'+h,p[:,idx]+[0,-.38,0],.45 if idx==-3 else .36,'e1c4f6',b,0,False,4)
  border('Train.Bind'+h,p[-1],.96,'dabee9',b,0,False,4)
 # Detachable double bell sleeves and shoulder lace
 for j,(v1,v2,r1,r2) in enumerate([(0,1,15,22),(.04,.56,17,28),(.42,.98,19,33),(-.01,.16,18,20),(.92,1.13,15,16)]):
  t=axis(n(8 if high else 6 if j in (1,2) else 4));a=ring(n(24 if high else 18));u=v1+(v2-v1)*t
  w=S((6 if j in [1,2] else 8)*a+t)*t
  r=(r1+(r2-r1)*t**1.59)*(1+w*.126)
  p=xyz(s*(62+40*u+.886*S(a)*r),-5-22*u-r*C(a),392-88*u+.45*S(a)*r+w*3.3)
  b='Arm'+h
  cloth('Sleeve.%d'%j+h,p,colmix(silk,'d6b4f0',sat(.12-.22*w)),b,True,s>0)
  border('Sleeve.Lace'+h,p[-1],1.15,trim,b)
  if high and j in (1,2):
   for i in [-3,-4]:
    border('Sleeve.Faggoting'+h,p[i],.61,'d3b7f1',b,0,True,4)
  if j==3:
   border('Sleeve.Band'+h,p[0],1.65,trim,b)
   jewel('Sleeve',(s*67,-27,385),5.1,b)
 # shoes with ankle lace and straps
 b='Foot'+h
 a=ring(n(24 if high else 20));t=axis(n(4));p=xyz(s*31+(19+t)*S(a),-(19+t)*C(a),67+12*t+2.1*S(9*a))
 cloth('Garter'+h,p,lace,b,flip=False)
 for pts in [p[0],p[-1]]:border('Ankle.Braid'+h,pts,1.25,trim,b)
 for v in [-1,1]:
  pipe('Shoe.Strap',[[s*31+v*20,-30,27],[s*31+v*15,-20,46],[s*31+v*7,-18,64],[s*31,-19,71]],1.85,trim,4,b,8)
 jewel('Garter',(s*31,-23,72),5.5,b)
 for dir in (-1,1):
  pts=[[s*31+dir*x,y,z] for x,y,z in [(0,-21,71),(6,-23,76),(12,-21,76),(11,-22,71),(7,-23,68),(0,-21,71)]]
  pipe('Shoe.Bow',pts,1.84,lace,0,b,9,5)
 loft('Shoe.Heel',[[.15,13,10,10,31*s],[3,15,11,10,31*s],[12,17,13,8,31*s],[14,16,11,8,31*s]],'e9d8f8',0,b,5,12)

 knot('Shoe',(s*29,-55,29),12,b,s*.1)
 tassel('Garter',s*51,-8,72,.55,b)
# Floating back lining follows the pelvis underneath the tail root.
# It stops above the heels and below the first caudal joint.
t=axis(n(11));v=axis(n(22)).T*2-1
p=xyz(v*(67+31*t),29+37*t**1.48+2*C(3*pi*v)-7*v*v,223-211*t+t*t*S(4*pi*v)*4)
cloth('Underskirt',p,'ebddf9','Pelvis',False,False)
border('Underskirt.Welt',p[-1],1.07,trim,'Pelvis',0,False)
# applique knots, crystals, silver chain and tassels
for s in [-1,1]:
 h=side(s);b='Tassel'+h
 knot('Waist',(49*s,-63,309),23,'Pelvis',s*.35)
 knot('Skirt',(58*s,-102,151-11*s),15.8,'Skirt',s*.4)
 for j in range(3):jewel('Skirt',(s*(55+j*1.4),-88+j*4,170-10*s+j*15),6-j*.5,'Skirt')
 tassel('Waist',s*53,-85,289,.75,b)
 tassel('Waist',s*73,-73,296,.52,b)
 for j in range(11):
  v=j/10;x=s*(1+44*v);y=-59+6*v*v;z=282+16*v*v
  a=np.linspace(0,2*pi,n(8)+1)
  border('Belt.Chain',xyz(x+3.9*C(a),y+1.9*S(a)*(j%2),z+(2.4-1.7*(j%2))*S(a)+2.1*v*C(a)),.89,'a991bf','Pelvis',4,False,4)
jewel('Waist',(0,-59,284),5,'Pelvis')
tassel('Chatelaine',23,-60,284,.62,'Tassel.L')
pipe("Waist.Drop",[[51,-63,301],[58,-84,292],[62,-96,277]],1.8,silver,4,"Tassel.L")
tassel('Chatelaine',62,-96,278,1.18,'Tassel.L')
# wearer left
knot('Temple',(132,-39,593),33.4,'Head',.775)
idx=len(groups)
tassel('Temple',139,-24,557,1.49,'Pendant')
for g in groups[idx:]:
 x,y,z=g['p'].T
 if 'Crystal' in g['name'] or 'Mount' in g['name']:
  xx=x-139;yy=y+28
  x[:]=139+.92*xx-.74*yy
  y[:]=-28+.92*xx+.74*yy
 for arr,d in [(x,139),(y,-30)]:
  arr[:]=d+.91*(arr-d)

for part in groups:
 if part['name'].startswith('Hair.'):
  x,y,z=part['p'].T
  local=np.exp(-((x+y-93)/72)**6-((z-589)/59)**6)
  d=np.maximum(0,x-y-155)*local
  x-=d*.36;y+=d*.64
  pressed=np.exp(-((y+27)/33)**4-((z-510)/51)**4)
  x-=np.maximum(0,x-128)*pressed

if high:
 for s in (-1,1):
  for j in range(10):
   a0=s*(.06+j*.127)
   u=np.linspace(0,pi,15)
   pt=gown(.891-.023*S(u),a0+.047*C(u));pt[:,:2]*=1.03
   border('Skirt.Petals',pt,.48,'b992dc','Skirt',0,False,w=4)
   if j%2:bead('Skirt.Pearl',pt[7],1.56,'fff8fd',4,'Skirt',4,6)
  for j in range(6):
   a0=s*(.165+.225*j)
   u=np.linspace(0,pi,12)
   a=a0+.101*C(u)
   pt=xyz(22.8*S(a),-7-23.9*C(a),443-4.3*S(u))
   border('Collar.Pearl',pt,.57,'e5cbf6','Spine',0,False,4)
