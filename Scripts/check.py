# Run in Blender on a relocated copy. Save evaluated triangles for inspection.
import bpy as b,sys,json,os,numpy as np
from pathlib import Path
folder=Path(__file__).resolve().parent;sys.path.insert(0,str(folder));os.chdir(folder.parent)
root=Path(sys.argv[-1]).resolve()
q=Path('QA/Stage-Reviews')
s=b.context;stats={}
def snapshot(name,colors=False):
 s.view_layer.update();dg=s.evaluated_depsgraph_get();rows=[];ts=[];off=0
 for ob in s.scene.objects:
  if ob.type!="MESH" or ob.name.startswith("Icosphere"):continue
  o=ob.evaluated_get(dg);m=o.data;m.calc_loop_triangles();A=np.array(o.matrix_world)
  p=np.empty(len(m.vertices)*3,'f');n=np.empty_like(p);m.vertices.foreach_get('co',p);m.vertices.foreach_get('normal',n)
  p=(p.reshape(-1,3)@A[:3,:3].T+A[:3,3])*400;n=n.reshape(-1,3)@A[:3,:3].T
  tri=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',tri)
  if colors:
   co=np.ones(len(p)*4,'f');m.color_attributes['Tint'].data.foreach_get('color_srgb',co);co=co.reshape(-1,4)[:,:3]*255
  else:co=np.broadcast_to([230,220,249],p.shape)
  rows.append(np.c_[p,n,co,np.full(len(p),7 if ob.name=='Expression' else 8 if ob.name.startswith(('Palm','Arm','Finger')) else 1 if ob.name.startswith(('Face.','Ear.','Neck','Leg','Shoulders')) else 2 if ob.name.startswith('Hair.') else 6 if ob.name.startswith('Horn') else 0)]);ts.append(tri.reshape(-1,3)+off);off+=len(p)
 v=np.vstack(rows);f=np.vstack(ts);assert np.isfinite(v).all()
 with open('../'+name+'.bin','wb') as out:
  np.array([len(v),len(f)],'i').tofile(out);v.astype('f').tofile(out);f.astype('i').tofile(out)
 return len(f)
for typ in ['glb','fbx','obj','High','Realtime']:
 b.ops.wm.read_factory_settings(use_empty=True)
 if typ in ['High','Realtime']:b.ops.wm.open_mainfile(filepath=str(root/'Blender'/('GPT-Dragon-Girl-'+typ+'.blend')))
 else:
  p=str(root/'Models'/('GPT-Dragon-Girl.'+typ))
  if typ=='glb':b.ops.import_scene.gltf(filepath=p)
  if typ=='fbx':b.ops.import_scene.fbx(filepath=p)
  if typ=='obj':b.ops.wm.obj_import(filepath=p)
 me=[o for o in s.scene.objects if o.type=="MESH" and not o.name.startswith("Icosphere")];rig=[o for o in s.scene.objects if o.type=='ARMATURE'];v=[v for o in me for v in o.data.vertices]
 keys=[k.name for ob in me if ob.data.shape_keys for k in list(ob.data.shape_keys.key_blocks)[1:]]
 w=[sum(g.weight for g in i.groups) for i in v]
 st=dict(meshes=len(me),vertices=len(v),triangles=snapshot('check-'+typ,typ in ['High','Realtime']),materials=len(set(mat.name for o in me for mat in o.data.materials if mat)),uv=all(len(o.data.uv_layers)>0 for o in me),bones=sum(len(o.data.bones) for o in rig),deform=sum(bone.use_deform for o in rig for bone in o.data.bones),keys=keys,weight_range=[round(min(w),6),round(max(w),6)],images=[[im.name,list(im.size),bool(im.packed_file)] for im in b.data.images if im.type=='IMAGE' and im.source=='FILE'])
 print(typ,st,flush=True);stats[typ]=st
 if typ=='Realtime':
  exec((folder/'pose.py').read_text())
  for i in range(7):s.scene.frame_set(1+i*15);snapshot('pose'+str(i),True)
  assert Path('../pose0.bin').read_bytes()==Path('../pose6.bin').read_bytes()
  for i in range(2):exec((folder/'look.py').read_text(),{})
  assert s.scene.render.engine=='CYCLES'
  for shader in ('Luna.Peach','Luna.Iris'):
   assert b.data.materials[shader].node_tree.nodes['Material Output'].inputs[0].links[0].from_node.name=='Portrait.Light'
  r=b.data.objects['Dragon.Rig'];pb=r.pose.bones
  for part,goal in [('Elbow','Wrist'),('Knee','Ankle')]:
   for side in ['.L','.R']:
    a=pb[part+side];target=pb['IK.'+goal+side];a.constraints[0].influence=1;target.location.y=.025;s.view_layer.update()
    stats[typ][part+side+'_IK_error_m']=round((a.tail-target.head).length,5);target.location.y=0;a.constraints[0].influence=0
Path('QA/Metrics.json').write_text(json.dumps(stats,indent=2))
