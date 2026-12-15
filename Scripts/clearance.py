"""Evaluate intersections of distinct assembly surfaces, in Blender, in design poses."""
from pathlib import Path
import bpy as b,os,json,sys,numpy as np
from mathutils.bvhtree import BVHTree
root=Path(__file__).resolve().parents[1];os.chdir(root)
folder=Path(sys.argv[-1]) if '--' in sys.argv else root
stats={}
tests={'hair_wing':('Hair.','Wing.'),'sleeve_wing':('Sleeve','Wing.'),'tail_gown':('Tail.',('Train.','Underskirt','Skirt.Ivory','Skirt.Welt')),'flounce_skirt':(('Train.Flounce','Train.Roll'),'Skirt.Ivory'),'train_skirt':('Train.Layer','Skirt.Ivory'),'leg_skirt':('Leg',('Skirt.Ivory','Train.Layer','Underskirt')),'fringe_eye':('Expression','Hair.'),'eye_skin':('Expression','Face.Porcelain')}
for name in ['Realtime','High']:
 b.ops.wm.open_mainfile(filepath=str((folder/'Blender'/('GPT-Dragon-Girl-'+name+'.blend')).resolve()))
 exec((root/'Scripts/pose.py').read_text(),{})
 case={}
 for frame in (list(range(1,92)) if name=='Realtime' else [1,16,31,46,61,76,91]):
  b.context.scene.frame_set(frame);dg=b.context.evaluated_depsgraph_get();cache={}
  def mesh(prefix):
   if prefix in cache:return cache[prefix]
   verts=[];faces=[];labels=[];off=0
   for ob in b.context.scene.objects:
    if ob.type!='MESH' or not ob.name.startswith(prefix):continue
    o=ob.evaluated_get(dg);m=o.data;m.calc_loop_triangles()
    v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v);v=v.reshape(-1,3)
    mat=np.array(o.matrix_world);verts.append(v@mat[:3,:3].T+mat[:3,3])
    f=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',f);f=f.reshape(-1,3)
    faces.append(f+off);off+=len(v);labels.extend([o.name]*len(f))
   cache[prefix]=(BVHTree.FromPolygons(np.vstack(verts).tolist(),np.vstack(faces).tolist(),all_triangles=True),labels)
   return cache[prefix]
  result={}
  for label,(a,c) in tests.items():
   A,aa=mesh(a);B,bb=mesh(c);pairs=A.overlap(B)
   result[label]=len(pairs)
   if pairs:
    from collections import Counter
    print(label,Counter((aa[x],bb[y]) for x,y in pairs).most_common(3))
  print(name,frame,result,flush=True);case[frame]=result
 stats[name]=case
Path('../baseline.json' if folder!=root else 'QA/Clearance.json').write_text(json.dumps(stats,indent=2))
