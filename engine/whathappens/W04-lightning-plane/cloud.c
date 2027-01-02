// storm cloud plates: out = moonlit, lightning-lit, opacity. cc -O3 -march=native -ffast-math -fopenmp -shared -fPIC cloud.c -o cloud.so -lm
#include <math.h>
#include <stdint.h>
#define I static inline
I float cl(float x){return x<0?0:x>1?1:x;} I float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
I float h3(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)*(1.f/16777215.f);}
I float n3(float x,float y,float z){float fx=floorf(x),fy=floorf(y),fz=floorf(z);int i=fx,j=fy,k=fz;x-=fx;y-=fy;z-=fz;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 float a=h3(i,j,k),b=h3(i+1,j,k),c=h3(i,j+1,k),d=h3(i+1,j+1,k),e=h3(i,j,k+1),f=h3(i+1,j,k+1),g=h3(i,j+1,k+1),h=h3(i+1,j+1,k+1);
 float p=a+(b-a)*x,q=c+(d-c)*x,r=e+(f-e)*x,s=g+(h-g)*x;p+=(q-p)*y;r+=(s-r)*y;return p+(r-p)*z;}
I float fbm(float x,float y,float z,int o){float s=0,a=.5;for(int i=0;i<o;i++){float n=n3(x,y,z);n=1-fabsf(2*n-1);s+=a*(i<1?n3(x+9,y,z):.35f*n3(x,y+4,z)+.65f*n);float t=x*1.6f+y*1.2f+3.1f;y=-x*1.2f+y*1.6f+1.7f;x=t;z=z*2.03f+5.3f;a*=.5f;}return s;}
// P: camx,camy(height),camz, yaw,pitch,fov, lightx,lighty,lightz, moonx,moony,moonz, mode(0 storm canyon,1 cloud sea), cover, seed, flashsize
static float den(float x,float y,float z,const float*P,int o){float n=fbm(x*.42f+P[14],y*.50f,z*.42f,o);float b;
 if(P[12]<.5f){float w=ss(1.2f,6.5f,fabsf(x-1.6f*sinf(z*.16f+1)));b=.40f*w+.34f*ss(.5f,-3.5f,y)+.20f*ss(4.5f,9,y)-.36f-.6f*ss(8,3.5f,z);}
 else b=.42f*ss(.6f,-1.6f,y-1.3f*(n3(x*.16f+P[14],3,z*.16f)-.3f))-.40f;
 return cl((n-.50f+b+P[13])*7.f);}
void plate(float*out,int w,int h,const float*P){float cy=cosf(P[3]),sy=sinf(P[3]),cp=cosf(P[4]),sp=sinf(P[4]);float ml=1/sqrtf(P[9]*P[9]+P[10]*P[10]+P[11]*P[11]);float mxx=P[9]*ml,my=P[10]*ml,mz=P[11]*ml;
#pragma omp parallel for schedule(dynamic,4)
for(int j=0;j<h;j++)for(int i=0;i<w;i++){float u=(i+.5f-w*.5f)/w*2*P[5],v=-(j+.5f-h*.5f)/w*2*P[5];float dx=u,dy=v*cp+sp,dz=cp-v*sp;float t=dx*cy+dz*sy;dz=-dx*sy+dz*cy;dx=t;float l=1/sqrtf(dx*dx+dy*dy+dz*dz);dx*=l;dy*=l;dz*=l;
 float T=1,A=0,B=0;float s=.5f+.12f*h3(i,j,1);
 for(int k=0;k<190&&T>.02f&&s<46;k++){float x=P[0]+dx*s,y=P[1]+dy*s,z=P[2]+dz*s,st=.07f+s*.010f;
  float d=den(x,y,z,P,5);if(d>.01f){float q=0,g=0;for(int m=1;m<5;m++){float e=.22f*m*m*.6f;q+=den(x+mxx*e,y+my*e,z+mz*e,P,3)*.22f*m;}
   float lx=P[6]-x,ly=P[7]-y,lz=P[8]-z,r=sqrtf(lx*lx+ly*ly+lz*lz)+1e-3f;for(int m=1;m<4;m++){float e=(r<2.4f?r:2.4f)*m*.28f/r;g+=den(x+lx*e,y+ly*e,z+lz*e,P,3)*.45f;}
   float a=1-expf(-d*st*3.2f);float hz=ss(14,44,s);A+=T*a*(hz*1.05f+(1-hz))*(hz>.0f?1:1)*(.16f*(.6f+.4f*ss(-3,5,y))+1.15f*expf(-q*2.1f)+.25f*expf(-q*.5f));B+=T*a*expf(-g*1.5f)*P[15]/(r*r+5.f);T*=1-a;}
  s+=st;}
 float*o=out+3*(j*w+i);if(P[12]<.5f){A+=T*.95f;T=0;}o[0]=A;o[1]=B;o[2]=1-T;}}
