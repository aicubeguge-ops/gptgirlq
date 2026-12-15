# Blender Text Editor, Alt-P toggles studio / toon
import bpy as b
s=b.context.scene
toon=s.render.engine!='BLENDER_EEVEE_NEXT'
s.render.engine='BLENDER_EEVEE_NEXT' if toon else 'CYCLES'
s.render.use_freestyle=toon
if toon:
 fs=s.view_layers[0].freestyle_settings
 lines=fs.linesets[0] if fs.linesets else fs.linesets.new('Ink')
 lines.select_crease=False;lines.select_border=False
 if lines.linestyle is None:lines.linestyle=b.data.linestyles.new("Contour")
 lines.linestyle.color=(.115,.055,.18)
 lines.linestyle.thickness=2.2
for m in b.data.materials:
 if not m.name.startswith('Luna.'):continue
 nt=m.node_tree;nodes=nt.nodes;link=nt.links.new
 p=nodes['Principled BSDF'];out=nodes['Material Output']
 if not toon:
  link((nodes.get('Portrait.Light') or p).outputs[0],out.inputs[0]);continue
 if not nodes.get('NPR'):
  def create(t,x,y):
   a=nodes.new(t);a.location=(x,y);return a
  diffuse=create('ShaderNodeBsdfDiffuse',-100,960)
  lum=create('ShaderNodeShaderToRGB',110,960);link(diffuse.outputs[0],lum.inputs[0])
  ramp=create('ShaderNodeValToRGB',360,980);link(lum.outputs[0],ramp.inputs[0])
  cr=ramp.color_ramp;cr.interpolation='CONSTANT';cr.elements[0].color=(.65,.52,.78,1)
  cr.elements[1].position=.69;cr.elements.new(.4).color=(.83,.77,.94,1)
  mul=create('ShaderNodeMixRGB',690,980);mul.blend_type='MULTIPLY';mul.inputs[0].default_value=.35 if m.name in ['Luna.Peach','Luna.Iris'] else .96
  link(p.inputs[0].links[0].from_socket,mul.inputs[1]);link(ramp.outputs[0],mul.inputs[2])
  em=create('ShaderNodeEmission',930,970);em.name='NPR';link(mul.outputs[0],em.inputs[0])
 link(nodes['NPR'].outputs[0],out.inputs[0]);out.location=(1210,440)
