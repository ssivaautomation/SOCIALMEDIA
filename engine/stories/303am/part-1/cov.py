from r import *
src=open('figs.py').read();exec(src[src.index('def big('):src.index('def spl(')])
F=(1080,1920)
def base(n,t,P,ex,k=.55):return np.ascontiguousarray(post(shade(n,t,P,*F),ex,1,.02,.6,k))
def save(f,n):g=f[...,:3];b=cv2.GaussianBlur(g,(0,0),1.3);cv2.imwrite(n,cv2.addWeighted(g,1.3,b,-.3,0),[1,94])
f=base('peep',3,[.50,.30,1.0,1.0,0,.45,0,1,1.12],2.6,.3);f=np.roll(f,-170,0);f[-170:]=f[-171:-170];f=np.ascontiguousarray(f);c=C.Context(surf(f));big(c,"DON'T",1560,250,'FFFFFF',560);big(c,'OPEN IT',1845,270,'FF3B1F',860,glow='FF2A00');del c;save(f,'cov-A.jpg')
a=clockshot(3,1.0)*.10;f=np.ascontiguousarray(post(np.ascontiguousarray(a),1.2,1,.02,.5,.4));L_=base('hall',3,[0,1.0,4.9,0,-.03,.52,.12,1.5,1,0,0,0,.03,0],2.6,.2);f[960:]=L_[620:1580];f=np.ascontiguousarray(f);c=C.Context(surf(f));c.save();c.rectangle(0,0,W,952);c.clip();phone(c,540,560,1.02,-.05,'03:03','call',1,.9);c.restore();c.rectangle(0,948,W,18);c.set_source_rgb(1,1,1);c.fill();big(c,'SAME WIFE.',1030,200,'FFFFFF',880);big(c,'SAME TIME.',1870,200,'FFD21F',900);del c;save(f,'cov-B.jpg')
f=base('hall',3,[0,1.35,1.7,0,-.035,.52,.0,2.6,1,0,.10,0,.0,0],2.7,.35);c=C.Context(surf(f));fig(c,adult,540,1330,560,'050507','FFB466',2.6);big(c,"SHE'S STILL",300,210,'FFFFFF',860);big(c,'AT WORK',1790,280,'FFD21F',900,glow='FF7A00');del c;save(f,'cov-C.jpg')
T=[cv2.imread(f'cov-{k}.jpg') for k in 'ABC'];h=np.hstack([cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in T]);s=np.hstack([cv2.resize(t,(135,240),interpolation=cv2.INTER_AREA) for t in T]);p=np.zeros((240,1620,3),np.uint8);p[:,:405]=s;cv2.imwrite('covs.jpg',np.vstack([h,p]))
