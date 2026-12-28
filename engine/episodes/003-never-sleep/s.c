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
I V aces(V c){c=mul(c,.82f);float*q=&c.x;for(int i=0;i<3;i++){float x=q[i];q[i]=cl((x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f));}return c;}
#define BEGIN(name) void name(float*o,int W,int H,float t,const float*P){_Pragma("omp parallel for schedule(dynamic,4)") for(int j=0;j<H;j++)for(int i=0;i<W;i++){float x=(i+.5f-W*.5f)/(W*.5f),y=-(j+.5f-H*.5f)/(W*.5f);V c=v(0,0,0);
#define END float*q=o+3*(j*W+i);q[0]=c.z;q[1]=c.y;q[2]=c.x;}}

I float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k);return b+(a-b)*h-k*h*(1-h);}
I float gs(float x,float w){return expf(-(x*x)/(w*w));}
I float len3(float x,float y,float z){return sqrtf(x*x+y*y+z*z);}
I float caps(V p,V a,V b,float r1,float r2){V pa=add(p,mul(a,-1)),ba=add(b,mul(a,-1));float h=cl(dot(pa,ba)/dot(ba,ba));V q=add(pa,mul(ba,-h));return sqrtf(dot(q,q))-(r1+(r2-r1)*h);}
I V cam(float x,float y,float yaw,float pit,float fov){float cy=cosf(yaw),sy=sinf(yaw),cp=cosf(pit),sp=sinf(pit);V d=norm(v(x*fov,y*fov,1));d=v(d.x,d.y*cp+d.z*sp,d.z*cp-d.y*sp);return v(d.x*cy+d.z*sy,d.y,d.z*cy-d.x*sy);}
// EYE: P=cx,cy,zoom,open,pupil,light,warm,cityRefl,gazex,gazey,starRefl
I float lidb(float X){float q=X/1.42f;return powf(cl(1-q*q),.80f);}
I float skinh(float X,float Y,float yu,float yl,float op){float d=Y-yu,h=0;
 if(Y>(yu+yl)*.5f){float dc=.15f+.26f*(1-op)+.03f*sinf(X*2.1f+.6f)+.02f*(fb2(X*3,1,3)-.5f);h=-.55f*(Y-.12f)*(Y-.12f)-.10f*X*X;h-=.035f*gs(d-dc,.020f)+.018f*gs(d-dc-.055f,.014f);h+=.060f*ss(dc,dc+.10f,d);h+=.020f*gs(d,.03f);h-=.010f*gs(d-dc*.55f,.012f)*(1-op*.6f);h+=.10f*ss(.55f,1.25f,d);}
 else{float e=yl-Y;h=-.35f*(Y+.35f)*(Y+.35f)-.08f*X*X+.022f*gs(e-.015f,.03f)-.020f*gs(e-.17f-.05f*X*X,.022f)-.014f*gs(e-.33f-.09f*X,.03f)-.05f*ss(.3f,.9f,e);}
 float w=fb2(X*7+3,Y*22+X*4,4)-.47f,q=fb2(X*46,Y*46,3)-.47f,m=1-fabsf(n2(X*30+Y*13,Y*34-X*9)*2-1);return h+.012f*w+.0036f*q-.0018f*m*m;}
BEGIN(eye)
 float X=(x-P[0])/P[2],Y=(y-P[1])/P[2],op=P[3],wm=P[6];float bs=lidb(X),yl=-.12f-.30f*bs-.03f*X,yo=-.12f+.66f*bs*(1+.10f*X)-.03f*X;float yc=yl+.012f+.02f*bs;float yu=yc+(yo-yc)*op;
 V KC=mix(v(.62f,.84f,1.35f),v(1.35f,.95f,.62f),wm);KC=mul(KC,P[5]);V LD=norm(v(-.55f+.2f*wm,.62f,.62f));
 float gx=P[8],gy=P[9]+.03f,Ri=.40f;float px=2.f/(W*P[2]);
 if(Y<yu&&Y>yl){V N=norm(v(X*.75f,(Y-.02f)*.75f,1));float di=cl(dot(N,LD));float vn=fb2(X*5+2,Y*5,3);float ve=1-fabsf(fb2(X*6+vn*2,Y*9+7,5)*2-.95f)*9;ve=mx(ve,0)*ss(.35f,1.1f,fabsf(X-gx));V sc=mix(v(.66f,.62f,.62f),v(.60f,.24f,.20f),ve*.45f+.12f*ss(.6f,1.3f,fabsf(X)));V col=had(sc,add(mul(KC,di*.75f),v(.018f,.024f,.04f)));
  float dx=X-gx,dy=Y-gy,r=sqrtf(dx*dx+dy*dy),rr=r/Ri;
  if(rr<1.08f){float a=atan2f(dy,dx),ca=cosf(a),sa=sinf(a),pr=P[4];float k=cl((rr-pr)/(1-pr));float wob=.10f*fbm(v(ca*3,sa*3,rr*3),3);float f=fbm(v(ca*13+wob*8,sa*13+wob*8,rr*2.2f),5),f2=fbm(v(ca*34+wob*14,sa*34,rr*3.1f+4),4);float fi=cl((f-.30f)*1.6f+(f2-.45f)*1.3f);float cr=gs(k-.22f-.10f*(f-.45f),.12f);
   V ic=mix(v(.015f,.075f,.11f),v(.20f,.60f,.74f),fi);ic=mix(ic,v(.72f,.44f,.13f),cl(cr*.85f+.35f*ss(.3f,.0f,k)));ic=mul(ic,.55f+.9f*fi);float crypt=ss(.33f,.22f,fbm(v(ca*5,sa*5,rr*4+9),4))*ss(.2f,.4f,k);ic=mul(ic,1-.6f*crypt);ic=mul(ic,1-.88f*ss(.80f,1.0f,rr));ic=mul(ic,.25f+.75f*ss(0,.10f,k));
   float ca2=cl(-(ca*LD.x+sa*LD.y)*.9f+.25f)*rr;V il=had(ic,add(mul(KC,.55f+2.6f*ca2*ca2),v(.02f,.03f,.05f)));float pu=ss(pr+.018f,pr-.018f,rr+.012f*(f-.45f));il=mix(il,v(.0015f,.002f,.004f),pu);col=mix(il,col,ss(.97f,1.05f,rr));}
  // reflections on the cornea: skyline and moon, or stars
  {float qx=dx/.50f,qy=dy/.50f,q2=qx*qx+qy*qy;if(q2<1.1f){float b=1+.35f*q2;qx*=b;qy*=b;float mk=ss(1.05f,.75f,q2);V rf=v(0,0,0);
    if(P[7]>0){float sx=qx*13+40;int i=floorf(sx);float fx=sx-i,h=-.30f+.62f*h3(i,3,5)*h3(i,8,2)+.22f*h3(i,5,9)-.10f*qx*qx;V sk=mul(v(.10f,.16f,.30f),.35f+.7f*expf(-(qy+.35f)*(qy+.35f)*7));if(qy<h&&qy>-.62f){float wx=fx*4,wy=qy*34;int a=floorf(wx),b2=floorf(wy);float on=h3(i*7+a,b2,77);float lit=ss(P[7]*.75f+.02f,P[7]*.75f-.02f,on);float wq=(wx-a>.2f&&wx-a<.8f&&wy-b2>.25f&&wy-b2<.8f)?1:.12f;sk=add(v(.004f,.006f,.012f),mul(mix(v(1.5f,.85f,.35f),v(.7f,.95f,1.4f),ss(.6f,.9f,h3(i,b2,3))),lit*wq*1.1f));}else if(qy<=-.62f)sk=v(0,0,0);rf=mul(sk,.85f);}
    if(P[10]>0){V st=stars(qx*.7f+.2f,qy*.7f+.1f,.0f);rf=add(rf,mul(st,P[10]*1.1f));}
    col=add(col,mul(rf,mk));}
   float mdx=dx+.150f,mdy=dy-.165f,md=sqrtf(mdx*mdx+mdy*mdy)/.062f;V mc=mul(mix(v(1.6f,1.8f,2.2f),v(2.6f,1.7f,.8f),wm),P[5]);col=add(col,mul(mc,ss(1.05f,.92f,md)*(.65f+.6f*fb2(mdx*30,mdy*30,3))+.10f*expf(-md*.9f)));col=add(col,mul(KC,.10f*gs(dx-.19f,.05f)*gs(dy+.20f,.03f)));}
  float sh=(.16f+.84f*ss(0,.24f,yu-Y))*(.45f+.55f*ss(0,.10f,Y-yl));col=mul(col,sh);float wet=gs(Y-yl-.016f,.010f)*(.4f+.9f*n2(X*22,3));col=add(col,mul(KC,wet*.45f));c=col;}
 else{float e=.004f,h0=skinh(X,Y,yu,yl,op);float bx=lidb(X+e);float yl2=-.12f-.30f*bx-.03f*(X+e),yo2=-.12f+.66f*bx*(1+.10f*(X+e))-.03f*(X+e),yc2=yl2+.012f+.02f*bx,yu2=yc2+(yo2-yc2)*op;float hx=(skinh(X+e,Y,yu2,yl2,op)-h0)/e,hy=(skinh(X,Y+e,yu,yl,op)-h0)/e;V N=norm(v(-hx*1.15f,-hy*1.15f,1));float n=fb2(X*4+7,Y*4,4);V al=mix(v(.30f,.155f,.105f),v(.44f,.25f,.175f),n);float dd=Y>0?Y-yu:yl-Y;al=mix(al,v(.34f,.13f,.10f),.55f*ss(.10f,0,dd));float mole=ss(.03f,.02f,sqrtf((X-.62f)*(X-.62f)+(Y+.93f)*(Y+.93f))+.01f*n);al=mul(al,1-.6f*mole);
  float di=cl(dot(N,LD)*.95f+.05f);V Hv=norm(add(LD,v(0,0,1)));float sp=powf(cl(dot(N,Hv)),26)*.16f+powf(cl(dot(N,Hv)),90)*.10f;float ao=.35f+.65f*ss(0,.10f,dd);V fill=mix(v(.035f,.05f,.10f),v(.10f,.045f,.03f),wm);c=add(had(al,add(mul(KC,di*1.05f*ao),fill)),mul(KC,sp*ao));c=add(c,mul(had(al,v(.9f,.25f,.12f)),.22f*P[5]*cl(.5f-dot(N,LD))*ao));
  if(Y<=yl){float mg=ss(.040f,.030f,yl-Y);c=mix(c,had(v(.62f,.30f,.26f),mul(KC,.40f)),mg*.8f);c=add(c,mul(KC,mg*.22f*gs(yl-Y-.012f,.007f)*(.5f+n2(X*30,9))));}
  c=mul(c,.22f+.78f*ss(1.75f,.45f,sqrtf(X*X*1.0f+(Y-.05f)*(Y-.05f)*.62f)));}
 // brow
 {float by=.98f+.10f*op-.20f*(X+.15f)*(X+.15f);for(int k=0;k<90;k++){float bx0=-1.2f+2.4f*k/89.f+.03f*(h3(k,1,3)-.5f);if(fabsf(bx0-X)>.26f)continue;float y0=.98f+.10f*op-.20f*(bx0+.15f)*(bx0+.15f)-.10f+.16f*h3(k,2,3);float L=.20f+.08f*h3(k,3,3),dirx=.55f+.75f*cl(bx0*.6f+.5f);float s=(X-bx0)/(L*dirx);if(s<0||s>1)continue;float yy=y0+L*(.95f-.55f*cl(bx0*.6f+.5f))*s-.07f*s*s;float w=.0085f*(1-s*.85f);c=mul(c,1-.80f*ss(w+px,w-px*.5f,fabsf(Y-yy)));}(void)by;}
 // lashes
 for(int k=0;k<128;k++){float rx=-1.22f+2.44f*k/127.f+.022f*(h3(k,1,8)-.5f);if(fabsf(rx-X)>.42f)continue;float b=lidb(rx),l0=-.12f-.30f*b-.03f*rx,o0=-.12f+.66f*b*(1+.10f*rx)-.03f*rx,cc=l0+.012f+.02f*b,ry=cc+(o0-cc)*op;float fl=op*1.35f-.42f;float ly=(.30f+.12f*h3(k,2,8))*fl,lx=rx*.24f+.10f*(h3(k,3,8)-.5f)+.03f*sinf(k*1.9f);if(fabsf(ly)<.03f)ly=ly<0?-.03f:.03f;float s=(Y-ry)/ly;if(s<0||s>1)continue;float xs=rx+lx*powf(s,1.5f);float w=.0105f*(1-s*.92f)+.001f;float a=ss(w+px,w-px*.6f,fabsf(X-xs));c=mix(c,mul(KC,.012f+.05f*s*ss(0,w,X-xs+w*.5f)*0),a*.96f);}
 for(int k=0;k<62;k++){float rx=-1.15f+2.3f*k/61.f+.03f*(h3(k,1,9)-.5f);if(fabsf(rx-X)>.2f)continue;float b=lidb(rx),ry=-.12f-.30f*b-.03f*rx-.032f;float ly=-(.10f+.07f*h3(k,2,9)),lx=rx*.10f+.05f*(h3(k,3,9)-.5f);float s=(Y-ry)/ly;if(s<0||s>1)continue;float xs=rx+lx*s*s;float w=.0055f*(1-s*.9f)+.0008f;c=mix(c,mul(KC,.012f),.85f*ss(w+px,w-px*.6f,fabsf(X-xs)));}
END
// CITY: P=camx,camy,camz,yaw,pitch,fov,wave,lit,day,stars,glow,sunaz,sunel,wave centre x,z,rain-wet
typedef struct{float T;int i,k,top;V n;}Hit;
I float bh(int i,int k){float a=h3(i,k,1),b=h3(i,k,2);float d=(i-.5f)*(i-.5f)+(k-15)*(k-15);if(a<.05f)return .06f;return .45f+1.5f*a*a+3.6f*b*b*b*expf(-d/70)+.5f*b;}
I int box(V O,V d,float x0,float x1,float y1,float z0,float z1,float*T,V*n){float ix=1/(fabsf(d.x)<1e-6f?1e-6f:d.x),iy=1/(fabsf(d.y)<1e-6f?1e-6f:d.y),iz=1/(fabsf(d.z)<1e-6f?1e-6f:d.z);float a=(x0-O.x)*ix,b=(x1-O.x)*ix,c=(-.01f-O.y)*iy,e=(y1-O.y)*iy,f=(z0-O.z)*iz,g=(z1-O.z)*iz;float t0=mn(a,b),t1=mn(c,e),t2=mn(f,g);float tn=mx(t0,mx(t1,t2)),tf=mn(mx(a,b),mn(mx(c,e),mx(f,g)));if(tn>tf||tn<.001f||tn>=*T)return 0;*T=tn;*n=tn==t0?v(d.x>0?-1:1,0,0):tn==t1?v(0,d.y>0?-1:1,0):v(0,0,d.z>0?-1:1);return 1;}
I int trc(V O,V d,int N,Hit*h){int i=floorf(O.x),k=floorf(O.z);float dx=1/mx(fabsf(d.x),1e-6f),dz=1/mx(fabsf(d.z),1e-6f);float tx=(d.x>0?i+1-O.x:O.x-i)*dx,tz=(d.z>0?k+1-O.z:O.z-k)*dz;float te=0;h->T=1e9f;for(int s=0;s<N;s++){float H=bh(i,k);float ye=O.y+d.y*te,yx=O.y+d.y*mn(tx,tz);if(mn(ye,yx)<H){float m=.13f+.04f*h3(i,k,4),T=1e9f;V n;int hit=0,top=0;float s1=H>1.2f?.62f*H:H;if(box(O,d,i+m,i+1-m,s1,k+m,k+1-m,&T,&n))hit=1;if(H>1.2f){float q=m+.07f+.05f*h3(i,k,6);if(box(O,d,i+q,i+1-q,H,k+q,k+1-q,&T,&n)){hit=1;top=1;}if(H>3&&box(O,d,i+.49f,i+.51f,H+.7f,k+.49f,k+.51f,&T,&n)){hit=1;top=2;}}if(hit){h->T=T;h->i=i;h->k=k;h->n=n;h->top=top;return 1;}}
  if(d.y>0&&ye>6.5f)return 0;if(d.y<0&&ye<-.02f)return 0;if(tx<tz){te=tx;tx+=dx;i+=d.x>0?1:-1;}else{te=tz;tz+=dz;k+=d.z>0?1:-1;}}return 0;}
I float litf(int i,int k,const float*P){float dx=i+.5f-P[13],dz=k+.5f-P[14];float r=sqrtf(dx*dx+dz*dz)+1.2f*h3(i,k,9);return P[7]*ss(0,1.2f,P[6]-r);}
I V csky(V d,const float*P,float t,V S){float h=mx(d.y,0),D=P[8];V nt=mul(mix(v(.95f,.50f,.24f),v(.10f,.11f,.24f),powf(cl(h*1.5f),.42f)),P[10]*(.10f+.42f*expf(-h*4.5f)));nt=add(nt,mul(v(.012f,.018f,.040f),1));if(P[9]>0){float a=atan2f(d.x,d.z),e=asinf(mx(-1,mn(1,d.y)));nt=add(nt,mul(stars(a*1.2f+.25f,e*1.2f-.42f,1.15f),P[9]*ss(.0f,.22f,d.y)));}
 V c=mul(nt,1-D);if(D>0){float sd=cl(dot(d,S));V dc=mix(v(.95f,.82f,.68f),v(.15f,.33f,.70f),powf(cl(h*1.7f),.6f));dc=add(dc,mul(v(1.3f,.9f,.5f),powf(sd,8)*.5f+powf(sd,120)*1.6f));dc=add(dc,mul(v(16,14,11),ss(.9992f,.9996f,sd)));if(d.y>.02f){float k=4/(d.y+.12f);float q=fb2(d.x*k*.4f+t*.05f,d.z*k*.4f,5);dc=mix(dc,v(1.15f,1.08f,1.0f),ss(.50f,.74f,q)*.75f*ss(.02f,.2f,d.y));}c=add(c,mul(dc,D));}
 else if(d.y>.03f){float k=4/(d.y+.12f);float q=fb2(d.x*k*.35f+t*.02f+3,d.z*k*.35f,5);c=mix(c,mul(v(.55f,.30f,.17f),P[10]*.45f),ss(.52f,.80f,q)*.55f*cl(P[10]));}return c;}
static V cshade(V O,V d,Hit*h,const float*P,float t,V S,float pxl){V p=add(O,mul(d,h->T)),c;float D=P[8],lf=litf(h->i,h->k,P);int id=h->i*131+h->k*17;float tone=h3(id,3,3);V base=mix(v(.050f,.055f,.066f),v(.17f,.145f,.12f),tone);if(tone>.72f)base=v(.055f,.085f,.115f);
 float sh=1;if(D>0){Hit q;V o2=add(p,mul(h->n,.004f));if(dot(h->n,S)>0&&trc(o2,S,14,&q))sh=0;}
 V amb=add(mul(v(.55f,.64f,.80f),D*1.15f),mul(v(.045f,.055f,.095f),1-D));V dir=mul(v(2.3f,1.9f,1.4f),D*sh*cl(dot(h->n,S)));V al=base;c=had(al,add(amb,dir));
 if(h->top==2)return add(mul(v(.03f,.03f,.035f),1),mul(v(3,.15f,.08f),(p.y>bh(h->i,h->k)+.62f)*(.5f+.5f*sinf(t*3+id))));
 if(h->n.y>.5f){float n=fb2(p.x*9,p.z*9,3);float fx=fr(p.x)-.5f,fz=fr(p.z)-.5f;c=mul(c,.6f+.8f*n);float ac=(n2(p.x*11,p.z*11)>.62f)?1.35f:1;c=mul(c,ac);(void)fx;(void)fz;return c;}
 float u=fabsf(h->n.x)>.5f?p.z:p.x;float wy=.060f,wx=(h3(id,7,1)>.5f?.046f:.030f)+.012f*h3(id,8,1);float a=u/wx,b=p.y/wy;int ia=floorf(a),ib=floorf(b);float fa=a-ia,fb=b-ib;float gf=h3(id,5,5);float x0=gf>.6f?.05f:.18f,y0=gf>.6f?.12f:.28f;
 float aw=pxl*h->T/wx,ah=pxl*h->T/wy;float mk=ss(x0-aw*.5f,x0+aw*.5f+.01f,fa)*ss(1-x0+aw*.5f+.01f,1-x0-aw*.5f,fa)*ss(y0-ah*.5f,y0+ah*.5f+.01f,fb)*ss(.92f+ah*.5f,.92f-ah*.5f-.01f,fb);float far=ss(.45f,1.3f,mx(aw,ah));mk=mk*(1-far)+far*(1-2*x0)*(.92f-y0);
 V R=add(d,mul(h->n,-2*dot(d,h->n)));float fre=.10f+.7f*powf(1-fabsf(dot(d,h->n)),4);V rs=mix(mul(v(.16f,.16f,.17f),D+.05f),csky(norm(v(R.x,fabsf(R.y),R.z)),P,t,S),ss(-.22f,.06f,R.y));rs=mul(rs,.75f);c=mix(c,add(mul(rs,fre+.12f*D),v(.006f,.008f,.012f)),mk);
 float fl=h3(id,ib,21),on;float pr=lf*(.55f+.9f*h3(id,2,8));if(fl>.80f)pr=lf*1.4f;on=h3(id*3+ia+(h->n.x>.5f?91:h->n.x<-.5f?37:0),ib,31+(h->n.z>0?5:0));float lit=on<pr?1:0;lit=lit*(1-far)+far*cl(pr)*.9f;float hue=h3(id,4,4)*.75f+.25f*h3(ia,ib,id);V wc=mix(v(1.55f,.86f,.36f),v(.80f,1.0f,1.30f),ss(.50f,.72f,hue));float in=(.35f+.9f*h3(ia,ib,id+9))*(1-far)+far*.75f;float dt=1;if(aw<.25f){float cu=n2(a*5,b*5);dt=.45f+.75f*fb+.25f*cu;if(h3(ia,ib,id+4)>.72f)dt*=fa<.5f?.35f:1;}
 c=add(c,mul(wc,mk*lit*in*dt*1.05f*(1-.93f*D)));float gl=cl(P[10]*.8f+.1f)*ss(0,.6f,lf+.2f);c=add(c,mul(had(add(al,v(.03f,.03f,.03f)),v(1.9f,1.05f,.48f)),expf(-p.y*3.2f)*1.2f*gl*(1-D)));if(p.y<.10f&&p.y>.012f){float sx=u/.16f;int q=floorf(sx);float r=h3(id,q,55);V sc=r<.35f?v(1.6f,.35f,.8f):r<.6f?v(.35f,1.1f,1.7f):v(1.9f,1.2f,.55f);c=add(c,mul(sc,ss(.03f,.12f,fr(sx))*ss(.97f,.88f,fr(sx))*.95f*lf*(1-.93f*D)*(.6f+.6f*n2(u*70,p.y*70))));}
 return c;}
I V cars(float X,float Z,float t,int seed,float len){V c=v(0,0,0);for(int s=0;s<2;s++)for(int l=0;l<2;l++){float off=(s?1:-1)*(.026f+.040f*l);float dx=X-off;if(fabsf(dx)>.035f)continue;float q=(Z+(s?1:-1)*t*(.85f+.25f*l)*-1+seed*3.7f)/.42f;int i=floorf(q);if(h3(i,seed*2+s,l+5)<.30f)continue;float f=q-i-.5f;float tw=gs(fabsf(dx)-.0085f,.0052f);float b=gs(f*.42f,.012f)+.55f*len*ss(.5f,0.f,s?-f+.0f:f)*(s?(f<0):(f>0));c=add(c,mul(s?v(2.6f,.20f,.10f):v(2.4f,2.1f,1.6f),tw*b*1.6f));}return c;}
BEGIN(city)
 V O=v(P[0],P[1],P[2]),d=cam(x,y,P[3],P[4],P[5]);V S=norm(v(sinf(P[11])*cosf(P[12]),sinf(P[12]),cosf(P[11])*cosf(P[12])));float D=P[8],pxl=2*P[5]/W;Hit h;float T=1e9f;V fogc=add(mul(v(.80f,.42f,.19f),P[10]*.42f*(1-D)),add(mul(v(.012f,.018f,.036f),1-D),mul(v(.78f,.76f,.74f),D*.85f)));
 if(trc(O,d,95,&h)){T=h.T;c=cshade(O,d,&h,P,t,S,pxl);}
 else if(d.y<-.002f){T=-O.y/d.y;V p=add(O,mul(d,T));float X=p.x-floorf(p.x+.5f),Z=p.z-floorf(p.z+.5f);int ix=floorf(p.x+.5f),iz=floorf(p.z+.5f);float n=fb2(p.x*14,p.z*14,4);float lf=litf((int)floorf(p.x),(int)floorf(p.z),P);float ns=1-D;
  V al=mix(v(.035f,.037f,.042f),v(.075f,.075f,.080f),n);int onx=fabsf(X)<.105f,onz=fabsf(Z)<.105f;if(!onx&&!onz)al=mul(v(.15f,.145f,.14f),.8f+.4f*n);else{float ln=onx?X:Z,lz=onx?p.z:p.x;if(!(onx&&onz)){float dash=gs(ln,.0028f)+(gs(fabsf(ln)-.052f,.002f))*(fr(lz*9)<.5f);al=mix(al,v(.55f,.50f,.38f),cl(dash)*.6f*ss(9,2,T));float zc=onx?fabsf(Z):fabsf(X);if(zc<.145f&&zc>.112f&&fr(ln*42)<.55f)al=mix(al,v(.55f,.55f,.55f),.55f*ss(8,2,T));}}
  float sh=1;if(D>0){Hit q;if(trc(v(p.x,.004f,p.z),S,14,&q))sh=0;}c=had(al,add(mul(v(.45f,.55f,.72f),D*.62f),mul(v(2.3f,1.9f,1.4f),D*sh*S.y)));c=add(c,mul(al,.03f));
  float lp1=0;{float zz=(fr(p.z*2)-.5f)/2,xx=(fr(p.x*2)-.5f)/2;if(onx||fabsf(X)<.14f)lp1+=gs(fabsf(X)-.10f,.07f)*gs(zz,.10f);if(onz||fabsf(Z)<.14f)lp1+=gs(fabsf(Z)-.10f,.07f)*gs(xx,.10f);}c=add(c,mul(had(add(al,v(.02f,.02f,.02f)),v(7.5f,4.1f,1.8f)),lp1*lf*ns));
  float ex=mn(1,.35f+.0f);if(onx)c=add(c,mul(cars(X,p.z,t,ix+9,ex),(ns*.9f+.10f)*cl(lf*1.6f)));if(onz&&!onx)c=add(c,mul(cars(Z,p.x,t,iz+31,ex),(ns*.9f+.10f)*cl(lf*1.6f)));
  if(P[15]>0){V R=norm(v(d.x+(n-.47f)*.10f,-d.y+.01f,d.z+(n2(p.x*40,p.z*40)-.5f)*.05f));Hit q;V rc=trc(v(p.x,.003f,p.z),R,28,&q)?cshade(v(p.x,.003f,p.z),R,&q,P,t,S,pxl*5):csky(R,P,t,S);float fre=.08f+.75f*powf(1-cl(-d.y),4);c=add(c,mul(rc,fre*P[15]*(.4f+.9f*ss(.35f,.6f,fb2(p.x*3,p.z*3,3)))));}}
 else{c=csky(d,P,t,S);T=1e9f;}
 if(T<1e8f){float fg=1-expf(-powf(T*.034f,1.25f));c=mix(c,fogc,fg*(.92f));}
END
// LANTERNS over water: P=camy,pitch,rise,goldwave,zoom
static float LP[73][5];static int Li=0;
static void lini(){if(Li)return;for(int k=0;k<73;k++){float a=k*2.399963f,r=sqrtf(k+.8f)*.62f;LP[k][0]=r*cosf(a)*1.05f;LP[k][2]=8.6f+r*sinf(a)*1.0f;LP[k][1]=.40f+4.6f*powf(h3(k,3,1),1.2f);LP[k][3]=h3(k,4,1);LP[k][4]=k%3==1?1:0;}Li=1;}
void lantinit(){lini();}
I V lanterns(V O,V d,float t,const float*P,float soft){V c=v(0,0,0);for(int k=0;k<73;k++){float ph=LP[k][3]*6.28f;V L=v(LP[k][0]+.06f*sinf(t*.5f+ph),LP[k][1]+P[2]*(.5f+LP[k][3])+.05f*sinf(t*.8f+ph*2),LP[k][2]);V r=add(L,mul(O,-1));float z=dot(r,d);if(z<.2f)continue;V q=add(r,mul(d,-z));float d2=q.x*q.x+q.y*q.y+q.z*q.z;if(d2>1.3f)continue;float qy=q.y/mx(sqrtf(1-d.y*d.y),.3f),qx=(q.x*d.z-q.z*d.x);
   float on=LP[k][4]>0?ss(0,.6f,P[3]*8-LP[k][3]*5.0f-.3f):1;float R=.15f;float w=.86f-.084f*mx(-1.5f,mn(1.5f,qy/R));float bx=fabsf(qx)/(R*w),by=fabsf(qy)/(R*1.30f);float s=d2>.2f?99:powf(bx+1e-4f,3.2f)+powf(by+1e-4f,3.6f);
   V hot=LP[k][4]>0?v(2.9f,1.65f,.42f):v(.40f,.66f,1.30f);V dim=v(.030f,.045f,.085f);float fl=.88f+.12f*sinf(t*7+ph*5)*sinf(t*3.1f+ph);V em=mix(dim,mul(hot,fl),on);
   float bd=ss(1.0f+soft,1.0f-soft-.10f,s);float in=.42f+1.0f*expf(-((qy+.05f)*(qy+.05f)+qx*qx)/(R*R*.55f));float rib=.86f+.14f*cosf(qx/R*11);c=mix(c,mul(em,in*rib),bd);c=add(c,mul(em,(on*.95f+.05f)*(.0036f/(d2+.016f))*(1-bd*.8f)*expf(-d2*.8f)*ss(1.3f,.7f,d2)));}return c;}
BEGIN(lant)
 V O=v(.0f,P[0],0),d=cam(x,y,0,P[1],P[4]);
 #define LBG(dd) add(mix(v(.030f,.050f,.115f),v(.006f,.010f,.034f),powf(cl((dd).y*1.6f),.5f)),mul(stars((dd).x*1.5f+2.3f,(dd).y*1.5f,.45f),.75f*ss(.02f,.3f,(dd).y)))
 if(d.y>=-.004f){c=LBG(d);float hl=fb2(d.x*5+3,1,5)*.13f;if(d.y<hl)c=mix(v(.004f,.006f,.014f),v(.03f,.04f,.08f),.4f*ss(hl,0,d.y));V l=lanterns(O,d,t,P,.05f);c=add(c,l);}
 else{float T=-O.y/d.y;V p=add(O,mul(d,T));float am=.055f/(1+T*.05f);float a0=fb2(p.x*3.2f+t*.3f,p.z*3.2f-t*.22f,4),a1=fb2(p.x*3.2f+t*.3f+.08f,p.z*3.2f-t*.22f,4),a2=fb2(p.x*3.2f+t*.3f,p.z*3.2f-t*.22f+.08f,4);V N=norm(v((a0-a1)*am*22,1,(a0-a2)*am*22));V R=norm(add(d,mul(N,-2*dot(d,N))));R.y=fabsf(R.y);V bg=LBG(R);V l=lanterns(p,R,t,P,.35f);float fre=.10f+.90f*powf(1-cl(-dot(d,N)),3.2f);c=mul(add(bg,l),fre*.85f);c=add(c,v(.002f,.005f,.012f));}
 c=add(c,mul(v(.10f,.07f,.05f),gs(d.y,.05f)*(.4f+P[3]*.8f)));
END
// BODY as heat: P=yaw,burn,zoom,cy,stride
I float body(V p,float t,float st){float w=sinf(t*3.0f)*st,w2=cosf(t*3.0f)*st;p.y-=.02f*fabsf(w);float d=1e9f;
 float hd=len3(p.x/.092f,(p.y-.80f)/.122f,(p.z-.012f)/.108f)-1;d=hd*.092f;d=smin(d,caps(p,v(0,.62f,-.01f),v(0,.74f,0),.052f,.048f),.03f);
 V q=p;q.z*=1.35f;d=smin(d,caps(q,v(0,.30f,0),v(0,.50f,0),.128f,.150f),.06f);d=smin(d,caps(q,v(-.135f,.555f,0),v(.135f,.555f,0),.062f,.062f),.06f);d=smin(d,caps(q,v(0,.08f,0),v(0,.20f,0),.130f,.112f),.06f);d=smin(d,caps(q,v(-.05f,.05f,0),v(.05f,.05f,0),.115f,.115f),.05f);
 for(int s=-1;s<2;s+=2){float a=w*s,b=mx(0,w2*s);V hp=v(s*.085f,.0f,0),kn=v(s*.095f,-.40f+.03f*fabsf(a),.42f*a*.55f+.06f*b),an=v(s*.095f,-.80f+.07f*b+.03f*fabsf(a),kn.z+(.10f*a)-.24f*b);d=smin(d,caps(p,hp,kn,.092f,.058f),.045f);d=smin(d,caps(p,kn,add(kn,mul(add(an,mul(kn,-1)),.35f)),.056f,.058f),.02f);d=smin(d,caps(p,kn,an,.056f,.034f),.02f);d=smin(d,caps(p,add(an,v(0,-.035f,-.03f)),add(an,v(s*.018f,-.050f,.135f)),.036f,.028f),.02f);
  V sh=v(s*.195f,.545f,0),el=v(s*.255f,.27f,-.22f*a*.6f-.02f),wr=v(s*.262f,.045f,el.z-.16f*a+.09f);d=smin(d,caps(p,sh,el,.056f,.042f),.035f);d=smin(d,caps(p,el,wr,.042f,.027f),.02f);d=smin(d,caps(p,wr,add(wr,v(-s*.005f,-.105f,.025f)),.029f,.020f),.015f);}
 return d;}
I V heat(float k){return v(ss(.12f,.62f,k)*1.25f+k*k*k*1.2f,ss(.38f,1.05f,k)*1.05f+k*k*k*.35f,ss(.0f,.25f,k)*.30f*(1-ss(.35f,.6f,k))+ss(.92f,1.35f,k)*.9f);}
BEGIN(bodyS)
 float X=x/P[2],Y=(y-P[3])/P[2];float ca=cosf(P[0]),sa=sinf(P[0]);
 {float g=fb2(X*1.5f,Y*1.5f-t*.35f,5);c=mul(mix(v(.004f,.007f,.020f),v(.016f,.026f,.062f),g),1+.7f*gs(X,1));float fl=ss(-.86f,-.90f,Y);c=add(c,mul(v(.30f,.10f,.03f),fl*P[1]*gs(X,.45f)*gs(Y+.93f,.12f)*.8f));}
 float md=1e9f,ac=0,tr=1;V em=v(0,0,0);if(fabsf(X)<.62f&&Y>-.98f&&Y<1.05f){float z=-.55f;for(int s=0;s<70&&z<.55f;s++){V p=v(X*ca+z*sa,Y,z*ca-X*sa);float dd=body(p,t,P[4]);md=mn(md,dd);if(dd<0){float de=-dd;float n=fbm(v(p.x*9,p.y*9-t*1.7f,p.z*9),4);float core=gs(len3(p.x-.02f,(p.y-.42f)*.8f,p.z),.17f)+.9f*gs(len3(p.x,p.y-.83f,p.z),.10f)+.55f*gs(len3(p.x,(p.y-.15f)*.8f,p.z),.16f);float hb=.85f+.15f*powf(cl(sinf(t*7.2f)),6);float k=.16f+P[1]*(.16f+.62f*core*hb)+de*1.6f*P[1]+(n-.46f)*1.25f*(.35f+P[1]);float st=.022f;float a=1-expf(-st*(7+30*P[1]*core));em=add(em,mul(heat(k),tr*a*1.25f));tr*=1-a;ac+=st;z+=st;}else z+=mx(dd*.8f,.012f);}}
 c=mul(c,tr);c=add(c,em);float rm=expf(-mx(md,0)*42);c=add(c,mul(mix(v(.10f,.35f,.95f),v(1.6f,.50f,.10f),P[1]),rm*(ac>0?.10f:.55f)));
 {float up=cl((Y+.6f)/1.6f);float wx=X+.10f*(fb2(Y*2-t*1.3f,3,3)-.47f)*(1+up);float n=fb2(wx*5,Y*2.6f-t*2.2f,5);float n2_=fb2(wx*13,Y*6-t*3.6f,3);float pl=ss(.40f,.74f,n+.2f*(n2_-.4f))*gs(wx,.26f+.18f*up)*ss(-.8f,.2f,Y)*ss(1.75f,.7f,Y);c=add(c,mul(v(1.15f,.32f,.06f),pl*P[1]*(ac>0?.05f:.42f)));
 for(int l=0;l<3;l++){float S=9+l*6,xx=X*S+sinf(t*.9f+l*2+Y*3)*.5f,yy=Y*S-t*(2.4f+l);int a=floorf(xx),b=floorf(yy);if(h3(a,b,l+40)<.95f)continue;float dx=xx-a-.5f,dy=yy-b-.5f;c=add(c,mul(v(2.6f,.95f,.22f),expf(-(dx*dx+dy*dy)*170)*P[1]*gs(X,.45f)*1.1f));}}
END
// WHEAT at night under harvest lights: P=camx,sway,light x,light power,drive
BEGIN(wheat)
 float hy=.16f;c=mix(v(.050f,.042f,.050f),v(.006f,.010f,.028f),powf(cl((y-hy)*.8f),.55f));c=add(c,mul(stars(x*.9f+.7f,y*.9f+2,.5f),.55f*ss(.3f,1.1f,y)));
 // far machines with floodlights
 float LX[4]={P[2],P[2]-1.05f,P[2]+.92f,P[2]-.52f},LZ[4]={1.f,.50f,.40f,.26f};
 for(int k=0;k<4;k++){float s=LZ[k],ly=hy+.02f+.16f*s;for(int q=-1;q<2;q++){float dx=x-LX[k]-q*.085f*s,dy=y-ly-.02f*s*(q==0);float r2=dx*dx+dy*dy;c=add(c,mul(v(1.5f,1.25f,.85f),P[3]*s*(.0011f*s/(r2+.00012f*s)+.045f*expf(-r2*11/s))));c=add(c,mul(v(1.2f,.9f,.6f),P[3]*.05f*s*expf(-fabsf(dy)*60)*expf(-fabsf(dx)*2.2f)));}float bx=fabsf(x-LX[k])/(.17f*s),by=(y-hy+.02f)/(.17f*s);if(bx<1&&by>0&&by<.80f)c=mix(c,v(.006f,.006f,.007f),.92f);if(bx<.45f&&by>.8f&&by<1.25f)c=mix(c,v(.008f,.008f,.010f),.9f);
  float du=fb2((x-LX[k])*3+k*5,y*4-t*.4f,5);c=add(c,mul(v(.95f,.62f,.34f),P[3]*s*.28f*ss(.35f,.8f,du)*gs(x-LX[k],.5f*s+.1f)*gs(y-hy-.08f,.30f*s)));}
 for(int L=0;L<34;L++){float f=L/33.f;float z=9.5f*powf(.066f,f);float sc=1/z;float gy=hy-1.12f*sc+.012f*(fb2(L*3.1f,1,2)-.5f);float hh=.46f*sc;if(y>gy+hh*1.5f)continue;
  float X=(x+P[0]*sc*.6f)*z+L*13.7f;float cell=.050f;V lc=v(0,0,0);float al=0;
  float body_=ss(gy+hh*(.62f+.22f*fb2(X*3,L,3)),gy+hh*.35f,y);float near=ss(.30f,.0f,z-.65f);
  float lx=0;for(int k=0;k<4;k++){float dx=x-LX[k];lx+=LZ[k]*expf(-dx*dx*1.3f/(LZ[k]+.15f));}lx=P[3]*(lx*(.35f+.65f*ss(1.2f,6,z))+.10f);
  V dk=mul(v(.085f,.050f,.018f),.25f+1.1f*lx);dk=mul(dk,.35f+.8f*fb2(X*26,y*z*6,3));lc=dk;al=body_;
  for(int o=-3;o<=3;o++){int i=floorf(X/cell)+o;float r1=h3(i,L,3),r2=h3(i,L,4),r3=h3(i,L,5);float x0=(i+.5f+.8f*(r1-.5f))*cell;float H=hh*(.78f+.42f*r2);float s=(y-gy)/H;if(s<0||s>1.32f)continue;float sw=(.045f*sinf(t*1.7f+X*1.1f+L*.4f)+.030f*sinf(t*3.1f+i))*P[1]+.05f*(r3-.5f);float xc=x0+sw*s*s;float dx=X-xc-.0f;float w;int ear=s>.74f;if(!ear)w=.0032f;else{float e=(s-.74f)/.30f;w=e<1?.0135f*sinf(3.1416f*powf(e,.7f)*.93f+.12f)*(.74f+.26f*fabsf(sinf(e*26))):0;}
   float pxz=1.4f*z/W*2;float a=ss(w+pxz,w-pxz*.4f,fabsf(dx));
   if(ear&&s>.80f){float e=(s-.80f)/.5f;float aw=fabsf(fabsf(dx)-.016f*e-.002f);float a2=ss(.0012f+pxz,.0f,aw)*.55f*ss(1,.4f,e);a=mx(a,a2);}
   if(a>.01f){V col=ear?v(1.05f,.66f,.22f):v(.62f,.44f,.17f);float tl=lx*(ear?1.25f:.70f)*(.45f+.75f*s);float ed=ear?.55f+.75f*ss(.0f,w,fabsf(dx)):.8f;V cc=mul(col,tl*ed*(.75f+.5f*r3)+.015f);lc=mix(lc,cc,a);al=mx(al,a);}}
  float fg=ss(1.2f,8,z);lc=add(mul(lc,1-fg*.45f),mul(v(.36f,.22f,.11f),fg*.34f*lx));c=mix(c,lc,al);}
 for(int l=0;l<3;l++){float S=7+l*5,xx=x*S+t*.7f+sinf(t+l)*.5f,yy=y*S-t*.35f*(l+1);int a=floorf(xx),b=floorf(yy);if(h3(a,b,l+22)<.93f)continue;float dx=xx-a-.5f,dy=yy-b-.5f;c=add(c,mul(v(1.3f,.9f,.5f),expf(-(dx*dx+dy*dy)*120)*.35f*P[3]*gs(x-P[2],.8f)));}
END
// BEDROOM: empty bed: P=camx,camy,camz,yaw,pitch,fov,moon,glow
I float rbox(V p,V b,float r){float x=fabsf(p.x)-b.x+r,y=fabsf(p.y)-b.y+r,z=fabsf(p.z)-b.z+r;return len3(mx(x,0),mx(y,0),mx(z,0))+mn(mx(x,mx(y,z)),0)-r;}
I float room(V p,int*m){float d=p.y;*m=0;float w=2.6f-p.z;if(w<d){d=w;*m=1;}w=p.x+2.1f;if(w<d){d=w;*m=1;}w=2.3f-p.x;if(w<d){d=w;*m=1;}
 V q=v(p.x+.05f,p.y-.40f,p.z-1.25f);float fo=0;if(fabsf(q.x)<1.35f&&fabsf(q.z)<.9f&&fabsf(q.y)<.45f)fo=.060f*(fb2(q.x*1.7f+1,q.z*2.2f+q.y*1.6f,3)-.47f);
 float e=rbox(v(q.x-.18f,q.y-.02f,q.z),v(.98f,.20f,.70f),.12f)-fo;if(e<d){d=e;*m=2;}e=rbox(v(q.x,q.y+.20f,q.z),v(1.12f,.12f,.66f),.03f);if(e<d){d=e;*m=3;}e=rbox(v(q.x+1.20f,q.y-.18f,q.z),v(.06f,.62f,.74f),.04f);if(e<d){d=e;*m=3;}
 for(int s=-1;s<2;s+=2){V r=v(q.x+.90f,q.y-.27f,q.z+s*.34f);float c_=cosf(.35f),s_=sinf(.35f);V u=v(r.x*c_-r.y*s_,r.x*s_+r.y*c_,r.z);e=(len3(powf(fabsf(u.x)/.23f,1.5f),powf(fabsf(u.y)/.12f,1.0f),powf(fabsf(u.z)/.31f,1.6f))-1)*.10f-.012f*(fb2(u.x*7,u.z*7,3)-.47f);if(e<d){d=e;*m=4;}}
 e=rbox(v(p.x-1.62f,p.y-.27f,p.z-1.9f),v(.24f,.27f,.24f),.02f);if(e<d){d=e;*m=3;}return d;}
I float winm(float X,float Y,float s){float a=ss(1.25f+s,1.25f-s,fabsf(X))*ss(.95f+s,.95f-s,fabsf(Y-1.75f));a*=1-ss(.035f+s,.035f-s*.5f,fabsf(fabsf(X)-.42f))*(s<.03f?1:.5f);a*=1-ss(.03f+s,.03f-s*.5f,fabsf(Y-1.95f))*(s<.03f?1:.5f);return a;}
BEGIN(bed)
 V O=v(P[0],P[1],P[2]),d=cam(x,y,P[3],P[4],P[5]);V L=norm(v(-.06f,.62f,1));V MC=mul(v(.62f,.86f,1.45f),P[6]);float T=.05f;int m=0,hit=0;for(int s=0;s<100;s++){V p=add(O,mul(d,T));float e=room(p,&m);if(e<.0012f*T){hit=1;break;}T+=e*.72f;if(T>12)break;}
 V p=add(O,mul(d,T));
 if(hit){V n0;{float e=.003f;int q;float a=room(p,&q);n0=norm(v(room(v(p.x+e,p.y,p.z),&q)-a,room(v(p.x,p.y+e,p.z),&q)-a,room(v(p.x,p.y,p.z+e),&q)-a));}
  float wm=m==1&&p.z>2.5f?winm(p.x,p.y,.006f):0;
  V al=m==0?mul(v(.16f,.095f,.060f),.55f+.8f*fb2(p.x*1.6f+7*floorf(p.z*6),p.z*34,3)):m==1?v(.17f,.19f,.24f):m==2?v(.66f,.68f,.76f):m==3?mul(v(.15f,.085f,.050f),.7f+.6f*fb2(p.x*3,p.y*22,3)):v(.80f,.81f,.86f);if(m==0&&fr(p.z*6)<.035f)al=mul(al,.3f);
  float k=(2.6f-p.z)/L.z;float wx=p.x+L.x*k,wy=p.y+L.y*k;float lit=k>0?winm(wx,wy,.012f+.02f*k):0;if(lit>.01f&&dot(n0,L)>0&&!(m==1&&p.z>2.5f)){float st=.03f;for(int s=0;s<26;s++){int q;float e=room(add(add(p,mul(n0,.01f)),mul(L,st)),&q);lit=mn(lit,mx(0,14*e/st));if(e<.001f||st>k*.93f)break;st+=mx(e,.02f);}}
  float ao=0;{for(int s=1;s<5;s++){int q;float e=.07f*s;ao+=(e-room(add(p,mul(n0,e)),&q))/s;}ao=cl(1-ao*1.7f);}
  float sky_=cl(.35f+.5f*n0.z*-1*0+.35f*n0.y)*(.25f+1.1f*expf(-len3(p.x,p.y-1.7f,p.z-2.6f)*.75f));V am=add(mul(v(.050f,.075f,.14f),sky_*P[6]*3.6f),mul(v(.10f,.055f,.03f),P[7]*.5f*sky_));c=had(al,add(mul(MC,cl(dot(n0,L))*lit*1.7f),mul(am,ao)));
  {V hv=norm(add(L,mul(d,-1)));c=add(c,mul(MC,lit*powf(cl(dot(n0,hv)),m==0?40:12)*(m==0?.30f:.03f)));}
  if(m==1&&p.z>2.5f){float ft=ss(1.33f,1.32f,fabsf(p.x))*ss(1.04f,1.03f,fabsf(p.y-1.75f));V fc=mul(v(.10f,.12f,.17f),.35f);c=mix(c,fc,ft);
   if(wm>0){float X=p.x*1.0f+P[0]*-.15f,Y=p.y-.8f;V sk=mix(v(.30f,.24f,.28f),v(.035f,.055f,.13f),cl(Y*.62f));sk=add(sk,mul(stars(X*.7f,Y*.7f+3,.3f),.4f));float mx_=X-.42f,my=Y-1.36f,mr=sqrtf(mx_*mx_+my*my)/.17f;sk=add(sk,mul(v(1.9f,2.0f,2.2f),ss(1.03f,.95f,mr)*(.55f+.7f*fb2(X*9,Y*9,5))*P[6]));sk=add(sk,mul(v(.35f,.5f,.8f),expf(-mr*.9f)*.45f*P[6]));
    for(int l=0;l<2;l++){float sx=X*(7-2*l)+20+l*7;int i=floorf(sx);float f=sx-i;float h=.10f+(.62f-.18f*l)*h3(i,l,6)*(.4f+.6f*h3(i,l,7));if(Y<h&&f>.03f){float a=f*7,b=Y*(24-5*l);int ia=floorf(a),ib=floorf(b);float o_=h3(i*9+ia,ib,l+3)<.80f*P[7]+.0f&&a-ia>.2f&&a-ia<.85f&&b-ib>.25f&&b-ib<.85f;sk=add(v(.012f,.016f,.030f),mul(mix(v(1.4f,.8f,.34f),v(.7f,.95f,1.3f),ss(.55f,.8f,h3(i,l,8))),o_*(.35f+.6f*h3(ia,ib,i))*(.5f+.4f*l)));}}
    c=mix(c,sk,wm);}}}
 // light shafts
 {float a=0;float mxT=mn(T,6);for(int s=0;s<26;s++){float q=mxT*(s+h3(i,j,3))/26;V r=add(O,mul(d,q));float k=(2.6f-r.z)/L.z;if(k>0)a+=winm(r.x+L.x*k,r.y+L.y*k,.03f+.02f*k)*(.55f+.9f*n3(r.x*2.2f+t*.1f,r.y*2.2f,r.z*2.2f));}c=add(c,mul(MC,a/26*.17f));}
END
// DREAM: P=camx,camy,camz,yaw,pitch,fov,life(1..0),whaleT,doorOpen
I float whale(V p,float t){float s=cl((p.x+1.5f)/2.6f);p.y-=.16f*sinf(t*1.1f+p.x*1.6f)*(1-s)*(1-s)*1.6f;float R=.40f*powf(s,.95f)*powf(1.0001f-s,.36f)*1.62f+.018f;float cx=mx(-1.5f,mn(1.1f,p.x));float yy=p.y+.04f*s;float d=len3(p.x-cx,yy*(yy<0?1.06f:1.18f),p.z)-R;d*=.62f;
 float az=fabsf(p.z);V f=v(p.x+1.55f+az*.42f,p.y,az-.24f);d=smin(d,(len3(f.x/.15f,f.y/.030f,f.z/.36f)-1)*.03f,.05f);V g=v(p.x-.42f+(az-.3f)*.75f,p.y+.20f+(az-.3f)*.45f,az-.52f);d=smin(d,(len3(g.x/.12f,g.y/.035f,g.z/.34f)-1)*.035f,.04f);V h=v(p.x+.55f,p.y-.20f,p.z);d=smin(d,(len3(h.x/.13f,h.y/.07f,h.z/.025f)-1)*.03f,.05f);return d;}
I float cldh(float x,float z,float t,int o){return 1.55f*fb2(x*.42f+t*.03f,z*.42f+5,o)-.72f+.42f*fb2(x*1.5f-t*.05f,z*1.5f,o>3?3:2);}
#define DW(tt) v(.35f-(tt)*.40f,3.42f+.10f*sinf((tt)*.8f),6.4f)
BEGIN(dream)
 V O=v(P[0],P[1],P[2]),d=cam(x,y,P[3],P[4],P[5]);float lf=P[6];V Mn=norm(v(-.16f,.36f,1));V MU=norm(v(1,0,.16f)),MW=v(Mn.y*MU.z-Mn.z*MU.y,Mn.z*MU.x-Mn.x*MU.z,Mn.x*MU.y-Mn.y*MU.x);
 #define DSKY(q) add(mix(mix(v(.80f,.30f,.36f),v(.22f,.09f,.36f),cl((q).y*3.2f)),v(.016f,.024f,.11f),powf(cl((q).y*1.25f),.75f)),mul(v(1.0f,.55f,.60f),powf(cl(dot(q,Mn)),18)*.20f))
 c=DSKY(d);c=add(c,mul(stars(d.x*1.3f+1,d.y*1.3f,.5f),.8f*ss(.12f,.5f,d.y)));
 {float a=dot(d,MU)/.25f,b=dot(d,MW)/.25f,r=a*a+b*b;if(r<1){float z=sqrtf(1-r);float n=fb2(a*2.2f+4,b*2.2f,6),cr=fb2(a*8,b*8,4);V m=mul(v(1.15f,.95f,.86f),(.30f+.75f*ss(.32f,.6f,n)+.28f*cr)*(.72f+.35f*z));c=mix(c,m,cl((1-sqrtf(r))*40));}else c=add(c,mul(v(1.0f,.55f,.58f),.17f*expf(-(sqrtf(r)-1)*2.6f)));}
 float T=.1f;V ca=v(0,0,0);float tr=1;float Dst=1e9f;V sc=v(0,0,0);int sol=0;
 // solids: stairs + door
 {for(int k=0;k<13;k++){float sx=-1.35f+k*.17f+.02f*sinf(k*2.f),sy=.30f+k*.115f+.02f*sinf(t*1.1f+k),sz=3.2f+k*.17f;V lo=v(sx-.30f,sy-.028f,sz-.10f),hi=v(sx+.30f,sy+.028f,sz+.10f);float t0=-1e9f,t1=1e9f;int ax=0;float*o_=&O.x,*dd=&d.x,*l_=&lo.x,*h_=&hi.x;for(int q=0;q<3;q++){float iv=1/(fabsf(dd[q])<1e-6f?1e-6f:dd[q]);float a=(l_[q]-o_[q])*iv,b=(h_[q]-o_[q])*iv;if(a>b){float w=a;a=b;b=w;}if(a>t0){t0=a;ax=q;}t1=mn(t1,b);}
   if(t0<t1&&t0>0&&t0<Dst){Dst=t0;sol=1;V p=add(O,mul(d,t0));float n=fb2(p.x*8,p.z*8+k,4);sc=mul(ax==1?(d.y<0?v(1.0f,.74f,.80f):v(.13f,.09f,.20f)):ax==2?v(.20f,.13f,.27f):v(.30f,.2f,.36f),.55f+.6f*n);float g=len3(p.x-.95f,p.y-2.2f,p.z-5.6f);sc=add(sc,mul(v(1.8f,1.0f,.35f),.32f*P[8]*expf(-g*1.0f)));}}
  float tz=(5.6f-O.z)/d.z;if(tz>0&&tz<Dst){float X=O.x+d.x*tz-.95f,Y=O.y+d.y*tz-1.86f;if(fabsf(X)<.44f&&Y>-.02f&&Y<1.42f){int fr_=fabsf(X)>.36f||Y>1.34f;if(fr_){Dst=tz;sol=1;sc=mul(v(.16f,.085f,.10f),.8f+.6f*fb2(X*20,Y*4,3));if(fabsf(X)<.385f||Y<1.36f)sc=add(sc,mul(v(2,1.2f,.4f),.35f*P[8]));}else if(X<-.36f+.72f*P[8]){Dst=tz;sol=1;float q=(X+.36f)/.72f;sc=mul(mix(v(3.4f,2.3f,1.0f),v(2.4f,1.2f,.35f),cl(Y*.5f+q*.2f)),lf);}else{Dst=tz;sol=1;sc=v(.11f,.06f,.10f);}}}}
 // whale
 {V C=DW(P[7]);V r=add(C,mul(O,-1));float z=dot(r,d);V q=add(r,mul(d,-z));if(z>0&&dot(q,q)<3.4f){float s=mx(.1f,z-2.0f);for(int k=0;k<60;k++){V p=add(O,mul(d,s));p=add(p,mul(C,-1));p.x=-p.x;float th=.35f;V u=v(p.x*cosf(th)-p.z*sinf(th),p.y,p.x*sinf(th)+p.z*cosf(th));u=mul(u,1/1.15f);float e=whale(u,t)*1.15f;if(e<.004f){if(s<Dst){Dst=s;sol=1;float h=.012f,a=whale(u,t);V N=norm(v(whale(v(u.x+h,u.y,u.z),t)-a,whale(v(u.x,u.y+h,u.z),t)-a,whale(v(u.x,u.y,u.z+h),t)-a));V vv=v(-N.x,N.y,N.z);float bl=ss(.02f,-.16f,u.y+.05f*u.x);V al=mix(v(.07f,.085f,.17f),v(.52f,.46f,.56f),bl*(.6f+.4f*ss(.3f,.7f,fabsf(sinf(u.z*60)))));float up=cl(.5f+.5f*N.y);sc=had(al,add(mul(v(1.0f,.62f,.78f),.35f+.75f*up),mul(v(1.5f,.95f,.95f),cl(dot(vv,Mn))*1.6f)));float rim=powf(1-cl(-(N.x*-d.x+N.y*d.y+N.z*d.z)),3);sc=add(sc,mul(v(1.25f,.68f,.78f),rim*.60f));float ey=len3(u.x-.78f,u.y+.02f,1);(void)ey;}break;}s+=e;if(s>z+2.6f)break;}}}
 // clouds
 if(d.y<.12f){for(int s=0;s<80&&tr>.02f;s++){V p=add(O,mul(d,T));if(T>Dst||T>42)break;if(p.y>1.45f&&d.y>=0)break;float h=cldh(p.x,p.z,t,4);float e=h-p.y;if(e>-.16f){float n=fb2(p.x*3.6f+t*.08f,p.z*3.6f+p.y*3.4f,4);float de=cl((e+.10f+(n-.47f)*.62f)*3.2f);if(de>0){float st=.05f+.020f*T;float li=cl((h-cldh(p.x+Mn.x*.35f,p.z+.35f,t,3))*1.5f+.45f+(n-.45f)*.8f)*cl(1-e*1.0f);V cc=mix(v(.085f,.050f,.19f),v(1.05f,.56f,.58f),li*li);float g=len3(p.x-.95f,p.y-1.9f,p.z-5.5f);cc=add(cc,mul(v(1.9f,1.0f,.35f),.42f*P[8]*expf(-g*1.1f)));float fg=1-expf(-T*.045f);cc=mix(cc,v(.62f,.25f,.36f),fg*.8f);float a=1-expf(-de*st*9);ca=add(ca,mul(cc,a*tr));tr*=1-a;}T+=.05f+.020f*T;}else T+=mx(-e*.55f,.05f+.012f*T);}}
 if(sol)c=sc;if(d.y<.02f&&!sol)c=mix(c,v(.62f,.25f,.36f),.8f);c=add(ca,mul(c,tr));
 for(int l=0;l<3;l++){float S=6+l*4,xx=x*S+sinf(t*.5f+l)*.6f,yy=y*S-t*.45f*(l+1);int a=floorf(xx),b=floorf(yy);if(h3(a,b,l+52)<.95f)continue;float dx=xx-a-.5f,dy=yy-b-.5f;c=add(c,mul(v(1.6f,1.0f,.7f),expf(-(dx*dx+dy*dy)*150)*.7f*(.5f+.5f*sinf(t*2+a))));}
 if(lf<1){float n=fbm(v(x*2.4f,y*2.4f+(1-lf)*1.2f,3),6);float e=n*1.05f+.13f-(1-lf)*1.05f;float k=ss(0,.05f,e);float ed=expf(-fabsf(e-.02f)*34)*(lf<.98f);float gy=(c.x+c.y+c.z)/3;c=mix(c,mul(v(.75f,.85f,1.1f),gy),cl((1-lf)*1.2f));c=mul(c,k);c=add(c,mul(v(1.3f,.75f,1.1f),ed*.55f*lf));}
END
// JELLY: P=n swarm,hero scale,cx,cy,scroll,glow,depthlight,floor
I V jel(V c,float X,float Y,float t,float ph,V ti,float br,int hq,float px){float pu=.5f+.5f*sinf(ph);pu=pu*pu;float a=1-.17f*pu,b=.70f+.15f*pu;if(X*X>2.2f||Y>1.1f||Y<-4.2f)return c;
 float my=-.10f-.05f*pu;float dy=my-Y;
 if(dy>-.15f){int nt=hq?26:9;float g=0;for(int k=0;k<nt;k++){float an=6.2832f*(k+.35f*h3(k,1,2))/nt;float u=cosf(an)*a*.93f,dp=.55f+.45f*sinf(an);float L=1.7f+1.9f*h3(k,2,2);if(dy>L||dy<-.02f)continue;float xc=u*(1-.22f*ss(0,2.2f,dy))+(.075f*sinf(dy*3.4f-ph*1.0f+k*1.3f)+.05f*sinf(dy*7-ph+k))*powf(mx(dy,0),.8f);float w=(.0085f*(1-dy/L)+.0025f+px*.5f);float bead=hq?.7f+.5f*cl(sinf(dy*62+k)):1;g+=expf(-(X-xc)*(X-xc)/(w*w))*(1-dy/L)*dp*bead;}
  c=add(c,mul(mix(ti,v(1,1,1),.25f),mn(g,1.6f)*br*.50f));
  for(int k=0;k<5;k++){float L=2.0f+.5f*h3(k,3,3);if(dy>L||dy<-.1f)continue;float s=cl(dy/L);float xc=(k-2)*.105f*(1+.6f*s)+.12f*sinf(dy*2.1f-ph*.9f+k*2)*s;float fr_=fb2((X-xc)*9+k*7,dy*6-t*.25f,4)-.45f;float w=(.105f*(1-s*.8f))*(1+1.7f*fr_*ss(0,.3f,dy));float q=fabsf(X-xc)/mx(w,.004f);if(q<1.2f){float al=ss(1.1f,.55f,q)*(.55f*(1-s));float ed=gs(q-.86f,.20f);float rg=.6f+.6f*fabsf(sinf(dy*30+(X-xc)*40+k));c=mix(c,mul(add(mul(ti,.45f*rg),mul(v(1.25f,.72f,.80f),ed*.65f)),br),al*.85f);}}}
 float by=Y>my?b:b*3;float r2=X*X/(a*a)+(Y>0?Y*Y/(by*by):Y*Y*.45f);float sph=asinf(mx(-1,mn(1,X/a)));float mrg=my-.040f*fabsf(cosf(sph*8))+.055f*(X*X);
 if(r2<1&&Y>mrg){float z=sqrtf(1-r2);float rim=powf(1-z,2.4f);float ph2=atan2f(X/a,z+.02f);float ele=cl(Y/b);float can=powf(fabsf(cosf(ph2*8)),26)*ss(.95f,.35f,ele);float n=fb2(X*8+3,Y*8,4);V bc=mul(ti,.16f+.95f*rim+.22f*n*z);bc=add(bc,mul(v(1.2f,.95f,1.05f),can*.24f*(.4f+rim)));float sp=hq?ss(.63f,.72f,n2(ph2*22+7,ele*20)):0;bc=add(bc,mul(v(1.2f,.7f,.8f),sp*.14f*z));
  for(int k=0;k<4;k++){float gx=(k==0?-.30f:k==1?.30f:k==2?-.11f:.12f)*a,gy=(k<2?.20f:k==2?.10f:.31f)*b*1.35f;float qx=(X-gx)/.155f,qy=(Y-gy)/.092f;float q=sqrtf(qx*qx+qy*qy);bc=add(bc,mul(v(1.55f,.62f,.78f),gs(q-.8f,.22f)*.55f+.16f*ss(1,.3f,q)));}
  bc=add(bc,mul(v(1.5f,1.45f,1.5f),powf(cl(dot(norm(v(X/a,Y/b,z)),norm(v(-.35f,.85f,.42f)))),46)*.55f));float mb=gs(Y-mrg-.02f,.022f);bc=add(bc,mul(ti,mb*.8f));float al=cl(.42f+.55f*rim+.3f*mb);float ed=cl((1-r2)*22)*cl((Y-mrg)/(.012f+px));c=add(mul(c,1-al*ed),mul(bc,br*ed));}
 {float q=sqrtf(X*X+Y*Y*1.2f);c=add(c,mul(ti,br*.085f*expf(-q*1.5f)*ss(1.40f,.7f,fabsf(X))*ss(1.08f,.5f,Y)));}return c;}
BEGIN(jelly)
 float D=P[6];float yy=y+P[4];c=mix(v(.002f,.007f,.020f),v(.010f,.085f,.150f),ss(-1.9f,2.0f,yy));c=mul(c,D);
 {float a=(x-.25f)/(3.4f-y);float ry=n2(a*7+t*.10f+3,t*.12f)*.5f+n2(a*17-t*.13f,t*.17f+3)*.32f+n2(a*37,t*.2f)*.18f;c=add(c,mul(v(.10f,.42f,.52f),D*ss(.25f,.95f,ry)*ss(-1.3f,1.9f,y)*.50f));float ca=1-fabsf(fb2(x*4,y*9+t*.2f,3)*2-1);(void)ca;}
 if(P[7]>0){for(int l=0;l<3;l++){float h=-1.32f-.12f*l+.42f*(fb2(x*(1.2f+.3f*l)+l*5+P[4]*.2f,l,5)-.45f)-P[4]*(.3f+.25f*l);float k=ss(0,.02f,h-y);float n=fb2(x*9,y*14+l*4,4);c=mix(c,mul(mix(v(.006f,.022f,.035f),v(.020f,.060f,.075f),n),(1.2f-.25f*l)*D),k*P[7]);}}
 int N=P[0];for(int k=0;k<N;k++){float z=5.5f-4.3f*k/mx(N-1,1);float s=.36f/z*1.25f;float px0=(h3(k,1,70)*2.7f-1.35f)+.05f*sinf(t*.3f+k),py0=(h3(k,2,70)*3.2f-1.35f)+t*.050f*(1.6f/z)-P[4]*.4f/z+.03f*sinf(t*1.3f+k);float an=.4f*(h3(k,3,70)-.5f)+.08f*sinf(t*.4f+k);float dx=x-px0,dy=y-py0;if(fabsf(dx)>s*1.8f&&fabsf(dy)>s*4.5f)continue;float X=(dx*cosf(an)+dy*sinf(an))/s,Y=(dy*cosf(an)-dx*sinf(an))/s;float hu=h3(k,4,70);V ti=mix(v(.20f,.72f,1.15f),v(.85f,.42f,1.05f),hu);c=jel(c,X,Y,t,t*1.5f+k*1.7f,ti,P[5]*(.95f/(.55f+z*.42f)),0,2.f/(W*s));}
 if(P[1]>0){float s=P[1],an=-.16f+.05f*sinf(t*.5f);float dx=x-P[2],dy=y-P[3];float X=(dx*cosf(an)+dy*sinf(an))/s,Y=(dy*cosf(an)-dx*sinf(an))/s;c=jel(c,X,Y,t,t*1.35f,v(.30f,.78f,1.20f),P[5]*1.15f,1,2.f/(W*s));}
 for(int l=0;l<4;l++){float S=6+l*5,xx=x*S+sinf(t*.3f+l+y)*.4f,Yy=(y+P[4]*.5f)*S+t*(.16f+.05f*l);int a=floorf(xx),b=floorf(Yy);if(h3(a,b,l+90)<.92f)continue;float dx=xx-a-.3f-.4f*h3(a,b,l+91),dy=Yy-b-.3f-.4f*h3(a,b,l+92);c=add(c,mul(v(.25f,.55f,.65f),expf(-(dx*dx+dy*dy)*130)*.30f*D));}
END
void post(float*a,const float*b,int n,uint8_t*o,float e,uint32_t seed,float gr,const float*vg){
 #pragma omp parallel for
 for(int i=0;i<n;i++){V c=v((a[3*i+2]+b[3*i+2])*e*vg[i],(a[3*i+1]+b[3*i+1])*e*vg[i],(a[3*i]+b[3*i])*e*vg[i]);c=aces(c);float g=(h3(i,seed,3)-.5f)*gr;float*q=&c.x;for(int k=0;k<3;k++){float z=powf(q[k],1/2.2f)+g;o[4*i+2-k]=(uint8_t)(cl(z)*255+.5f);}o[4*i+3]=255;}}
