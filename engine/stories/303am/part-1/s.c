// cc -O3 -march=native -ffast-math -fopenmp -shared -fPIC s.c -o s.so -lm
#include <math.h>
#include <stdint.h>
typedef struct{float x,y,z;}V;
#define I static inline
I V v(float a,float b,float c){V r={a,b,c};return r;}
I V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} I V mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);}
I V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);} I float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
I V norm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));} I V mix(V a,V b,float k){return add(mul(a,1-k),mul(b,k));}
I float cl(float x){return x<0?0:x>1?1:x;} I float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
I float fr(float x){return x-floorf(x);} I float mx(float a,float b){return a>b?a:b;} I float mn(float a,float b){return a<b?a:b;}
I float h3(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)*(1.f/16777215.f);}
I float n3(float x,float y,float z){float fx=floorf(x),fy=floorf(y),fz=floorf(z);int i=fx,j=fy,k=fz;x-=fx;y-=fy;z-=fz;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 float a=h3(i,j,k),b=h3(i+1,j,k),c=h3(i,j+1,k),d=h3(i+1,j+1,k),e=h3(i,j,k+1),f=h3(i+1,j,k+1),g=h3(i,j+1,k+1),h=h3(i+1,j+1,k+1);
 float p=a+(b-a)*x,q=c+(d-c)*x,r=e+(f-e)*x,s=g+(h-g)*x;p+=(q-p)*y;r+=(s-r)*y;return p+(r-p)*z;}
I float fbm(V p,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*n3(p.x,p.y,p.z);p=v(p.x*1.6f+p.y*1.2f+3.1f,-p.x*1.2f+p.y*1.6f+1.7f,p.z*2.03f+5.3f);a*=.5f;}return s;}
I float n2(float x,float y){float fx=floorf(x),fy=floorf(y);int i=fx,j=fy;x-=fx;y-=fy;x=x*x*x*(x*(x*6-15)+10);y=y*y*y*(y*(y*6-15)+10);float a=h3(i,j,7),b=h3(i+1,j,7),c=h3(i,j+1,7),d=h3(i+1,j+1,7);a+=(b-a)*x;c+=(d-c)*x;return a+(c-a)*y;}
I float fb2(float x,float y,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*n2(x,y);float t=1.6f*x-1.2f*y+3.7f;y=1.2f*x+1.6f*y+1.3f;x=t;a*=.5f;}return s;}
static V stars(float x,float y,float mw){V c=v(0,0,0);
 for(int l=0;l<3;l++){float S=(l==0?14:l==1?30:62);float px=x*S+l*17.3f,py=y*S+l*9.1f;int i=floorf(px),j=floorf(py);
  float r=h3(i,j,l+1);if(r<(l==2?.80f:l==1?.86f:.90f))continue;float ax=.2f+.6f*h3(i,j,l+11),ay=.2f+.6f*h3(i,j,l+21);float dx=(px-i-ax)/S,dy=(py-j-ay)/S;float m=h3(i,j,l+31);m=m*m*m*m;
  float w=(l==0?.0032f:.0021f)*(0.7f+m);float g=expf(-(dx*dx+dy*dy)/(w*w))*(l==0?2.6f:l==1?1.3f:.6f)*(.15f+m*1.6f);float k=h3(i,j,l+41);c=add(c,mul(mix(v(1,.78f,.55f),v(.65f,.8f,1),k),g));}
 if(mw>0){float a=(x*.55f+y*.83f)*1.0f,b=(-x*.83f+y*.55f);float w=b+.25f*(fb2(a*1.3f,b*1.3f,3)-.45f);float d=expf(-w*w*7);float n=fb2(x*3.1f+5,y*3.1f,6),dl=ss(.42f,.66f,fb2(x*2.3f+9,y*2.3f+3,6))*expf(-w*w*30);
  c=mul(c,1+d*1.2f);c=add(c,mul(mix(v(.25f,.32f,.6f),v(.95f,.62f,.45f),cl(d*n*1.3f)),mw*d*(.25f+n*.9f)*(1-.85f*dl)));}
 return c;}
static const uint8_t*DAY,*NGT,*CLD;static int TW,TH;
void tex(const uint8_t*d,const uint8_t*n,const uint8_t*c,int w,int h){DAY=d;NGT=n;CLD=c;TW=w;TH=h;}
I V t3(const uint8_t*T,float u,float w){u=fr(u)*TW-.5f;w=cl(w)*(TH-1);if(u<0)u+=TW;int i=(int)u%TW,j=w;float a=u-(int)u,b=w-j;int i1=(i+1)%TW,j1=j<TH-1?j+1:j;const uint8_t*p=T+3*(j*TW+i),*q=T+3*(j*TW+i1),*r=T+3*(j1*TW+i),*s=T+3*(j1*TW+i1);
 float A=(1-a)*(1-b),B=a*(1-b),C=(1-a)*b,D=a*b;V c=v(p[2]*A+q[2]*B+r[2]*C+s[2]*D,p[1]*A+q[1]*B+r[1]*C+s[1]*D,p[0]*A+q[0]*B+r[0]*C+s[0]*D);return mul(c,1/255.f);}
I float t1(const uint8_t*T,float u,float w){u=fr(u)*TW;w=cl(w)*(TH-1);int i=(int)u%TW,j=w;float a=u-(int)u,b=w-j;int i1=(i+1)%TW,j1=j<TH-1?j+1:j;return ((T[j*TW+i]*(1-a)+T[j*TW+i1]*a)*(1-b)+(T[j1*TW+i]*(1-a)+T[j1*TW+i1]*a)*b)/255.f;}
// earth on unit disc; returns alpha
static float earth(float X,float Y,V L,float sun,float amb,float lon,float tilt,float ice,float city,V atm,float px,V*out){float r2=X*X+Y*Y,r=sqrtf(r2);*out=v(0,0,0);
 if(r<1){float Z=sqrtf(1-r2),ct=cosf(tilt),st=sinf(tilt);float y=Y*ct+Z*st,z=Z*ct-Y*st;float la=asinf(mx(-1,mn(1,y))),lo=atan2f(X,z);float u=lo/6.2831853f+.5f+lon/360,w=.5f-la/3.14159265f;
  V d=t3(DAY,u,w),n=t3(NGT,u,w);d=v(d.x*d.x*1.3f+.004f,d.y*d.y*1.3f+.006f,d.z*d.z*1.35f+.012f);float c=t1(CLD,u+.01f,w);c*=1-ice*.75f;V N=v(X,Y,Z);float di=dot(N,L);float df=cl(di*1.15f+.05f);
  if(ice>0){V p=v(cosf(la)*sinf(lo+lon*.01745f),sinf(la),cosf(la)*cosf(lo+lon*.01745f));float f=fbm(mul(p,5),6),cr=fabsf(fbm(add(mul(p,9),v(3,1,2)),6)-.48f);float k=ss(0,.16f,ice*1.35f-(1-fabsf(y))*.95f-.35f+(f-.45f)*.9f+.15f*0);
   V ic=mix(v(.42f,.6f,.82f),v(.92f,.97f,1.0f),ss(.3f,.62f,f));ic=mul(ic,.55f+.45f*ss(0,.035f,cr));d=mix(d,mul(ic,.85f),k);c*=1-.6f*k;}
  d=mix(d,v(.95f,.96f,1),c*.93f);float spec=0;V H=norm(add(L,v(0,0,1)));if(ice<.3f){float se=ss(.02f,.0f,d.x-.1f*d.z);spec=powf(cl(dot(N,H)),60)*se*(1-c)*.8f;}
  V col=mul(d,df*sun);col=add(col,mul(v(1,.85f,.6f),spec*sun));col=add(col,had(d,mul(v(.45f,.65f,1),amb*(.35f+.65f*cl(.5f+.5f*dot(N,norm(v(-.5f,.7f,.6f))))))));
  float ng=1-cl(df*sun*3);float nl=mx(n.x-.12f,0)*cl((n.x-n.z*.75f)*6);V nn=v(nl*1.5f,nl*1.02f,nl*.5f);col=add(col,mul(nn,city*ng*5*(1-c*.75f)));
  float rim=powf(1-Z,3.2f);col=add(col,mul(atm,rim*(cl(di+.35f)*sun*1.6f+amb*.9f)));*out=col;return cl((1-r)/px);}
 float g=expf(-(r-1)*22);V N=v(X/r,Y/r,0);*out=mul(atm,g*(cl(dot(N,L)*.8f+.35f)*sun*.8f+amb*.35f));return 0;}
I V aces(V c){c=mul(c,.82f);float*q=&c.x;for(int i=0;i<3;i++){float x=q[i];q[i]=cl((x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f));}return c;}
#define BEGIN(name) void name(float*o,int W,int H,float t,const float*P){_Pragma("omp parallel for schedule(dynamic,4)") for(int j=0;j<H;j++)for(int i=0;i<W;i++){float x=(i+.5f-W*.5f)/(W*.5f),y=-(j+.5f-H*.5f)/(W*.5f);V c=v(0,0,0);
#define END float*q=o+3*(j*W+i);q[0]=c.z;q[1]=c.y;q[2]=c.x;}}
I V bb(float k){return v(ss(-.05f,.5f,k)*1.05f+k*k*1.5f,powf(cl(k),2.3f)*.92f+k*k*k*k*.7f,powf(cl(k),5)*.55f+.004f);}

I float len3(V a){return sqrtf(dot(a,a));} I V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
I float sbox(V p,V b){V q=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);V m=v(mx(q.x,0),mx(q.y,0),mx(q.z,0));return len3(m)+mn(mx(q.x,mx(q.y,q.z)),0);}
I float smn(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k);return b+(a-b)*h-k*h*(1-h);}
I float caps3(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba));return len3(sub(pa,mul(ba,h)))-(r1+(r2-r1)*h);}
// ---- HALL inside. P:0-2 cam 3 yaw 4 pitch 5 fov 6 phone light 7 underdoor light 8 feet(0/1) 9 door shake 10 moon/lightning 11 handle angle 12 feet shift 13 lamp
#define DZ 7.f
static float hallm(V p,const float*P,int*m){float d=1e9f,q;
#define U(e,k) q=(e);if(q<d){d=q;*m=k;}
 U(p.y,1);U(2.65f-p.y,2);
 // left wall with a doorway z 1.9..2.8, right wall
 {float w=p.x+1.12f;float hole=mx(fabsf(p.z-2.35f)-.46f,p.y-2.08f);U(mx(w,-hole),3);V f=v(p.x+1.12f,p.y,p.z-2.35f);float fr_=mx(mx(fabsf(f.x)-.05f,mx(fabsf(f.z)-.55f,f.y-2.17f)),-mx(fabsf(f.z)-.46f,f.y-2.08f));U(fr_,4);}
 U(1.12f-p.x,3);
 // end wall with front door opening
 {float ws=DZ-p.z;float op=mx(fabsf(p.x)-.50f,p.y-2.10f);U(mx(ws,-op),3);V f=v(p.x,p.y,p.z-DZ);U(mx(mx(fabsf(f.z)-.055f,mx(fabsf(f.x)-.60f,f.y-2.20f)),-mx(fabsf(f.x)-.50f,f.y-2.10f)),4);
  V dq=v(p.x,p.y-1.062f,p.z-(DZ+.05f+P[9]));float db=sbox(dq,v(.495f,1.040f,.025f));for(int a=0;a<2;a++)for(int b=0;b<2;b++){V c=v(fabsf(p.x)-.235f,p.y-(b?1.58f:.62f),p.z-(DZ+.018f+P[9]));db=mx(db,-sbox(c,v(.155f,b?.36f:.36f,.012f)));}U(db,5);
  V hc=sub(p,v(.40f,1.02f,DZ-.03f+P[9]));U(mx(sqrtf(hc.x*hc.x+hc.y*hc.y)-.032f,fabsf(hc.z)-.035f),6);float ca=cosf(P[11]),sa=sinf(P[11]);V a=v(.40f,1.02f,DZ-.075f+P[9]),b=v(.40f-.13f*ca,1.02f-.13f*sa,DZ-.080f+P[9]);U(caps3(p,a,b,.013f,.010f),6);
  V ph=sub(p,v(0,1.53f,DZ+.01f+P[9]));U(mx(sqrtf(ph.x*ph.x+ph.y*ph.y)-.017f,fabsf(ph.z)-.022f),6);V ch=sub(p,v(.40f,1.25f,DZ+.005f+P[9]));U(sbox(ch,v(.045f,.022f,.028f)),6);}
 // skirting, runner rug
 U(mx(mn(p.x+1.12f,1.12f-p.x)-.018f,mx(p.y-.11f,-mx(.48f-fabsf(p.z-2.35f),-p.x))),4);U(sbox(sub(p,v(0,.004f,4.1f)),v(.42f,.007f,2.3f)),7);
 // frames on walls
 U(sbox(sub(p,v(-1.10f,1.55f,4.1f)),v(.018f,.20f,.27f)),8);U(sbox(sub(p,v(-1.10f,1.50f,5.4f)),v(.018f,.24f,.18f)),8);U(sbox(sub(p,v(1.10f,1.56f,3.2f)),v(.018f,.22f,.30f)),8);
 // side table with vase, coat on hook
 {V t=sub(p,v(.93f,.74f,5.0f));U(sbox(t,v(.17f,.018f,.40f)),9);V l=v(t.x,t.y+.37f,fabsf(t.z)-.36f);U(sbox(v(fabsf(l.x)-.14f,l.y,l.z),v(.016f,.37f,.016f)),9);V vz=sub(p,v(.95f,.90f,5.12f));float r=.05f+.022f*sinf(vz.y*17+.8f);U(mx(sqrtf(vz.x*vz.x+vz.z*vz.z)-r,fabsf(vz.y)-.14f)*.7f,10);}
 {V c=sub(p,v(1.02f,1.42f,6.15f));float w=.10f+.05f*ss(.3f,-.5f,c.y);float dc=mx(sqrtf(c.x*c.x*1.6f+c.z*c.z*.55f)-w-.012f*sinf(atan2f(c.z,c.x)*9),fabsf(c.y)-.50f)*.55f;U(dc,11);}
 return d;}
I V nrm_h(V p,const float*P){int m;float e=.0016f;float d=hallm(p,P,&m);return norm(v(hallm(v(p.x+e,p.y,p.z),P,&m)-d,hallm(v(p.x,p.y+e,p.z),P,&m)-d,hallm(v(p.x,p.y,p.z+e),P,&m)-d));}
I float shad(V p,V l,const float*P,float k){V d=sub(l,p);float D=len3(d);d=mul(d,1/D);float t=.03f,r=1;int m;for(int i=0;i<34&&t<D-.03f;i++){float h=hallm(add(p,mul(d,t)),P,&m);if(h<.0008f)return 0;r=mn(r,k*h/t);t+=mx(h,.012f);}return cl(r);}
BEGIN(hall)
 float cy=cosf(P[3]),sy=sinf(P[3]),cp=cosf(P[4]),sp=sinf(P[4]);V d=norm(v(x*P[5],y*P[5],1));d=v(d.x,d.y*cp+d.z*sp,d.z*cp-d.y*sp);d=v(d.x*cy+d.z*sy,d.y,d.z*cy-d.x*sy);V O=v(P[0],P[1],P[2]);
 float T=.05f;int m=0,hit=0;for(int s=0;s<150;s++){float h=hallm(add(O,mul(d,T)),P,&m);if(h<.0007f*T+.0002f){hit=1;break;}T+=h*.92f;if(T>13)break;}
 V glowc=v(1.0f,.66f,.36f);
 if(hit){V p=add(O,mul(d,T));V N=nrm_h(p,P);V al=v(.3f,.3f,.3f);float gl=0;float n=fb2((p.x+p.z)*6,p.y*6+p.x*3,5);
  if(m==1){float bx=p.x/.135f;int bi=floorf(bx);float off=h3(bi,3,1)*3;float g=fb2(p.x*46+bi*7,p.z*2.2f+off,5);float ed=mn(fr(bx),1-fr(bx)),ez=fabsf(fr((p.z+off)/1.5f)-.5f)*2;al=mul(mix(v(.20f,.105f,.050f),v(.36f,.21f,.115f),g),.7f+.6f*h3(bi,(int)floorf((p.z+off)/1.5f),5));al=mul(al,.25f+.75f*ss(0,.045f,ed)*ss(1.0f,.985f,ez));gl=.55f;N=norm(add(N,v((g-.5f)*.05f,0,(n-.5f)*.03f)));}
  else if(m==2)al=v(.42f,.41f,.40f);
  else if(m==3){al=p.y<.98f?v(.23f,.27f,.265f):mix(v(.36f,.325f,.26f),v(.40f,.36f,.29f),n);float u=fabsf(N.x)>.5f?p.z:p.x;if(p.y>.98f){float s=.5f+.5f*sinf(u*42);al=mul(al,.86f+.16f*ss(.2f,.8f,s));float mo=ss(.55f,.75f,fb2(u*1.4f+3,p.y*1.4f,6));al=mul(al,1-.38f*mo*ss(1.4f,2.6f,p.y));}else{float s=fabsf(fr(u*3.6f)-.5f);al=mul(al,.55f+.45f*ss(.0f,.05f,s));}if(fabsf(p.y-.98f)<.022f)al=v(.44f,.42f,.38f);al=mul(al,.85f+.3f*n);}
  else if(m==4){al=mul(v(.44f,.42f,.38f),.85f+.3f*n);gl=.12f;}
  else if(m==5){float g=fb2(p.x*30,p.y*2.6f,5);al=mix(v(.115f,.050f,.030f),v(.205f,.098f,.055f),g);gl=.35f;}
  else if(m==6){al=v(.55f,.42f,.20f);gl=1.4f;}
  else if(m==7){float z=fabsf(p.x);al=mix(v(.22f,.035f,.030f),v(.33f,.075f,.050f),fb2(p.x*90,p.z*90,2));if(z>.34f&&z<.385f)al=v(.48f,.36f,.18f);float q=fabsf(sinf(p.z*7)*.16f)-z;if(fabsf(q)<.02f)al=v(.42f,.30f,.15f);}
  else if(m==8){V c=fabsf(p.z-4.1f)<.3f?v(-1.10f,1.55f,4.1f):fabsf(p.z-5.4f)<.3f?v(-1.10f,1.50f,5.4f):v(1.10f,1.56f,3.2f);float hy=fabsf(p.z-5.4f)<.3f?.24f:fabsf(p.z-4.1f)<.3f?.20f:.22f,hz=fabsf(p.z-5.4f)<.3f?.18f:fabsf(p.z-4.1f)<.3f?.27f:.30f;float a=mx(fabsf(p.y-c.y)-hy+.035f,fabsf(p.z-c.z)-hz+.035f);al=a<0?mix(v(.10f,.09f,.08f),v(.36f,.32f,.27f),fb2(p.y*7+c.z,p.z*7,4)*(p.y<c.y?.6f:1)):v(.09f,.05f,.03f);gl=a<0?.5f:.3f;}
  else if(m==9){al=mix(v(.12f,.055f,.030f),v(.2f,.10f,.055f),n);gl=.4f;} else if(m==10){al=v(.18f,.26f,.28f);gl=.8f;} else if(m==11)al=mul(v(.055f,.060f,.080f),.6f+.9f*n);
  // ambient occlusion
  int mm;float ao=1;{float s=1;ao=0;for(int i=1;i<5;i++){float h=.045f*i*i*.6f;ao+=s*(h-hallm(add(p,mul(N,h)),P,&mm));s*=.6f;}ao=cl(1-2.6f*ao);}
  V R=add(d,mul(N,-2*dot(d,N)));V q=add(p,mul(N,.006f));c=mul(al,.0055f*ao);c=add(c,had(al,mul(v(.10f,.16f,.30f),.055f*ao*(.4f+.6f*cl(.5f+.5f*N.y)))));
  // phone light, held low in front
  if(P[6]>0){V l=add(O,add(mul(v(sy*cp,sp,cy*cp),.34f),v(.05f*cy,-.26f,-.05f*sy)));V dl=sub(l,p);float D2=dot(dl,dl);V ld=mul(dl,1/sqrtf(D2));float f=cl(dot(N,ld))/(D2+.10f)*shad(q,l,P,14);c=add(c,had(al,mul(v(.42f,.62f,1.0f),P[6]*f*.85f)));c=add(c,mul(v(.42f,.62f,1),P[6]*gl*powf(cl(dot(R,ld)),22)*.18f/(D2+.3f)*f*2));}
  // light spilling under the door, with foot shadows
  if(P[7]>0){float a=0,sb=0;for(int k=0;k<16;k++){float lx=-.52f+1.04f*(k+.5f)/16;V l=v(lx,.045f,DZ+.9f);float tz=(DZ+.32f-l.z)/(p.z-l.z);float xx=l.x+(p.x-l.x)*tz,yy=l.y+(p.y-l.y)*((DZ+.02f-l.z)/(p.z-l.z));float xd=l.x+(p.x-l.x)*((DZ+.02f-l.z)/(p.z-l.z));float vis=ss(.042f,.012f,yy)*ss(.50f,.46f,fabsf(xd));if(P[8]>0){float fx=P[12];vis*=1-P[8]*ss(.085f,.055f,fabsf(xx-fx-.115f));vis*=1-P[8]*ss(.085f,.055f,fabsf(xx-fx+.115f));}V dl=sub(l,p);float D2=dot(dl,dl);float cs=cl(dot(N,mul(dl,1/sqrtf(D2)))+(m==1||m==7?.10f:0));a+=vis*cs/(D2+.35f);if(gl>0)sb+=vis*powf(cl(dot(R,mul(dl,1/sqrtf(D2)))),40);}
   if(p.z<DZ+.02f){float w=(m==1||m==7)?1:.55f;c=add(c,had(al,mul(glowc,P[7]*a*.62f*w*ao)));c=add(c,mul(glowc,P[7]*sb*gl*.020f));}}
  if(P[10]>0){V l=v(-3.0f,1.9f,2.2f);V dl=sub(l,p);float D2=dot(dl,dl);float f=cl(dot(N,mul(dl,1/sqrtf(D2))))*shad(q,l,P,20);c=add(c,had(al,mul(v(.55f,.72f,1.1f),P[10]*f*2.2f/(1+D2*.12f))));c=add(c,had(al,mul(v(.4f,.55f,.9f),P[10]*.05f*ao)));}
  if(P[13]>0){V l=v(0,2.45f,3.6f);V dl=sub(l,p);float D2=dot(dl,dl);c=add(c,had(al,mul(v(1,.72f,.42f),P[13]*cl(dot(N,mul(dl,1/sqrtf(D2))))*1.2f/(D2+.4f)*shad(q,l,P,8))));}
  if(P[7]>0&&p.z>DZ+.02f&&p.y<.06f&&fabsf(p.x)<.5f){float k=1;if(P[8]>0){k*=1-P[8]*ss(.075f,.05f,fabsf(p.x-P[12]-.115f));k*=1-P[8]*ss(.075f,.05f,fabsf(p.x-P[12]+.115f));}c=add(c,mul(glowc,P[7]*1.9f*k));}
 }
 else if(d.z>0&&P[7]>0)c=mul(glowc,P[7]*1.6f);
 // light in dusty air near the gap
 if(P[7]>0){V g=v(0,.03f,DZ);V og=sub(g,O);float tt=mx(dot(og,d),0);if(tt<T+.3f){V q=sub(add(O,mul(d,tt)),g);float r2=q.y*q.y*9+mx(fabsf(q.x)-.45f,0)*mx(fabsf(q.x)-.45f,0)*9;c=add(c,mul(glowc,P[7]*.045f/(r2*7+.10f)));}}
 for(int l=0;l<3;l++){float S2=5+l*4,xx=x*S2+sinf(t*.3f+l)*.5f,yy=y*S2-t*(.12f+.05f*l);int a=floorf(xx),b=floorf(yy);if(h3(a,b,l+60)<.8f)continue;float dx=xx-a-.3f-.4f*h3(a,b,l+70),dy=yy-b-.3f-.4f*h3(a,b,l+80);c=add(c,mul(v(.35f,.5f,.8f),(P[6]*.030f+P[10]*.05f)*expf(-(dx*dx+dy*dy)*120)));}
END
// ---- PEEPHOLE. P:0 woman z 1 head tilt 2 lamp 3 eyes 4 sway 5 barrel 6 lean 7 present 8 zoom
static float wom(V p,const float*P,int*m){float d=1e9f,q;p=sub(p,v(P[4],0,P[0]));p.x-=P[6]*p.y*p.y*.12f;
 float cr=sqrtf(p.x*p.x*1.0f+p.z*p.z*1.9f);float w=p.y>1.02f?.185f-.03f*(p.y-1.02f)+.03f*ss(1.05f,1.33f,p.y):.185f+.14f*(1.02f-p.y);float fold=.010f*sinf(atan2f(p.z,p.x)*13+p.y*2)*ss(1.1f,.5f,p.y);float coat=mx(cr-w-fold,mx((p.y-(1.475f-.62f*cr))*.85f,.42f-p.y))*.70f;coat-=.012f;{float cl_=mx(sqrtf(p.x*p.x+p.z*p.z)-.082f+.10f*(p.y-1.40f),fabsf(p.y-1.42f)-.045f);coat=smn(coat,cl_,.03f);}
 for(int s=-1;s<2;s+=2){coat=smn(coat,caps3(p,v(s*.135f,1.325f,0),v(s*.222f,1.07f,.02f),.070f,.056f),.07f);coat=smn(coat,caps3(p,v(s*.215f,1.07f,.02f),v(s*.215f,.80f,-.03f),.055f,.046f),.02f);}
 U(coat,1);for(int s=-1;s<2;s+=2){U(caps3(p,v(s*.215f,.78f,-.035f),v(s*.215f,.66f,-.045f),.034f,.022f),2);U(caps3(p,v(s*.09f,.45f,0),v(s*.095f,.06f,0),.048f,.036f),2);U(sbox(sub(p,v(s*.095f,.035f,-.05f)),v(.038f,.032f,.10f))-.01f,3);}
 U(caps3(p,v(0,1.38f,0),v(0,1.50f,-.005f),.050f,.045f),2);
 V h=sub(p,v(0,1.50f,0));float ca=cosf(P[1]),sa=sinf(P[1]);h=v(h.x*ca-h.y*sa,h.x*sa+h.y*ca,h.z);h.y-=.115f;V f=v(h.x/.079f,h.y/.112f,(h.z+.008f)/.092f);U((len3(f)-1)*.078f,2);
 {V g=v(h.x/.105f,(h.y-.022f)/.120f,(h.z-.022f)/.112f);float hr=(len3(g)-1)*.10f;V s=v(fabsf(h.x)-.078f,h.y+.13f,h.z-.012f);float ln=(len3(v(s.x/.040f,s.y/.22f,s.z/.068f))-1)*.038f;V bk=v(h.x/.10f,(h.y+.11f)/.24f,(h.z-.055f)/.055f);hr=smn(hr,ln,.03f);hr=smn(hr,(len3(bk)-1)*.052f,.03f);hr+=.0035f*sinf(h.x*210+h.z*160+sinf(h.y*23)*2);U(hr*.7f,4);}
 return d;}
static float corm(V p,const float*P,int*m){float d=1e9f,q;U(p.y,11);U(2.6f-p.y,12);U(1.25f-fabsf(p.x),13);U(9-p.z,13);for(int k=0;k<3;k++){float zz=2.2f+k*2.6f;U(sbox(sub(p,v(1.25f,1.03f,zz)),v(.03f,1.03f,.46f)),14);U(sbox(sub(p,v(-1.25f,1.03f,zz+1.2f)),v(.03f,1.03f,.46f)),14);}U(sbox(sub(p,v(0,1.03f,9)),v(.46f,1.03f,.04f)),14);U(sbox(sub(p,v(0,2.58f,3.9f)),v(.16f,.05f,.16f)),15);U(mx(1.25f-fabsf(p.x)-.02f,p.y-.12f),14);if(P[7]>0){int w=0;float a=wom(p,P,&w);if(a<d){d=a;*m=w;}}return d;}
BEGIN(peep)
 float X=x/P[8],Y=y/P[8];float r2=X*X+Y*Y;float R1=.93f;if(r2<R1*R1){float r=sqrtf(r2);float k=1+P[5]*r2;V d=norm(v(X*k,Y*k,.72f));V O=v(0,1.50f,0);float T=.12f;int m=0,hit=0;for(int s=0;s<130;s++){float h=corm(add(O,mul(d,T)),P,&m);if(h<.0008f*T+.0002f){hit=1;break;}T+=h*.9f;if(T>12)break;}
  if(hit){V p=add(O,mul(d,T));int mm;float e=.0018f;float d0=corm(p,P,&mm);V N=norm(v(corm(v(p.x+e,p.y,p.z),P,&mm)-d0,corm(v(p.x,p.y+e,p.z),P,&mm)-d0,corm(v(p.x,p.y,p.z+e),P,&mm)-d0));float n=fb2(p.x*8+p.z*5,p.y*8+p.z*3,4);V al=v(.3f,.3f,.3f);float gl=0;
   if(m==1){al=mul(v(.40f,.050f,.045f),.65f+.6f*n);} else if(m==2){al=v(.50f,.44f,.40f);} else if(m==3){al=v(.03f,.03f,.03f);gl=.5f;} else if(m==4){al=mul(v(.030f,.020f,.016f),.7f+.8f*fb2(p.x*190,p.y*7,3));gl=.20f;}
   else if(m==11){float a=fr(p.x*2.5f),b=fr(p.z*2.5f);al=((int)floorf(p.x*2.5f)+(int)floorf(p.z*2.5f))&1?v(.30f,.27f,.22f):v(.085f,.095f,.085f);al=mul(al,(.7f+.5f*n)*(mn(mn(a,1-a),mn(b,1-b))<.02f?.4f:1));gl=.35f;} else if(m==12)al=v(.36f,.35f,.31f); else if(m==13){al=p.y<1.1f?v(.13f,.17f,.135f):v(.36f,.34f,.25f);al=mul(al,.65f+.6f*n);if(fabsf(p.y-1.1f)<.018f)al=v(.06f,.05f,.04f);float st=ss(.56f,.75f,fb2(p.z*1.2f+p.x,p.y*1.1f,6));al=mul(al,1-.5f*st);} else if(m==14)al=mul(v(.15f,.075f,.045f),.7f+.6f*n);
   if(m==15)c=mul(v(2.6f,2.1f,1.3f),P[2]);
   else{V q=add(p,mul(N,.008f));c=mul(al,.012f);for(int k=0;k<2;k++){V l=k?v(0,2.45f,8.3f):v(0,2.44f,3.9f);V dl=sub(l,p);float D=len3(dl);V ld=mul(dl,1/D);float sh=1,tt=.04f;for(int s=0;s<30&&tt<D-.12f;s++){float h=corm(add(q,mul(ld,tt)),P,&mm);if(h<.001f){sh=0;break;}sh=mn(sh,9*h/tt);tt+=mx(h,.02f);}sh=cl(sh);float w=k?.35f:1.0f;c=add(c,had(al,mul(v(1.0f,.80f,.50f),P[2]*w*3.0f*cl(dot(N,ld))*sh/(D*D*.55f+.45f))));if(gl>0||m==4){V R=add(d,mul(N,-2*dot(d,N)));c=add(c,mul(v(1,.8f,.5f),P[2]*w*gl*powf(cl(dot(R,ld)),24)*sh*.8f));}float rim=powf(1-cl(-dot(N,d)),3)*cl(dot(N,ld)+.5f);if(m<5)c=add(c,mul(v(1,.78f,.48f),P[2]*w*rim*.28f/(D*.5f+.4f)));}c=add(c,had(al,mul(v(.9f,.8f,.6f),P[2]*.045f)));if(m==2&&p.y>1.45f)c=mul(c,.40f);}
   if(P[3]>0&&P[7]>0&&m<5){V h=sub(p,v(P[4],1.50f,P[0]));h.x-=P[6]*p.y*p.y*.12f;float ca=cosf(P[1]),sa=sinf(P[1]);h=v(h.x*ca-h.y*sa,h.x*sa+h.y*ca-.115f,h.z);for(int s=-1;s<2;s+=2){float ex=h.x-s*.031f,ey=h.y-.012f;float r=(ex*ex+ey*ey);if(h.z<-.03f)c=add(c,mul(v(.95f,.95f,.85f),P[3]*(expf(-r*190000)*1.6f+expf(-r*9000)*.10f)));}}
  }
  float ed=ss(R1,R1-.16f,r);c=mul(c,ed*(1-.45f*r2/(R1*R1)));c=add(c,mul(v(.10f,.085f,.055f),P[2]*ss(R1-.07f,R1-.01f,r)*.35f));float gr=fb2(X*3,Y*3,4);c=mul(c,.86f+.24f*gr);}
 else{float r=sqrtf(r2);c=mul(v(.030f,.022f,.014f),P[2]*expf(-(r-R1)*16)*(.6f+.6f*fb2(X*9,Y*9,4)));}
END
void post(float*a,const float*b,int n,uint8_t*o,float e,uint32_t seed,float gr,const float*vg){
 #pragma omp parallel for
 for(int i=0;i<n;i++){V c=v((a[3*i+2]+b[3*i+2])*e*vg[i],(a[3*i+1]+b[3*i+1])*e*vg[i],(a[3*i]+b[3*i])*e*vg[i]);c=aces(c);float g=(h3(i,seed,3)-.5f)*gr;float*q=&c.x;for(int k=0;k<3;k++){float z=powf(q[k],1/2.2f)+g;o[4*i+2-k]=(uint8_t)(cl(z)*255+.5f);}o[4*i+3]=255;}}
