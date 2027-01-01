# new Anna stills for part 6 (test quickly with Q=.25). usage: OUT=$PWD/img python3 shots.py cover,sad,...
import sys;sys.path.insert(0,'/home/claude/kit');_a=sys.argv[1];sys.argv=['x','none'];from shots import *
def lit(name,w,h,spp,pct,expr,L,a=.0,nod=0,lens=86,dist=.84,cov=-.05,exp=.6,roll=0,part=-.018,n=26000):
    t=time.time();reset();H=anna((0,-dist,1.48),a,nod,expr,n=int(n*max(QQ,.4)),cover=cov,part=part,full=False);e=H['el'][2]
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
QQ=float(os.environ.get('Q','1'))
def slab(x0,x1,y0,y1,z0,z1,mat,sm=0):
    V=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];o=mesh('b',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,0,False)
    if sm:m=o.modifiers.new('b','BEVEL');m.width=sm;m.segments=3
    return o
def glowm(name,col,p):
    m=N(name);m.set(Base_Color=(0,0,0,1),Emission_Color=(*col,1),Emission_Strength=p);return m.m
def wood(name='wd',k=1.):return flat(name,(.10*k,.040*k,.018*k),.42,.002,9,(.035*k,.012*k,.006*k))
def metal(name,col,r=.28):
    m=N(name);m.set(Base_Color=(*col,1),Metallic=1.,Roughness=r);return m.m
def peek(a=.17,cv=-.42,f=1,nm='cover',part=.018):
    "Anna leaning out from behind the bedroom door, one eye showing"
    t=time.time();reset();H=anna((.02*f,-.84,1.49),a,0,{'mouth-corner-puller':1.,'mouth-elevation':.3,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.55,'eyebrows-right-down':.55},n=int(26000*max(QQ,.4)),cover=cv,part=part,full=False);e=H['el'][2]
    F=lambda x0,x1:sorted((x0*f,x1*f));d=wood('door',1.7);slab(*F(.022,.9),-.215,-.170,e-1.2,e+1.2,d,.004);slab(*F(.060,.068),-.219,-.214,e-1.2,e+1.2,flat('gr',(.012,.006,.004)))
    slab(-3,3,2.4,2.5,e-2,e+2,flat('wl',(.55,.34,.18)));light('AREA',(-.9*f,1.7,e+.2),(-.4*f,2.4,e),2.2,.4,(1,.55,.22))
    for x,y,z,p,s_,c in((-.52,-.55,-.30,3.4,.10,(1,.60,.30)),(-.20,-.74,.02,.5,.10,(.6,.8,1)),(-.75,.55,.35,13,.25,(1,.52,.20)),(.50,-1.2,.35,3.,.5,(.35,.55,1))):light('AREA',(x*f,y,e+z),(0 if x<0 else .25*f,-.05 if y<0 else 0,e-.03),p,s_,c)
    cam((0,-.84,e-.02),(0,0,e-.055),84,dof=.725,f=5.,roll=-.05*f);render(f'{OUT}/{nm}.png',1080,1920,int(44*max(QQ,.25)),int(74*QQ),amb=(.004,.004,.006),exp=.6);print('cover',round(time.time()-t),flush=True)
def slot():
    "the letter slot in the front door, from inside: shut, then two eyes"
    t=time.time();reset();H=anna((.0,-.62,1.50),.0,0,{'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.8,'eyebrows-right-down':.8},n=11000,cover=-1.1,part=.0,full=False);e=H['el'][2]+.002
    d=wood('door',1.5);b=metal('brass',(.62,.40,.14));w,h=.066,.027;y0,y1=-.205,-.165
    for q in((-.8,-w,e-1.2,e+1.2),(w,.8,e-1.2,e+1.2),(-w,w,e+h,e+1.2),(-w,w,e-1.2,e-h)):slab(q[0],q[1],y0,y1,q[2],q[3],d)
    f=.013
    for q in((-w-f,-w+.001,e-h-f,e+h+f),(w-.001,w+f,e-h-f,e+h+f),(-w,w,e+h-.001,e+h+f),(-w,w,e-h-f,e-h+.001)):slab(q[0],q[1],y0-.007,y0+.004,q[2],q[3],b,.002)
    for x in(-w-.0065,w+.0065):bpy.ops.mesh.primitive_uv_sphere_add(radius=.0042,location=(x,y0-.007,e));bpy.context.object.data.materials.append(b)
    for z in(.20,-.20):slab(-.16,.16,y0-.006,y0,e+z-.004,e+z+.004,flat('g',(.02,.008,.005)))
    light('AREA',(-.35,-.75,e+.45),(0,-.2,e),2.4,.25,(1,.62,.34));light('AREA',(.4,-.8,e-.3),(0,-.2,e),1.6,.3,(.40,.60,1))
    A_=[light('AREA',(x,-.150,e+z),(-x*.2,-.09,e),p,.04,(.80,.92,1)) for x,z,p in((-.055,-.050,.065),(.055,-.050,.065),(0,.055,.03))]
    cam((0,-.70,e-.01),(0,-.2,e-.012),55,dof=.58,f=9.,roll=.02);K=dict(w=1080,h=1920,spp=int(40*max(QQ,.25)),pct=int(74*QQ),amb=(.004,.004,.006),exp=.6)
    render(f'{OUT}/slot1.png',**K)
    fl=slab(-w,w,y0-.004,y0,e-h,e+h,metal('br2',(.50,.32,.11),.5),.002);render(f'{OUT}/slot0.png',**K);print('slot',round(time.time()-t),flush=True)
def room():
    "the bedroom door at the end of the hall: dark, then lit, then with her in it"
    t=time.time();reset();wl=flat('wl',(.20,.21,.24),.9,.001,30);tr=flat('tr',(.34,.31,.27),.5);d=wood('door',2.2);fl=N('fl');tc=fl.n('ShaderNodeTexCoord').outputs['Object'];br=fl.n('ShaderNodeTexBrick',{'Vector':fl.n('ShaderNodeMapping',{'Vector':tc,'Rotation':(0,0,math.pi/2)}).outputs[0],'Scale':1.,'Mortar Size':.004,'Brick Width':1.3,'Row Height':.13});br.inputs['Color1'].default_value=(.20,.090,.038,1);br.inputs['Color2'].default_value=(.13,.055,.024,1);br.inputs['Mortar'].default_value=(.01,.005,.003,1);fl.set(Base_Color=br.outputs[0],Roughness=.28)
    slab(-3,3,-5,4,-.1,0,fl.m);slab(-3,3,-5,4,2.5,2.6,wl);slab(-.95,-.85,-5,0,0,2.5,wl);slab(.85,.95,-5,0,0,2.5,wl)
    slab(-.95,-.42,0,.1,0,2.5,wl);slab(.42,.95,0,.1,0,2.5,wl);slab(-.42,.42,0,.1,2.05,2.5,wl)
    for x in(-.47,.42):slab(x,x+.05,-.02,.12,0,2.10,tr,.004)
    slab(-.47,.47,-.02,.12,2.05,2.11,tr,.004)
    for x in(-.85,.83):slab(x,x+.02,-5,0,0,.13,tr)
    slab(-2.2,-2.1,.1,4,0,2.5,wl);slab(2.1,2.2,.1,4,0,2.5,wl);slab(-2.2,2.2,3.6,3.7,0,2.5,wl)
    # picture frames on the wall
    for y in(-1.9,-1.0):slab(-.85,-.83,y,y+.42,1.25,1.80,tr,.004);slab(-.835,-.825,y+.05,y+.37,1.30,1.75,flat('pi',(.05,.07,.10),.3))
    o=slab(0,.83,-.02,.02,0,2.03,d,.004);o.location=(-.42,.08,0);k=slab(.74,.79,-.09,.09,.98,1.03,metal('br',(.6,.42,.18)),.01);k.location=o.location
    def ang(a):o.rotation_euler=k.rotation_euler=(0,0,a)
    ang(math.radians(48))
    light('AREA',(0,-4.2,2.3),(0,-1,.6),26,.8,(.35,.52,1));light('AREA',(-.5,-2.2,2.4),(-.2,0,.6),5,.5,(.35,.52,1))
    cam((.10,-3.1,1.30),(.04,0,1.08),33);K=dict(w=1080,h=1920,spp=int(48*max(QQ,.25)),pct=int(74*QQ),amb=(.006,.008,.014),exp=.75);render(f'{OUT}/room0.png',**K)
    L=[light('AREA',(.9,2.6,1.5),(.0,0,.6),130,.45,(1,.60,.27)),light('AREA',(-.4,2.2,2.3),(-.2,3.6,1.2),90,.6,(1,.55,.24))];render(f'{OUT}/room1.png',**K)
    ang(math.radians(80));bk=flat('blk',(.012,.010,.010));_,A=place(lambda:anna((.1,-3,1.4),.13,.02,{},n=int(14000*max(QQ,.4)),cover=-.1),.10,1.0,1.)
    light('AREA',(.35,-.6,1.9),(.1,1,1.5),.5,.2,(1,.55,.35));render(f'{OUT}/room2.png',**K);print('room',round(time.time()-t),flush=True)
S_=lambda k:int(k*max(QQ,.25));P_=lambda k:int(k*QQ)
BL,RD=(.25,.50,1),(1,.16,.09)
def cov_():
    lit('cover',1080,1920,S_(40),P_(74),{'mouth-corner-puller':.55,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':1.,'eyebrows-right-down':1.},[(-.72,-.30,-.05,13,.12,BL),(.72,-.30,-.05,14,.12,RD),(0,-.80,-.30,.55,.08,(1,.9,.8)),(-.5,.7,.5,7,.2,BL),(.5,.7,.5,7,.2,RD)],a=.0,part=0,cov=-.55,lens=88,exp=.62)
def left():
    lit('left',1080,1920,S_(36),P_(70),{'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.,'mouth-corner-puller':.25,'eye-left-opened-up':.3,'eye-right-opened-up':.3},[(-.60,-.62,.16,15,.22,(.34,.58,1)),(-.10,-.80,-.25,1.1,.12,(.55,.75,1)),(-.7,.7,.4,20,.25,(.35,.55,1))],a=.07,part=.018,cov=-.5,lens=80,exp=.62)
def right():
    lit('right',1080,1920,S_(36),P_(70),{'mouth-corner-puller':1.,'mouth-elevation':.25,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.5,'eyebrows-right-down':.5},[(.60,-.60,-.06,15,.20,(1,.20,.11)),(.10,-.80,.20,.9,.10,(1,.75,.60)),(.7,.7,.4,22,.25,(1,.18,.10))],a=-.09,cov=-.5,lens=80,exp=.62)
def yell6():
    t=time.time();reset();H=anna((.02,-.44,1.47),.20,.02,{'mouth-open':1.,'mouth-corner-puller':.7,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':1.,'eyebrows-right-down':1.},n=int(24000*max(QQ,.4)),cover=-.42,part=.018,full=False);e=H['el'][2]
    for x,y,z,p,s_,c in((-.35,-.75,.25,3.2,.14,(.45,.65,1)),(.35,-.75,-.30,4.2,.12,RD),(0,-.7,-.02,.7,.08,(.9,.95,1)),(-.7,.6,.3,16,.2,BL),(.8,.5,.3,18,.2,RD)):light('AREA',(x,y,e+z),(0,0,e-.04),p,s_,c)
    cam((.02,-.47,e-.06),(0,0,e-.07),40,dof=.38,f=7.,roll=-.09);render(f'{OUT}/scare.png',1080,1920,S_(36),P_(70),amb=(.02,.02,.03),exp=.6);print('scare',round(time.time()-t),flush=True)
def hallway(front=True):
    wl=flat('wl',(.20,.21,.24),.9,.001,30);tr=flat('tr',(.34,.31,.27),.5);fl=N('fl');tc=fl.n('ShaderNodeTexCoord').outputs['Object'];br=fl.n('ShaderNodeTexBrick',{'Vector':fl.n('ShaderNodeMapping',{'Vector':tc,'Rotation':(0,0,math.pi/2)}).outputs[0],'Scale':1.,'Mortar Size':.004,'Brick Width':1.3,'Row Height':.13});br.inputs['Color1'].default_value=(.20,.090,.038,1);br.inputs['Color2'].default_value=(.13,.055,.024,1);br.inputs['Mortar'].default_value=(.01,.005,.003,1);fl.set(Base_Color=br.outputs[0],Roughness=.28)
    slab(-3,3,-5,4,-.1,0,fl.m);slab(-3,3,-5,4,2.5,2.6,wl);slab(-.95,-.85,-5,0,0,2.5,wl);slab(.85,.95,-5,0,0,2.5,wl)
    slab(-.95,-.42,0,.1,0,2.5,wl);slab(.42,.95,0,.1,0,2.5,wl);slab(-.42,.42,0,.1,2.05,2.5,wl)
    for x in(-.47,.42):slab(x,x+.05,-.02,.12,0,2.10,tr,.004)
    slab(-.48,.48,-.024,.124,2.05,2.115,tr,.004)
    for x in(-.85,.83):slab(x,x+.02,-5,0,0,.13,tr)
    return wl,tr
def door():
    "the front door from inside: shut, handle moving (close), then open a little with her behind it"
    t=time.time();reset();hallway();d=flat('door',(.16,.062,.028),.42,.002,9,(.10,.038,.017));b=metal('brass',(.62,.40,.14));dk=flat('g',(.02,.008,.005))
    slab(-1.3,1.3,2.,2.1,0,2.5,flat('out',(.02,.008,.008)))
    PT=[];piv=(-.42,.06,0)
    def dp(*q,mat=None,sm=0):
        if mat is None:q,mat=q[:-1],q[-1]
        o=slab(*q,mat,sm);o.location=piv;PT.append(o);return o
    dp(0,.83,-.025,.025,.012,2.04,d,sm=.004)
    for z0,z1 in((.18,.80),(1.28,1.90)):
        for x0,x1 in((.10,.38),(.45,.73)):dp(x0,x1,-.030,-.02,z0,z1,d,sm=.008);[dp(*q,mat=dk) for q in((x0-.006,x0,-.029,-.02,z0,z1),(x1,x1+.006,-.029,-.02,z0,z1),(x0,x1,-.029,-.02,z0-.006,z0),(x0,x1,-.029,-.02,z1,z1+.006))]
    dp(.33,.50,-.034,-.02,1.02,1.08,b,sm=.003);dp(.345,.485,-.036,-.02,1.035,1.065,dk)
    hx_,hz=.765,1.02;dp(.735,.795,-.032,-.02,.90,1.12,b,sm=.006);dp(.758,.772,-.034,-.02,.935,.960,dk)
    hp=(piv[0]+hx_,piv[1]-.03,hz);HD=[]
    for q in((-.012,.012,-.052,.0,-.012,.012),(-.135,.014,-.062,-.040,-.011,.011)):o=slab(*q,b,.008);o.location=hp;HD.append(o)
    def turn(a):
        for o in HD:o.rotation_euler=(0,-a,0)
    warm=[light('AREA',(.1,-1.6,2.42),(.05,-.6,.6),30,.5,(1,.68,.38)),light('AREA',(-.3,-3.6,2.2),(.1,0,1.1),16,.6,(1,.66,.40))]
    light('AREA',(.0,.5,.05),(.0,-.6,.0),26,.5,RD)
    K=dict(w=1080,h=1920,pct=P_(74),amb=(.006,.007,.012))
    cam((.20,-3.0,1.30),(.02,0,1.08),32);render(f'{OUT}/door0.png',spp=S_(44),exp=.6,**K)
    light('AREA',(-.25,-.55,1.35),(.33,0,1.0),2.6,.15,(1,.25,.14));cam((.02,-.62,1.13),(.285,0,1.005),46,dof=.66,f=5.)
    for i,a in enumerate((0,22,46)):turn(math.radians(a));render(f'{OUT}/hand{i}.png',spp=S_(40),exp=.6,**K)
    for o in PT+HD:
        r=math.radians(-36)
        if o in PT:o.rotation_euler=(0,0,r)
        else:
            x,y=hp[0]-piv[0],hp[1]-piv[1];o.location=(piv[0]+x*math.cos(r)-y*math.sin(r),piv[1]+x*math.sin(r)+y*math.cos(r),hz);o.rotation_euler=(0,0,r)
    for l in warm:l.hide_render=True
    light('AREA',(-.3,-3.4,2.3),(.1,0,1.1),15,.7,(.30,.48,1))
    bk=flat('blk',(.012,.010,.010));_,A=place(lambda:anna((.1,-3,1.35),.10,.02,{'eye-left-opened-up':1.,'eye-right-opened-up':1.,'mouth-corner-puller':.8},n=int(14000*max(QQ,.4)),cover=-.3,part=.018),.345,.42,1.)
    light('AREA',(.50,-.35,1.15),(.34,.4,1.45),1.3,.12,(1,.55,.45));light('AREA',(.9,1.5,1.9),(.3,.4,1.3),46,.4,RD)
    cam((.24,-3.0,1.30),(.06,0,1.08),32);render(f'{OUT}/door1.png',spp=S_(48),exp=.75,**K);print('door',round(time.time()-t),flush=True)
def bed():
    "she stands in the lit bedroom doorway, seen low and nearer than in part 5"
    t=time.time();reset();wl,tr=hallway();slab(-2.2,-2.1,.1,4,0,2.5,wl);slab(2.1,2.2,.1,4,0,2.5,wl);slab(-2.2,2.2,3.6,3.7,0,2.5,wl)
    o=slab(0,.83,-.02,.02,0,2.03,wood('door',2.2),.004);o.location=(-.42,.08,0);o.rotation_euler=(0,0,math.radians(84))
    light('AREA',(0,-4.2,2.3),(0,-1,.6),22,.8,(.35,.52,1));light('AREA',(.9,2.6,1.5),(0,0,.6),120,.45,(1,.60,.27));light('AREA',(-.4,2.2,2.3),(-.2,3.6,1.2),90,.6,(1,.55,.24))
    place(lambda:anna((-.2,-3,1.2),-.08,.03,{'eyebrows-left-inner-up':.8,'eyebrows-right-inner-up':.8},n=int(15000*max(QQ,.4)),cover=-.35),.06,.35,1.)
    light('AREA',(-.35,-1.1,1.7),(.05,.3,1.35),2.4,.25,(.55,.70,1))
    cam((-.28,-2.0,.95),(.05,.3,1.12),33);render(f'{OUT}/bed.png',1080,1920,S_(48),P_(74),amb=(.006,.008,.014),exp=.7);print('bed',round(time.time()-t),flush=True)
J=dict(happy=lambda:happy('happy',590,810,S_(28)),cover=cov_,left=left,right=right,scare=yell6,door=door,bed=bed)
for w in _a.split(','):
    if w in J:J[w]()
