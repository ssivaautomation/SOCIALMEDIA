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
// SUN: P=cx,cy,R,dissolve,intensity, ex,ey,eR, elon, flash, ring, starAmt
BEGIN(sunS)
 c=mul(stars(x*.8f,y*.8f,.35f),P[11]);float dx=x-P[0],dy=y-P[1],R=P[2],r=sqrtf(dx*dx+dy*dy),q0=r/R;
 if(P[4]>0){float al=atan2f(dy,dx);
  float cor=0;{float k=(r-R)/R;if(k>-.02f){float n=fbm(v(cosf(al)*2.6f,sinf(al)*2.6f,k*2.2f-t*.55f),5),f2=fbm(v(cosf(al)*9,sinf(al)*9,k*3-t*.9f),4);cor=expf(-k*3.6f)*(.35f+1.5f*n*n*1.6f)+expf(-k*14)*(.5f+1.2f*f2);}}
  float gone=0;V s=v(0,0,0);
  if(q0<1){float z=sqrtf(1-q0*q0);V N=v(dx/R,dy/R,z);float ca=cosf(t*.10f),sa=sinf(t*.10f);V p=v(N.x*ca+N.z*sa,N.y,N.z*ca-N.x*sa);
   V wv=v(fbm(add(mul(p,3.1f),v(0,t*.16f,0)),4),fbm(add(mul(p,3.1f),v(5,2,t*.14f)),4),fbm(add(mul(p,3.1f),v(t*.15f,7,3)),4));V pw=add(mul(p,5),mul(wv,3.2f));
   float a=fbm(add(pw,v(t*.12f,0,0)),6);float gr=fbm(add(mul(p,34),v(0,0,t*.9f)),3);float fil=1-fabsf(fbm(add(mul(p,7),mul(wv,2.4f)),5)*2-.98f)*2.6f;fil=mx(fil,0);
   float k=(a-.47f)*2.1f+.47f+(gr-.44f)*.42f+fil*fil*.34f;k=cl(k*.86f)*(.50f+.56f*powf(z,.6f));float sp=ss(.33f,.27f,a+gr*.12f);k*=1-.6f*sp;s=mul(bb(k),P[4]);
   if(P[3]>0){float nd=fbm(mul(p,3.4f),6)*1.0f+.22f*(1-z)*0+.35f*(p.x*.35f+p.y*.35f+.35f);float e=nd-P[3]*1.15f;gone=ss(.0f,-.012f,e);float ed=expf(-fabsf(e)*42);s=add(mul(s,1-gone),mul(v(3.2f,1.5f,.42f),ed*P[4]*(P[3]<1?1:0)));}
   float ea=cl((1-q0)*R*W*.5f);c=mul(c,1-ea*(gone>.5f?1:1));c=add(c,mul(s,ea));}
  float fade=cl(1-P[3]*.85f);c=add(c,mul(add(mul(v(1.5f,.55f,.13f),cor),mul(v(1,.8f,.5f),cor*cor*.7f)),(q0<1?ss(.98f,1,q0):1)*P[4]*fade));}
 if(P[9]>0){float f=P[9];c=add(c,mul(v(1,.86f,.66f),f*(.010f/(r*r+.0015f)+1.1f*expf(-fabsf(dy)*46)*expf(-fabsf(dx)*1.5f)+.35f*expf(-r*2.2f))));}
 if(P[10]>0){float rr=P[10]*3.0f,w=.02f+.10f*P[10],k=expf(-(r-rr)*(r-rr)/(w*w))*(1-P[10]);c=add(c,mul(v(.7f,.85f,1.3f),k*1.3f*(.6f+.8f*fbm(v(x*4,y*4,t),4))));}
 if(P[7]>0){V e;V L=norm(v(P[0]-P[5],P[1]-P[6],-.62f));float a=earth((x-P[5])/P[7],(y-P[6])/P[7],L,1.7f*P[4]*cl(1.2f-P[3]),.05f,P[8],.25f,0,.35f,v(.35f,.6f,1.2f),2.f/(W*P[7]),&e);c=add(mul(c,1-a),e);}
END
// LAND: P=camx,camy,camz,yaw,pitch,fov, sunaz,sunel,day,snow,ice,moon,starAmt,night,fall
I float terr(float x,float z,int o){float r=0,a=.5f,px=x*.16f+3.2f,pz=z*.16f+1.4f,w=1;for(int i=0;i<o;i++){float n=1-fabsf(n2(px,pz)*2-1);n*=n;r+=a*n*w;w=cl(n*1.7f);float q=1.6f*px-1.2f*pz+2.1f;pz=1.2f*px+1.6f*pz+.7f;px=q;a*=.47f;}
 float base=r*4.6f-1.05f;float cx=x+.15f*z*0;float val=ss(.9f,5.0f,fabsf(cx+1.2f*sinf(z*.13f)));return base*(.10f+1.25f*val)-.55f*(1-val)+.55f*val;}
I V sky(V d,const float*P,float t,V S){float day=P[8];float h=mx(d.y,0);V c=mix(v(1.05f,.66f,.40f),v(.16f,.34f,.72f),powf(cl(h*2.1f),.55f));float sd=cl(dot(d,S));c=add(c,mul(v(1.25f,.66f,.28f),powf(sd,7)*.55f));c=add(c,mul(v(1.4f,1.05f,.7f),powf(sd,90)*.9f));c=add(c,mul(v(14,12,9),ss(.99935f,.99965f,sd)));
 c=mul(c,day);if(P[12]>0){float a=atan2f(d.x,d.z),e=asinf(mx(-1,mn(1,d.y)));c=add(c,mul(stars(a*1.25f+.4f,e*1.25f-.2f,.85f),P[12]*ss(-.02f,.12f,d.y)));c=add(c,mul(v(.05f,.08f,.15f),P[12]*(.35f+.65f*expf(-h*4))));}
 if(d.y>.02f){float k=6/(d.y+.08f);float q=fb2(d.x*k*.32f+t*.02f+2,d.z*k*.32f,6);float m=ss(.47f,.78f,q)*ss(.02f,.16f,d.y)*(P[9]>.5f?.55f:.8f);V cc=mul(mix(v(.62f,.45f,.42f),v(1.7f,1.35f,1.05f),powf(sd,3)*.8f+.3f),day);cc=add(cc,mul(v(.035f,.05f,.085f),1-day));c=mix(c,cc,m);}
 return c;}
BEGIN(land)
 float cy=cosf(P[3]),sy=sinf(P[3]),cp=cosf(P[4]),sp=sinf(P[4]);V d=norm(v(x*P[5],y*P[5],1));d=v(d.x,d.y*cp+d.z*sp,d.z*cp-d.y*sp);d=v(d.x*cy+d.z*sy,d.y,d.z*cy-d.x*sy);V O=v(P[0],P[1],P[2]);V S=norm(v(sinf(P[6])*cosf(P[7]),sinf(P[7]),cosf(P[6])*cosf(P[7])));
 V SL=mul(v(2.5f,1.75f,1.05f),P[8]);V MD=norm(v(-.45f,.6f,.25f));V ML=mul(v(.30f,.42f,.68f),P[13]);V SA=add(mul(v(.34f,.40f,.55f),P[8]),mul(v(.055f,.085f,.15f),P[13]));
 float T=.05f,hit=-1,ph=0;for(int s=0;s<110;s++){V p=add(O,mul(d,T));if(p.y>4.2f&&d.y>0)break;float h=p.y-mx(terr(p.x,p.z,5),0);if(h<.0022f*T){hit=T;break;}ph=h;T+=mx(h*.42f,.004f*T);if(T>75)break;}
 V sk=sky(d,P,t,S);
 if(hit>0){V p=add(O,mul(d,T));float th=terr(p.x,p.z,9);float fog=1-expf(-powf(T*.030f,1.35f));
  if(th<.0f||p.y<.012f&&th<.004f){float ice=P[10];float e=.02f+.004f*T;V N;float fx=p.x*2.6f,fz=p.z*2.6f;float a0=fb2(fx+t*.35f,fz-t*.25f,5),a1=fb2(fx+t*.35f+.05f,fz-t*.25f,5),a2=fb2(fx+t*.35f,fz-t*.25f+.05f,5);float am=(1.15f/(1+T*.16f))*(1-ice);N=norm(v((a0-a1)*am*2.4f,1,(a0-a2)*am*2.4f));
   float vd=dot(d,N);V R=add(d,mul(N,-2*vd));R.y=fabsf(R.y)+.004f;V rc=sky(norm(R),P,t,S);
   float RT=.1f;int bl=0;for(int s=0;s<26;s++){V q=add(p,mul(R,RT));if(q.y>4)break;float h=q.y-terr(q.x,q.z,4);if(h<.01f){bl=1;break;}RT+=mx(h*.7f,.05f*RT);if(RT>40)break;}
   if(bl)rc=add(mul(v(.14f,.12f,.13f),P[8]),mul(v(.018f,.026f,.05f),P[13]));float fre=.04f+.96f*powf(1-cl(-vd),5);c=add(mul(rc,fre),mul(add(mul(v(.012f,.055f,.075f),P[8]),mul(v(.004f,.012f,.024f),P[13])),1-fre));
   c=add(c,mul(SL,powf(cl(dot(norm(R),S)),220)*3.2f*(1-bl)));
   if(ice>0){float n=fb2(p.x*1.4f,p.z*1.4f,6),cr=fabsf(fb2(p.x*.9f+4,p.z*.9f,6)-.47f);float k=ss(.0f,.2f,ice*1.25f-n+.0f);V ic=mix(v(.50f,.68f,.86f),v(.9f,.95f,1),ss(.3f,.65f,n));ic=mul(ic,(.30f+.42f*n)*(.45f+.55f*ss(.0f,.025f,cr)));V li=add(mul(SL,cl(S.y)),add(SA,mul(ML,.8f)));c=mix(c,add(had(ic,li),mul(rc,.10f)),k);}}
  else{float e=.004f+.0016f*T;float hx=terr(p.x+e,p.z,9)-terr(p.x-e,p.z,9),hz=terr(p.x,p.z+e,9)-terr(p.x,p.z-e,9);V N=norm(v(-hx,2*e,-hz));
   float n=fb2(p.x*7,p.z*7,5);V al=mix(v(.13f,.10f,.085f),v(.30f,.25f,.21f),n);al=mix(al,v(.075f,.105f,.035f),ss(.72f,.9f,N.y+n*.15f)*ss(1.4f,.4f,p.y));float sl=2.0f-P[9]*2.3f;float sn=ss(sl,sl+.5f,p.y+(n-.5f)*.9f)*ss(.42f,.68f,N.y+n*.12f);al=mix(al,v(.86f,.91f,.98f),sn);
   float sh=1;if(P[8]>0){float st=.05f;for(int s=0;s<22;s++){V q=add(p,mul(S,st));float h=q.y-terr(q.x,q.z,4);sh=mn(sh,9*h/st);if(h<.001f||q.y>4)break;st+=mx(h*.8f,.06f);}sh=cl(sh);}
   c=had(al,add(mul(SL,cl(dot(N,S))*sh),add(mul(SA,.45f+.55f*N.y),mul(ML,cl(dot(N,MD))))));}
  V fc=add(mul(mix(v(.95f,.62f,.42f),v(1.7f,1.0f,.5f),powf(cl(dot(d,S)),6)),P[8]*.72f),mul(v(.045f,.07f,.125f),P[13]));c=mix(c,fc,fog*.9f);}
 else c=sk;
 if(P[11]>-1){V M=norm(v(-.30f,.70f,1));V U=norm(v(1,0,.30f)),W2=v(0,0,0);W2=v(M.y*U.z-M.z*U.y,M.z*U.x-M.x*U.z,M.x*U.y-M.y*U.x);float mxx=dot(d,U)/.085f,my=dot(d,W2)/.085f,mr=mxx*mxx+my*my;if(dot(d,M)>0&&hit<0){if(mr<1){float z=sqrtf(1-mr);float l=cl(dot(v(mxx,my,z),norm(v(.75f,-.25f,.28f)))*1.4f);float n=fb2(mxx*2.6f+8,my*2.6f,6);float cr=fb2(mxx*7,my*7,4);V m=mul(v(1.0f,.97f,.9f),l*(.55f+.75f*ss(.3f,.62f,n)+.25f*cr)*1.5f*mx(P[11],0));float a=cl((1-sqrtf(mr))*20);c=add(mul(c,1-a),mul(m,a));}else c=add(c,mul(v(.5f,.6f,.8f),expf(-(sqrtf(mr)-1)*2.4f)*.22f*mx(P[11],0)));}}
 if(P[14]>0){for(int l=0;l<5;l++){float S2=6+l*6,xx=x*S2+t*(.9f+l*.35f)+sinf(t*.7f+y*2+l)*.5f,yy=y*S2+t*(3.0f+l*1.3f);int a=floorf(xx),b=floorf(yy);float r=h3(a,b,l+60);if(r<.70f)continue;float dx=xx-a-.3f-.4f*h3(a,b,l+70),dy=yy-b-.3f-.4f*h3(a,b,l+80);c=add(c,mul(v(.55f,.65f,.8f),P[14]*expf(-(dx*dx+dy*dy)*(70+l*14))*(.8f-.1f*l)));}}
END
// JUPITER: P=cx,cy,R,lon,light,starAmt
I V jup(float la,float lo,float t){float cx=cosf(la)*cosf(lo),cz=cosf(la)*sinf(lo),sy=sinf(la);V p=v(cx,sy,cz);
 float w1=fbm(v(cx*2.2f,sy*9,cz*2.2f),4)-.47f;float ed=fbm(v(cx*5+w1*3,sy*26,cz*5+t*.05f),5)-.48f;float s=sy+w1*.055f+ed*.050f;
 float gl=lo-1.2f;gl=gl-6.2831853f*floorf(gl/6.2831853f+.5f);float gx=gl/.27f,gy=(la+.38f)/.115f,g=gx*gx+gy*gy;if(g<6){float a=2.6f*expf(-g*.55f);float ca=cosf(a),sa=sinf(a);float X=gx*ca-gy*sa,Y=gx*sa+gy*ca;s=mix(v(s,0,0),v(sinf(-.38f)+Y*.10f,0,0),expf(-g*.5f)).x;}
 float b=.5f+.5f*sinf(s*19+1.2f*sinf(s*7+.6f));float b2=n3(s*30+7,1,2),fi=fbm(v(cx*9+ed*4,s*70,cz*9),4);float k=cl(b*.7f+b2*.35f+(fi-.45f)*.7f);
 V c=mix(v(.30f,.115f,.045f),v(.80f,.56f,.34f),k);c=mix(c,v(.92f,.82f,.66f),ss(.74f,1,k)*.7f);c=mix(c,v(.42f,.40f,.42f),ss(.62f,.95f,fabsf(sy))*.7f);
 if(g<6){float e=ss(1.25f,.55f,g+ed*1.1f);c=mix(c,mix(v(.72f,.24f,.11f),v(.88f,.42f,.24f),fi),e);float rg=expf(-(g-1.7f)*(g-1.7f)*3);c=mix(c,v(.96f,.90f,.8f),rg*.5f);}return c;}
BEGIN(jupS)
 c=mul(stars(x*.75f+.3f,y*.75f,.8f),P[5]);float X=(x-P[0])/P[2],Y=(y-P[1])/P[2]*1.065f;float a=.055f;float xr=X*cosf(a)-Y*sinf(a),yr=X*sinf(a)+Y*cosf(a);float r2=xr*xr+yr*yr;V L=norm(v(.72f,.28f,.62f));
 if(r2<1){float z=sqrtf(1-r2);float la=asinf(yr),lo=atan2f(z,xr)+P[3];V al=jup(la,lo,t);float di=cl(dot(v(xr,yr,z),L));V s=mul(al,powf(di,.8f)*1.35f*P[4]*(.35f+.65f*powf(z,.35f)));float sx=(xr-.16f)/.055f,sy2=(yr-.13f)/.055f;s=mul(s,1-.93f*ss(1.25f,.75f,sx*sx+sy2*sy2));float e=cl((1-sqrtf(r2))*P[2]*W*.5f);c=add(mul(c,1-e),mul(s,e));}
 else{float r=sqrtf(r2);c=add(c,mul(v(.9f,.6f,.35f),expf(-(r-1)*16)*.16f*P[4]*cl(.4f+dot(v(xr/r,yr/r,0),L))));}
 {float mxx=(x-P[6])/P[8],my=(y-P[7])/P[8],mr=mxx*mxx+my*my;if(mr<1){float z=sqrtf(1-mr);float n=fbm(v(mxx*3+4,my*3,z*3),5);V m=mix(v(.75f,.55f,.18f),v(.98f,.88f,.55f),n*1.2f);c=mul(m,cl(dot(v(mxx,my,z),L))*1.5f*P[4]);}}
END
// GLOBE: P=cx,cy,R,lon,tilt,ice,city,sun,amb,Lx,Ly,Lz,starAmt,streak,drift,ember
BEGIN(globe)
 {float sx=x*.8f+P[14],sy=y*.8f;c=mul(stars(sx,sy,.6f),P[12]*(1-P[13]));if(P[13]>0){V q=v(0,0,0);for(int k=0;k<30;k++){float f=k/29.f;q=add(q,stars(sx+f*P[13]*.13f,sy+f*P[13]*.038f,0));}V mw=stars(sx,sy,.6f);c=add(c,mul(add(mul(q,.15f),mul(mw,.35f)),P[12]*P[13]));}}
 V e;float a=earth((x-P[0])/P[2],(y-P[1])/P[2],norm(v(P[9],P[10],P[11])),P[7],P[8],P[3],P[4],P[5],P[6],v(.35f,.62f,1.25f),2.f/(W*P[2]),&e);c=add(mul(c,1-a),e);
 if(P[15]>0){float dx=x-P[0]-.1f*P[2],dy=y-P[1]+.12f*P[2],r2=(dx*dx+dy*dy)/(P[2]*P[2]);c=add(c,mul(v(2.2f,.75f,.18f),P[15]*(expf(-r2*900)*1.6f+expf(-r2*60)*.28f)));}
END
// VENT: P=camy(depth 0 bed..), glow, zoom, camx, iceAmt
I float chim(float x,float y,float cx,float top,float w,float s){float n=fb2(x*7+s,y*5+s,5)-.47f;float wd=w*(1.0f+.9f*ss(top,top-1.6f,y))+n*w*1.1f;float a=wd-fabsf(x-cx-.05f*sinf(y*3+s));return mn(a,(top-y)+n*.12f);}
BEGIN(vent)
 float X=x*P[2]+P[3],Y=y*P[2]+P[0];float up=ss(0,7,Y);V deep=mix(v(.0025f,.010f,.020f),v(.020f,.11f,.17f),up);c=deep;
 float ray=fb2(X*1.4f+Y*.25f+t*.05f,3+t*.04f,4);c=add(c,mul(v(.05f,.20f,.27f),up*ray*.7f));
 if(P[4]>0){float ic=Y-7.4f-.7f*(fb2(X*1.1f,2,5)-.5f)-.25f*fb2(X*4,5,4);if(ic>-1.6f){float k=ss(-.02f,.05f,ic);float n=fb2(X*3,Y*3,6),cr=fabsf(fb2(X*1.7f,Y*1.7f+3,6)-.47f);V iv=mul(mix(v(.10f,.30f,.42f),v(.55f,.82f,.95f),n),.25f+.8f*ss(0,.05f,cr));c=add(c,mul(v(.10f,.32f,.42f),expf(ic*2.2f)*(ic<0?.6f:0)));c=mix(c,iv,k);}}
 // far ridges
 for(int l=0;l<3;l++){float par=.35f+l*.22f;float XX=x*P[2]*(.6f+l*.15f)+P[3]*par+l*7.7f;float h=-1.55f-l*.22f+1.5f*(fb2(XX*.8f,l*3+1,6)-.45f);float YY=y*P[2]*(.6f+l*.15f)+P[0]*(.75f+l*.09f);float k=ss(0,.03f,h-YY);V rc=mul(v(.012f,.034f,.046f),1.1f-l*.28f);rc=add(rc,mul(v(.20f,.055f,.012f),P[1]*.35f*l*expf(-powf(X,2)*.35f)*ss(-2.2f,-1.0f,YY)));c=mix(c,rc,k);}
 // glow & plumes
 float cxs[4]={-.72f,.18f,.95f,-1.55f},tp[4]={-.35f,.32f,-.62f,-.95f},wd[4]={.17f,.22f,.14f,.13f};
 for(int k=0;k<4;k++){float dy=Y-tp[k],dx=X-cxs[k];c=add(c,mul(v(1.5f,.42f,.08f),P[1]*(.030f/(dx*dx*1.6f+dy*dy*.9f+.035f))*.55f));
  if(dy>-.1f){float sw=.10f+.30f*powf(mx(dy,0),.75f);float wx=X-cxs[k]-.22f*(fb2(Y*1.1f-t*.75f,k*3.f,3)-.44f)*mx(dy,0)*1.6f;float n=fb2(wx*3.2f/(.5f+dy*.5f)+k*9,Y*2.6f-t*1.9f,6);float n2_=fb2(wx*7+k*4,Y*6-t*3.4f,4);float de=expf(-wx*wx/(sw*sw))*ss(.30f,.62f,n+.18f*n2_)*expf(-dy*.42f)*ss(-.05f,.08f,dy);
   V sm=add(mul(v(.050f,.058f,.066f),1),mul(v(1.9f,.55f,.12f),P[1]*expf(-dy*1.7f)*(.35f+n2_)));c=mix(c,sm,cl(de*1.6f));}}
 for(int k=0;k<4;k++){float s=chim(X,Y,cxs[k],tp[k],wd[k],k*13.3f);if(s>-.02f){float e=.02f;float hx=chim(X+e,Y,cxs[k],tp[k],wd[k],k*13.3f)-s;float n=fb2(X*13,Y*11,5);float vein=1-fabsf(fb2(X*6+k*5,Y*5,5)*2-.95f)*7;vein=mx(vein,0)*ss(tp[k]-1.5f,tp[k],Y);
   V rk=mul(mix(v(.030f,.036f,.042f),v(.15f,.13f,.115f),n),.75f);float rim=expf(-mx(s,0)*22);rk=add(rk,mul(v(.10f,.20f,.24f),rim*.35f));rk=add(rk,mul(v(1.7f,.45f,.07f),P[1]*(vein*.85f+expf(-(tp[k]-Y)*5.5f)*1.25f)*(.45f+n)));c=mix(c,rk,ss(-.02f,.015f,s));}}
 {float h=-1.62f+.30f*(fb2(X*1.5f,9,6)-.45f)+.05f*fb2(X*9,2,3);float k=ss(0,.03f,h-Y);if(k>0){float n=fb2(X*9,Y*16,5);V fl=mul(mix(v(.035f,.038f,.042f),v(.13f,.10f,.085f),n),.8f);float gl=0;for(int q=0;q<4;q++)gl+=.10f/((X-cxs[q])*(X-cxs[q])+.12f);fl=add(fl,mul(v(.85f,.24f,.05f),P[1]*gl*.33f*(.3f+n)*expf(-(h-Y)*1.1f)));c=mix(c,fl,k);}}
 // tube worms
 for(int k=0;k<34;k++){float s=k*1.7f;float gx=(k<18?-.42f+.55f*(h3(k,1,1)-.5f)*1.7f:.62f+.9f*(h3(k,2,1)-.5f)),L=.40f+.42f*h3(k,3,1),by=-1.72f-.14f*h3(k,5,1);float yy=(Y-by)/L;if(yy<-.05f||yy>1.35f)continue;float bx=gx+(.14f*(h3(k,4,1)-.5f)*2)*yy*yy+.035f*sinf(t*1.5f+s+yy*2.6f)*yy;float dx=X-bx;float dp=.65f+.5f*h3(k,6,1);
   if(yy<1){float w=.026f;float a=ss(w,w-.008f,fabsf(dx))*ss(0,.02f,yy);float sh=.5f+.5f*(-dx/w);V tb=mul(mix(v(.42f,.38f,.33f),v(.86f,.80f,.70f),cl(sh)),.36f*dp*(.8f+.2f*sinf(yy*70)));tb=add(tb,mul(v(.4f,.12f,.02f),P[1]*.35f*cl(1-sh)));c=mix(c,tb,a);}
   float py=(yy-1.08f)*L,q=dx*dx/(.055f*.055f)+py*py/(.105f*.105f);float fe=fabsf(sinf(atan2f(dx,py+.12f)*17));if(q<1){float a=ss(1,.7f,q+.25f*fe);c=mix(c,mul(add(mix(v(.55f,.03f,.03f),v(1.0f,.16f,.09f),fe),v(.16f*P[1],.03f,0)),dp*.8f),a);}}
 // marine snow + bioluminescence
 for(int l=0;l<4;l++){float S2=6+l*5,xx=X*S2+sinf(t*.4f+l+Y)*.4f,yy=Y*S2+t*(.35f+.12f*l);int a=floorf(xx),b=floorf(yy);float r=h3(a,b,l+90);if(r<.86f)continue;float dx=xx-a-.3f-.4f*h3(a,b,l+91),dy=yy-b-.3f-.4f*h3(a,b,l+92);float g=expf(-(dx*dx+dy*dy)*(60));int bio=r>.985f;c=add(c,mul(bio?mul(v(.15f,1.0f,.95f),1.6f*(.5f+.5f*sinf(t*2.3f+a*3))):v(.30f,.42f,.46f),g*(bio?1.2f:.45f)));}
END
void post(float*a,const float*b,int n,uint8_t*o,float e,uint32_t seed,float gr,const float*vg){
 #pragma omp parallel for
 for(int i=0;i<n;i++){V c=v((a[3*i+2]+b[3*i+2])*e*vg[i],(a[3*i+1]+b[3*i+1])*e*vg[i],(a[3*i]+b[3*i])*e*vg[i]);c=aces(c);float g=(h3(i,seed,3)-.5f)*gr;float*q=&c.x;for(int k=0;k<3;k++){float z=powf(q[k],1/2.2f)+g;o[4*i+2-k]=(uint8_t)(cl(z)*255+.5f);}o[4*i+3]=255;}}
