# new Anna stills for part 3. usage: OUT=$PWD/img python3 shots.py cover,sad,...
import sys;sys.path.insert(0,'/home/claude/kit');_a=sys.argv[1];sys.argv=['x','none'];from shots import *
def lit(name,w,h,spp,pct,expr,L,a=.0,nod=0,lens=86,dist=.84,cov=-.05,exp=.6,roll=0):
    t=time.time();reset();H=anna((0,-dist,1.48),a,nod,expr,n=26000,cover=cov,full=False);e=H['el'][2]
    for x,y,z,p,s,c in L:light('AREA',(x,y,e+z),(0,-.05 if y<0 else 0,e-.03),p,s,c)
    cam((0,-dist,e-.02),(0,0,e-.055),lens,dof=dist-.115,f=5.,roll=roll);render(f'{OUT}/{name}.png',w,h,spp,pct,amb=(.004,.004,.006),exp=exp);print(name,round(time.time()-t),flush=True)
O=dict
J=dict(happy=lambda:happy('happy',590,810,28),
 cover=lambda:lit('cover',1080,1920,40,72,{'mouth-open':.7,'mouth-corner-puller':1.,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.8,'eyebrows-right-down':.8},[(-.16,-.72,-.40,5.2,.10,(.55,.76,1)),(.75,.40,.15,16,.2,(1,.16,.09)),(-.5,.8,.6,26,.3,(.6,.85,1))],a=-.24,nod=.08,cov=.10,exp=.55),
 sad=lambda:lit('sad',1080,1920,28,62,{'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.,'mouth-depression':.55,'eye-left-opened-up':.15,'eye-right-opened-up':.15},[(-.55,-.7,.10,15,.4,(.42,.66,1)),(.6,-.6,-.1,4,.4,(.5,.6,1)),(.3,.8,.55,26,.3,(1,.72,.45))],a=.13,lens=74,cov=-.5),
 empty=lambda:peep('empty',.05,empty=True,px=1200,spp=30,lamp=.9,h=1.75,to=1.30),
 mid=lambda:peep('mid',2.3,.0,px=1100,spp=26,lamp=.9,nod=.36,n=12000,cover=.2,front=1.2),
 scare=lambda:peep('scare',.36,-.42,fov=116,px=1100,spp=38,front=2.1,lamp=.5,cover=-.10,expr={'mouth-open':.7,'mouth-corner-puller':1.,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.8,'eyebrows-right-down':.8},nod=.04,seed=7))
for w in _a.split(','):
    if w in J:J[w]()
