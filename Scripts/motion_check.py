"""Measure the 11 new deformation controls in the actual evaluated rig."""
import bpy as b
import json,os,math,numpy as np
from mathutils import Matrix
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
report={}
for k in ['Realtime','High']:
 b.ops.wm.open_mainfile(filepath=str(Path('Blender/GPT-Dragon-Girl-'+k+'.blend').resolve()))
 rig=b.data.objects['Dragon.Rig']
 results={}
 def pos(obj):
  b.context.view_layer.update()
  m=obj.evaluated_get(b.context.evaluated_depsgraph_get()).data
  arr=np.empty(len(m.vertices)*3,'f')
  m.vertices.foreach_get('co',arr)
  return arr.reshape(-1,3).astype(float)*400
 def move(bone,obj,axis,angle):
  pb=rig.pose.bones[bone]
  base=pos(obj)
  rest=pb.matrix_basis.copy()
  a=pb.bone.matrix_local.to_3x3()
  pb.matrix_basis=(a.inverted()@Matrix.Rotation(math.radians(angle),3,axis)@a).to_4x4()
  diff=np.linalg.norm(base-pos(obj),axis=-1)
  pb.matrix_basis=rest
  err=np.max(abs(pos(obj)-base))
  assert np.isfinite(diff).all() and diff.max()>1 and err<.001,(bone,diff.max(),err)
  results[bone]={'angle_deg':angle,'mesh':obj.name,'max_motion_mm':round(2.5*float(diff.max()),3),'return_error_mm':round(2.5*float(err),6)}
 for h in ('.L','.R'):
  for j in range(5):
   move('Finger%dTip'%j+h,b.data.objects['Finger%d'%j+h],'X',-35)
 move('Mane.End',b.data.objects['Hair.Cascade.L'],'X',-12)
 report[k]=results
 print(k,results,flush=True)
Path('QA/Motion.json').write_text(json.dumps(report,indent=2))
