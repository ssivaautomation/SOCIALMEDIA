"""Victor (father) and Leo (son) for UNSENT. MakeHuman body + its public-domain skins and clothes."""
import sys,os,json;K='/home/claude/kit';sys.path.insert(0,K)
src=open(K+'/anna.py').read()
src=src.replace("d.update(gender=0.0,age=.50,muscle=.45,weight=.40,height=.5,proportions=.9,cupsize=.1,firmness=.6);d['race']=dict(asian=.15,caucasian=.77,african=.08)","d.update(MAC);d['race']=dict(RACE)")
src=src.replace("for l in gzip.open(TD+f+'.target.gz','rt')","for l in gzip.open((TD if '/' not in f else K+'/mpfb2/src/mpfb/data/targets/')+f+'.target.gz','rt')")
# photo skin as base colour
src=src.replace("base=mix((.60,.36,.26,1),(.70,.50,.42,1),pale);c=mix(base,","im=s.n('ShaderNodeTexImage',interpolation='Cubic');im.image=bpy.data.images.load(K+'/mh/'+SKIN,check_existing=True);base=mix(im.outputs[0],(*TONE,1),1.,'MULTIPLY');c=mix(base,")
src=src.replace("mr(nz(14),.45,.75,0,.40)","mr(nz(14),.45,.75,0,.10)").replace("mr(nz(340,2),.66,.78,0,.42)","mr(nz(340,2),.66,.78,0,.16)").replace("mr(at('red'),0,1,0,.24)","mr(at('red'),0,1,0,.10)").replace("mr(at('dark'),0,1,0,.55)","mr(at('dark'),0,1,0,.10)").replace("mr(tex('lips'),0.1,.9,0,.62)","mr(tex('lips'),0.1,.9,0,.12)").replace("mr(at('scalp'),0,1,0,.80)","mr(at('scalp'),0,1,0,SCALP)")
src=src.replace("m=hairmat(.95,.3);S=[]","m=hairmat(*BROW);S=[]").replace("('Melanin Redness',.55)","('Melanin Redness',RED)")
src=src.replace("show=lambda f:(lambda m:(m[2]>nk[2]-.028 and abs(m[0])<.10) or abs(m[0])>wx-.03 or m[2]<.62)(Pz[list(f)].mean(0))","show=lambda f:(lambda m:(m[2]>nk[2]-.10 and abs(m[0])<.085) or m[2]>nk[2]+.02 or abs(m[0])>wx-.035)(Pz[list(f)].mean(0))")
src=src.replace('.3,.7,.36,.52)','.3,.7,.47,.62)').replace('Specular_IOR_Level=.5,Coat_Weight=.08','Specular_IOR_Level=.36,Coat_Weight=.02');exec(compile(src,'anna','exec'))
sh=open(K+'/shots.py').read();exec(sh[sh.index('def tilt('):sh.index('def skirt(')])
RED=.3;BROW=(.95,.3);SCALP=0.;TONE=(1,1,1)
def B(k,w):return {k.replace('#',s):w for s in('l','r')}
WHO=dict(
 victor=dict(mac=dict(gender=1.,age=.80,muscle=.42,weight=1.0,height=.42,proportions=.55,cupsize=.5,firmness=.4),race=dict(asian=.35,caucasian=.50,african=.15),skin='old_lightskinned_male_diffuse2.png',tone=(.93,.95,.97),brow=(.22,.35),red=.1,
  face={**B('cheek/#-cheek-volume-incr',.9),**B('eyes/#-eye-bag-incr',.5),'neck/neck-double-incr':.9,'head/head-age-incr':.9,'head/head-round':.55,'head/head-fat-incr':.5,'nose/nose-scale-horiz-incr':.45,'nose/nose-point-width-incr':.5},suit='male_casualsuit05'),
 leo=dict(mac=dict(gender=1.,age=.60,muscle=.56,weight=.52,height=.60,proportions=.75,cupsize=.5,firmness=.5),race=dict(asian=.35,caucasian=.50,african=.15),skin='middleage_lightskinned_male_diffuse2.png',tone=(.84,.72,.64),brow=(.97,.3),red=.08,
  face={'head/head-round':.15,'head/head-square':.25,'nose/nose-scale-horiz-incr':.25,'chin/chin-width-incr':.3,**B('eyes/#-eye-bag-incr',.15)},suit='male_casualsuit01'))
def plain(name,col,rough=.5,metal=0.):s=N(name);s.set(Base_Color=(*col,1),Roughness=rough,Metallic=metal);return s.m
def clothes(H,name,tint=None,ang=36):
    j=json.load(open(f'{K}/mh/{name}/{name}.json'));co=arms_down(H,H['co'],ang);r=np.array(j['ref_vIdxs']);w=np.array(j['weights']);of=np.array(j['offsets'])*.1;of=np.stack([of[:,0],-of[:,2],of[:,1]],1)
    v=(co[r]*w[:,:,None]).sum(1)+of;f=np.array(j['faces']).reshape(-1,10);uv=np.array(j['uvs'][0]).reshape(-1,2)[f[:,6:10]].reshape(-1,2)
    s=N(name);im=s.n('ShaderNodeTexImage',interpolation='Cubic');im.image=bpy.data.images.load(f"{K}/mh/{name}/textures/{name}_diffuse.png");tc=s.n('ShaderNodeTexCoord').outputs['Object']
    m=s.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');I=[i for i in m.inputs if i.enabled];I[0].default_value=1.;s.t.links.new(im.outputs[0],I[1]);I[2].default_value=(*(tint or (1,1,1)),1)
    wv=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':900.,'Detail':3.}).outputs['Fac'];fo=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':11.,'Detail':5.,'Distortion':.8}).outputs['Fac']
    b1=s.n('ShaderNodeBump',{'Height':fo,'Strength':.35,'Distance':.014}).outputs['Normal'];b3=s.n('ShaderNodeBump',{'Height':im.outputs[0],'Strength':.5,'Distance':.003,'Normal':b1}).outputs['Normal'];b2=s.n('ShaderNodeBump',{'Height':wv,'Strength':.3,'Distance':.0006,'Normal':b3}).outputs['Normal']
    s.set(Base_Color=[o for o in m.outputs if o.enabled][0],Roughness=.82,Sheen_Weight=.15,Normal=b2,Specular_IOR_Level=.25);o=mesh('clothes',v,[tuple(map(int,q[1:5])) for q in f],s.m,2,uv=uv);x=o.modifiers.new('t','SOLIDIFY');x.thickness=.003;x.offset=-1;return o
def strands(H,ok,n,L0,out,wh,rad,mat,name,wild=.16,seed=5,dens=None,bend=.10,lay=.004,shrt=None):
    rg=np.random.default_rng(seed);P,F=H['P2'],H['F2'];cen=H['cen'];ar=np.array([np.linalg.norm(np.cross(P[F[i][1]]-P[F[i][0]],P[F[i][-1]]-P[F[i][0]])) for i in ok]);S=[];k=10;cl=rg.normal(size=(400,3))*wild*.9;ch=rg.choice(len(ok),n*2,p=ar/ar.sum())
    bv=BVHTree.FromPolygons([tuple(map(float,q)) for q in P],[tuple(f) for f in F])
    for c in ch:
        f=F[ok[c]];w=rg.dirichlet(np.ones(len(f)));p=(P[list(f)]*w[:,None]).sum(0)
        if dens is not None and rg.random()>dens(p):continue
        nr=p-cen;nr/=np.linalg.norm(nr);h=wh(p) if callable(wh) else np.array(wh,float);g=cl[int((p[0]*80+50)//1*7+(p[1]*80+90)//1*13+(p[2]*80)//1)%400];v=nr*out+h+g+rg.normal(size=3)*wild;v/=np.linalg.norm(v);L=L0*(.6+.6*rg.random());q=p-nr*.0008;s=[];sd=shrt(p) if shrt else 1.;L*=sd
        lift=.0006+lay*sd*rg.random()**1.5
        for a in range(k):
            s.append(q.copy());v=v+h*bend;v/=np.linalg.norm(v);q=q+v*L/(k-1);lo,no,_,_=bv.find_nearest(Vector(q),.06)
            if lo is not None:
                no=np.array(no);no=no if no@nr>0 else -no;ds=(q-np.array(lo))@no;m_=lift*min(1,(a+1)/4)
                if ds<m_:q=q+no*(m_-ds);v=v-no*min(0,v@no);v/=np.linalg.norm(v)
        S.append(s)
        if len(S)>=n:break
    return curves(name,np.array(S),rad,mat)
def areas(H):
    e=(H['el']+H['er'])/2;H['e']=e
    if 'P2' not in H:
        from PIL import Image
        dg=bpy.context.evaluated_depsgraph_get();me=H['bod'].evaluated_get(dg).to_mesh();q=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',q);q=q.reshape(-1,3);H['P2']=q.copy();H['F2']=[tuple(p.vertices) for p in me.polygons if q[p.vertices[0]][2]>e[2]-.16]
        im=np.asarray(Image.open(K+'/mpfb2/src/mpfb/data/textures/mpfb_lips.jpg').convert('L'))/255.;uv=me.uv_layers[0].data;L=[]
        for p in me.polygons:
            if p.center[2]>e[2]-.12 and p.center[1]<e[1]+.01 and abs(p.center[0])<.04:
                u=uv[p.loop_indices[0]].uv
                if im[min(im.shape[0]-1,int((1-u[1])*im.shape[0])),min(im.shape[1]-1,int(u[0]*im.shape[1]))]>.5:L.append(p.center[:])
        L=np.array(L);H['lip']=np.array([0,L[:,1].min(),(L[:,2].min()+L[:,2].max())/2]);H['liph']=(L[:,2].max()-L[:,2].min())/2;H['lipw']=abs(L[:,0]).max();print('lips',H['lip']-e,H['liph'],H['lipw'])
    P,F=H['P2'],H['F2'];H['cen']=np.array([0,e[1]+.095,e[2]+.03]);return e,np.array([P[list(f)].mean(0) for f in F])
def scalp(H,dens):
    me=H['bod'].data;e=H['e'];cen=H['cen'];me.attributes['scalp'].data.foreach_set('value',np.array([dens(np.array(v.co))*(0 if abs(v.co.x)>.070 and abs(v.co.z-e[2]+.016)<.034 and abs(v.co.y-cen[1])<.04 else 1) if v.co.z>e[2]-.06 else 0. for v in me.vertices],np.float32))
def headhair(H,who):
    e,fc=areas(H);cen=H['cen'];d=fc-cen;ear=(abs(fc[:,0])>.070)&(abs(fc[:,2]-e[2]+.016)<.034)&(d[:,1]<.035)&(d[:,1]>-.045)
    near=[i for i in range(len(fc)) if fc[i,2]>e[2]-.07 and np.linalg.norm(d[i])<.18 and not ear[i]]
    def dens(p):
        x=abs(p[0]);dy=p[1]-cen[1];hl=e[2]+.070+.010*np.clip((x-.022)/.02,0,1)-.062*np.clip((x-.040)/.022,0,1)-(.040*np.clip((x-.060)/.006,0,1) if who=='leo' else 0)   # forehead line, slight temple recession, sideburn
        bk=e[2]-.045+.03*np.clip((.05-dy)/.04,0,1);t=np.clip((dy+.035)/.03,0,1);lim=hl*(1-t)+bk*t;return float(np.clip((p[2]-lim)/.014,0,1))**.8
    if who=='leo':
        
        at=H['bod'].data.attributes['scalp'];at.data.foreach_set('value',np.array([dens(q)*(0 if abs(q[0])>.070 and abs(q[2]-e[2]+.016)<.034 and abs(q[1]-cen[1])<.04 else 1) if q[2]>e[2]-.06 else 0. for q in H['P']],np.float32)) if len(at.data)==len(H['P']) else scalp(H,dens)
        def way(p):
            t=float(np.clip((p[2]-e[2]-.055)/.050,0,1));t=t*t*(3-2*t);fr=float(np.clip((cen[1]-p[1]+.01)/.05,0,1));return np.array([.22*t+.25*np.sign(p[0])*(1-t),(.45-.60*fr)*t+.40*(1-t),.34*t-.80*(1-t)])
        strands(H,near,95000,.030,.36,way,.00006,hairmat(1.,.32),'hair',.15,dens=dens,lay=.013,shrt=lambda p:float(.28+.72*np.clip((p[2]-e[2]-.050)/.045,0,1)))
    else:strands(H,near,42000,.016,.42,lambda p:np.array([0,.35,-.75]),.000062,hairmat(.10,.35),'hair',.13,dens=dens,lay=.007)
def beard(H,n,L,mat,tash=False,name='beard'):
    e,fc=areas(H);z=H['lip'][2];lh,lw=H['liph'],H['lipw'];P=H['P2'];nz=.020
    ok=[i for i in range(len(fc)) if z-.075<fc[i,2]<e[2]+.01 and abs(fc[i,0])<.095 and fc[i,1]<e[1]+.075]
    def dens(p):
        x=abs(p[0]);dz=p[2]-z
        if tash:return float(np.clip((lw+.008-x)/.006,0,1)*np.clip((dz-lh*(1-(min(x,lw)/lw)**2)+.001)/.002,0,1)*np.clip((lh+.0165-x*.30-dz)/.004,0,1))
        lip=(x/(lw+.002))**2+(dz/(lh+.0015))**2;up=.002+.85*max(0,x-.030)
        r=np.clip((lip-1.)/.35,0,1)*np.clip((up-dz)/.014,0,1)
        if dz>0 and x<lw+.010:r=np.clip((lip-1.)/.35,0,1)*np.clip((lh+.013-dz)/.004,0,1)
        r*=np.clip((dz+.060)/.014,0,1)*(1. if p[1]<H['lip'][1]+.045 or (x>.045 and p[1]<H['lip'][1]+.085 and dz>-.048) else 0.)
        return float(r)
    strands(H,ok,n,L,.30 if tash else .45,(lambda p:np.array([np.sign(p[0])*.75,-.25,-.55])) if tash else (0,-.05,-.55),.000055 if not tash else .00008,mat,name,.10 if tash else .08,seed=8,dens=dens,lay=.0045 if tash else .0016)
def glasses(H,R=.0265,col=(.02,.016,.014)):
    P=H['P'];e=(H['el']+H['er'])/2;dx=abs(H['el'][0]-H['er'][0])/2;nb=P[(abs(P[:,0])<.004)&(abs(P[:,2]-e[2]-.004)<.006)][:,1].min();y=min(nb-.004,P[(abs(abs(P[:,0])-dx)<.03)&(abs(P[:,2]-e[2])<.03)][:,1].min()-.004);f=plain('frame',col,.22);z=e[2]-.004
    g=N('lens');g.t.nodes.remove(g.b);mx=g.n('ShaderNodeMixShader',{'Fac':g.n('ShaderNodeMath',{0:g.n('ShaderNodeFresnel',{'IOR':1.35}).outputs[0],1:.55},operation='MULTIPLY').outputs[0]});g.t.links.new(g.n('ShaderNodeBsdfTransparent').outputs[0],mx.inputs[1]);g.t.links.new(g.n('ShaderNodeBsdfGlossy',{'Roughness':.02}).outputs[0],mx.inputs[2]);g.t.links.new(mx.outputs[0],g.out.inputs[0])
    for s in(-1,1):
        c=(s*(dx+.0015),y+.001,z);rot=(math.pi/2,0,s*.07);bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=.0017,major_segments=128,minor_segments=20,location=c,rotation=rot);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(f)
        bpy.ops.mesh.primitive_circle_add(vertices=96,radius=R,fill_type='NGON',location=c,rotation=rot);o=bpy.context.object;o.data.materials.append(g.m);o.visible_shadow=False
    def wire(pts,r):
        cu=bpy.data.curves.new('w','CURVE');cu.dimensions='3D';sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
        for b,p in zip(sp.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
        cu.bevel_depth=r;cu.bevel_resolution=6;o=bpy.data.objects.new('w',cu);bpy.context.collection.objects.link(o);cu.materials.append(f)
    i=dx+.0015-R;wire([(-i,y,z+.006),(0,y-.003,z+.010),(i,y,z+.006)],.0016);hw=abs(P[(abs(P[:,2]-e[2])<.012)&(P[:,1]>e[1]+.018)&(P[:,1]<e[1]+.034)][:,0]).max()
    for s in(-1,1):wire([(s*(dx+R),y+.003,z+.006),(s*(hw+.001),y+.022,z+.008),(s*(hw+.003),e[1]+.055,z+.008),(s*(hw-.002),e[1]+.095,z+.004)],.0015)
def cap(H,col=(.055,.060,.050)):
    P=H['P'];e=(H['el']+H['er'])/2;cen=np.array([0,e[1]+.095,e[2]+.03]);z0=e[2]+.046;top=P[:,2].max()+.016;n=96;rows=26;hd=P[(P[:,2]>z0-.03)];V=[];Q=[]
    a=np.arctan2(hd[:,1]-cen[1],hd[:,0]);r=np.hypot(hd[:,1]-cen[1],hd[:,0]);A=np.linspace(0,2*np.pi,n,endpoint=False);near=hd[:,2]<z0+.03;R0=np.array([max(r[near][np.abs((a[near]-t+np.pi)%(2*np.pi)-np.pi)<.16].max(initial=.07),.07) for t in A]);R0=np.convolve(np.r_[R0[-6:],R0,R0[:6]],np.hanning(13)/np.hanning(13).sum(),'valid')+.0075
    dip=lambda t:-.022*np.sin(t)           # back sits lower than the front
    for i in range(rows):
        u=i/(rows-1);k=(1-u**2.6)**(1/2.1) if u<1 else .0;k=max(k,.02)
        for t,R_ in zip(A,R0):V.append((R_*k*1.01*np.cos(t),cen[1]+R_*k*np.sin(t),z0+(top-z0)*u+dip(t)*(1-u)**1.5))
    for i in range(rows-1):
        for j in range(n):Q.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    s=N('cap');tc=s.n('ShaderNodeTexCoord').outputs['Object'];w1=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1100.,'Detail':2.}).outputs['Fac'];w2=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':16.,'Detail':6.}).outputs['Fac'];cr=s.n('ShaderNodeValToRGB',{'Fac':w2});E=cr.color_ramp.elements;E[0].position=.3;E[1].position=.8;E[0].color=(*col,1);E[1].color=(*(c*1.9 for c in col),1)
    s.set(Base_Color=cr.outputs[0],Roughness=.9,Sheen_Weight=.25,Specular_IOR_Level=.2,Normal=s.n('ShaderNodeBump',{'Height':w1,'Strength':.45,'Distance':.0007,'Normal':s.n('ShaderNodeBump',{'Height':w2,'Strength':.5,'Distance':.008}).outputs['Normal']}).outputs['Normal'])
    o=mesh('cap',V,Q,s.m,1);x=o.modifiers.new('t','SOLIDIFY');x.thickness=.003
    # peak
    V=[];Q=[];m=40;L=12;sp=1.02
    for i in range(L):
        u=i/(L-1)
        for j in range(m):
            v=(j/(m-1)*2-1);t=-math.pi/2+v*sp;R_=np.interp(t%(2*np.pi),A,R0,period=2*np.pi);out=.066*math.sqrt(max(0,1-abs(v)**2.6))*u;x_,y_=(R_-.001)*math.cos(t),cen[1]+(R_-.001)*math.sin(t)
            V.append((x_*(1+.10*u*(1-abs(v))),y_-out,z0+dip(t)+.002-.20*out-.16*abs(x_)**2/.07*u-.0))
    for i in range(L-1):
        for j in range(m-1):Q.append((i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))
    o=mesh('peak',V,Q,s.m,2);x=o.modifiers.new('t','SOLIDIFY');x.thickness=.0035
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.006,location=(0,cen[1],top+.002));o=bpy.context.object;o.scale=(1,1,.5);o.data.materials.append(s.m)
def person(who,look,expr={},turn=0,nod=0,ang=36,hat=True):
    """build Victor or Leo at the origin, facing -Y. Same settings every time, so they match in every clip."""
    w=WHO[who];g=globals();g.update(MAC=w['mac'],RACE=w['race'],SKIN=w['skin'],TONE=w['tone'],BROW=w['brow'],RED=w['red'],SCALP=.80 if who=='leo' else 0.);H=human({**w['face'],**expr})
    if turn or nod:tilt(H,turn,nod)
    b=body(H);H['bod']=b;eyes(H,look=look,iris=(.11,.055,.025));brows_lashes(H,b);clothes(H,w['suit'],ang=ang);headhair(H,who)
    if who=='victor':beard(H,20000,.019,hairmat(.13,.35),True,'tash');beard(H,9000,.0028,hairmat(.12,.4),name='stubble');glasses(H);cap(H) if hat else None
    else:beard(H,26000,.0065,hairmat(.96,.35))
    return H,(H['el']+H['er'])/2
