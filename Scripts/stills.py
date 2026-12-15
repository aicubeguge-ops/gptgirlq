from photos import *
f='Renders/'
for name,a,e,y,per in [('Front',0,0,0,0),('Perspective',38,3,18,.00021),('Back',180,0,0,0),('Side',90,0,44,0),('Wireframe',-34,4,14,0)]:
 print(name,flush=True)
 shot('../high' if name!='Wireframe' else '../rt',a,e,3840,3072,904,396,0,y,3 if name=='Wireframe' else 0,per,.89,aa=1).save(f+name+'.png')
shot('../high',0,0,3840,3840,414,605,0,0,line=1.02,aa=1).save(f+'Face-Closeup.png')
details=[shot('../high',a,e,1920,1920,size,z,x,y,mode=1,aa=1) for a,e,size,z,x,y in [(31,4,217,550,123,-37),(-12,3,214,347,2,-43),(178,8,341,137,-118,182),(6,2,197,86,0,-20)]]
sheet(details,2,f+'Details.png')
sheet([Image.open(f+k+'.png') for k in ('Front','Perspective','Back')],3,'Renders/Overview.jpg',1000)
