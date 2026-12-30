# colder, darker, half the face in shadow. raw render -> img/cover.png
import cv2,numpy as np
a=cv2.imread('s/cover_raw.png').astype(np.float32)/255;h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);x/=w;y/=h
q=lambda e0,e1,v:(lambda t:t*t*(3-2*t))(np.clip((v-e0)/(e1-e0),0,1))
l=a.mean(2,keepdims=True);a=(a*.72+l*.28)**1.4*1.22*np.float32([1.16,1.03,.86])
m=(1-.78*q(.36,.60,x+.10*(y-.4))*(1-.8*q(.68,.80,x)))*(1-.55*q(.24,.05,y))
cv2.imwrite('img/cover.png',np.clip(a*m[...,None],0,1).__mul__(255).astype(np.uint8))
