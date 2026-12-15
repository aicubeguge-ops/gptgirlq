from PIL import Image,ImageDraw
import os,sys,subprocess,io
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
os.environ['OMP_NUM_THREADS']='4'
qa=Path('QA/Stage-Reviews')
def shot(bin='../rt',angle=0,el=0,H=950,W=760,size=908,z=395,x=0,y=0,mode=0,per=0,line=.92,aa=2):
 a=['../render',bin+'.bin',W*aa,H*aa,angle,el,size,z,x,y,mode,1,per,line]
 return Image.open(io.BytesIO(subprocess.check_output(list(map(str,a))))).resize((W,H),Image.Resampling.LANCZOS)
def sheet(ims,n,path,h=None):
 w0,h0=ims[0].size
 if h:w0=round(w0*h/h0);h0=h
 im=Image.new('RGB',(w0*n,h0*((len(ims)+n-1)//n)),'white')
 for i,v in enumerate(ims):im.paste(v.resize((w0,h0),Image.Resampling.LANCZOS),(i%n*w0,i//n*h0))
 im.save(path)
def views(st,mode=0,bin='../rt'):
 fs=[]
 for name,a,e in [('Front',0,0),('Side',90,0),('Back',180,0),('Quarter',43,5),('Opposite',-43,5)]:
  im=shot(bin,a,e,y=35 if a==90 else 0,mode=mode);im.save(qa/f'{st:02}-{name}.png');fs.append(im)
 sheet(fs,5,qa/f'{st:02}-Sheet.jpg',385)
if __name__=='__main__':views(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else '../rt')
