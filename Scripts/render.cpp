// CPU triangle renderer. Geometry in design units. RGB colors in display space.
#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdlib>
#include <cstring>
using namespace std;
struct V{
 float x,y,z;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(float f)const{return {x*f,y*f,z*f};}
 V operator*(V a)const{return {x*a.x,y*a.y,z*a.z};}
 float dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 V unit()const{return *this*(1.f/sqrtf(dot(*this)+1.e-14f));}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
struct Vert{V p,n,c;float m;};
struct Tri{int a,b,c;};
struct Pixel{float z; V n,c;float m;float edge;};
float sat(float x){return max(0.f,min(x,1.f));}
float sq(float x){return x*x;}
float smooth(float x){x=sat(x);return x*x*(3-2*x);}
const float PI=3.14159265;
int main(int argc,char** argv){
 FILE*f=fopen(argv[1],"rb");if(!f)return 1;
 int nv,nt;fread(&nv,4,1,f);fread(&nt,4,1,f);vector<Vert>a(nv);vector<Tri>b(nt);fread(a.data(),40,nv,f);fread(b.data(),12,nt,f);fclose(f);
 int W=atoi(argv[2]),H=atoi(argv[3]);float az=atof(argv[4]),el=atof(argv[5])*PI/180,s=H/atof(argv[6]),dz=atof(argv[7]),dx=atof(argv[8]),dy=atof(argv[9]);
 int mode=atoi(argv[10]),frames=atoi(argv[11]);float persp=atof(argv[12]),line=atof(argv[13]);bool toon=mode==0||mode==4;bool gray=mode==2||mode==3;
 vector<V>v(nv);vector<Pixel>P(W*H);vector<unsigned char>img(W*H*3);
 for(int t=0;t<frames;t++){
 float ang=(az+360.f*t/frames)*PI/180;
 V R={cosf(ang),sinf(ang),0},F={sinf(ang)*cosf(el),-cosf(ang)*cosf(el),sinf(el)},U=F.cross(R);
 for(int i=0;i<nv;i++){V p=a[i].p-V{dx,dy,dz};float z=p.dot(F),k=s/(1-z*persp);v[i]={W*.5f+k*p.dot(R),H*.5f-k*p.dot(U),z};}
 #pragma omp parallel for schedule(dynamic,1)
 for(int tile=0;tile<16;tile++){
 int ya=H*tile/16,yb=H*(tile+1)/16;
 for(int i=ya*W;i<yb*W;i++)P[i].z=-10000;
 for(auto tr:b){
 V x=v[tr.a],y=v[tr.b],z=v[tr.c];int lo=max(ya,int(ceilf(min({x.y,y.y,z.y})))),hi=min(yb-1,int(floorf(max({x.y,y.y,z.y}))));if(lo>hi)continue;
 int l=max(0,int(ceilf(min({x.x,y.x,z.x})))),r=min(W-1,int(floorf(max({x.x,y.x,z.x}))));if(l>r)continue;
 V u=y-x,w=z-x;float d=u.x*w.y-u.y*w.x;if(fabsf(d)<1.e-9f)continue;float id=1/d;
 for(int j=lo;j<=hi;++j)for(int i=l;i<=r;++i){
 float q=((i-x.x)*w.y-(j-x.y)*w.x)*id,h=((j-x.y)*u.x-(i-x.x)*u.y)*id,k=1-q-h;if(min(k,min(q,h))<-.00002f)continue;
 float dep=x.z+q*u.z+h*w.z;Pixel &p=P[j*W+i];if(dep<=p.z)continue;
 p.z=dep;p.n=a[tr.a].n*k+a[tr.b].n*q+a[tr.c].n*h;p.c=a[tr.a].c*k+a[tr.b].c*q+a[tr.c].c*h;p.m=a[tr.a].m;
 if(mode==3)p.edge=min({k*abs(d)/sqrtf(sq(w.x-u.x)+sq(w.y-u.y)),q*abs(d)/sqrtf(sq(w.x)+sq(w.y)),h*abs(d)/sqrtf(sq(u.x)+sq(u.y))});
 }
 }}
 V L=(R*-.48f+U*.78f+F*.55f).unit(),halfway=(L+F).unit();
 const int ns=frames>1?14:40;
 V offsets[48];for(int o=0;o<ns;o++){float rad=(1.2+32*sq((o+.45f)/ns))*s,ph=o*2.39996;offsets[o]={roundf(cosf(ph)*rad),roundf(sinf(ph)*rad),rad};}
 #pragma omp parallel for schedule(dynamic,16)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
 int idx=j*W+i;auto &p=P[idx];V col;float rim=0;
 if(p.z<-9000){
 float u=1.f*j/H,rr=sq((i-W*.45f)/H)+sq(u-.4f);
 col= mode==4? V{74,66,94}*(1.16f-rr*.5f):mode==2?V{166,163,178}:V{250,248,255}-V{31,37,12}*(rr+u*.36f);
 float ground=(H*.5f-j)/s+cosf(el)*dz+(-sinf(ang)*dx+cosf(ang)*dy)*sinf(el);
 if(dz>250&&el>=-.02f){float xx=(i-W*.5f)/s;float shade=expf(-sq(xx/158)-sq(ground/(10+fabs(sinf(el))*103)))*.28+expf(-sq(xx/76)-sq(ground/(4+fabs(sinf(el))*53)))*.24;
 col=col-V{97,96,65}*shade;}
 }else{
 V n=p.n.unit();if(n.dot(F)<0)n=n*-1;float nf=n.dot(F),nl=n.dot(L);int m=roundf(p.m);
 float ao=0,sh=0,edge=0;
 for(int o=0;o<ns;o++){
 auto off=offsets[o];int ii=i+(int)off.x,jj=j+(int)off.y;if(ii<0||jj<0||ii>=W||jj>=H)continue;
 float d=(P[jj*W+ii].z-p.z)*s;
 if(d>0)ao+=sat((d-.28f*off.z)/(off.z*1.6f))*sat(1-d/(s*95));
 }
 ao=sat(ao*2.85f/ns);
 for(int o=1;o<=9;o++){
 float dist=(1.8f+o*o*.82f)*s;int ii=i-int(.56f*dist),jj=j-int(.84f*dist);if(ii<0||jj<0)continue;
 float d=(P[jj*W+ii].z-p.z)*s;
 sh=max(sh,smooth((d-.77f*dist)/(1+.32f*dist))*(1-o*.082f)*sat(1-d/(s*220)));
 }
 if(toon&&line>0){
 int k=max(1,int(roundf(line*s)));
 for(int off:{-W*k,W*k,-k,k}){int e=idx+off;if(e<0||e>=H*W)continue;float d=p.z-P[e].z;
 if(m==1&&P[e].z>-9000&&P[e].m==1&&d<19.f)continue;
 if(d>max(3.f,k*2.9f/s))edge=max(edge,sat((d-2)/6));}
 }
 float gloss=(m==4?1.12f:m==5?.76f:m==2?.54f:m==6?.52f:.21f);
 float spec=powf(sat(n.dot(halfway)),m==4?55.f:m==2?23.f:34.f)*gloss;
 float back=powf(1-sat(nf),3)*sat(.3f+n.dot(R)*.5f+n.dot(U)*.66f);
 float light=toon?(.19f+.49f*smooth((nl+.07f)*12)+.21f*smooth((nl-.57f)*9)+.11f*nl):(.2f+.8f*sat(.32f+.68f*nl));
 float shade=(1-light)*.82f+ao*.49f+sh*.39f;
 if(m==1)shade=toon ? .135f*shade+.121f*ao : shade*.37f+.08f*ao;
 if(m==8)shade=shade*.36f+.18f*ao;
 if(toon&&m==2)shade=.438f*shade+.084f*ao;
 if(toon&&m==6)shade*=.72f;
 V base=gray?V{225,222,231}:p.c;
 if(m==1&&toon){back=0;spec=0;}
 if(m==7&&!gray){shade=0;spec=0;back=0;}
 col=base*(V{1.015,1.01,1.023}-V{.285,.349,.175}*min(1.33f,shade));
 col=col+V{26,23,18}*spec+V{55,52,58}*back;
 if(m==4&&!gray)col=col+V{53,59,64}*powf(nf,12);
 if(toon){float e=edge*(m==1?.85f:(m==2?.49f:.81f));col=col*(1-e)+V{69,43,93}*e;}
 if(mode==3)col=col*(.4f+.6f*smooth(p.edge/.95f));}
 V q=col;img[idx*3]=clamp(q.x,0.f,255.f);img[idx*3+1]=clamp(q.y,0.f,255.f);img[idx*3+2]=clamp(q.z,0.f,255.f);
 }
 if(frames==1)printf("P6\n%d %d\n255\n",W,H);fwrite(img.data(),1,img.size(),stdout);
 }}
