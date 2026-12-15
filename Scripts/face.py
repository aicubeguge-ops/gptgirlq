# Curved eye panels, hand-profiled eyelids and crystalline iris zones.
def eye(s):
 h=side(s);bone='Eye'+h
 def panel(name,x,z,depth,co,tag='eye',bo='Head',closed=False,rev=False):
  px,zz=np.broadcast_arrays(x*s,z)
  return add(name+h,xyz(px,bed(px,zz)-depth,zz),co,7,bo,closed=closed,flip=(s<0)^rev,expr=tag+h)
 def lens(name,x,z,rx,rz,col,off,nb=18,nr=4,tag='eye',bo=bone,bias=0):
  t=axis(n(nr))*.9996+.0004;a=ring(n(nb))
  xx=x+rx*t*S(a)*(1+bias*C(a));zz=z+rz*t*C(a)
  if name=='Iris':zz-=sat((504-zz)/7)*np.minimum(1.32,((xx-x)/7.8)**2*1.21)
  panel(name,xx,zz,off,col(t,a,xx,zz) if callable(col) else col,tag,bo,True)
 # sclera is tapered to a point at the tear duct, the outer corner runs into the lash
 xs=np.array([22,24,29,36,45,54,64,72,78,82,84.5])
 bottom=[528,515,505,499,494.9,494.4,497.3,501,506,514,526]
 top=[528,530,534.5,538,540,540,538.8,536.3,533,530,526]
 t=axis(n(9));a=axis(n(23)).T
 x=22.04+62.4*(.5-.5*C(pi*a));z=(1-t)*PchipInterpolator(xs,bottom)(x)+t*PchipInterpolator(xs,top)(x)
 v=sat((z-504)/27)
 scl=colmix('fffafc','bda9ce',.05+.67*sat((v-.55)*2.5)*sat((x-19)/50))
 scl=colmix(scl,'ffece9',sat((29-x)/7)*.5)
 panel('Sclera',x,z,1.02,scl)
 def spectrum(t,a,x,z):
  r=(x-49.6)/19.5
  v=(z-494)/44
  arc=v+.265*r**2
  base=colmix('edd2ff','debbf5',sat((arc-.15)*4))
  base=colmix(base,'ac84d1',sat((arc-.39)*9))
  base=colmix(base,'865cb2',sat((arc-.604)*8))
  base=colmix(base,'9d7bc0',sat((v-.68)*5))
  base=colmix(base,'624383',sat((v-.815)*7))
  # reflected pool, inner aureole, tapered edge
  pool=np.exp(-((x-48.4)/11.9)**2-((z-499.5)/8.8)**2)
  base=colmix(base,'fff5ff',pool*.94)
  base+=np.exp(-((t-.58)/.047)**2)[...,None]*np.array([7,6,5.5])
  base+=np.maximum(-C(a),0)[...,None]*(S(a*19+t*1.7)**8)[...,None]*np.array([6,7,8])
  edge=colmix('7549a0','2f153c',sat((v-.19)*1.55))
  edge=colmix(edge,'ce91b6',sat((.085-v)*11))
  return colmix(base,edge,sat((t-.868)*10)*(.6+.4*sat(v*2.5)))
 lens('Iris',49.6,517.1,19.38,22.92,spectrum,1.64,32,15,bias=.086)
 lens('Pupil',49.2,516.8,3.06,6.06,lambda t,a,x,z:colmix('6e4894','8965ac',sat(t**4+.41*(519-z)/9)),2.16,15,4)
 lens('Prism',49,500.25,10.25,7.22,lambda t,a,x,z:colmix('fff9ff','e8c9f7',sat(t**1.96*.8)),2.24,20,5,'spark')
 lens('Glint',48.1,529.1,3.26,3.86,lambda t,a,x,z:colmix('ffffff','eee7ff',t**4),2.72,14,3,'spark')
 lens('Glint.far',61.8,527,2.61,1.25,'b598d3',2.57,8,2,'spark')
 lens('Glint.ray',62.6,504,.89,.66,'fcefff',2.6,10,2,'spark')
 lens('Glint.ray',35.8,503.4,.63,.84,'fdf6ff',2.6,8,2,'spark')
 # Boundary-defined strokes wrap the orbital surface. Variable width is independent of depth.
 def stroke(name,pts,c,depth,tag,D=14,W=3):
  x0,lo,up=np.array(pts).T;t=axis(n(W));x=np.linspace(x0[0],x0[-1],n(D)+1)[None,:]
  z=PchipInterpolator(x0,lo)(x)*(1-t)+PchipInterpolator(x0,up)(x)*t
  panel(name,x,z,depth,c(t,x,z) if callable(c) else c,tag)
 def lash(t,x,z):
  col=colmix('39213c','281431',sat((x-43)/31)+0*t)
  col=colmix(col,'71363d',sat((x-70)/21)**1.25+.85*sat((37-x)/16))
  return colmix(col,'80669a',.64*np.exp(-((x-45)/16)**2-((t-.65)/.36)**2))
 stroke('Lid.Shade',[(20,531.9,532),(31,539,541),(43,544,546),(60,544.5,546.5),(74,540,542),(85,534,535)],'edbdbe',1.28,'fold')
 stroke('Eyelid',[(23,527.8,527.9),(27,532,536.4),(35,534.9,541),(46,535.7,544.4),(57,534.7,544.2),(66,533.2,543.4),(77,529.8,539.8),(84,524.4,535),(89,527,531),(97,529.7,529.8)],lash,3.25,'lash',25,6)
 stroke('Eyeliner',[(69,532.1,532.2),(76,529,536.5),(80,524,535.6),(81.4,517,535.1),(82,510.5,534.5),(83.3,507,533.7),(86.3,518,532.3),(91,526,531),(97,529.7,529.8)],lambda t,x,z:colmix('77404b','321829',sat((z-511)/19)*sat((99-x)/14)),3.4,'lash',16,3)
 stroke('Lash.A',[(68,540.6,540.7),(74,538.4,541.9),(80,536,540.8),(85,533.3,534)],'3f2234',3.52,'lash',6,2)
 stroke('Lash.B',[(68.5,540,540.5),(74,540,542.2),(80,542,545),(81,545.2,545.3)],'432139',3.58,'lash',6,2)
 stroke('Lash.Inner',[(24,531.6,531.7),(29,536,538.1),(34,539.9,541.3),(40,541.9,542)],'663345',3.54,'lash',7,2)
 stroke('Lower',[(36,498.1,498.2),(43,494.4,495.1),(51,493.9,494.7),(57,494.7,495.2),(63,498.1,498.2)],'dfa9b7',2.34,'eye',9,2)
 stroke('Fold',[(26,541.2,541.25),(31,546,547.5),(43,549.2,550.6),(51,549.1,550.1),(63,545.8,545.9)],'e1aaae',1.53,'fold',15,2)
 stroke('Brow',[(20,579.6,579.7),(32,581,582.45),(42,581,583.05),(57,579,581),(74,574,575.4),(91,562,562.1)],'b597be',1.65,'brow',17,3)
 for i in range(4):
  x=51+5*i
  stroke('Blush',[(x,483,483.1),(x+.9,484,486.2),(x+2.2,487,489.1),(x+2.7,489.3,489.4)],'ffd4d9',.61,'blush',4,2)
for s in [-1,1]:eye(s)
t=axis(n(5));a=ring(n(24))
x=2.56*t*C(a);z=474.07+.73*t*S(a)-1.14*(x/2.56)**2
add('Mouth',xyz(x,facey(x,z)-1.02-.17*(1-t*t),z),colmix('f8a4ac','8c414f',sat(.18+t*.35+S(a)*.30)),7,'Head',expr='mouth',flip=True)
# In the neutral shape these two curved insets stay under the lip surface.
# Their individual coordinates are driven by the same viseme weights.
u=axis(n(3));v=axis(n(11)).T*2-1
for tag in ['enamel','tongue']:
 h=tag=='enamel'
 x=(.77 if h else .75)*v+u*0
 top=(.86-.43*v*v) if h else (-.16-.41*v*v)
 lower=(.60-.2*v*v) if h else (-.90+.30*v*v)
 z=lower+u*(top-lower)
 shade=colmix('fffafa','fcdede',u*.75) if h else colmix('e57791','ffbdc3',u*.78)
 px=2.56*x;pz=474.07+.73*z-1.14*x*x
 add('Mouth.'+tag,xyz(px,facey(px,pz)+.75,pz),shade,7,'Head',closed=False,expr=tag)
bead('Nose.light',(0,float(facey(0.,493))-.24,493),(.93,.36,.79),'fffefb',7,'Head',4,8)
