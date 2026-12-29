# new Anna stills for part 2. usage: OUT=$PWD/img python3 shots.py duo,cover,...
import sys;sys.path.insert(0,'/home/claude/kit');_a=sys.argv[1];sys.argv=['x','none'];from shots import *
def two(name,w,h,spp,pct,expr,a=.0,lens=86,dist=.84,look=-.03,k=1.,cov=-.05):
    "her face lit blue from the phone side and red from the door side"
    t=time.time();reset();H=anna((0,-dist,1.48),a,0,expr,n=26000,cover=cov,full=False);e=H['el'][2]
    light('AREA',(-.62,-.62,e+.02),(0,-.05,e-.03),15*k,.22,(.30,.55,1));light('AREA',(.62,-.62,e+.02),(0,-.05,e-.03),17*k,.22,(1,.13,.07));light('AREA',(0,-.95,e-.35),(0,0,e-.05),2.6*k,.3,(1,.85,.75));light('AREA',(0,.8,e+.6),(0,0,e),24,.3,(1,.65,.4))
    cam((0,-dist,e-.02),(0,0,e-.055),lens,dof=dist-.115,f=5.,roll=0);render(f'{OUT}/{name}.png',w,h,spp,pct,amb=(.004,.004,.006),exp=.6);print(name,round(time.time()-t),flush=True)
O=dict
J=dict(happy=lambda:happy('happy',590,810,28),
 cover=lambda:two('cover',1080,1920,40,70,{'mouth-corner-puller':.8,'mouth-elevation':.1,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.35,'eyebrows-right-down':.35},a=.10),
 duo=lambda:two('duo',1080,1920,28,66,{'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5,'mouth-depression':.25,'eye-left-opened-up':.4,'eye-right-opened-up':.4},lens=70,cov=-.55),
 lips=lambda:peep('lips',.66,-.10,spp=28,front=1.35,lamp=.65,cover=.15,expr={'eye-left-opened-up':.5,'eye-right-opened-up':.5,'mouth-depression':.1}),
 b1=lambda:peep('b1',2.9,.0,px=720,spp=22,lamp=.8,nod=.42,n=11000),
 b2=lambda:peep('b2',1.35,.0,px=720,spp=22,lamp=.6,nod=.36,n=12000,cover=.2),
 scare=lambda:peep('scare',.37,.46,fov=116,spp=40,front=1.9,lamp=.35,cover=-.05,expr={'mouth-open':1.,'mouth-corner-puller':.7,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-down':.7,'eyebrows-right-down':.7},nod=.10,seed=5))
for w in _a.split(','):
    if w in J:J[w]()
