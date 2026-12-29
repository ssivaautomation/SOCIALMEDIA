import ctypes as ct,numpy as np,cv2,time
L=ct.CDLL('./s.so');cv2.setNumThreads(2)
P0='dl/x/package/example/'
D=cv2.imread(P0+'img/earth-blue-marble.jpg');N=cv2.imread(P0+'img/earth-night.jpg');K=cv2.resize(cv2.imread(P0+'clouds/clouds.png',-1)[...,3],(D.shape[1],D.shape[0])).copy()
ptr=lambda a:a.ctypes.data_as(ct.c_void_p)
L.tex(ptr(D),ptr(N),ptr(K),D.shape[1],D.shape[0])
def shade(name,t,P,w=540,h=960,tw=1080,th=1920):
    o=np.zeros((h,w,3),np.float32);p=np.array(list(P)+[0]*4,np.float32);getattr(L,name)(ptr(o),w,h,ct.c_float(t),ptr(p))
    return o if (w,h)==(tw,th) else cv2.resize(o,(tw,th),interpolation=cv2.INTER_CUBIC)
_vg={}
def post(a,ex=1.,seed=0,grain=.035,bloom=.32,vig=.5):
    h,w=a.shape[:2];np.maximum(a,0,a);s=cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA);s=np.minimum(s,12);b=np.maximum(s-.55,0)
    g=cv2.GaussianBlur(b,(0,0),5)*.55+cv2.resize(cv2.GaussianBlur(cv2.resize(b,(w//16,h//16),interpolation=cv2.INTER_AREA),(0,0),7),(w//4,h//4))*.7
    g=cv2.resize(g*bloom,(w,h))
    if (w,h,vig) not in _vg:
        y,x=np.mgrid[0:h,0:w].astype(np.float32);r=((x/w-.5)*1.5)**2+((y/h-.5)*1.5)**2;_vg[w,h,vig]=np.clip(1-vig*r,.2,1).astype(np.float32)
    o=np.zeros((h,w,4),np.uint8);L.post(ptr(np.ascontiguousarray(a)),ptr(np.ascontiguousarray(g)),w*h,ptr(o),ct.c_float(ex),ct.c_uint(seed),ct.c_float(grain),ptr(_vg[w,h,vig]));return o
