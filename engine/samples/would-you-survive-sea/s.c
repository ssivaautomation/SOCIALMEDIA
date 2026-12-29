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

// COAST. P: 0-2 cam, 3 yaw, 4 pitch, 5 fov, 6 sea level L, 7 wave z, 8 wave height, 9 shadow, 10 wallmode, 11 haze, 12 gloom
#define ROADX -10.f
I float hash2(int a,int b){return h3(a,b,77);}
I float hillh(float x,float z){float k=ss(16,88,x+7*sinf(z*.05f)+.10f*z*0);float zf=ss(30,-22,z)*ss(-420,-230,z);return 44*k*zf;}
I float pathd(float x,float z){float c=-34-.62f*(x-18)+5*sinf(x*.13f);return fabsf(z-c);}
static int HS_side;
#pragma omp threadprivate(HS_side)
static float house(float x,float z,int*id,float*roof){*id=0;*roof=0;if(z>-36||z<-330||x>18+4*sinf(z*.1f)||x<-190||fabsf(x-ROADX)<9)return 0;float gx=x/15.f,gz=z/17.f;int a=floorf(gx),b=floorf(gz);float r=hash2(a,b);if(r<.24f)return 0;float fx=(gx-a-.5f)*15,fz=(gz-b-.5f)*17;float wx=4.2f+1.6f*hash2(a+9,b),wz=4.6f+1.8f*hash2(a,b+9);if(fabsf(fx)>wx||fabsf(fz)>wz)return 0;{float ex_=wx-fabsf(fx),ez_=wz-fabsf(fz);HS_side=ex_<ez_?(fx>0?1:-1):(fz>0?2:-2);}*id=1+(int)(hash2(a+3,b+5)*6);float H=3.4f+3.4f*floorf(hash2(a+5,b+2)*2.2f);*roof=H;return H+(1-fabsf(fx)/wx)*2.4f;}
I float bed(float x,float z,int o){float h;if(z>0){h=-.034f*z;float n=fb2(x*.10f+3,z*.10f,o);h+=(n-.47f)*(.9f*ss(4,40,z));float rk=fb2(x*.055f+9,z*.055f+4,o);h+=2.6f*ss(.60f,.80f,rk)*ss(12,45,z);}
 else{h=.095f*mn(-z,26);h+=(fb2(x*.35f,z*.35f,mn(o,4))-.47f)*.22f*ss(0,-4,z);}
 if(x>8){float k=hillh(x,z);if(k>.02f){h+=k+(fb2(x*.07f,z*.07f,o)-.47f)*5*ss(0,8,k);}}return h;}
I float bore(float x,float z,float t,const float*P){float f=P[7]+9*(n2(x*.045f,t*.35f)-.5f)+3*(n2(x*.2f,t*.9f+4)-.5f);float d=z-f;return P[8]*ss(0,7,d)*(1+.10f*expf(-powf((d-8)/7,2)));}
I float wat(float x,float z,float t,const float*P,int o){float w=P[6];if(P[10]<.5f&&P[8]>0){float b=bore(x,z,t,P);float f=ss(-1,10,z-P[7]);w+=b+(fb2(x*.16f+t*.7f,z*.16f-t*1.2f,o)-.47f)*(.35f+2.0f*f*expf(-mx(z-P[7],0)*.02f));}
 w+=(fb2(x*.22f+t*.25f,z*.22f+t*.45f,o)-.47f)*.42f;return w;}
I V skyc(V d,float t,V S,const float*P){float h=mx(d.y,0);V c=mix(v(.74f,.84f,.93f),v(.13f,.33f,.74f),powf(cl(h*1.7f),.6f));if(d.y>.015f){float k=5/(d.y+.10f);float q=fb2(d.x*k*.30f+t*.012f+4,d.z*k*.30f+1,6);float m=ss(.45f,.72f,q)*ss(.015f,.14f,d.y);float l=fb2(d.x*k*.30f+.12f+4,d.z*k*.30f+1.1f,5);c=mix(c,mix(v(.62f,.66f,.74f),v(1.25f,1.22f,1.18f),cl(.55f+(q-l)*3.2f)),m*.9f);}
 V g=mix(v(.30f,.33f,.37f),v(.13f,.16f,.20f),cl(h*1.6f));return mix(c,g,P[12]*.85f);}
I float cap(V p,V a,V b,float r){V pa=add(p,mul(a,-1)),ba=add(b,mul(a,-1));float h=cl(dot(pa,ba)/dot(ba,ba));V q=add(pa,mul(ba,-h));return sqrtf(dot(q,q))-r;}
BEGIN(coast)
 float cy=cosf(P[3]),sy=sinf(P[3]),cp=cosf(P[4]),sp=sinf(P[4]);V d=norm(v(x*P[5],y*P[5],1));d=v(d.x,d.y*cp+d.z*sp,d.z*cp-d.y*sp);d=v(d.x*cy+d.z*sy,d.y,d.z*cy-d.x*sy);V O=v(P[0],P[1],P[2]);
 V S=norm(v(-.16f,.60f,-.78f));float gl=P[12];V SL=mul(v(2.35f,2.08f,1.72f),1-.62f*gl),SA=mix(v(.42f,.52f,.66f),v(.30f,.34f,.40f),gl);
 float T=.15f,hit=-1;int wh=0;float Tm=520;for(int s=0;s<190;s++){V p=add(O,mul(d,T));if(p.y>62&&d.y>0)break;int id;float rf;float b=bed(p.x,p.z,4);float hs=p.z<-34?house(p.x,p.z,&id,&rf):0;float w=wat(p.x,p.z,t,P,3);float g=mx(b+hs,w);float h=p.y-g;if(h<.0016f*T){hit=T;wh=w>b+hs;break;}
   float st=mx(h*(p.z<-28?.34f:.55f),.0035f*T);if(p.z<-30&&p.y<14)st=mn(st,.9f+.012f*T);T+=st;if(T>Tm)break;}
 if(hit<0&&d.y<-.0004f){float Tw=(O.y-P[6])/-d.y;if(Tw>Tm*.6f&&O.z+d.z*Tw>20){hit=Tw;wh=1;}}
 V sk=skyc(d,t,S,P);
 // distant wall of water
 int wall=0;float vh=0;V wp=v(0,0,0);if(P[10]>.5f&&P[8]>0&&d.z>.02f){float zz=P[7];float Tw=(zz-O.z)/d.z;V q=add(O,mul(d,Tw));zz+=P[8]*.8f*(n2(q.x/P[8]*.35f,t*.25f)-.5f)*2;Tw=(zz-O.z)/d.z;q=add(O,mul(d,Tw));float top=P[8]*(.86f+.22f*n2(q.x/P[8]*.5f+t*.12f,3)+.10f*fb2(q.x/P[8]*2.6f,t*.8f,4));vh=(q.y-P[6])/top;if(vh<1&&vh>-.2f&&(hit<0||Tw<hit)){wall=1;hit=Tw;wp=q;}
   else if(vh>=1&&(hit<0||Tw<hit)){float m=expf(-(vh-1)*5.5f)*(.35f+.9f*fb2(q.x/P[8]*1.6f+t*.5f,q.y/P[8]*2-t*.9f,5));sk=mix(sk,v(.88f,.92f,.95f),cl(m*.85f));if(hit>=0)hit=-1;}}
 if(wall){float X=wp.x/P[8],Yv=vh;float w1=fb2(X*3.1f,Yv*2.4f-t*.35f,4);float st=fb2(X*7+w1*2.2f,Yv*5+t*1.3f+w1*1.5f,6),f1=fb2(X*3.4f-t*.12f+w1,Yv*4.2f+t*1.9f,6),f2=fb2(X*13+w1*2,Yv*11+t*3.2f,5);
  float crest=ss(.66f,.93f,Yv+.55f*(f1-.45f)),base=ss(.42f,.06f,Yv-.75f*(f1-.45f)),str=ss(.47f,.66f,st*.6f+f2*.42f);float foam=cl(crest*(.55f+.8f*f2)+base*(.75f+.6f*f2)+str*.42f*(.4f+Yv));
  float rl=(fb2(X*6+.05f,Yv*5+t*1.3f,5)-fb2(X*6,Yv*5+.05f+t*1.3f,5))*7;V deep=mix(v(.020f,.034f,.034f),v(.075f,.135f,.115f),cl(Yv*Yv*1.2f)*(.45f+st));
  V wc=had(deep,add(mul(SL,cl(.42f+rl)),mul(SA,1.1f)));wc=add(wc,mul(v(.05f,.11f,.09f),ss(.55f,.95f,Yv)*(1-foam)*.8f));
  c=mix(wc,had(mul(v(.80f,.84f,.85f),.62f+.7f*f2),add(mul(SL,.26f*cl(.5f+rl)),mul(SA,.58f))),foam);c=mul(c,.50f+.62f*ss(-.1f,.9f,Yv));}
 else if(hit>0){V p=add(O,mul(d,hit));int id=0;float rf=0;float b=bed(p.x,p.z,8);float hs=p.z<-34?house(p.x,p.z,&id,&rf):0;
  // self shadow of the viewer
  float shd=1;if(P[9]>.5f){V o=v(P[0],bed(P[0],P[2],3),P[2]);V ro=add(p,mul(S,.02f));float md=1;for(int k=0;k<72;k++){V q=add(add(ro,mul(S,k*.055f)),mul(o,-1));float dd=mn(cap(q,v(0,.95f,0),v(0,1.36f,0),.20f),cap(q,v(0,1.66f,0),v(0,1.74f,0),.115f));dd=mn(dd,mn(cap(q,v(-.10f,0,0),v(-.10f,.92f,0),.085f),cap(q,v(.10f,0,0),v(.10f,.92f,0),.085f)));dd=mn(dd,mn(cap(q,v(-.25f,1.38f,0),v(-.40f,.86f,.05f),.055f),cap(q,v(.25f,1.38f,0),v(.40f,.86f,.05f),.055f)));md=mn(md,dd/.03f);}shd=cl(md);}
  if(wh){float e=.05f+.006f*hit;float w0=wat(p.x,p.z,t,P,6),hx=wat(p.x+e,p.z,t,P,6)-w0,hz=wat(p.x,p.z+e,t,P,6)-w0;V N=norm(v(-hx*.8f,e,-hz*.8f));float nd=cl(dot(N,S));V R=add(d,mul(N,-2*dot(d,N)));R.y=fabsf(R.y)+.01f;V rc=skyc(norm(R),t,S,P);float fre=.03f+.97f*powf(1-cl(-dot(d,N)),5);float dep=mx(w0-b-hs,0);V wc=mix(v(.10f,.36f,.36f),v(.012f,.085f,.13f),1-expf(-dep*.35f));float bf=0;if(P[8]>0&&P[10]<.5f){float dz=p.z-P[7];float f=ss(-3,4,dz);wc=mix(wc,v(.16f,.17f,.13f),f*.75f);bf=f*(ss(36,2,dz)*.85f+.28f);}
   V base=had(wc,add(mul(SL,.35f+.5f*nd),SA));base=mix(base,mix(v(.42f,.38f,.29f),wc,1-expf(-dep*2.4f)),expf(-dep*3)*.7f);c=add(mul(base,1-fre),mul(rc,fre*.9f));c=add(c,mul(SL,powf(cl(dot(norm(R),S)),160)*1.3f));
   float fm=fb2(p.x*.55f+t*.35f,p.z*.55f+t*.8f,6),fm2=fb2(p.x*2.1f-t*.3f,p.z*2.1f+t*.9f,5);float fo=ss(.55f,.05f,dep+(fm-.45f)*.9f)*.95f+ss(.60f,.74f,fm)*.35f*ss(30,3,dep*8);fo=mx(fo,bf*ss(.34f,.60f,fm*.6f+fm2*.42f));if(hs>0&&dep<1.6f)fo=mx(fo,.7f*fm2);c=mix(c,had(v(.90f,.93f,.94f),add(mul(SL,.22f+.36f*nd),mul(SA,.75f))),cl(fo));}
  else{float e=.02f+.0025f*hit;int i2;float r2;float hx=bed(p.x+e,p.z,8)-bed(p.x-e,p.z,8),hz=bed(p.x,p.z+e,8)-bed(p.x,p.z-e,8);V N=norm(v(-hx,2*e,-hz));V al;float gloss=0;float n=fb2(p.x*3.1f,p.z*3.1f,5),nn=fb2(p.x*.6f,p.z*.6f,5);
   if(hs>0&&id>0){float hh=p.y-b;float ex=.06f+.002f*hit;int q;float r;house(p.x,p.z,&q,&r);int sd=HS_side;float px=house(p.x+ex,p.z,&q,&r),mx_=house(p.x-ex,p.z,&q,&r);static const float W_[6][3]={{.80f,.74f,.64f},{.86f,.84f,.80f},{.70f,.52f,.42f},{.58f,.68f,.72f},{.82f,.68f,.46f},{.72f,.76f,.66f}};V wl=v(W_[(id-1)%6][0],W_[(id-1)%6][1],W_[(id-1)%6][2]);
     if(hh>rf-.08f){al=mix(v(.36f,.13f,.085f),v(.24f,.20f,.19f),id%3==0);al=mul(al,.75f+.5f*n);N=norm(v(-(px-mx_)>0?-.5f:.5f,1,0));}
     else{al=mul(wl,.8f+.3f*n);int sideZ=(sd==2||sd==-2);N=sideZ?v(0,0,sd>0?1:-1):v(sd,0,0);float u=sideZ?p.x:p.z;float wx=fr(u/2.4f),wy=fr((hh)/3.4f);if(wx>.28f&&wx<.72f&&wy>.34f&&wy<.76f)al=v(.06f,.085f,.11f),gloss=.35f;}}
   else if(p.z>-1){float wet=ss(-6,4,p.z);al=mix(v(.66f,.55f,.385f),v(.255f,.20f,.135f),wet);al=mul(al,(.74f+.38f*n)*(.80f+.38f*fb2(p.x*19,p.z*19,3)));float rk=fb2(p.x*.055f+9,p.z*.055f+4,8);float r_=ss(.585f,.63f,rk+.05f*(n-.45f))*ss(12,45,p.z);al=mix(al,mul(mix(v(.075f,.068f,.058f),v(.085f,.10f,.045f),ss(.50f,.66f,nn)),.45f+1.2f*fb2(p.x*2.3f,p.z*2.3f,6)),r_);float rip=sinf(p.z*7.5f+3.5f*nn*2+sinf(p.x*.9f)*1.4f);N=norm(add(N,v(0,0,.16f*rip*(1-r_)*expf(-hit*.03f))));float pool=ss(.40f,.30f,fb2(p.x*.24f+2,p.z*.24f,5))*ss(2,7,p.z)*(1-r_);gloss=.16f*wet*(1-r_)+pool*.8f;if(pool>.3f)N=norm(add(mul(N,.2f),v(0,1,0)));al=mul(al,1-.45f*pool);}
   else if(p.x>8&&hillh(p.x,p.z)>1.0f){float pd=pathd(p.x,p.z);al=mix(v(.085f,.16f,.035f),v(.21f,.27f,.075f),n);al=mix(al,v(.30f,.24f,.15f),ss(.60f,.72f,nn)*.6f);float bl=fb2(p.x*11,p.z*11,4);al=mul(al,.6f+.85f*bl);float w=ss(1.7f,1.1f,pd+(n-.45f)*.7f);al=mix(al,mul(v(.50f,.38f,.24f),.7f+.6f*bl),w);if(w>.5f){float k=fr(p.y*2.2f);al=mul(al,k<.16f?.42f:1);}}
   else if(p.z<-26){float r=fabsf(p.x-ROADX);if(r<5){al=mul(v(.085f,.085f,.092f),.8f+.4f*n);if(r<.12f&&fr(p.z*.16f)<.55f)al=v(.7f,.68f,.6f);}else if(r<6.6f)al=mul(v(.42f,.41f,.38f),.85f+.3f*n);else{al=mix(v(.12f,.17f,.05f),v(.30f,.27f,.17f),nn);al=mul(al,.7f+.6f*n);}}
   else{float wet=ss(-6,4,p.z);al=mix(v(.66f,.55f,.385f),v(.255f,.20f,.135f),wet);al=mul(al,(.74f+.38f*n)*(.80f+.38f*fb2(p.x*19,p.z*19,3)));gloss=.16f*wet;}
   float sh=1;{float st=.12f;for(int s=0;s<16;s++){V q=add(p,mul(S,st));int j;float r;float h=q.y-bed(q.x,q.z,3)-(q.z<-34?house(q.x,q.z,&j,&r):0);sh=mn(sh,7*h/st+.3f);if(h<-.02f){sh=0;break;}st*=1.5f;}sh=cl(sh);}
   float nd=cl(dot(N,S));c=had(al,add(mul(SL,nd*sh*shd),mul(SA,.55f+.45f*N.y)));if(gloss>0){V R=add(d,mul(N,-2*dot(d,N)));R.y=fabsf(R.y);float fre=.06f+.94f*powf(1-cl(-dot(d,N)),4);c=mix(c,skyc(norm(R),t,S,P),cl(gloss*fre*1.6f+gloss*.10f));}}
  float hz_=1-expf(-powf(hit*.0011f*(1+P[11]),1.2f));c=mix(c,mix(v(.72f,.81f,.89f),v(.27f,.30f,.34f),gl*.8f),hz_*.85f);}
 if(hit<0)c=sk;
 else if(wall){float hz_=1-expf(-hit*.00042f*(1+P[11]));c=mix(c,mix(v(.72f,.81f,.89f),v(.30f,.33f,.37f),gl*.8f),hz_*.8f);}
END
float bedpy(float x,float z){return bed(x,z,5);}
void post(float*a,const float*b,int n,uint8_t*o,float e,uint32_t seed,float gr,const float*vg){
 #pragma omp parallel for
 for(int i=0;i<n;i++){V c=v((a[3*i+2]+b[3*i+2])*e*vg[i],(a[3*i+1]+b[3*i+1])*e*vg[i],(a[3*i]+b[3*i])*e*vg[i]);c=aces(c);float g=(h3(i,seed,3)-.5f)*gr;float*q=&c.x;for(int k=0;k<3;k++){float z=powf(q[k],1/2.2f)+g;o[4*i+2-k]=(uint8_t)(cl(z)*255+.5f);}o[4*i+3]=255;}}
