"""Surface visibility checks. Remove the dress only in these part studies."""
from photos import *
from form import raster
import pickle
data=pickle.load(open('../high.pkl','rb'))
def part(prefix,angle,el,x,y,z,span,positive=False):
 groups=[g for g in data if g['name'].startswith(prefix) and (not positive or g['p'][:,0].mean()>0)]
 raster(groups,'../isolated.bin')
 return shot('../isolated',angle,el,680,800,span,z,x,y,0,0,.66,aa=2)
feet=('Sole','Slipper','Shoe.','Garter','Ankle.')
ims=[part(feet,90,0,31,-16,46,118,True),part(feet,21,4,31,-16,46,118,True),
     part('Tail.',166,-53,-122,179,86,284),part('Wing.',14,3,161,66,339,231,True)]
sheet(ims,2,qa/'06-Parts.png')
