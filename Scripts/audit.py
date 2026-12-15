"""Verify source paths, packed media and pose data in the release files.
blender -t 3 -b --factory-startup --python-exit-code 1 -P Scripts/audit.py
"""
import bpy as b,json,hashlib,os,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1];os.chdir(root)
report={}
for path in sorted([*Path('Blender').glob('*.blend'), *Path('Checkpoints').glob('*.blend')]):
 b.ops.wm.open_mainfile(filepath=str(path.resolve()))
 counts={};reports={}
 assert not b.data.libraries and not b.data.movieclips and not b.data.sounds
 for im in b.data.images:
  if im.source in ('VIEWER','GENERATED'):continue
  assert im.source=='FILE' and im.packed_file and im.name in ('BaseColor.png','Normal.png','ORM.png'),(path,im.name)
  assert all(part.filepath==im.filepath for part in im.packed_files)
  tex=(path.parent/im.filepath[2:]).resolve()
  assert im.filepath.startswith('//../Textures/') and (root/'Textures') in tex.parents
  h=hashlib.sha256(im.packed_file.data).hexdigest()
  assert h==hashlib.sha256(tex.read_bytes()).hexdigest()
  reports[im.name]=h
 for t in b.data.texts:
  assert t.name in ('pose.py','look.py')
  assert t.as_string().strip()==(root/'Scripts'/t.name).read_text().strip()
 if path.parent.name=='Blender':
  for obj in b.data.objects:
   if obj.type=='MESH' and obj.name in ('Face.Porcelain','Expression','Tail.Belly','Tail.Scale'):
    obj.data.calc_loop_triangles();counts[obj.name]=len(obj.data.loop_triangles)
  r=b.data.objects['Dragon.Rig'];bones=r.data.bones
  assert all('Finger%dTip'%j+h in bones for h in ['.L','.R'] for j in range(5))
  assert 'Mane.End' in bones
  for h in ['.L','.R']:assert abs(bones['Knee'+h].head_local.z*400-171)<.001
  assert len(reports)==3
  assert len(b.data.objects['Expression'].data.shape_keys.key_blocks)==17
  assert len([bone for bone in bones if bone.use_deform])==68
  assert min(len(o.vertex_groups) for o in b.context.scene.objects if o.type=='MESH')>0
  for ob in b.context.scene.objects:
   if ob.type!='MESH':continue
   assert all(len(v.groups)>0 for v in ob.data.vertices),ob.name
 report[path.as_posix()]=dict(embedded=reports,texts=[t.name for t in b.data.texts],triangles=counts)
 print('Verified:',path,counts,flush=True)
assert len(report)==8
Path('QA/Packed.json').write_text(json.dumps(report,indent=2))
