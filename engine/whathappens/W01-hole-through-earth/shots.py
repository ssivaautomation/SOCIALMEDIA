# W01 man (not Anna): 40s, short dark hair, stubble, teal jacket, arms flung out, falling. OUT=$PWD/img python3 shots.py
import sys,time,os;K='/home/claude/kit';sys.path.insert(0,K)
src=open(K+'/anna.py').read().replace("gender=0.0,age=.50,muscle=.45,weight=.40","gender=1.0,age=.66,muscle=.62,weight=.52").replace("asian=.15,caucasian=.77,african=.08","asian=.30,caucasian=.50,african=.20")
src=src.replace('(.60,.36,.26,1),(.70,.50,.42,1)','(.40,.22,.14,1),(.52,.32,.23,1)');exec(compile(src,'anna','exec'))
sh=open(K+'/shots.py').read();exec(sh[sh.index('def tilt('):sh.index('def skirt(')])
_ad=arms_down;arms_down=lambda H,co,ang=36:_ad(H,co,-38)
def shorthair(H,b,n=46000):
    rg=np.random.default_rng(5);P,F=H['P'],H['F'];ey=(H['el']+H['er'])/2;cen=np.array([0,ey[1]+.095,ey[2]+.03]);fc=np.array([P[list(f)].mean(0) for f in F]);d=fc-cen
    hl=ey[2]+.066-.02*(abs(fc[:,0])/.07)**2;back=ss(-.045,.0,d[:,1]);lim=hl*(1-back)+(ey[2]-.05)*back
    ok=[i for i in range(len(F)) if fc[i,2]>lim[i] and np.linalg.norm(d[i])<.17 and not(abs(fc[i,0])>.072 and abs(fc[i,2]-ey[2])<.045 and d[i,1]<.03)]
    def grow(ok,n,L0,out,wh,rad,mat,name):
        ar=np.array([np.linalg.norm(np.cross(P[F[i][1]]-P[F[i][0]],P[F[i][-1]]-P[F[i][0]])) for i in ok]);ch=rg.choice(len(ok),n,p=ar/ar.sum());k=10;S=np.zeros((n,k,3),np.float32)
        for j in range(n):
            f=F[ok[ch[j]]];w=rg.dirichlet(np.ones(len(f)));p=(P[list(f)]*w[:,None]).sum(0);nr=(p-cen);nr/=np.linalg.norm(nr);v=nr*out+np.array(wh)+rg.normal(size=3)*.16;v/=np.linalg.norm(v);L=L0*(.6+.6*rg.random());q=p.copy()
            for a in range(k):S[j,a]=q;v=v+np.array(wh)*.10;v/=np.linalg.norm(v);q=q+v*L/(k-1)
        curves(name,S,rad,mat)
    grow(ok,n,.026,.55,(.05,.20,.40),.00006,hairmat(1.,.32),'hair')
    m=H['mouth'];z=H.get('lipz',m[2]);be=[i for i in range(len(F)) if m[2]-.075<fc[i,2]<m[2]-.004 and abs(fc[i,0])<.075 and fc[i,1]<ey[1]+.075 and not(abs(fc[i,0])<.036 and abs(fc[i,2]-z)<.017) and (fc[i,0]/.031)**2+((fc[i,2]-m[2]+.018)/.030)**2>1]
    grow(be,30000,.009,.5,(0,-.1,-.5),.00005,hairmat(.88,.35),'beard')
def pants(b):
    s=N('pants');s.set(Base_Color=(.02,.022,.03,1),Roughness=.8);me=b.data;me.materials.append(s.m)
    for p in me.polygons:
        if np.mean([me.vertices[i].co.z for i in p.vertices])<.64:p.material_index=1
t=time.time();reset()
H=human({'mouth-open':.75,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.});tilt(H,.08,-.24)
CP=(.07,-.66,1.80)
b=body(H,.12);eyes(H,look=CP,iris=(.10,.055,.02));brows_lashes(H,b);pants(b);coat(H,b,col=(.008,.13,.16));shorthair(H,b);e=(H['el']+H['er'])/2
def go(name,L,wh,pct,spp,amb,exp,wide):
    if wide:cam((.06,-.92,2.0),(0,-.02,e[2]-.10),19)
    else:cam(CP,(.0,-.02,e[2]-.12),27)
    ls=[light('AREA',(x,y,e[2]+z),(0,0,e[2]-.05),p,s,c) for x,y,z,p,s,c in L];render(f'{OUT}/{name}.png',*wh,spp,pct,True,amb,exp=exp);[bpy.data.objects.remove(l) for l in ls];print(name,round(time.time()-t),flush=True)
OUT=os.environ['OUT'];q=len(sys.argv)>1
DAY=[(-.3,-1.1,1.2,24,.7,(.86,.94,1)),(.9,.7,.2,18,.4,(1,.55,.25)),(-.9,.8,.1,22,.4,(.35,.65,1))];HOT=[(.1,-1.0,.9,7,.8,(1,.75,.5)),(.8,-.3,-.9,34,.6,(1,.36,.10)),(-.9,-.2,-.7,34,.6,(1,.30,.08)),(0,1.,.3,30,.6,(1,.6,.2))]
if q:go('test',DAY,(1080,1920),25,12,(.05,.06,.08),.5,0);go('testw',DAY,(1600,1600),25,12,(.05,.06,.08),.5,1)
else:
    go('man',DAY,(1080,1920),90,36,(.05,.06,.08),.5,0);go('manw',DAY,(1600,1600),80,28,(.05,.06,.08),.5,1);go('hotw',HOT,(1600,1600),70,24,(.10,.04,.02),.2,1);go('hot',HOT,(1080,1920),70,28,(.10,.04,.02),.2,0)
