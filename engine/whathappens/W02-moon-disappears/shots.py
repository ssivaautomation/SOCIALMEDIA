# W02 woman (not Anna): 60s, short silver hair, mustard coat, looks up at the sky. OUT=$PWD/img python3 shots.py [q] [names]
import sys,time,os;K='/home/claude/kit';sys.path.insert(0,K)
src=open(K+'/anna.py').read().replace("gender=0.0,age=.50,muscle=.45,weight=.40","gender=0.0,age=.80,muscle=.45,weight=.55").replace("asian=.15,caucasian=.77,african=.08","asian=.35,caucasian=.45,african=.20")
src=src.replace('m[2]>nk[2]-.028 and abs(m[0])<.10','((m[2]>nk[2]+.035 and abs(m[0])<.115) or (m[2]>nk[2]-.012 and abs(m[0])<.062))');src=src.replace('(.60,.36,.26,1),(.70,.50,.42,1)','(.46,.27,.18,1),(.58,.37,.27,1)').replace("m=hairmat(.95,.3);S=[]","m=hairmat(.30,.3);S=[]").replace("('Melanin Redness',.55)","('Melanin Redness',.05)");exec(compile(src,'anna','exec'))
sh=open(K+'/shots.py').read();exec(sh[sh.index('def tilt('):sh.index('def skirt(')])
def silver(H,n=60000):
    rg=np.random.default_rng(5);P,F=H['P'],H['F'];ey=(H['el']+H['er'])/2;cen=np.array([0,ey[1]+.095,ey[2]+.03]);fc=np.array([P[list(f)].mean(0) for f in F]);d=fc-cen
    hl=ey[2]+.064-.02*(abs(fc[:,0])/.07)**2;back=ss(-.045,.0,d[:,1]);lim=hl*(1-back)+(ey[2]-.06)*back
    ok=[i for i in range(len(F)) if fc[i,2]>lim[i] and np.linalg.norm(d[i])<.17 and not(abs(fc[i,0])>.072 and abs(fc[i,2]-ey[2])<.045 and d[i,1]<.03)]
    ar=np.array([np.linalg.norm(np.cross(P[F[i][1]]-P[F[i][0]],P[F[i][-1]]-P[F[i][0]])) for i in ok]);ch=rg.choice(len(ok),n,p=ar/ar.sum());k=14;S=np.zeros((n,k,3),np.float32);cl=rg.normal(size=(300,3))*.28
    for j in range(n):
        f=F[ok[ch[j]]];w=rg.dirichlet(np.ones(len(f)));p=(P[list(f)]*w[:,None]).sum(0);nr=(p-cen);nr/=np.linalg.norm(nr);sd=1 if p[0]>.02 else -1;c=cl[int((p[0]*90+50)//1*7+(p[1]*70+90)//1*13+(p[2]*70)//1)%300]
        v=nr*.50+np.array([sd*.16+p[0]*3,.42,.12])+c+rg.normal(size=3)*.10;v/=np.linalg.norm(v);L=.047*(.65+.5*rg.random());q=p.copy()
        for a in range(k):
            S[j,a]=q;v=v+np.array([0,.03,-.17]);v/=np.linalg.norm(v);q=q+v*L/(k-1);r=q-cen;m=np.linalg.norm(r*[1.18,1,.93])
            if m<.106:q=cen+r*(.106/m)
    curves('hair',S,.00006,hairmat(.10,.30))
def pants(b):
    s=N('pants');s.set(Base_Color=(.02,.022,.03,1),Roughness=.8);me=b.data;me.materials.append(s.m)
    for p in me.polygons:
        if np.mean([me.vertices[i].co.z for i in p.vertices])<.64:p.material_index=1
OUT=os.environ['OUT'];A=sys.argv[1:];q='q' in A;A=[a for a in A if a!='q'];t=time.time()
def build(look,a,nod,expr):
    reset();H=human(expr);tilt(H,a,nod);b=body(H,.3);eyes(H,look=look,iris=(.13,.09,.04));brows_lashes(H,b);pants(b);coat(H,b,col=(.62,.30,.022));silver(H);return H,(H['el']+H['er'])/2
def go(name,e,cl,ct,lens,L,amb,exp,spp=40):
    if A and name not in A:return
    cam(cl,ct,lens);ls=[light('AREA',(x,y,e[2]+z),(0,0,e[2]-.02),p,s,c) for x,y,z,p,s,c in L];render(f'{OUT}/{name}.png',1080,1920,14 if q else spp,30 if q else 92,True,amb,exp=exp);[bpy.data.objects.remove(l) for l in ls];print(name,round(time.time()-t),flush=True)
M=(.80,.90,1.);W={'mouth-open':.45,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.}
if not A or set(A)&{'moon','dark','back'}:
    H,e=build((-.9,-2.6,3.3),.03,-.20,W);c1=(.24,-.80,e[2]-.13);c2=(0.,.02,e[2]-.045)
    go('moon',e,c1,c2,50,[(-.75,-1.0,1.0,40,.5,M),(.9,.5,.5,16,.4,(.45,.62,1))],(.03,.045,.08),.4)
    go('dark',e,c1,c2,50,[(.10,-.75,-.55,3.2,.16,(1,.62,.32)),(-.9,.6,.5,15,.5,(.30,.45,1)),(.9,.5,.5,10,.4,(.30,.45,1))],(.012,.02,.045),.4)
    go('back',e,(.10,1.75,e[2]-.18),(0,0,e[2]-.18),42,[(-.5,-1.5,1.1,70,.7,M),(.9,-.8,.5,30,.5,M),(-.3,1.6,.6,9,.9,(.45,.6,1))],(.02,.03,.06),.4,30)
if not A or 'cam' in A:
    c1=(.02,-.86,0);H,e=build((.02,-.86,1.60),.05,.0,{**W,'mouth-open':.10,'eye-left-opened-up':.6,'eye-right-opened-up':.6});c1=(.02,-.86,e[2]+.0)
    go('cam',e,c1,(0,0,e[2]-.05),46,[(-1.0,-.45,.35,34,.4,M),(1.0,-.35,.2,26,.4,(.62,.30,1.)),(0,-1.1,.2,4,.5,(1,.9,.8))],(.025,.03,.06),.4)
