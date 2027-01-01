# W03 woman (not Anna): late 20s, very short black hair, orange pressure suit, clear helmet. OUT=$PWD/img python3 shots.py [q] [names]
import sys,time,os;K='/home/claude/kit';sys.path.insert(0,K)
src=open(K+'/anna.py').read().replace("gender=0.0,age=.50,muscle=.45,weight=.40","gender=0.0,age=.52,muscle=.42,weight=.46").replace("asian=.15,caucasian=.77,african=.08","asian=.15,caucasian=.15,african=.70")
src=src.replace('(.60,.36,.26,1),(.70,.50,.42,1)','(.185,.088,.050,1),(.26,.13,.078,1)').replace('(.50,.22,.16,1),mr(nz(14)','(.17,.07,.045,1),mr(nz(14)').replace('(.36,.20,.13,1),mr(nz(340','(.12,.06,.035,1),mr(nz(340').replace('(.62,.23,.20,1)','(.28,.10,.07,1)').replace('(.30,.13,.14,1)','(.09,.04,.035,1)').replace('(.40,.10,.105,1)','(.27,.085,.075,1)')
src=src.replace("for i in range(6):\n        for x in(-.052","for i in range(0):\n        for x in(-.052");src=src.replace('(-.66,.232,.170),(-.86,.262,.196)','(-.58,.196,.145),(-.66,.165,.125)').replace('or m[2]<.62)','or m[2]<.02)')
src=src.replace("    o=mesh('coat',V,Q,s.m)",'''    for q in'lr':
        a,e,w=J(f'joint-{q}-upper-leg'),J(f'joint-{q}-knee'),J(f'joint-{q}-ankle');sd=1 if a[0]>0 else -1;P_=[a+[0,0,.06],a*.7+e*.3,a*.3+e*.7,e,e*.5+w*.5,w+[0,0,.035]];tube([(p+np.array([sd*.022*(1-i/5),0,0]),(1,0,0),(0,1,0),r,r*1.06) for i,(p,r) in enumerate(zip(P_,(.100,.104,.088,.078,.074,.066)))]);H['ank_'+q]=w
    o=mesh('coat',V,Q,s.m)''');exec(compile(src,'anna','exec'))
sh=open(K+'/shots.py').read();exec(sh[sh.index('def tilt('):sh.index('def skirt(')])
_ad=arms_down;ANG=-38;arms_down=lambda H,co,ang=36:_ad(H,co,ANG)
def short(H,n=70000):
    rg=np.random.default_rng(5);P,F=H['P'],H['F'];ey=(H['el']+H['er'])/2;cen=np.array([0,ey[1]+.095,ey[2]+.03]);fc=np.array([P[list(f)].mean(0) for f in F]);d=fc-cen
    HL=lambda x:ey[2]+.060-.050*np.minimum(1.1,abs(x)/.07)**4;hl=HL(fc[:,0])-.012;back=ss(-.045,.0,d[:,1]);lim=hl*(1-back)+(ey[2]-.05)*back
    ok=[i for i in range(len(F)) if fc[i,2]>lim[i] and np.linalg.norm(d[i])<.17 and not(abs(fc[i,0])>.072 and abs(fc[i,2]-ey[2])<.045 and d[i,1]<.03)]
    ar=np.array([np.linalg.norm(np.cross(P[F[i][1]]-P[F[i][0]],P[F[i][-1]]-P[F[i][0]])) for i in ok]);ch=rg.choice(len(ok),n,p=ar/ar.sum());k=12;S=np.zeros((n,k,3),np.float32)
    for j in range(n):
        for _ in range(30):
            f=F[ok[ch[j]]];w=rg.dirichlet(np.ones(len(f)));p=(P[list(f)]*w[:,None]).sum(0)
            if p[1]-cen[1]>-.03 or p[2]>HL(p[0])+.003*rg.normal():break
            ch[j]=rg.integers(len(ok))
        nr=(p-cen);nr/=np.linalg.norm(nr);t1=np.cross(nr,[.3,.2,1]);t1/=np.linalg.norm(t1);t2=np.cross(nr,t1);ph=rg.random()*6.28;L=.030*(.75+.4*rg.random());r=.0035
        for a in range(k):u=a/(k-1);S[j,a]=p+nr*L*u+r*u*(t1*math.cos(ph+u*15)+t2*math.sin(ph+u*15))
    curves('hair',S,.00007,hairmat(1.,.35))
def plain(name,col,rough=.5,metal=0.):s=N(name);s.set(Base_Color=(*col,1),Roughness=rough,Metallic=metal);return s.m
def ring(R,r,loc,mat,sc=(1,1,1),rot=(0,0,0)):bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=20,location=loc,rotation=rot);o=bpy.context.object;o.scale=sc;bpy.ops.object.shade_smooth();o.data.materials.append(mat);return o
def suit(H,b):
    nk=H['co'][H['grp']('joint-neck')].mean(0);e=(H['el']+H['er'])/2;me=b.data;me.materials.append(plain('glove',(.55,.55,.56),.6));me.materials.append(plain('boot',(.62,.20,.02),.7));me.materials.append(plain('sole',(.03,.03,.035),.5))
    wx=max(abs(v.co.x) for v in me.vertices)
    for p in me.polygons:
        q=np.mean([me.vertices[i].co[:] for i in p.vertices],0)
        if abs(q[0])>wx*.60:p.material_index=1
        elif q[2]<.64:p.material_index=3 if q[2]<.17 else 2
    w=plain('white',(.72,.73,.75),.35);g=plain('grey',(.10,.11,.13),.4);m=plain('metal',(.6,.62,.66),.25,1.)
    c=(0,nk[1]-.005,nk[2]-.008);ring(.142,.017,c,w,(1,.92,1),(.16,0,0));ring(.150,.007,(0,c[1],c[2]-.022),m,(1,.92,1),(.16,0,0))
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.140,depth=.012,location=(0,c[1],c[2]-.012),rotation=(.16,0,0));bpy.context.object.scale=(1,.92,1);bpy.context.object.data.materials.append(plain('neckdisc',(.30,.05,.004),.7))
    # clear helmet: only its reflections show
    s=N('glass');s.t.nodes.remove(s.b);fr=s.n('ShaderNodeMath',{0:s.n('ShaderNodeFresnel',{'IOR':1.22}).outputs[0],1:.50},operation='MULTIPLY').outputs[0];tr=s.n('ShaderNodeBsdfTransparent',{'Color':(.97,.985,1,1)});gl=s.n('ShaderNodeBsdfGlossy',{'Color':(.9,.95,1,1),'Roughness':.02});mx=s.n('ShaderNodeMixShader',{'Fac':fr});s.t.links.new(tr.outputs[0],mx.inputs[1]);ad=s.n('ShaderNodeAddShader');em=s.n('ShaderNodeEmission',{'Color':(.45,.68,1,1),'Strength':.38});s.t.links.new(gl.outputs[0],ad.inputs[0]);s.t.links.new(em.outputs[0],ad.inputs[1]);s.t.links.new(ad.outputs[0],mx.inputs[2]);s.t.links.new(mx.outputs[0],s.out.inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=1,location=(0,e[1]+.085,e[2]+.000));o=bpy.context.object;o.scale=(.170,.178,.196);bpy.ops.object.shade_smooth();o.data.materials.append(s.m);o.visible_shadow=False
    bt=plain('bootm',(.60,.61,.63),.5)
    for k in'lr':
        w_=H['ank_'+k];sd=1 if w_[0]>0 else -1;V=[];Q=[];n=32
        def tb(R_):
            b0=len(V)
            for c0,ax,ay,rx,ry in R_:
                for i in range(n):a=2*math.pi*i/n;V.append(tuple(np.array(c0)+np.array(ax)*rx*math.cos(a)+np.array(ay)*ry*math.sin(a)))
            for r in range(len(R_)-1):
                for i in range(n):Q.append((b0+r*n+i,b0+r*n+(i+1)%n,b0+(r+1)*n+(i+1)%n,b0+(r+1)*n+i))
            Q.append(tuple(range(b0,b0+n)));Q.append(tuple(range(b0+(len(R_)-1)*n,b0+len(R_)*n)))
        x,y,z=w_;tb([((x,y,z+h_),(1,0,0),(0,1,0),r,r*1.1) for h_,r in((.12,.082),(.05,.078),(-.03,.064))]);tb([((x+sd*.012,y+dy,z-.045+dz),(1,0,0),(0,0,1),rx,rz) for dy,dz,rx,rz in((.07,0,.035,.03),(.045,0,.052,.045),(-.06,-.003,.056,.045),(-.14,-.012,.060,.036),(-.185,-.018,.042,.024))])
        bo=mesh('boot',V,Q,bt);x_=bo.modifiers.new('r','REMESH');x_.mode='VOXEL';x_.voxel_size=.008;x_.use_smooth_shade=True;x_=bo.modifiers.new('k','SMOOTH');x_.factor=.6;x_.iterations=6
    # harness: straps follow the suit
    dg=bpy.context.evaluated_depsgraph_get();T_=BVHTree.FromObject(bpy.data.objects['coat'],dg);z0=nk[2]
    def strap(pts,wd=.019):
        V=[];Q=[]
        for i in range(len(pts)):
            a=np.array(pts[max(0,i-1)]);bb=np.array(pts[min(len(pts)-1,i+1)]);t=bb-a;t/=np.linalg.norm(t);nn=np.array([t[1],-t[0]])
            for k in(-1,1):
                q=np.array(pts[i])+nn*wd*k;l,no,_,_=T_.ray_cast(Vector((q[0],-1,q[1])),Vector((0,1,0)))
                if l is None:l=Vector((q[0],c[1]-.1,q[1]));no=Vector((0,-1,0))
                V.append(tuple(l+Vector((0,-.007,0))))
            if i:Q.append((2*i-2,2*i-1,2*i+1,2*i))
        mo=mesh('strap',V,Q,g);x=mo.modifiers.new('s','SOLIDIFY');x.thickness=.006
    for sd in(-1,1):strap([(sd*(.115-.03*u),z0-.085-.46*u) for u in np.linspace(0,1,26)])
    strap([(x,z0-.25) for x in np.linspace(-.17,.17,24)],.016);strap([(x,z0-.47) for x in np.linspace(-.18,.18,24)],.02)
    l,no,_,_=T_.ray_cast(Vector((0,-1,z0-.25)),Vector((0,1,0)));bpy.ops.mesh.primitive_cube_add(size=1,location=(0,l[1]-.018,z0-.25));o=bpy.context.object;o.scale=(.085,.035,.065);x=o.modifiers.new('b','BEVEL');x.width=.006;x.segments=3;o.data.materials.append(w)
    for i,co in enumerate(((.75,.03,.02),(.02,.45,.08))):bpy.ops.mesh.primitive_cylinder_add(radius=.009,depth=.01,location=(-.018+.036*i,l[1]-.038,z0-.245),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(plain('b%d'%i,co,.3))
OUT=os.environ['OUT'];A=sys.argv[1:];q='q' in A;A=[a for a in A if a!='q'];t=time.time();want=lambda *n:not A or set(A)&set(n)
def build(look,a,nod,expr,ang=-38):
    global ANG;ANG=ang;reset();H=human(expr);tilt(H,a,nod);b=body(H,.4);eyes(H,look=look,iris=(.07,.035,.015));brows_lashes(H,b);coat(H,b,col=(.56,.080,.002));[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('collar')];short(H);suit(H,b);return H,(H['el']+H['er'])/2
def go(name,e,cl,ct,lens,L,wh,pct,spp,amb,exp):
    if A and name not in A:return
    cam(cl,ct,lens);ls=[light('AREA',(x,y,e[2]+z),(0,0,e[2]-.03),p,s,c) for x,y,z,p,s,c in L];[setattr(l,'visible_glossy',l.location.y>0) for l in ls];render(f'{OUT}/{name}.png',*wh,12 if q else spp,26 if q else pct,True,amb,exp=exp);[bpy.data.objects.remove(l) for l in ls];print(name,round(time.time()-t),flush=True)
SUN=[(.15,-1.3,.0,13,.5,(1,.95,.9)),(-.9,-1.2,.9,42,.35,(1,.97,.92)),(.9,-.5,-.7,20,.7,(.40,.66,1)),(.8,.8,.4,26,.3,(1,.98,.95)),(-.8,.7,-.2,16,.5,(.35,.6,1))]
ICE=[(.15,-1.3,.0,10,.5,(.7,.86,1)),(-.8,-1.2,.6,20,.5,(.55,.78,1)),(.9,-.5,-.6,20,.7,(.35,.62,1)),(.8,.8,.4,22,.3,(.7,.88,1)),(-.8,.7,-.2,16,.5,(.35,.6,1))]
FEAR={'mouth-open':.80,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.}
CP=(.07,-.74,1.84);TA=(.05,.055,.065)
if want('face','wide','cold'):
    H,e=build(CP,.07,-.20,FEAR)
    go('face',e,CP,(0,-.02,e[2]-.085),29,SUN,(1080,1920),90,36,TA,.45);go('wide',e,(.08,-1.25,2.35),(0,0,e[2]-.30),20,SUN,(1600,1600),75,26,TA,.45);go('cold',e,CP,(0,-.02,e[2]-.085),29,ICE,(1080,1920),80,30,(.03,.05,.08),.3)
if want('calm','hang'):
    c1=(-.04,-.95,0);H,e=build((-.04,-.95,1.60),-.05,.0,{'mouth-open':.16,'eye-left-opened-up':.7,'eye-right-opened-up':.7,'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6},-58)
    go('calm',e,(-.04,-.95,e[2]-.02),(0,0,e[2]-.07),42,SUN,(1080,1920),90,36,TA,.45);go('hang',e,(.3,-2.9,e[2]-.9),(0,0,e[2]-.52),36,SUN,(1200,1600),70,26,TA,.45)
