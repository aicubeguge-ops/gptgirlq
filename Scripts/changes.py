"""Rebuild the before/after board with an optional previous build's high.bin."""
from photos import *
if __name__=='__main__':
 old=sys.argv[1]
 rows=[]
 for az,el,span,z,x,y in [(0,0,353,593,0,0),(90,0,365,592,0,0),(8,1,239,343,0,-32),(178,5,361,164,-93,120),(0,0,907,396,0,0),(180,0,907,396,0,0)]:
  for path in [old,'../high']:
   rows.append(shot(path,az,el,780,880,span,z,x,y,line=.92,aa=2 if span<500 else 1))
 board=Image.new('RGB',(1760,4680))
 for i,im in enumerate(rows):board.paste(im,(880*(i%2),780*(i//2)))
 board.save('Renders/Revision.jpg',quality=94,subsampling=0)
