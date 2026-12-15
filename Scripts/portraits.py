from photos import *
from form import raster
from expressions import deform
import pickle
g=pickle.load(open('../rt.pkl','rb'))
for key in ['Basis','Smile','Joy','Blink','Open','Plain']:
 gg=[dict(a,p=deform(a,key)) for a in g if key!='Plain' or not a['expr'].startswith('spark')]
 raster(gg,'../pose.bin')
 ims=[shot('../pose',a,e,550,550,326,543,0,-54,mode=1 if key=='Plain' else 0) for a,e in ([(0,0),(90,0),(45,0),(-45,0),(0,-19)] if key=='Basis' else [(0,0),(90,0)])]
 sheet(ims,len(ims),qa/f'02-{key}.png')
