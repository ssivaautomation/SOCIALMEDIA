# new Anna stills for part 4. usage: OUT=$PWD/img python3 shots.py cover,sad,...
import sys;sys.path.insert(0,'/home/claude/kit');_a=sys.argv[1];sys.argv=['x','none'];from shots import *
def lit(name,w,h,spp,pct,expr,L,a=.0,nod=0,lens=86,dist=.84,cov=-.05,exp=.6,roll=0):
    t=time.time();reset();H=anna((0,-dist,1.48),a,nod,expr,n=26000,cover=cov,full=False);e=H['el'][2]
    for x,y,z,p,s,c in L:light('AREA',(x,y,e+z),(0,-.05 if y<0 else 0,e-.03),p,s,c)
    cam((0,-dist,e-.02),(0,0,e-.055),lens,dof=dist-.115,f=5.,roll=roll);render(f'{OUT}/{name}.png',w,h,spp,pct,amb=(.004,.004,.006),exp=exp);print(name,round(time.time()-t),flush=True)
O=dict

def flat(name,col,r=.9,bump=0,sc=30,col2=None):
    s=N(name);tc=s.n('ShaderNodeTexCoord').outputs['Object'];z=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':9.,'Roughness':.65}).outputs['Fac']
    if col2:
        m=s.n('ShaderNodeValToRGB',{'Fac':z});e=m.color_ramp.elements;e[0].position=.36;e[0].color=(*col,1);e[1].position=.66;e[1].color=(*col2,1);s.set(Base_Color=m.outputs[0])
    else:s.set(Base_Color=(*col,1))
    s.set(Roughness=r)
    if bump:s.set(Normal=s.n('ShaderNodeBump',{'Height':z,'Strength':.6,'Distance':bump}).outputs['Normal'])
    return s.m
def fog(y,a):
    m=N('fog');t=m.n('ShaderNodeBsdfTransparent');e=m.n('ShaderNodeEmission',{'Color':(.40,.44,.48,1),'Strength':.62});x=m.n('ShaderNodeMixShader',{0:a});m.t.links.new(t.outputs[0],x.inputs[1]);m.t.links.new(e.outputs[0],x.inputs[2]);m.t.links.new(x.outputs[0],m.out.inputs[0]);mesh('fog',[(-14,y,-1),(14,y,-1),(14,y,9),(-14,y,9)],[(0,1,2,3)],m.m,0,False)
def umb(x,y,z,mat,R=.56,tx=.0):
    V=[];Q=[];n=64;m=10
    for r in range(m):
        q=r/(m-1)*1.15;
        for i in range(n):a=2*math.pi*i/n;sc=1-.10*abs(math.sin(a*4))*(r/(m-1))**2;V.append((R*math.sin(q)/math.sin(1.15)*math.cos(a)*sc,R*math.sin(q)/math.sin(1.15)*math.sin(a)*sc,.36*(math.cos(q)-math.cos(1.15))/(1-math.cos(1.15))+.03*abs(math.sin(a*4))*(r/(m-1))**2))
    for r in range(m-1):
        for i in range(n):Q.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    o=mesh('umb',V,Q,mat,1);o.location=(x,y,z);o.rotation_euler=(tx,0,0)
def rod(p,q,r,mat):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,rotation=(q-p).to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(mat)
def place(f,x,y,k=1.):
    a=set(bpy.data.objects);H=f();new=[o for o in bpy.data.objects if o not in a];e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
    e.location=(x,y,0);e.scale=(k,k,k);return H,new
SM={'mouth-corner-puller':.75,'eye-left-opened-up':.9,'eye-right-opened-up':.9}
YELL={'mouth-open':1.,'mouth-corner-puller':.55,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.9,'eyebrows-right-down':.9}
def yard(near=0,ground=True):
    bk=flat('black',(.012,.012,.014),.6,.004,14);rg=np.random.default_rng(3)
    gr=flat('ground',(.030,.040,.016),1,.03,5,(.075,.070,.035));mesh('g',[(-14,-5,0),(14,-5,0),(14,16,0),(-14,16,0)],[(0,1,2,3)],gr,0,False)
    if ground:
        n=70000;x=rg.uniform(-3,3,n);y=-2.6+7*rg.random(n)**1.6;h=rg.uniform(.03,.11,n);a=rg.normal(size=(n,2))*.035;t=np.linspace(0,1,5);S=np.stack([x[:,None]+a[:,:1]*t**2,y[:,None]+a[:,1:]*t**2,h[:,None]*t],2);curves('grass',S,.0016,flat('gr',(.045,.075,.022),.8,0,3,(.13,.13,.05)))
    st=flat('stone',(.10,.105,.10),.85,.006,16,(.25,.25,.235))
    P=[(-.40,0),(-.40,.80)]+[(.40*math.cos(a),.80+.24*math.sin(a)) for a in np.linspace(math.pi,0,26)][1:-1]+[(.40,.80),(.40,0)];n=len(P);o=mesh('stone',[(x,y,z) for y in(0,.15) for x,z in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],st,0,False);m=o.modifiers.new('b','BEVEL');m.width=.012;m.segments=3
    import glob;F=sorted(glob.glob('/usr/share/fonts/**/*Serif*Bold.ttf',recursive=True));ft=bpy.data.fonts.load(F[0]) if F else None;ink=flat('ink',(.006,.006,.006),.7)
    for tx,z,sz in(('ANNA',.68,.235),('BELOVED WIFE',.54,.066),('FOREVER LOVED',.44,.050)):
        c=bpy.data.curves.new(tx,'FONT');c.body=tx;c.size=sz;c.align_x='CENTER';c.extrude=.002
        if ft:c.font=ft
        o=bpy.data.objects.new(tx,c);o.location=(0,-.003,z);o.rotation_euler=(math.pi/2,0,0);o.data.materials.append(ink);bpy.context.collection.objects.link(o)
    w=flat('petal',(.62,.60,.55),.6);lf=flat('leaf',(.02,.045,.015),.6)
    for i in range(110):
        a=rg.uniform(0,6.28);r=.20*rg.random()**.5;p=(r*1.5*math.cos(a),-.16+r*.45*math.sin(a),.05+.11*(1-r/.2)+.03*rg.random());bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=rg.uniform(.012,.028),location=p);o=bpy.context.object;o.scale=(1,1,.6);o.data.materials.append(w if i%3 else lf)
    # Daniel, face hidden by the umbrella
    def dan():
        H=human({});b=body(H);c,k=coat(H,b,col=(.010,.010,.013));return H
    _,DN=place(dan,-.34,1.0,1.13)
    def legs(x,y,d=.13,r=.10,h=.80):
        for s in(-d,d):
            rod((x+s,y+.02,.0),(x+s*.8,y,h),r,bk);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x+s,y-.06,.045));o=bpy.context.object;o.scale=(r*1.05,r*1.9,.06);o.data.materials.append(bk)
    legs(-.34,1.0)
    umb(-.36,.80,1.50,bk,.50,.30);rod((-.36,.74,1.02),(-.36,.80,1.80),.009,flat('rod',(.25,.25,.27),.3));bpy.ops.mesh.primitive_uv_sphere_add(radius=.048,location=(-.36,.74,1.06));bpy.context.object.data.materials.append(bk);rod((-.36,.74,1.04),(-.52,.93,1.02),.055,bk)
    # mourners in the fog
    for x,y,k in((-1.35,3.0,1.),(-2.1,4.2,1.05),(1.7,4.0,1.),(2.6,5.4,1.04),(-.8,5.6,1.)):
        e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
        for o in DN:
            if o.parent and o.parent.name.startswith('e'):q=o.copy();q.parent=e;bpy.context.collection.objects.link(q)
        e.location=(x,y,0);e.scale=(1.08*k,)*3;e.rotation_euler=(0,0,-x*.18);legs(x,y);umb(x,y-.16,1.44*k,bk,.50,.26)
    def tree(p,d,L,r,n):
        q=p+d*L;rod(p,q,r,bk);bpy.context.object.scale=(1,1,1.03)
        if n:
            for i in range(3 if n<4 else 2):
                v=(d+Vector((rg.normal()*.55,rg.normal()*.3,rg.normal()*.25+.12))).normalized();tree(q if i else p+d*L*rg.uniform(.6,1),v,L*rg.uniform(.62,.85),r*(.72 if i else .5),n-1)
    for x,y,r in((-3.0,8,.17),(2.9,7.2,.14),(.9,10,.15),(-1.3,11,.12)):tree(Vector((x,y,0)),Vector((.03,0,1)),2.1,r,4)
    for x,y in((-1.9,2.2),(1.35,2.9),(2.4,3.6)):bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,.35));o=bpy.context.object;o.scale=(.6,.14,.75);o.data.materials.append(st)
    for y,a in((2.6,.13),(3.5,.22),(4.8,.32),(6.4,.42),(9,.55),(13,.85)):fog(y,a)
    light('AREA',(-3,-3,5),(0,1,.6),190,3.,(.80,.90,1.))
def photo_():
    t=time.time();reset();yard();H,A=place(lambda:anna((-.52,-4.95,1.25),.10,.05,SM,n=16000,cover=.05),.52,1.95);k_=bpy.data.materials['black']
    for s_ in(-.10,.10):rod((.52+s_,1.97,0),(.52+s_*.8,1.95,.62),.062,k_)
    for o in A:
        if o.name.startswith('coat') and 0:pass
    K_=dict(w=1080,h=1350,amb=(.30,.34,.38),exp=.35)
    cam((0,-3.0,1.22),(.04,0,.93),43);render(f'{OUT}/grave1.png',spp=40,**K_)
    e=H['el'][2];cam((0,-3.0,1.22),(.40,1.95,e-.10),165);render(f'{OUT}/grave2.png',spp=40,**K_)
    for o in A:o.hide_render=True
    cam((0,-3.0,1.22),(.04,0,.93),43);render(f'{OUT}/grave0.png',spp=40,**K_);print('grave',round(time.time()-t),flush=True)
def yell():
    t=time.time();reset()
    H=anna((0,-.46,1.50),-.16,.05,YELL,n=26000,cover=-.02,full=False);e=H['el'][2]
    light('AREA',(-.25,-.9,e+.45),(0,0,e-.04),1.1,.35,(.85,.94,1));light('AREA',(.1,-.6,e-.5),(0,-.05,e),3.6,.08,(.75,.92,1));light('AREA',(-.7,.6,e+.3),(0,0,e),16,.2,(.6,.8,1));light('AREA',(.8,.5,e+.3),(0,0,e),12,.2,(1,.25,.15))
    cam((0,-.52,e-.03),(0,0,e-.06),42,dof=.42,f=7.,roll=.05);render(f'{OUT}/scare.png',1080,1920,36,70,amb=(.03,.035,.04),exp=.55);print('scare',round(time.time()-t),flush=True)
J=dict(happy=lambda:happy('happy',590,810,28),grave=photo_,scare=yell,
 cover=lambda:lit('cover',1080,1920,40,72,{'mouth-corner-puller':1.,'mouth-elevation':.25,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5},[(-.20,-.78,.12,4.6,.14,(.72,1.,.90)),(-.12,-.72,-.42,2.6,.12,(.55,1,.85)),(.8,.4,.2,20,.2,(.25,1,.70)),(-.6,.8,.6,22,.3,(.7,.9,1))],a=-.10,nod=.0,cov=-.18,exp=.6),
 soft=lambda:lit('soft',1080,1920,28,62,{'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.,'mouth-corner-puller':.35,'eye-left-opened-up':.2,'eye-right-opened-up':.2},[(.6,-.7,.12,15,.45,(.45,.68,1)),(-.6,-.6,-.1,4,.4,(.5,.62,1)),(-.4,.8,.5,28,.3,(1,.70,.42))],a=-.12,lens=72,cov=-.55))
for w in _a.split(','):
    if w in J:J[w]()
