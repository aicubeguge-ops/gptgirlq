from photos import *
from form import raster
import pickle
g=pickle.load(open('../s3.pkl','rb'))
raster([a for a in g if not a['name'].startswith('Hair.')],'../cut.bin')
ims=[shot('../cut',a,e) for a,e in [(180,0),(124,12)]]+[shot('../rt',140,72)]
sheet(ims,3,qa/'03-Structure.png')
