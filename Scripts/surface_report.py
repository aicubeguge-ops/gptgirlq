"""Measure actual neutral tessellation in float32, before DCC export."""
import json,pickle,numpy as np,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
def metrics(file):
 with Path(file).open('rb') as f:objects=pickle.load(f)
 def part(keep):
  report=dict(vertices=0,triangles=0,zero_area=0)
  for g in objects:
   if not keep(g):continue
   q=g['f'];ids=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]],g['cap']])
   p=(g['p']/400).astype('f').astype('d')
   a,b,c=p[ids].transpose(1,0,2)
   area=np.linalg.norm(np.cross(b-a,c-a),axis=1)
   assert np.isfinite(p).all()
   report['zero_area']+=int((area==0).sum())
   report['triangles']+=len(ids)
   report['vertices']+=len(p)
  return report
 out={'all':part(lambda g:True),'face':part(lambda g:g['name'].startswith('Face.') or bool(g['expr']))}
 for name in ['Hair.','Tail.','Wing.','Train.','Temple.']:
  out[name]=part(lambda g:g['name'].startswith(name))
 iris=next(g for g in objects if g['name']=='Iris.L')
 out['iris_width_depth_height']=np.ptp(iris['p'],axis=0).round(3).tolist()
 return out
if __name__=='__main__':
 result={name:metrics('../'+name+'.pkl') for name in ['rt','high']}
 print(result)
 Path('QA/Surface.json').write_text(json.dumps(result,indent=2))
