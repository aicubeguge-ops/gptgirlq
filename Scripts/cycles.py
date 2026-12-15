import bpy as b,sys,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
for ext in ['High','Realtime','glb','fbx','obj']:
 b.ops.wm.open_mainfile(filepath=str(root/'Blender'/('GPT-Dragon-Girl-'+('High' if ext=='High' else 'Realtime')+'.blend')))
 s=b.context.scene
 if ext in ['glb','fbx','obj']:
  for o in list(s.objects):
   if o.type in ('MESH','ARMATURE'):b.data.objects.remove(o,do_unlink=True)
  b.ops.outliner.orphans_purge(do_recursive=True)
  fn=str(root/'Models'/('GPT-Dragon-Girl.'+ext))
  if ext=='glb':b.ops.import_scene.gltf(filepath=fn)
  elif ext=='obj':b.ops.wm.obj_import(filepath=fn)
  else:b.ops.import_scene.fbx(filepath=fn)
 s.render.use_stamp_filename=False
 s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.max_bounces=3;s.cycles.use_denoising=False
 s.render.resolution_percentage=18;s.render.filepath=str(root/'QA/Stage-Reviews'/('06-Cycles-'+ext+'.png'))
 b.ops.render.render(write_still=True)
 if ext=='High':
  s.camera=b.data.objects['Portrait.Front']
  s.render.resolution_x=800;s.render.resolution_y=800;s.render.resolution_percentage=100
  s.cycles.samples=25;s.camera.data.ortho_scale=1.14
  s.render.filepath=str(root/'QA/Stage-Reviews/06-Cycles-Portrait.png')
  b.ops.render.render(write_still=True)
