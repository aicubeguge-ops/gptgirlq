"""Shared, view-independent portrait surface. All dimensions in design units.
Columns are height, half-width, depth at the midline, depth at the ear and malar curvature.
Evaluate the same profile in Blender for mouth/eyelid shape keys, using NumPy only.
"""
import numpy as np
profile=np.array([
 [450,.8,58,-56,0],[451,16,78,-54,1],[453,31,90,-51,2],[457,50,100,-46,5],
 [462,64,107,-42,12],[469,74,113,-38,20],[476,80,116,-33,31],
 [484,87,118.1,-27,45],[491,94,118.7,-21,56],[496,99,118.3,-17,65],
 [501,103,116.5,-12,74],[508,109,112.4,-7,83],[517,114,111.1,-3,90],
 [530,118,112.1,0,94],[545,120,114,1,88],[563,123,118,2,71],
 [584,124,120,3,52],[607,120,119,3,35],[639,104,106,4,18],
 [663,84,80,6,6],[680,57,50,7,2],[691,26,18,6,0],[694,.7,-4.5,5,0]],float)
def smooth_profile(z):
 x=profile[:,0];p=profile[:,1:];h=np.diff(x)
 d=np.diff(p,axis=0)/h[:,None]
 mid=(d[:-1]*h[1:,None]+d[1:]*h[:-1,None])/(h[:-1,None]+h[1:,None])
 slopes=np.vstack([d[0],mid,d[-1]])
 i=np.clip(np.searchsorted(x,z)-1,0,len(h)-1);t=np.clip((z-x[i])/h[i],0,1)[...,None]
 return np.moveaxis(p[i]+(p[i+1]-p[i])*t*t*(3-2*t)+h[i][...,None]*t*(1-t)*((1-t)*slopes[i]-t*slopes[i+1]),-1,0)
def facey(x,z):
 w,d,o,b=smooth_profile(z)
 r=np.minimum(1,(x/w)**2);c=np.sqrt(1-r)
 y=o-(o+d)*c+b*(.223*(1-np.exp(-(x/30)**2))*(1-r**3)+.055*r*c)
 # Curvature follows the eye socket, eased into the cheek and temple.
 a=np.abs(x)
 orbital=-d+(d-100.1)*(1-np.exp(-(a/25)**2))+.00137*a*a+.198*(np.sqrt(a*a+64)-8)+.0052*np.maximum(a-60,0)**2
 smooth=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
 mask=smooth((z-465)/29)*smooth((599-z)/49)*smooth((1-a/w)/.29)
 y=y*(1-mask)+orbital*mask
 # slight nose ramp and recessed eyelid transition
 return y-2.9*np.exp(-(x/8.9)**2-((z-497)/4.9)**2)-1.26*np.exp(-(x/8.5)**2-((z-474.2)/4.75)**2)+.74*np.exp(-(x/6)**2-((z-473.55)/1.52)**2)
def bed(x,z):
 r=((abs(x)-50)/36)**2+((z-516)/28)**2
 return facey(x,z)-1.04*np.exp(-1.45*r)
