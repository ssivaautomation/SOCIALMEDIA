// W01: the hole through the Earth. tun(): look along a rough round tunnel, optional ground above it or sky at its end
#include <math.h>
#include <stdint.h>
typedef struct{float x,y,z;}V;static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline float mixf(float a,float b,float k){return a+(b-a)*k;}static inline float cl(float x){return x<0?0:x>1?1:x;}static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){uint32_t n=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y,float z){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
#define Q(a,b,c) h3(i+a,j+b,k+c)
return mixf(mixf(mixf(Q(0,0,0),Q(1,0,0),x),mixf(Q(0,1,0),Q(1,1,0),x),y),mixf(mixf(Q(0,0,1),Q(1,0,1),x),mixf(Q(0,1,1),Q(1,1,1),x),y),z);}
static float fb(float x,float y,float z,int o){float s=0,a=.5;while(o--){s+=a*ns(x,y,z);x=x*2.03f+7;y=y*2.03f+3;z=z*2.03f+5;a*=.5f;}return s;}
static float rad(float x,float y,float z,float st,int o){float r=sqrtf(x*x+y*y)+1e-6f;return 1.12f-.42f*fb(x/r*2.3f,y/r*2.3f,z*.9f*st,o);}
// P: 0,1 cam x,y  2 cam z  3,4 look x,y  5 roll  6 focal  7 heat  8 exit distance(0 none)  9 height above ground(0 inside)  10 stretch  11 lamp  12 white core  13 sun  14 exit look (0 sky)
void tun(float*o,int w,int h,float t,const float*P){float cr=cosf(P[5]),sr=sinf(P[5]),H=P[9],heat=P[7],st=P[10]>0?P[10]:1;
#pragma omp parallel for schedule(dynamic,8)
for(int j=0;j<h;j++)for(int i=0;i<w;i++){float a=(i+.5f-w*.5f)/(w*.5f),b=(j+.5f-h*.5f)/(w*.5f),u=a*cr-b*sr,q=a*sr+b*cr;float dx=u/P[6]+P[3],dy=q/P[6]+P[4],l=1/sqrtf(dx*dx+dy*dy+1);dx*=l;dy*=l;float dz=l;V c=v(0,0,0);float x=P[0],y=P[1],z=0,sun=P[13];int inside=1;
 if(H>0){float s=H/dz;x+=dx*s;y+=dy*s;z=H;float r=sqrtf(x*x+y*y),an=atan2f(y,x),R=1.02f+.16f*(fb(cosf(an)*3,sinf(an)*3,2,4)-.5f)*2;
  if(r>R){inside=0;float g=fb(x*1.7f,y*1.7f,3,6),g2=fb(x*14,y*14,9,4),e=fb(x*1.7f+.03f,y*1.7f+.03f,3,6);float d=ss(1.0f,2.0f,r-R+.9f*g);
   V gr=v(.05f+.12f*g2,.12f+.20f*g2,.02f+.05f*g2),so=v(.20f+.2f*g2,.12f+.13f*g2,.07f+.07f*g2);if(P[14]>0){float q=.70f+.30f*g2;gr=v(.62f*q,.72f*q,.86f*q);so=v(.30f+.2f*g2,.34f+.2f*g2,.42f+.2f*g2);}float big=P[14]>0?0:fb(x*.18f,y*.18f,5,4);gr.x+=.10f*big;gr.y+=.05f*big;
   c=v(mixf(so.x,gr.x,d),mixf(so.y,gr.y,d),mixf(so.z,gr.z,d));float cr_=fabsf(sinf(an*5.5f+2.5f*fb(x*2,y*2,1,4)*2))/(.03f+.02f/r)*r*.30f;float ck=(1-cl(cr_*.35f))*(1-ss(1.2f,2.6f,r));c.x*=1-.8f*ck;c.y*=1-.8f*ck;c.z*=1-.8f*ck;
   float li=1.15f+5.0f*(g-e);li*=mixf(.45f,1,ss(0,.22f,r-R));c.x*=li*sun*1.15f;c.y*=li*sun*1.05f;c.z*=li*sun*.9f;}}
 if(inside){float s=0,wz=0;int hit=0,ex=0;float x0=x,y0=y;for(int k=0;k<34;k++){float X=x0+dx*s,Y=y0+dy*s,Z=dz*s;if(P[8]>0&&Z>P[8]){ex=1;break;}if(s>60)break;float d=rad(X,Y,Z+P[2],st,k<12?2:4)-sqrtf(X*X+Y*Y);if(d<.004f*(1+s)){hit=1;break;}float sl=sqrtf(dx*dx+dy*dy)+.02f;s+=fminf(d/sl*.75f,3);}
  float X=x0+dx*s,Y=y0+dy*s,Z=dz*s,zz=Z+P[2];wz=Z+(H>0?0:0);
  if(ex){float up=cl(.5f+.5f*Y),cu=ss(.42f,.68f,fb(X*1.3f+t*.05f,Y*1.3f,4,5));c=v(mixf(.28f,.62f,up),mixf(.58f,.82f,up),1.05f);c.x=mixf(c.x,1.15f,cu);c.y=mixf(c.y,1.15f,cu);c.z=mixf(c.z,1.15f,cu);c.x*=1.35f;c.y*=1.35f;c.z*=1.35f;}
  else{float r=sqrtf(X*X+Y*Y)+1e-6f,nx=-X/r,ny=-Y/r,e=.035f+.01f*s,R0=rad(X,Y,zz,st,5);float tx=-ny,ty=nx,ga=(rad(X+tx*e,Y+ty*e,zz,st,5)-R0)/e,gz=(rad(X,Y,zz+e,st,5)-R0)/e;V n=v(nx+ga*tx,ny+ga*ty,gz);float nl=1/sqrtf(n.x*n.x+n.y*n.y+n.z*n.z);n.x*=nl;n.y*=nl;n.z*=nl;
   float cav=ss(.72f,1.02f,R0),sa=fb(zz*2.2f*st,X/r*.8f,Y/r*.8f,4),g=fb(X/r*9,Y/r*9,zz*6*st,4);V k=v(mixf(.20f,.46f,sa)*(.6f+.8f*g),mixf(.13f,.30f,sa)*(.6f+.8f*g),mixf(.10f,.20f,sa)*(.6f+.8f*g));
   if(P[13]>1.5f){}
   float dif=cl(-(n.x*dx+n.y*dy+n.z*dz))*.75f+.25f*cl(n.y*-.6f+.5f);float lamp=P[11]*1.7f/(1+.10f*s*s);float top=(H>0||P[13]>0)?sun*2.0f*expf(-wz*.55f)*(.35f+.65f*cl(.5f-n.z*.5f+n.x*.4f)):0;
   if(P[8]>0){top+=2.6f*expf(-(P[8]-Z)*.42f)*(.3f+.7f*cl(n.z+.5f));}
   float ao=1-.55f*cav;c=v(k.x*(dif*lamp+top)*ao,k.y*(dif*lamp+top*1.05f)*ao,k.z*(dif*lamp*1.05f+top*1.15f)*ao);
   float rg=fabsf(fb(X/r*2.6f+3,Y/r*2.6f,zz*1.5f*st,5)*2-.97f),crk=expf(-rg*rg*420)*.9f+expf(-rg*rg*46)*.30f;float em=heat*(crk*3.2f+.22f*cav);
   c.x+=em*1.5f;c.y+=em*(.36f+.5f*crk*heat+.7f*P[12]);c.z+=em*(.05f+.12f*crk*heat+.45f*P[12]);
   float f=1-expf(-s*(.055f+.07f*heat));float gl=heat*(.42f+.75f*P[12]);V fg=v(.02f+gl*1.25f,.025f+gl*(.36f+.62f*P[12]),.04f+gl*(.07f+.62f*P[12]));if(P[8]>0){float m=expf(-(P[8]-Z)*.1f);fg.x+=.25f*m;fg.y+=.40f*m;fg.z+=.6f*m;}
   c.x=mixf(c.x,fg.x,f);c.y=mixf(c.y,fg.y,f);c.z=mixf(c.z,fg.z,f);}
  float dc=dx*dx+dy*dy;float gw=heat*expf(-dc*(P[12]>0?14:26))*(.35f+1.6f*P[12]);c.x+=gw*1.2f;c.y+=gw*(.55f+.5f*P[12]);c.z+=gw*(.15f+.7f*P[12]);}
 o[(j*w+i)*3]=c.z;o[(j*w+i)*3+1]=c.y;o[(j*w+i)*3+2]=c.x;}}
