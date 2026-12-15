# Seven test poses on the active, unanimated rig.
import bpy as b, math
from mathutils import Matrix
r=b.data.objects['Dragon.Rig'];sh=b.data.objects['Expression'].data.shape_keys.key_blocks
poses=[({},{}),({'Head':('Z',24),'Arm.L':((.18,1,0),-41),'Elbow.L':('X',-24),'Tassel.L':('Y',-11),**{'Finger%dTip.L'%i:('X',-33) for i in range(5)}},{'Smile':.85,'Blink.L':.95}),({'Head':('Z',-22),'Leg.L':('X',-19),'Knee.L':('X',32),'Skirt':('X',-8),'Train.L':('Y',-5)},{'Open':.83}),({'Wing.L':('Y',-17),'Wing.R':('Y',17),'WingTip.L':('Y',-16),'WingTip.R':('Y',16),'Head':('X',-5)},{'Joy':.94}),({'WingTip.L':((-.65,.65,-.32),34),'WingTip.R':((-.65,-.65,.32),34),'Wing.L':('Z',5),'Wing.R':('Z',-5),'Mane':('X',5),'Mane.End':('X',-12)},{'Sleepy':.79}),({'Tail.03':('Z',-13),'Tail.07':('X',14),'Tail.09':('Y',-20),'Ahoge':('Y',12)},{'Smile':.94,'Blink':1}),({},{})]
for i,(rot,face) in enumerate(poses):
 f=1+i*15
 for name in set(n for p,_ in poses for n in p):
  pb=r.pose.bones[name];axis,angle=rot.get(name,('X',0));a=pb.bone.matrix_local.to_3x3()
  pb.rotation_mode='QUATERNION';pb.rotation_quaternion=(a.inverted()@Matrix.Rotation(math.radians(angle),3,axis)@a).to_quaternion()
  pb.keyframe_insert('rotation_quaternion',frame=f)
 for key in list(sh)[1:]:
  key.value=face.get(key.name,0);key.keyframe_insert('value',frame=f)
b.context.scene.frame_end=91;b.context.scene.frame_set(1)
