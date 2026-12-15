from photos import *
from form import raster
import pickle
g=pickle.load(open('../high.pkl' if 'high' in sys.argv else '../rt.pkl','rb'))
k=[a for a in g if a['p'][:,2].max()>395 and not ('bare' in sys.argv and a['name'].startswith(('Hair.','Temple')))]
raster(k,'../head.bin')
for name,angle,y in [('front',0,0),('side',90,0),('oblique',39,0),('opposite',-33,0)]:
 shot('../head',angle,0,780,880,390,616,0,y,0,0,.95).save('../'+name+'.png')
