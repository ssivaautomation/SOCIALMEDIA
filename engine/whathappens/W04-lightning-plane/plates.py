# cloud plates -> img/*.npy (moonlit, lightning-lit, opacity). python3 plates.py [q]
import ctypes as ct,numpy as np,cv2,sys,time
L=ct.CDLL('./cloud.so');q='q' in sys.argv
J=dict(storm=(0,0,0,.5,.05,.62,1.0,1.4,13,.5,.75,-.25,0,.03,3,36),deep=(0,1.,0,.75,.10,.60,-1.5,3.0,12,-.7,.6,-.2,0,.10,11,36),low=(0,2.6,0,-.55,-.12,.62,.6,-.5,12,.6,.7,-.2,0,.02,23,36),day=(0,2.0,0,0,-.10,.62,2,0,9,-.6,.42,.55,1,.0,7,20))
for n,P in J.items():
    t=time.time();w,h=(270,480) if q else (900,1600);o=np.zeros((h,w,3),np.float32);p=np.array(P,np.float32);L.plate(o.ctypes.data_as(ct.c_void_p),w,h,p.ctypes.data_as(ct.c_void_p));np.save(f'img/{n}.npy',o.astype(np.float16));print(n,round(time.time()-t,1),o.reshape(-1,3).max(0),o.reshape(-1,3).mean(0))
