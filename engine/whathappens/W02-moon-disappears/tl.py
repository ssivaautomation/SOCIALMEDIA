import json,re,numpy as np,soundfile as sf
V=json.load(open('v.json'));S={};WHO={};W_=[];t=.12
for i,who,txt,d,g in V:
    a,sr=sf.read(i+'.wav');n=int(sr*.02);e=np.array([np.sqrt((a[j:j+n]**2).mean()) for j in range(0,len(a)-n,n)])
    ph=[p for p in re.findall(r"[^.,?!]+[.,?!]*",txt) if p.strip()]
    for th in(.012,.02,.035,.06,.09):
        q=list(e<th);runs=[];s=None
        for j,b in enumerate(q+[False]):
            if b and s is None:s=j
            if not b and s is not None:
                if s>5 and j<len(e)-5 and j-s>1:runs.append((j-s,s*.02,j*.02))
                s=None
        if len(runs)>=len(ph)-1:break
    cut=sorted(sorted(runs,reverse=True)[:len(ph)-1],key=lambda r:r[1]);print(i,th,[(round(r[0]*.02,2),round(r[1],2)) for r in cut]) if __name__=='__main__' else 0
    if len(cut)<len(ph)-1:ph=[' '.join(ph)];cut=[]
    for p,x,y in zip(ph,[0]+[c[2] for c in cut],[c[1] for c in cut]+[d-.07]):
        w=p.split();L=[len(z.strip('.,?'))+1.6 for z in w];c=np.cumsum([0]+L)/sum(L)
        for k,z in enumerate(w):W_.append([t+x+(y-x)*c[k],t+x+(y-x)*c[k+1],z,i,k==len(w)-1])
    S[i]=(t,t+d);WHO[i]=who;t+=d+g
VO=t;END=round((t+2.1)*30)/30
CH=[];cur=[]
for w in W_:
    cur.append(w)
    if w[4] or w[2][-1] in '.,?!':
        n=len(cur);k=-(-n//4);CH+=[cur[j*n//k:(j+1)*n//k] for j in range(k)];cur=[]
def wt(sub,seg):return next(w[0] for w in W_ if w[3]==seg and sub in w[2].lower())
if __name__=='__main__':
    print(VO,END);[print(k,WHO[k],round(a,2),round(b,2)) for k,(a,b) in S.items()];print([' '.join(w[2] for w in c) for c in CH])
