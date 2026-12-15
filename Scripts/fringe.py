# Loft each moving cross-section between hand drawn inner and outer contours.
# x/y/z, half width vector in XYZ, depth and twist are independently editable.
# Softly chamfered edges carry a violet pencil accent in the consolidated UV atlas.
def blade(name,k,b='Head',d=18,width=10,mirror=1,pale=1):
 m=spline(k,axis(n(d))[:,0]);a=ring(n(width))
 middle=m[:,None,:3];left=m[:,None,3:6]
 tg=unit(np.gradient(middle,axis=0))
 normal=unit(np.cross(tg,left))
 e=np.maximum(m[:,6:7],.04)
 co=C(a);si=S(a)
 puff=si*(1+.17*co+.025*S(5*a+axis(n(d))*3))
 p=middle+left*co[...,None]+normal*(puff*e)[...,None]
 p[:,:,0]*=mirror
 x,y,z=np.moveaxis(p,-1,0)
 # Lift the fringe away from the face and leave the full lid arc free when blinking.
 if name.startswith(('Part','Fringe','WispFringe','Temple','Silhouette')):
  use=(z>492)&(z<613)
  orbital=bed(x[use],z[use])
  # Keep thickness. A softplus raises the section without clamping all
  # inner and outer vertices onto a shared depth plane.
  margin=11.1 if name.startswith('Temple') else 11.3 if name.startswith('Part') else 9.2
  approach=.81*3.4*np.logaddexp(0,(y[use]-orbital+margin)/3.4)
  falloff=sat((613-z[use])/20)*sat((z[use]-492)/16)*sat((111-abs(x[use]))/9)
  y[use]-=approach*falloff*falloff*(3-2*falloff)
 # satin strands: cloudy diffuse, muted edge violet, wide highlight running along the section
 u=axis(n(d));hi=np.exp(-((p[:,:,2]-628-3*C(a*3+u*2.4))/23)**2)
 mask=.041+.16*u**2+.47*abs(co)**5+.24*abs(co)**17+.085*S(2*a-u*3)+.05*S(4*a+u*3)
 mask+=.084*C(6*a+u*3)+.045*S(9*a-u*4)+.15*np.exp(-((abs(co)-.86)/.091)**2)
 col=colmix('fffcff','c7a7df',sat(mask)) + hi[...,None]*[7,12,9]
 g=add('Hair.'+name,p,col,2,b,cap=True,flip=mirror<0)
 return g
for s in [-1,1]:
 h=side(s);bn='Lock'+h
 # from crown to the outside of the eyelash
 blade('Part'+h,[
 [4,-65,702,2,0,0,3],[19,-95,687,13,0,7,12],[45,-105,656,22,7,13,16],
 [69,-93,612,19,10,11,15],[77,-81,578,12,10,11,10],[80,-77,562,7,5,9,5],[87,-72,537,.08,.07,.08,.08]],d=20,width=10,mirror=s)
 blade('Fringe'+h,[
 [4,-82,699,1,0,0,2],[20,-109,677,14,3,6,10],[43,-119,643,23,6,7,14],
 [54,-107,609,14 if s<0 else 20,10,6,12],[61,-93,574,5,8,3,6],[68,-80,540,.08,.11,.08,.15]],d=16,mirror=s)
 # large cheek framing locks are hollow underneath at the outer canthus
 blade('Temple'+h,[
 [6,-58,706,2,0,0,3],[42,-77,691,13,6,9,13],[77,-87,658,21,12,14,18],
 [104,-68,610,23,13,9,16],[114,-42,563,20,13,5,19],
 [117,-43,526,21,14,-2,19],[103,-55,498,15,9,-6,15],[87,-69,484,6,4,-5,8],[64,-85,479,.03,.05,-.11,.12]],bn,25,12,s)
 blade('Feather'+h,[
 [8,-35,713,1,0,0,3],[57,-49,689,15,8,11,17],[98,-46,650,23,13,12,26],
 [122,-26,595,17,15,6,21],[128,-13,532,13,13,3,17],[117,-26,489,19,14,-5,18],
 [100,-30,462,11,6,-7,12],[75,-41,449,4,4,-6,8],[53,-57,449,.01,.04,-.12,.12]],bn,24,10,s)
 blade('Cheek'+h,[
 [118,6,577,18,12,7,17],[125,-6,516,20,14,4,16],[110,-17,472,16,15,6,18],
 [86,-23,443,14,16,7,16],[72,-41,419,10,10,4,12],[72,-47,396,6,5,-3,7],[82,-45,385,.07,.05,-.08,.13]],bn,18,9,s)
 blade('Trace'+h,[[100,-74,625,1,1,1,1],[132,-27,569,3,5,0,5],[131,-18,518,3,5,1,6],[117,-49,480,3,4,3,3],[93,-56,458,.04,.03,.05,.06]],bn,15,6,s)
 blade('Silhouette'+h,[[26,-94,677,1,1,1,1],[72,-111,634,4,2,3,3],[94,-91,588,3.7,3,1,4],[104,-66,545,2.6,2,1,3],[104,-63,509,1.8,1.2,-1,2],[91,-66,488,.05,.05,-.07,.1]],bn,17,6,s)
 blade('WispFringe'+h,[[7,-112,680,1,1,1,1],[33,-130,646,3,1,1,2],[43,-126,603,2,2,1,2],[57,-105,567,2,1,1,2],[68,-88,552,.11,.1,.11,.2]],d=14,width=5,mirror=s)
 # single filament beside ear
 lock('Flyaway'+h,mirror([[53,-59,684,2,2],[111,-22,631,4.3,4.1],[160,-4,568,3.7,3.7],[179,4,520,2.8,2.6],[168,-17,488,1.8,1.8],[154,-8,478,.1,.1]],s),bn,.3,s*.21,w=6,d=18)
# centered fringe drawn in layered opposing arcs, with a split lock
blade('Wick',[[4,-113,666,8,2,0,8],[5,-119,617,21,7,1,10],[7,-130,577,17,6,0,12],[2,-125,542,12,6,-2,9],[-5,-118,526,5,6,-2,6],[-17,-111,517,.08,.09,-.1,.1]],d=20,width=10)
blade('Center',[[-6,-88,700,1,0,0,1],[-21,-121,667,17,-4,-1,14],[-25,-137,624,18,-3,-3,12],[-19,-139,579,15,1,3,13],[-13,-136,548,12,2,7,11],[4,-127,529,7,4,4,6],[22,-110,517,.1,.08,.09,.09]],d=25,width=12)
blade('Split',[[-7,-92,700,1,0,0,2],[-6,-126,675,14,1,3,14],[2,-143,643,20,5,4,14],[7,-144,609,21,5,3,13],[13,-142,574,11,6,1,10],[19,-132,550,5,4,2,5],[16,-126,535,.1,.12,.02,.11]],d=21,width=12)
blade('Stroke',[[-9,-118,677,1,1,0,2],[-19,-149,633,2,1,1,2],[-17,-153,603,2,1,1,2],[1,-153,578,2,1,2,2],[29,-137,558,.06,.09,.06,.07]],d=16,width=7)
# diagonally oriented cowlick reads as a hook in both projections
lock('Ahoge',[[-10,-63,704,2,2],[-36,-84,738,8,6],[-37,-77,768,6,5],[-14,-56,788,6,5],[14,-24,789,4,3.5],[34,-9,773,3.1,3],[27,-14,754,.1,.1]],'Ahoge',-.25,.41,d=28)
