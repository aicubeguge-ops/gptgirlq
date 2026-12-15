from pathlib import Path
import bpy as b
out=str(Path('Models/GPT-Dragon-Girl').absolute())
b.ops.object.select_all(action='DESELECT')
for ob in b.context.scene.objects:
 if ob.type in ('MESH','ARMATURE'):ob.select_set(True)
# Export only the portable PBR branches. Restore the active shader afterwards.
links=[]
for mat in b.data.materials:
 if not mat.use_nodes or not mat.name.startswith('Luna.'):continue
 nt=mat.node_tree;output=nt.nodes.get('Material Output');bs=nt.nodes.get('Principled BSDF')
 if output and bs and output.inputs[0].is_linked:
  links.append((nt,output.inputs[0].links[0].from_socket,output.inputs[0]))
  nt.links.new(bs.outputs[0],output.inputs[0])
b.ops.export_scene.gltf(filepath=out+'.glb',export_format='GLB',use_selection=True,export_animations=False,export_skins=True,export_def_bones=True,export_morph=True,export_morph_normal=False,export_vertex_color='NONE',export_image_format='AUTO')
# Blender's binary FBX writer stores absolute build paths in video nodes
# and the ApplicationNativeFile field. Relativize those strings at export.
import os
from io_scene_fbx import encode_bin
_cls=encode_bin.FBXElem
_unicode,_bytes=_cls.add_string_unicode,_cls.add_string
def portable(value):
 if os.path.isabs(value) and value.startswith(str(Path(out).parent.parent)+os.sep):
  return os.path.relpath(value,str(Path(out).parent)).replace(os.sep,'/')
 return value
def clean_bytes(obj,raw):
 if raw.startswith(os.fsencode(Path(out).parent.parent)+os.fsencode(os.sep)):
  raw=os.fsencode(portable(os.fsdecode(raw)))
 return _bytes(obj,raw)
try:
 _cls.add_string_unicode=lambda obj,v:_unicode(obj,portable(v))
 _cls.add_string=clean_bytes
 b.ops.export_scene.fbx(filepath=out+'.fbx',use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=False,add_leaf_bones=False,use_armature_deform_only=True,bake_anim=False,path_mode='COPY',embed_textures=True,colors_type='NONE')
finally:
 _cls.add_string_unicode,_cls.add_string=_unicode,_bytes
b.ops.wm.obj_export(filepath=out+'.obj',export_selected_objects=True,export_materials=True,export_colors=False,path_mode='RELATIVE')
for nt,source,socket in links:nt.links.new(source,socket)
mtl=Path(out+'.mtl');lines=[]
for l in mtl.read_text().splitlines():
 if l.startswith('map_'):continue
 if l.startswith('Kd '):l='Kd 1.0 1.0 1.0'
 lines.append(l)
 if l.startswith('illum '):lines+=['map_Kd ../Textures/2K/BaseColor.png','norm ../Textures/2K/Normal.png']
mtl.write_text('\n'.join(lines)+'\n')
