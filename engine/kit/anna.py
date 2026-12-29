"""Realistic Anna: MakeHuman (CC0) body, own skin/eyes/hair/coat, rendered with Blender Cycles."""
import os;K=os.environ.get('KIT','/home/claude/kit');os.environ['BLENDER_USER_EXTENSIONS']=K+'/ext';os.environ['BLENDER_USER_CONFIG']=K+'/cfg'
import bpy,addon_utils,importlib,numpy as np,math,gzip,sys
from mathutils import Vector,noise
from mathutils.bvhtree import BVHTree
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
    except Exception:pass
class N:
    """tiny node helper"""
    def __init__(s,name):s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes.get('Principled BSDF');s.out=s.t.nodes.get('Material Output')
    def n(s,ty,inp={},**k):
        x=s.t.nodes.new(ty)
        for a,b in k.items():setattr(x,a,b)
        for a,b in inp.items():
            if isinstance(b,bpy.types.NodeSocket):s.t.links.new(b,x.inputs[a])
            else:x.inputs[a].default_value=b
        return x
    def set(s,**k):
        for a,b in k.items():
            a=a.replace('_',' ')
            if isinstance(b,bpy.types.NodeSocket):s.t.links.new(b,s.b.inputs[a])
            else:s.b.inputs[a].default_value=b
def attr_col(me,name,v):
    a=me.attributes.new(name,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(v,np.float32))
def human(expr={}):
    P='bl_ext.user_default.mpfb.services.';H=importlib.import_module(P+'humanservice').HumanService;T=importlib.import_module(P+'targetservice').TargetService
    d=T.get_default_macro_info_dict();d.update(gender=0.0,age=.50,muscle=.45,weight=.40,height=.5,proportions=.9,cupsize=.1,firmness=.6);d['race']=dict(asian=.15,caucasian=.77,african=.08)
    o=H.create_human(macro_detail_dict=d,mask_helpers=False,feet_on_ground=True,scale=.1)
    dg=bpy.context.evaluated_depsgraph_get();me=o.evaluated_get(dg).to_mesh();n=len(me.vertices);co=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3).copy()
    TD=K+'/mpfb2/src/mpfb/data/targets/expression/units/caucasian/'
    for f,w in expr.items():
        for l in gzip.open(TD+f+'.target.gz','rt'):
            q=l.split()
            if len(q)==4 and q[0]!='#':i=int(q[0]);x,y,z=(float(a)*.1*w for a in q[1:]);co[i]+=(x,-z,y)
    faces=[tuple(p.vertices) for p in me.polygons];G={g.name:g.index for g in o.vertex_groups};VG={}
    for v in o.data.vertices:
        for g in v.groups:
            if g.weight>.4:VG.setdefault(g.group,[]).append(v.index)
    grp=lambda k:np.array(sorted(VG.get(G[k],[])));nm=[g for g in G];uv=np.zeros(len(me.loops)*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv)
    R=dict(co=co,faces=faces,grp=grp,names=nm,uv=uv.reshape(-1,2),loops=[tuple(p.loop_indices) for p in me.polygons]);bpy.data.objects.remove(o);return R
def mesh(name,co,faces,mat=None,sub=0,smooth=True,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,c)) for c in co],[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if mat:me.materials.append(mat)
    if uv is not None:me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    if sub:m=o.modifiers.new('s','SUBSURF');m.levels=sub;m.render_levels=sub
    return o
def pick(H,keep):
    """sub-mesh with faces whose vertices are all in keep"""
    k=np.zeros(len(H['co']),bool);k[keep]=True;F=[f for f in H['faces'] if all(k[i] for i in f)];L=[l for f,l in zip(H['faces'],H['loops']) if all(k[i] for i in f)];u=np.unique([i for f in F for i in f]);r={a:b for b,a in enumerate(u)}
    return u,[tuple(r[i] for i in f) for f in F],H['uv'][[i for l in L for i in l]]
def arms_down(H,co,ang=36):
    c=co.copy()
    for s in(1,-1):
        a=co[H['grp']('joint-l-shoulder' if s>0 else 'joint-r-shoulder')].mean(0);x=co[:,0]*s;w=ss(a[0]*s-.035,a[0]*s+.045,x)*(co[:,2]>a[2]-.62)*(x>.10);t=math.radians(ang)*w*s;d=co-a;m=w>0;c[m,0]=(a[0]+d[:,0]*np.cos(t)+d[:,2]*np.sin(t))[m];c[m,2]=(a[2]-d[:,0]*np.sin(t)+d[:,2]*np.cos(t))[m]
    return c
def normals(co,faces):
    n=np.zeros_like(co)
    for f in faces:
        q=np.cross(co[f[1]]-co[f[0]],co[f[-1]]-co[f[0]])
        for i in f:n[i]+=q
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
def skin(pale=.35):
    s=N('skin');tc=s.n('ShaderNodeTexCoord').outputs['Object'];nz=lambda sc,d=6,r=.6:s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':d,'Roughness':r}).outputs['Fac']
    at=lambda k:s.n('ShaderNodeAttribute',attribute_name=k).outputs['Fac']
    def mix(a,b,f,mode='MIX'):
        m=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode);S=[i for i in m.inputs if i.enabled]
        for q,v in zip(S,(f,a,b)):
            if isinstance(v,bpy.types.NodeSocket):s.t.links.new(v,q)
            else:q.default_value=v
        return [o for o in m.outputs if o.enabled][0]
    mr=lambda x,a,b,c,d:s.n('ShaderNodeMapRange',{'Value':x,'From Min':a,'From Max':b,'To Min':c,'To Max':d}).outputs['Result']
    def tex(k):
        i=s.n('ShaderNodeTexImage');i.image=bpy.data.images.load(K+f'/mpfb2/src/mpfb/data/textures/mpfb_{k}.jpg',check_existing=True);i.image.colorspace_settings.name='Non-Color';return i.outputs[0]
    base=mix((.60,.36,.26,1),(.70,.50,.42,1),pale);c=mix(base,(.50,.22,.16,1),mr(nz(14),.45,.75,0,.40));c=mix(c,(.36,.20,.13,1),mr(nz(340,2),.66,.78,0,.42));c=mix(c,(.62,.23,.20,1),mr(at('red'),0,1,0,.24));c=mix(c,(.30,.13,.14,1),mr(at('dark'),0,1,0,.55));c=mix(c,(.40,.10,.105,1),mr(tex('lips'),0.1,.9,0,.62))
    c=mix(c,(.035,.022,.018,1),mr(at('scalp'),0,1,0,.80))
    v=s.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':520.}).outputs['Distance'];h=s.n('ShaderNodeMath',{0:mr(v,0,.5,0,1),1:mr(nz(160,4),.3,.7,0,1.2)},operation='ADD').outputs[0]
    bp=s.n('ShaderNodeBump',{'Height':h,'Strength':.45,'Distance':.0009}).outputs['Normal']
    s.set(Base_Color=c,Roughness=mr(nz(60,3),.3,.7,.36,.52),Normal=bp,Subsurface_Weight=1.0,Subsurface_Radius=(1.0,.32,.16),Subsurface_Scale=.0040,Specular_IOR_Level=.5,Coat_Weight=.08,Coat_Roughness=.34);return s.m
def body(H,pale=.35):
    co=H['co'];b=H['grp']('body');u,F,uv=pick(H,b);c=arms_down(H,co)[u];nk=co[H['grp']('joint-neck')].mean(0);wx=abs(co[H['grp']('joint-l-hand')].mean(0)[0]);Pz=co[u]
    show=lambda f:(lambda m:(m[2]>nk[2]-.028 and abs(m[0])<.10) or abs(m[0])>wx-.03 or m[2]<.62)(Pz[list(f)].mean(0))   # nothing under the coat, so nothing can poke through
    k_=[show(f) for f in F];at_=0;U_=[]
    for f,q in zip(F,k_):
        if q:U_.append(uv[at_:at_+len(f)])
        at_+=len(f)
    o=mesh('body',c,[f for f,q in zip(F,k_) if q],skin(pale),2,uv=np.concatenate(U_))
    # masks from geometry: lips, sockets, nose/cheeks
    g=lambda k:co[H['grp'](k)].mean(0);el,er=g('helper-l-eye'),g('helper-r-eye');mo=g('joint-mouth');P=co[u];H.update(el=el,er=er,mouth=mo)
    dk=np.zeros(len(u));rd=np.zeros(len(u));front=P[:,1]<el[1]+.03
    for e in(el,er):q=(P-e)*[1/.030,1/.05,1/.022];dk=np.maximum(dk,np.exp(-(q**2).sum(1)*1.1))
    ey=(el+er)/2;ed=abs(el[0]-er[0])/2
    for x in(1.25,-1.25):q=(P-[ey[0]+x*ed,P[:,1].min(),ey[2]-.040])*[1/.030,0,1/.024];rd=np.maximum(rd,.7*np.exp(-(q**2).sum(1)))
    q=(P-[ey[0],0,ey[2]-.045])*[1/.016,0,1/.016];rd=np.maximum(rd,np.exp(-(q**2).sum(1)))
    hl=ey[2]+.060-.02*(abs(P[:,0])/.07)**2;sc=ss(-.006,.012,P[:,2]-hl)
    H['P']=P;H['u']=u;H['F']=F
    import json
    LT=json.loads(gzip.open(K+'/mpfb2/src/mpfb/data/mesh_metadata/'+'basemesh_vertex_to_face_table.json.gz').read()) if False else None
    zm=H.get('lipz',mo[2]);y0=P[(abs(P[:,0])<.03)&(abs(P[:,2]-zm)<.02)][:,1].min();ex=abs(P[:,0])/.026;lh=np.where(P[:,2]>zm,.0085,.0105)*np.sqrt(np.clip(1-ex**2,0.02,1));lip=np.clip(1.6-1.6*(abs(P[:,2]-zm)/lh)**2,0,1)*(ex<1.02)*(P[:,1]<y0+.022)
    attr_col(o.data,'dark',dk*front);attr_col(o.data,'red',rd*front);attr_col(o.data,'lip',lip);attr_col(o.data,'scalp',np.maximum(sc,(P[:,1]>ey[1]+.10)*(P[:,2]>ey[2]-.06)));return o
def eyes(H,look=(0,-3,1.5),glow=0,iris=(.16,.10,.05)):
    out=[]
    for k in('helper-l-eye','helper-r-eye'):
        p=H['co'][H['grp'](k)];c=(p.max(0)+p.min(0))/2;r=float((p.max(0)-p.min(0)).max()/2);d=(Vector(look)-Vector(c)).normalized()
        s=N('eye');tc=s.n('ShaderNodeTexCoord').outputs['Object'];sx=s.n('ShaderNodeSeparateXYZ',{'Vector':tc});z=sx.outputs['Z']  # z along gaze, unit radius
        ln=s.n('ShaderNodeVectorMath',{0:s.n('ShaderNodeCombineXYZ',{'X':sx.outputs['X'],'Y':sx.outputs['Y']}).outputs[0]},operation='LENGTH').outputs['Value']
        an=s.n('ShaderNodeMath',{0:sx.outputs['Y'],1:sx.outputs['X']},operation='ARCTAN2').outputs[0]
        fb=s.n('ShaderNodeTexNoise',{'Vector':s.n('ShaderNodeCombineXYZ',{'X':an,'Y':ln}).outputs[0],'Scale':14.,'Detail':6.}).outputs['Fac']
        cr=s.n('ShaderNodeValToRGB',{'Fac':ln});e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.002,.002,.002,1);e[1].position=1;e[1].color=(.50,.22,.18,1)
        for q,col in((.17,(.002,.002,.002,1)),(.20,(iris[0]*1.5,iris[1]*1.4,iris[2]*1.2,1)),(.36,(*iris,1)),(.44,(.012,.010,.009,1)),(.50,(.60,.55,.51,1)),(.72,(.62,.50,.45,1))):x=e.new(q);x.color=col
        m=s.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');I=[i for i in m.inputs if i.enabled];s.t.links.new(s.n('ShaderNodeMapRange',{'Value':ln,'From Min':.40,'From Max':.46,'To Min':1.,'To Max':0.}).outputs[0],I[0]);s.t.links.new(cr.outputs[0],I[1]);s.t.links.new(s.n('ShaderNodeMapRange',{'Value':fb,'From Min':.3,'From Max':.7,'To Min':.45,'To Max':1.7}).outputs[0],I[2])
        s.set(Base_Color=[q for q in m.outputs if q.enabled][0],Roughness=.28,Subsurface_Weight=.15,Subsurface_Scale=.004,Coat_Weight=1.,Coat_Roughness=.015,Coat_IOR=1.45)
        if glow:s.set(Emission_Color=[q for q in m.outputs if q.enabled][0],Emission_Strength=glow)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,radius=1,location=c);o=bpy.context.object;bpy.ops.object.shade_smooth();o.scale=(r*.985,)*3;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(s.m)
        # cornea bulge
        for v in o.data.vertices:
            q=math.hypot(v.co.x,v.co.y)
            if v.co.z>0 and q<.5:v.co.z+=.10*(1-(q/.5)**2)**1.5
        out.append(o)
    return out
def curves(name,S,rad,mat,taper=True):
    """S: (n,k,3) strands"""
    n,k,_=S.shape;h=bpy.data.hair_curves.new(name);h.add_curves([k]*n);h.position_data.foreach_set('vector',S.astype(np.float32).ravel())
    r=np.tile(rad*(1-(np.linspace(0,1,k)**3*.7 if taper else 0)),n).astype(np.float32);a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',r);h.materials.append(mat);o=bpy.data.objects.new(name,h);bpy.context.collection.objects.link(o);return o
def hairmat(mel=.93,rough=.22):
    m=bpy.data.materials.new('hair');m.use_nodes=True;t=m.node_tree;t.nodes.clear();b=t.nodes.new('ShaderNodeBsdfHairPrincipled');b.parametrization='MELANIN'
    for k,v in(('Melanin',mel),('Melanin Redness',.55),('Roughness',rough),('Radial Roughness',.35),('Random Roughness',.3),('Random Color',.25),('Coat',.4)):
        if k in b.inputs:b.inputs[k].default_value=v
    o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(b.outputs[0],o.inputs[0]);return m
def hair(H,bod,n=30000,part=.012,length=.42,cover=.0,seed=2,solid=None):
    """long straight wet hair, parted, falling over face edges and shoulders"""
    rg=np.random.default_rng(seed);dg=bpy.context.evaluated_depsgraph_get();B=[BVHTree.FromObject(o,dg) for o in([bod]+(solid or []))]
    P,F=H['P'],H['F'];ey=(H['el']+H['er'])/2;top=P[:,2].max();cen=np.array([0,ey[1]+.095,ey[2]+.030])
    # scalp faces
    fc=np.array([P[list(f)].mean(0) for f in F]);d=fc-cen;hl=ey[2]+.062-.02*(abs(fc[:,0])/.07)**2;back=ss(-.045,.0,d[:,1]);lim=hl*(1-back)+(ey[2]-.075)*back;lim=np.where(abs(fc[:,0])>.055,np.minimum(lim,ey[2]+.030),lim)
    ok=[i for i in range(len(F)) if fc[i,2]>lim[i] and np.linalg.norm(d[i])<.16 and not(abs(fc[i,0])>.072 and abs(fc[i,2]-ey[2])<.05 and d[i,1]<.02)]
    ar=np.array([np.linalg.norm(np.cross(P[F[i][1]]-P[F[i][0]],P[F[i][-1]]-P[F[i][0]])) for i in ok]);ch=rg.choice(len(ok),n,p=ar/ar.sum());K_=44;S=np.zeros((n,K_,3),np.float32)
    clump=rg.normal(size=(500,3));cid=rg.integers(0,500,n)
    for j in range(n):
        f=F[ok[ch[j]]];w=rg.dirichlet(np.ones(len(f)));p=(P[list(f)]*w[:,None]).sum(0);nr=(p-cen);nr/=np.linalg.norm(nr);sd=1 if p[0]>part else -1
        L=length*(.86+.2*rg.random());st=L/(K_-1);q=p.copy();v=nr*.55+np.array([sd*.75,-.10 if p[1]<cen[1] else .25,.05]);v/=np.linalg.norm(v);c=clump[cid[j]];lift=.0015+.009*rg.random()**1.6
        for k in range(K_):
            S[j,k]=q;t=k/(K_-1);g=np.array([c[0]*.03+sd*.02,c[1]*.03,-1.])
            v=v*(.74 if k<14 else .70)+g*(.26 if k<14 else .30)+(np.array([-sd*cover,-.25*cover,0])*(.2 if 6<k<24 else 0));v+=rg.normal(size=3)*.010;v/=np.linalg.norm(v);q=q+v*st
            for b in B:
                loc,no,_,ds=b.find_nearest(Vector(q),.05)
                if loc is not None:
                    s_=(Vector(q)-loc).dot(no)
                    if s_<lift:q=np.array(loc+no*lift);v=v-np.array(no)*min(0,float(np.dot(v,np.array(no))));v/=np.linalg.norm(v)+1e-9
    # gather in wet clumps toward ends
    for c in range(500):
        i=np.where(cid==c)[0]
        if len(i)<3:continue
        # nearest sub groups by root side and angle
        a=np.arctan2(S[i,0,1]-cen[1],S[i,0,0]);o_=np.argsort(a)
        for g in np.array_split(i[o_],max(1,len(i)//9)):
            w=(np.linspace(0,1,K_)**1.5*.80)[None,:,None];S[g]=S[g]*(1-w)+S[g].mean(0,keepdims=True)*w
    return curves('hair',S,.000062,hairmat())
def brows_lashes(H,bod,seed=1):
    rg=np.random.default_rng(seed);dg=bpy.context.evaluated_depsgraph_get();b=BVHTree.FromObject(bod,dg);m=hairmat(.95,.3);S=[]
    for e in(H['el'],H['er']):
        sd=np.sign(e[0])
        for j in range(520):
            t=rg.random();x=e[0]+sd*(-.019+.043*t);z=e[2]+.0185+.0065*math.sin(t*2.4)-.004*t+(rg.random()-.5)*.0075*(1-.6*t);loc,no,_,_=b.ray_cast(Vector((x,e[1]-.2,z)),Vector((0,1,0)))
            if loc is None:continue
            d=Vector((sd*(.4+.8*t),-.15,.9*(1-t)-.05+rg.normal()*.12)).normalized();L=.0075*(.7+.5*rg.random());S.append([np.array(loc+no*.0002+d*L*k/7+no*(.0012*math.sin(k/7*2.2))) for k in range(8)])
    br=curves('brows',np.array(S),.000050,m);S=[]
    for q in('l','r'):
        for w,up in((1,1),(2,-1)):
            p=H['co'][H['grp'](f'helper-{q}-eyelashes-{w}')];e=H['el'] if q=='l' else H['er']
            if not len(p):continue
            # root = points closest to the eye centre per x-bin
            for x in np.linspace(p[:,0].min()+.001,p[:,0].max()-.001,75 if up>0 else 45):
                x+=rg.normal()*.0003;i=np.argsort(abs(p[:,0]-x))[:4];r=p[i[np.argmin(np.linalg.norm(p[i]-e,axis=1))]].copy();r[0]=x;L=(.0085 if up>0 else .0045)*(.7+.5*rg.random());side=(x-e[0])/.016
                S.append([r+np.array([side*.45*L*k/7,-L*.85*k/7,up*L*(.15*k/7+.65*(k/7)**2)]) for k in range(8)])
    if S:curves('lash',np.array(S),.000055,m)
    return br
def coat(H,bod,col=(.30,.010,.012)):
    co=arms_down(H,H['co']);J=lambda k:co[H['grp'](k)].mean(0);nk=H['co'][H['grp']('joint-neck')].mean(0)
    s=N('coat');tc=s.n('ShaderNodeTexCoord').outputs['Object'];w1=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':900.,'Detail':3.}).outputs['Fac'];w2=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':7.,'Roughness':.55,'Distortion':.6}).outputs['Fac'];wv=s.n('ShaderNodeTexWave',{'Vector':tc,'Scale':700.,'Distortion':2.5}).outputs['Fac']
    b1=s.n('ShaderNodeBump',{'Height':w2,'Strength':.7,'Distance':.022}).outputs['Normal'];b2=s.n('ShaderNodeBump',{'Height':s.n('ShaderNodeMath',{0:w1,1:wv},operation='ADD').outputs[0],'Strength':.22,'Distance':.0006,'Normal':b1}).outputs['Normal']
    s.set(Base_Color=(*col,1),Roughness=.62,Sheen_Weight=.12,Sheen_Roughness=.4,Normal=b2,Specular_IOR_Level=.35);
    V=[];Q=[];n=40
    def tube(rings):
        b=len(V)
        for c,ax,ay,rx,ry in rings:
            for i in range(n):a=2*math.pi*i/n;V.append(tuple(np.array(c)+np.array(ax)*rx*math.cos(a)+np.array(ay)*ry*math.sin(a)))
        for r in range(len(rings)-1):
            for i in range(n):Q.append((b+r*n+i,b+r*n+(i+1)%n,b+(r+1)*n+(i+1)%n,b+(r+1)*n+i))
        Q.append(tuple(range(b,b+n)));Q.append(tuple(range(b+(len(rings)-1)*n,b+len(rings)*n)))
    X,Y=(1,0,0),(0,1,0);tube([((0,nk[1]+.010-.004*0,nk[2]+z),X,Y,rx,ry) for z,rx,ry in((.012,.072,.064),(-.02,.098,.080),(-.040,.150,.104),(-.068,.186,.120),(-.12,.206,.138),(-.22,.206,.146),(-.36,.206,.148),(-.50,.214,.156),(-.66,.232,.170),(-.86,.262,.196))])
    for q in'lr':
        a,e,w=J(f'joint-{q}-shoulder'),J(f'joint-{q}-elbow'),J(f'joint-{q}-hand');P_=[a+(a-e)*.18,a,a*.5+e*.5,e,e*.5+w*.5,w-(w-e)*.02];r=(.058,.074,.070,.063,.058,.058);R_=[]
        for i,p in enumerate(P_):d=(P_[min(i+1,5)]-P_[max(i-1,0)]);d=d/np.linalg.norm(d);u_=np.cross(d,[0,1,0]);u_/=np.linalg.norm(u_);R_.append((p,u_,np.cross(d,u_),r[i],r[i]))
        tube(R_)
    o=mesh('coat',V,Q,s.m);m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.011;m.use_smooth_shade=True;m=o.modifiers.new('k','SMOOTH');m.factor=.6;m.iterations=10
    tx=bpy.data.textures.new('fold','CLOUDS');tx.noise_scale=.13;tx.noise_depth=3;m=o.modifiers.new('d','DISPLACE');m.texture=tx;m.strength=.030;m.mid_level=.5;m=o.modifiers.new('k2','SMOOTH');m.factor=.5;m.iterations=3
    bt=N('btn');bt.set(Base_Color=(.012,.010,.010,1),Roughness=.5);dg=bpy.context.evaluated_depsgraph_get();T_=BVHTree.FromObject(o,dg)
    for i in range(6):
        for x in(-.052,.052):
            loc,no,_,_=T_.ray_cast(Vector((x,-1,nk[2]-.10-.105*i)),Vector((0,1,0)))
            if loc:bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=.007,location=loc+no*.003,rotation=no.to_track_quat('Z','Y').to_euler());q=bpy.context.object;q.data.materials.append(bt.m);w=q.modifiers.new('b','BEVEL');w.width=.002;w.segments=3
    # stand collar
    V=[];Q=[];n=48
    for r,(rx,ry,z,dy) in enumerate(((.078,.070,-.012,.0),(.074,.066,.016,.0),(.080,.072,.050,.004),(.086,.078,.056,.004),(.090,.082,.044,.004),(.088,.080,.008,.0))):
        for i in range(n):a=2*math.pi*i/n;op=.010*math.exp(-((a-1.5*math.pi)/.25)**2);V.append((nk[0]+rx*math.cos(a),nk[1]+.004+dy+ry*math.sin(a)-op,nk[2]+z-.022*max(0,-math.sin(a))**2-.004))
    for r in range(5):
        for i in range(n):Q.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    cl=mesh('collar',V,Q,s.m,2);return o,cl
def light(kind,loc,to,power,size,col=(1,1,1),size_y=None,spot=None):
    l=bpy.data.lights.new('l',kind);l.energy=power;l.color=col
    if kind=='AREA':
        l.size=size
        if size_y:l.shape='RECTANGLE';l.size_y=size_y
    else:l.shadow_soft_size=size
    if spot:l.spot_size=math.radians(spot);l.spot_blend=.7
    o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);return o
def cam(loc,to,lens=70,dof=None,f=2.8,roll=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);o.location=loc;q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler();o.rotation_euler.rotate_axis('Z',roll);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;c.clip_start=.005
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=f
    return o
def render(path,w=1080,h=1920,spp=96,pct=100,transparent=False,amb=(.004,.006,.012),view='AgX',exp=0):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.max_bounces=6;c.device='CPU'
    if not s.world:s.world=bpy.data.worlds.new('w')
    s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(*amb,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=1
    r=s.render;r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=pct;r.film_transparent=transparent;r.filepath=path;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.view_settings.view_transform=view;s.view_settings.look='AgX - Medium High Contrast' if view=='AgX' else 'None';s.view_settings.exposure=exp;bpy.ops.render.render(write_still=True)
