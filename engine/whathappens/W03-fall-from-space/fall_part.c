// ---- W03 scene, appended to s.c. FALL: real air (Rayleigh) over a round planet, any height from 60 km to the ground
// P:0 height km 1 pitch down 2 roll 3 focal 4 planet radius km 5 east km 6 north km 7 cloud 8 turn 9 sunset 10 stars 11,12 sun dir (turn, up)
static float fbL(float x,float y,float o){int n=o;float s=0,a=.5f;for(int i=0;i<=n&&i<11;i++){float k=i==n?o-n:1;s+=a*(k*n2(x,y)+(1-k)*.5f);float t=1.6f*x-1.2f*y+3.7f;y=1.2f*x+1.6f*y+1.3f;x=t;a*=.5f;}return s+a*0;}
BEGIN(fall) float cr=cosf(P[2]),sr=sinf(P[2]),X=x*cr-y*sr,Y=x*sr+y*cr;float f=P[3],R=P[4],A=P[0];V d=norm(v(X/f,Y/f,1));float cp=cosf(P[1]),sp=sinf(P[1]);d=v(d.x,d.y*cp-d.z*sp,d.z*cp+d.y*sp);float ct=cosf(P[8]),st=sinf(P[8]);d=v(d.x*ct+d.z*st,d.y,d.z*ct-d.x*st);
 V S=norm(v(sinf(P[11])*cosf(P[12]),sinf(P[12]),cosf(P[11])*cosf(P[12])));V sc=mix(v(1,.97,.92),v(1.15f,.62f,.34f),P[9]);
 V O=v(0,R+A,0);float b=dot(O,d),qq=b*b-(dot(O,O)-R*R);float T=-1;if(qq>0&&b<0)T=-b-sqrtf(qq);float pf=1/(f*540);
 if(T>0){V p=add(O,mul(d,T));float u=R*atan2f(p.x,p.y)+P[5],w=R*atan2f(p.z,p.y)+P[6];float fp=T*pf/mx(.12f,-dot(d,norm(p)));
  float o1=cl((log2f(46/(fp*2.5f)))/10)*10;float l=fbL(u/46+2.3f,w/46+5.1f,mx(1,o1)),m=fbL(u/9+9,w/9,mx(1,o1-2)),g=fbL(u/.8f,w/.8f+4,mx(1,mn(6,o1-5)));
  float la=ss(.475f,.487f,l);V sea_=mix(v(.006f,.045f,.085f),v(.02f,.20f,.24f),ss(.41f,.478f,l));V ld=mix(v(.07f,.125f,.035f),v(.30f,.235f,.13f),ss(.36f,.62f,m));ld=mix(ld,v(.19f,.17f,.15f),ss(.60f,.70f,l));ld=mul(ld,.6f+.8f*g);ld=mix(ld,v(.46f,.40f,.27f),ss(.499f,.487f,l)*.8f);
  if(A<12){float fx=u/.42f+.3f*m,fy=w/.3f;int i_=floorf(fx),j_=floorf(fy);float e=mn(mn(fr(fx),1-fr(fx)),mn(fr(fy),1-fr(fy)));V fc=mix(v(.10f,.19f,.04f),v(.40f,.33f,.12f),h3(i_,j_,3));fc=mul(fc,.75f+.5f*g);fc=mul(fc,.6f+.4f*ss(0,.05f,e));ld=mix(ld,fc,.8f*ss(12,7,A)*ss(.64f,.58f,l)*ss(.487f,.505f,l));}
  c=mix(sea_,ld,la);V N=norm(p);float sh=fbL((u+2.2f)/17+1,(w+2.2f)/17,mx(1,o1-1)*.8f);c=mul(had(c,sc),(1.9f*cl(dot(N,S))+.12f)*(1-.5f*ss(.60f-.25f*P[7],.72f-.2f*P[7],sh)));
  if(la<.5f){V H=norm(sub(S,d));c=add(c,mul(sc,1.1f*powf(cl(dot(N,H)),260)+.18f*powf(cl(dot(N,H)),30)));}}
 // clouds on a shell at 2.6 km
 if(A>2.9f){float Rc=R+2.6f,qc=b*b-(dot(O,O)-Rc*Rc);if(qc>0&&b<0){float Tc=-b-sqrtf(qc);V p=add(O,mul(d,Tc));float u=R*atan2f(p.x,p.y)+P[5],w=R*atan2f(p.z,p.y)+P[6];float fp=Tc*pf/mx(.10f,-dot(d,norm(p)));float o1=mx(1,mn(9,log2f(17/(fp*2.5f))));
   float big=fb2(u/75+3,w/75,3);float a0=fbL(u/17+1,w/17,o1)+.55f*(big-.47f),a1=fbL((u+.7f*sinf(P[11])+.1f)/17+1,(w+.7f*cosf(P[11]))/17,o1)+.55f*(big-.47f);float k=ss(.60f-.25f*P[7],.74f-.25f*P[7],a0);float li=cl(.68f+(a0-a1)*9);V cc=mul(had(v(.95f,.97f,1.0f),sc),(.45f+1.25f*li)*mx(.25f,S.y+.25f));c=mix(c,cc,k*.96f);}}
 // air
 float far=T>0?T:0;if(T<0){float Ra=R+70,qa=b*b-(dot(O,O)-Ra*Ra);far=qa>0?-b+sqrtf(qa):0;if(A>70&&b>0)far=0;}
 float tau=0;int n=22;float pr=0;for(int k=1;k<=n;k++){float s=far*(k*k)/(float)(n*n);float md=(s+pr)*.5f;V p=add(O,mul(d,md));float h=mx(0,len3(p)-R);tau+=expf(-h/8)*(s-pr);pr=s;}
 V be=v(.0062f,.0140f,.0335f);V tr=v(expf(-tau*be.x),expf(-tau*be.y),expf(-tau*be.z));float mu=dot(d,S);V air=v(1-tr.x,1-tr.y,1-tr.z);float gl=powf(cl(mu),8)*.5f+powf(cl(mu),90)*1.2f;V sk=had(had(air,mix(v(1,1,1),sc,.8f)),v(.85f,.92f,1.0f));sk=mul(sk,(.62f+.2f*mu*mu+gl)*mx(.35f,cl(S.y*1.5f+.45f)));
 if(T<0){V s=stars(x*.8f+2,y*.8f,.35f);c=mul(s,P[10]);float a=acosf(mn(1,mu));c=add(c,mul(sc,24*ss(.030f,.022f,a)+1.3f*expf(-a*16)+.28f*expf(-a*4)));}
 c=add(had(c,tr),sk);
END
