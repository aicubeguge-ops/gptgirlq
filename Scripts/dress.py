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
 a=ring(4)+pi/2
 t=np.array([.01,.35,.93,1,.91,.08])[:,None]
 p=xyz(x+r*t*S(a)*width,y+np.array([-.56,-.49,-.19,0,.16,.32])[:,None]*r,z+r*t*C(a))
 add(name+'.Crystal',p,np.array([rgb(s) for s in ['ffffff','eccdff','9955db','734792','b18feb','ebcfff']])[:,None],5,b,cap=True,flip=True)
 border(name+'.Mount',p[3],.11*r+ .28,silver,b,4,w=4)
def knot(name,loc,r,b,tilt=0):
 # Six interleaved loops, with an axial wave at each crossing
 x,y,z=loc
 wide=1.365 if name=='Temple' else 1
 g=bead(name+'.Mount', (0,0,0),(r*.94*wide,r*.265,r*.94),'80638c',4,b,7,16)
 X,Y,Z=g['p'].copy().T
 g['p'][:]=xyz(x+X*cos(tilt)-(Y+r*.40)*sin(tilt),y+(Y+r*.40)*cos(tilt)+X*sin(tilt),z+Z)
 y-=r*.115
 for j in range(6):
  u=j*pi/3;t=np.linspace(0,2*pi,n(19 if name=='Temple' else 15)+1)
  xx=.514+.366*C(t);zz=.407*S(t)+.175*C(t)
  X=wide*r*(cos(u)*xx+sin(u)*zz);Z=r*(cos(u)*zz-sin(u)*xx);Y=r*(.115*S(t-.3)+.052*S(2*t+.8))
  pts=xyz(x+X*cos(tilt)-Y*sin(tilt),y+Y*cos(tilt)+X*sin(tilt),z+Z)
  border(name+'.Knot',pts,.144*r,'fff9ff',b,0,False,w=7)
  knotg=groups[-1];v=knotg['p'][:-2].reshape(len(pts),-1,3)-pts[:,None,:]
  nface=unit(v)@np.array([sin(tilt),-cos(tilt),0.])
  tint=colmix('fffbff','aa84c1',sat(1-nface)**1.38*.77)
  knotg['c'][:-2]=tint.reshape(-1,3)
 bead(name+'.Pearl',loc,r*.184,'ece3ff',4,b,4,8)
def tassel(name,x,y,z,q,b):
 pipe(name+'.String',[[x,y+19,z+10*q],[x,y,z+3*q],[x,y-2,z-10*q],[x,y-4,z-34*q]],1.4*q,silver,4,b,4,5)
 bead(name+'.Bead',(x,y-2,z-5*q),4.6*q,ice,4,b,4,7)
 jewel(name,[x,y-4,z-18*q],10.7*q,b)
 bead(name+'.Bead',(x,y-5,z-32*q),4.5*q,silver,4,b,4,7)
 k=[[x,y-5,z-33*q,3*q],[x,y-6,z-38*q,6*q],[x+q,y-7,z-58*q,7*q],[x+q,y-7,z-68*q,8*q],[x+q,y-7,z-69*q,6*q]]
 g=tube(name+'.Tassel',k,lace,0,b,8,12,flute=lambda t,a:1+.094*C(6*a))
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
t=axis(n(13));a=ring(n(60 if high else 54))
p=gown(t,a);cloth('Skirt.Ivory',p,colmix(silk,'d8bff6',sat(.03+.23*t*(-S(a*9+1.5*t)))), 'Skirt')
for v,r,c in [(1,1.45,trim),(.956,1.25,'c6a3eb'),(.925,.86,'d3b4ed')]:
 p=gown(np.array([[v]]),a)[0];p[:,:2]*=1.017;border('Skirt.Welt',p,r,c,'Skirt')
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
  t=axis(n(22 if high else 17));u=axis(n(36 if high else 29)).T
  a=.79+j*.53+u*(2.36-j*.53-.18*S(t*pi)**2)
  a=a+.052*S(7*pi*t+u*3+j*.7)*(1-u)**2
  waves=S(12*a+3*t+j*1.4)+.33*C(21*a-4*t)
  f=(t**.71)*(.073*waves+.055*S(7*pi*t+j)*(1-u)**3)
  rx=(57+112*t**.91-36*j*t)*(1+f)
  ry=(51+88*t-32*j*t)*(1+f)
  z=311-(311-j*35)*t+4*S(a*9+t)*t-(1-u)*t*S(4*pi*t+j)*8+8*t
  z+=np.maximum(0,2-z)
  p=xyz(rx*S(a)*s,7+30*t-ry*C(a),z)
  # stagger the two linings
  p[:,:,1]+=1*j
  cloth('Train.Layer%d'%j+h,p,colmix('fef8ff','c8a5eb',sat(.23-.22*waves+.16*j)),b,False,s>0)
  for pts in [p[:,0],p[-1]]:
   border('Train.Piping'+h,pts,1.75,trim,b,0,False)
  # Ruffle strip lies in front of the opening, with a rolled edge
  edge=p[:,0];v=axis(n(7)).T;tt=axis(n(55));a0=.667+j*.31
  wave=S(2*pi*(3.15*tt+.18*v+j*.38)+.35)
  q=(21+37*tt)*v
  base=(56+121*tt**.91-8*j*tt)
  x=base*sin(a0)+q*.43+(wave*(8+16*tt))*(.33+v*.91)
  y=-2+20*tt-(55+90*tt)*cos(a0)-q*(1.17-.34*wave)
  z=305-286*tt+(v*15+2)*C(6.30*pi*tt+1.13*v+j*2.38+.35)+9*j
  z=np.maximum(z,2)
  basep=spline(edge,tt)
  # stitched seam follows the cut edge of the train exactly
  p=xyz(s*x,y+v*23*tt,z)
  p=basep*(1-v[...,None])+p*v[...,None]
  p[:,:,0]+=s*7*S(np.pi*v)*wave
  p[:,:,1]-=S(np.pi*v)*11
  cloth('Train.Flounce'+h,p,colmix('fffaff','cdb0ef',.36+.28*wave),b,False,s<0)
  border('Train.Roll'+h,p[:,-1],1.16,'c5abe1',b,0,False)
 # Detachable double bell sleeves and shoulder lace
 for j,(v1,v2,r1,r2) in enumerate([(0,1,15,22),(.04,.56,17,28),(.42,.98,19,33),(-.01,.16,18,20),(.92,1.13,15,16)]):
  t=axis(n(6 if high or j in (1,2) else 5));a=ring(n(24 if high else 20));u=v1+(v2-v1)*t
  w=S((6 if j in [1,2] else 8)*a+t)*t
  r=(r1+(r2-r1)*t**1.59)*(1+w*.126)
  p=xyz(s*(62+40*u+.886*S(a)*r),-5-22*u-r*C(a),392-88*u+.45*S(a)*r+w*3.3)
  b='Arm'+h
  cloth('Sleeve.%d'%j+h,p,colmix(silk,'d6b4f0',sat(.12-.22*w)),b,True,s>0)
  border('Sleeve.Lace'+h,p[-1],1.15,trim,b)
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
