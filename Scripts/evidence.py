from photos import *
ims=[shot('../pose'+str(i),[0,18,-34,-10,112,168,0][i],4,H=805,W=620,mode=0) for i in range(7)]
sheet(ims+[shot('../pose2',90,4,H=805,W=620,mode=0)],4,qa/'06-Poses.png')
sheet([shot('../check-'+k,30,3,H=900,W=685,mode=2) for k in ['glb','fbx','obj']],3,qa/'06-Reimport.png')
views(6,0,'../check-Realtime')
sheet([shot('../high',a,5,1000,800,mode=m) for a,m in [(28,1),(28,4),(153,1),(153,4)]],2,qa/'05-Lighting.png')
sheet([shot('../rt',a,2,700,700,sz,z,x,y,2) for a,sz,z,x,y in [(16,198,565,116,-37),(15,198,312,0,-64),(0,183,83,0,-10)]],3,qa/'04-Macro.png')

sheet([shot('../high',a,e,880,880,size,z,x,y,line=.79,aa=1) for a,e,size,z,x,y in [(0,0,210,347,0,-46),(27,1,130,284,124,-35),(12,3,145,53,20,-25),(164,11,333,147,-112,182)]],2,qa/'06-Ornaments.png')
sheet([shot('../pose'+str(i),a,2,H=540,W=540,size=286,z=516,x=0,y=-37,line=.93) for i,a in [(1,18),(2,-34),(3,-10),(5,0)]],2,qa/'06-Mixed.png')
