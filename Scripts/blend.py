"""Run inside Blender, not from a system Python interpreter."""
import bpy, sys, os, pickle, math, json, numpy as np
from collections import defaultdict
from pathlib import Path
from mathutils import Vector
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder));os.chdir(folder.parent)
from skeleton import make_rig,assign,V
from expressions import keys,deform
b=bpy;C=b.context
arg=sys.argv[sys.argv.index('--')+1];final=arg in ['rt','high'];high=arg=='high';tex=final or arg=='s5'
tag='High' if high else 'Realtime'
data=pickle.load(open('../'+(('high' if arg=='s5' else arg)+'-uv' if tex else arg)+'.pkl','rb'))
b.ops.wm.read_factory_settings(use_empty=True)
C.preferences.filepaths.save_version=0
scene=C.scene;scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=False
scene.render.resolution_x=3072;scene.render.resolution_y=3840;scene.render.resolution_percentage=100;scene.render.fps=30
scene.view_settings.view_transform='Standard'
world=b.data.worlds.new('Pearl');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.71,.68,.85,1);world.node_tree.nodes['Background'].inputs[1].default_value=.59;scene.world=world
def collection(name):
 coll=b.data.collections.new(name);scene.collection.children.link(coll);return coll
studio=collection('Studio • Body & Portrait');rig=make_rig(scene) if final else None
def aim(o,pt):o.rotation_euler=(V(pt)-o.location).to_track_quat('-Z','Y').to_euler()
for name,deg in [('Front',0),('Side',90),('Back',180),('Quarter.L',45),('Quarter.R',-45)]:
 d=b.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=2.26
 o=b.data.objects.new(name,d);studio.objects.link(o);phi=math.radians(deg);off=44 if deg==90 else 0
 o.location=V([2400*math.sin(phi),off-2400*math.cos(phi),396+(0 if deg%90==0 else 167)]);aim(o,[0,off,396])
 if name=='Front':scene.camera=o
for name,deg in [('Portrait.Front',0),('Portrait.Side',90),('Portrait.ThreeQuarter',35)]:
 d=b.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=1.39
 o=b.data.objects.new(name,d);studio.objects.link(o);phi=math.radians(deg)
 o.location=V([2400*math.sin(phi),-2400*math.cos(phi),593]);aim(o,[0,0,593])
for name,loc,power,radius,tint in [('Key',(-2.5,-3.4,4.5),248,3,(1,.95,.91)),('Fill',(3,-2.6,3.1),125,3,(.83,.8,1)),('Edge',(1.4,2.7,3.8),275,2,(.98,.87,1))]:
 d=b.data.lights.new(name,'AREA');o=b.data.objects.new(name,d);studio.objects.link(o);o.location=loc;d.energy=power*.44;d.shape='DISK';d.size=radius;d.color=tint;aim(o,[0,0,410])
studio.hide_viewport=True
images={}
if tex:
 for name in ['BaseColor','Normal','ORM']:
  image=b.data.images.load(str(Path('Textures','4K' if high or arg=='s5' else '2K',name+'.png').absolute()))
  if name!='BaseColor':image.colorspace_settings.name='Non-Color'
  image.pack();images[name]=image
def mat(id):
 label=['Satin','Peach','Moonlight','Wing','Silver','Amethyst','Pearl','Iris'][id]
 m=b.data.materials.new('Luna.'+label);m.use_nodes=True;m.use_backface_culling=False
 nt=m.node_tree;nodes=nt.nodes;link=nt.links.new;bs=nodes.get('Principled BSDF');bs.location=(110,50)
 def node(type,x,y):
  a=nodes.new(type);a.location=(x,y);return a
 if tex:
  def inp(k,y):
   a=node('ShaderNodeTexImage',-900,y);a.image=images[k];a.label=k;return a.outputs[0]
  col=inp('BaseColor',510);orm=inp('ORM',145);nor=inp('Normal',-205)
  sn=node('ShaderNodeNormalMap',-362,-200);link(nor,sn.inputs['Color']);sn.inputs[0].default_value=.39;link(sn.outputs[0],bs.inputs['Normal'])
  sep=node('ShaderNodeSeparateColor',-504,132);link(orm,sep.inputs[0]);link(sep.outputs[1],bs.inputs['Roughness']);link(sep.outputs[2],bs.inputs['Metallic'])
  gr=b.data.node_groups.get('glTF Material Output')
  if not gr:
   gr=b.data.node_groups.new('glTF Material Output','ShaderNodeTree');gr.interface.new_socket(name='Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
  gn=node('ShaderNodeGroup',-190,241);gn.node_tree=gr;link(sep.outputs[0],gn.inputs['Occlusion'])
 else:
  vc=node('ShaderNodeVertexColor',-510,490);vc.layer_name='Tint';col=vc.outputs['Color']
 link(col,bs.inputs['Base Color'])
 if id==7:link(col,bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.2;bs.inputs['Specular IOR Level'].default_value=.08
 if tex and id in (1,7):
  # Preserve skin warmth under the bangs, and keep the iris readable.
  # Only primary rays see the fill. Indirect light uses the underlying BSDF.
  ray=node('ShaderNodeLightPath',-765,-568)
  amt=node('ShaderNodeMath',-510,-583);amt.operation='MULTIPLY';amt.label='Portrait fill'
  amt.inputs[1].default_value=.61 if id==1 else .74
  link(ray.outputs['Is Camera Ray'],amt.inputs[0])
  flat=node('ShaderNodeEmission',-241,-574);link(col,flat.inputs[0])
  mix=node('ShaderNodeMixShader',428,73);mix.name='Portrait.Light';mix.label='Portrait fill'
  link(amt.outputs[0],mix.inputs[0]);link(bs.outputs[0],mix.inputs[1]);link(flat.outputs[0],mix.inputs[2])
  out=nodes['Material Output'];out.location=(706,79);link(mix.outputs[0],out.inputs[0])
 if id==3:bs.inputs['Transmission Weight'].default_value=.11
 if id==0:bs.inputs['Sheen Weight'].default_value=.12
 if id==2:bs.inputs['Anisotropic'].default_value=.23
 return m
materials=[mat(i) for i in range(8)]
folders={};objparts=defaultdict(list)
for i,g in enumerate(data):
 label=g['name'].split('.')[0]
 if g['expr']:group='01 • Expression';key='Expression'
 elif label in ['Hair','Horn','Ear']:group='02 • Locks & ears';key=g['name']
 elif label=='Tail':group='03 • Tail';key=g['name']
 elif label=='Wing':group='04 • Wings';key=g['name']
 elif label in ('Face','Palm','Arm','Leg','Neck','Shoulders','Finger0','Finger1','Finger2','Finger3','Finger4','Nose'):group='05 • Body';key=g['name']
 else:group='06 • Couture';key=g['name']
 if group not in folders:folders[group]=collection(group)
 objparts[(group,key)].append(g)
for (group,name),gs in objparts.items():
 ps=[];faces=[];mats=[];uvs=[];colors=[];offset=0
 for g in gs:
  p=g['p'];ps.append(p);f=g['f'];c=g['cap'];q=g['uv'];mats.extend([g['mat']]*(len(f)+len(c)))
  for idx in [f,c]:
   if not len(idx):continue
   faces.extend((idx+offset).tolist());uv=q[idx].copy()
   seam=np.ptp(uv[:,:,0],axis=1)>.6
   uv[seam,:,0]=np.where(uv[seam,:,0]<.1,1,uv[seam,:,0])
   if tex:
    x,y,k=g['tile'];uv[:,:,0]=x+uv[:,:,0]*k;uv[:,:,1]=y-(uv[:,:,1]-.004)/.992*k
   uvs.append(uv.reshape(-1,2))
  offset+=len(p);colors.append(g['c'])
 me=b.data.meshes.new(name);me.from_pydata((np.vstack(ps)/400).tolist(),[],faces);me.update()
 o=b.data.objects.new(name,me);folders[group].objects.link(o)
 layer=me.uv_layers.new(name='Silk');layer.data.foreach_set('uv',np.vstack(uvs).astype('f').ravel())
 attr=me.color_attributes.new(name='Tint',type='BYTE_COLOR',domain='POINT')
 attr.data.foreach_set('color_srgb',np.c_[np.clip(np.vstack(colors)/255,0,1),np.ones(offset)].astype('f').ravel())
 if arg in ('s1','s4'):
  me.materials.append(materials[0]);nt=materials[0].node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(.7,.7,.73,1)
  for l in list(bs.inputs[0].links):nt.links.remove(l)
 else:
  use=sorted(set(mats))
  for m in use:me.materials.append(materials[m])
  me.polygons.foreach_set('material_index',np.array([use.index(i) for i in mats],dtype='i'))
 me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
 if name=='Expression':
  o.shape_key_add(name='Basis')
  for k in keys:
   sh=o.shape_key_add(name=k,from_mix=False);p=np.vstack([deform(g,k) for g in gs]);sh.data.foreach_set('co',(p/400).astype('f').ravel())
 if final:assign(o,gs,rig)
if high:
 guide=collection('Guides • cross sections')
 for g in data:
  if not g['name'].startswith(('Hair.','Horn','Tail.Core','Wing.Rib')):continue
  h,w,_=g['hw'];centers=g['p'][:h*w].reshape(h,w,3).mean(1);d=b.data.curves.new('Spine.'+g['name'],'CURVE');d.dimensions='3D'
  sp=d.splines.new('BEZIER');pts=centers[np.unique(np.linspace(0,h-1,9).astype(int))];sp.bezier_points.add(len(pts)-1)
  for bp,p in zip(sp.bezier_points,pts):bp.co=V(p);bp.handle_left_type=bp.handle_right_type='AUTO'
  ob=b.data.objects.new(d.name,d);guide.objects.link(ob)
 guide.hide_viewport=True;guide.hide_render=True
for a in C.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='VERTEX';sp.shading.light='STUDIO'
  sp.region_3d.view_location=(0,0,.99);sp.region_3d.view_distance=3.3;sp.region_3d.view_rotation=(.707107,.707107,0,0);sp.region_3d.view_perspective='ORTHO'
if tex:
 for n,im in images.items():im.filepath='//../Textures/'+('4K' if high or arg=='s5' else '2K')+'/'+n+'.png'
 for im in images.values():
  for packed in im.packed_files:packed.filepath=im.filepath
if final:
 for script in ['look.py','pose.py']:
  txt=b.data.texts.new(script);txt.write((folder/script).read_text())
 scene['Instructions']='README.md • Alt-P on look.py to switch appearance. Run pose.py on a copy.'
 C.view_layer.objects.active=b.data.objects['Expression'];C.view_layer.objects.active.select_set(True)
def save(p):b.ops.wm.save_as_mainfile(filepath=str(Path(p).resolve()),compress=True)
if final:
 save('Blender/GPT-Dragon-Girl-'+tag+'.blend')
 if not high:
  save('Checkpoints/06-Rig.blend')
  exec((folder/'export.py').read_text())
else:save('Checkpoints/0'+arg[1]+'-'+['','Block','Face','Dragon','Gown','Finish'][int(arg[1])]+'.blend')
