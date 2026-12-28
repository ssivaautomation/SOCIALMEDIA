import json,re,numpy as np,soundfile as sf
V=json.load(open('v.json'));GAP=dict(s1=.45,s2=.5,s3=.3,s4=.3,s5=.3,s6=.4,s7=.4,s8=.35,s9=1.3)
S={};WORDS=[];t=.15
for i,txt,d in V:
    a,sr=sf.read(i+'.wav');n=int(sr*.02);e=np.array([np.sqrt((a[j:j+n]**2).mean()) for j in range(0,len(a)-n,n)])
    q=e<.012;runs=[];s=None
    for j,b in enumerate(list(q)+[False]):
        if b and s is None:s=j
        if not b and s is not None:
            if s>5 and j<len(e)-5:runs.append((j-s,s*.02,j*.02))
            s=None
    ph=[p for p in re.findall(r"[^.,?]+[.,?]?",txt) if p.strip()]
    cut=sorted(sorted(runs,reverse=True)[:len(ph)-1],key=lambda r:r[1])
    if len(cut)<len(ph)-1: ph=[' '.join(ph)];cut=[]
    st=[0]+[c[2] for c in cut];en=[c[1] for c in cut]+[d-.05]
    for p,x,y in zip(ph,st,en):
        w=p.split();L=[len(z.strip('.,?'))+1.5 for z in w];c=np.cumsum([0]+L)/sum(L)
        for k,z in enumerate(w):WORDS.append([t+x+(y-x)*c[k],t+x+(y-x)*c[k+1],z,i,k==len(w)-1])
    S[i]=(t if i!='s1' else 0,t+d+GAP[i],t);t+=d+GAP[i]
END=t
# caption chunks: up to 3 words, break at phrase end
CH=[];cur=[]
for w in WORDS:
    cur.append(w)
    if w[4]:
        n=len(cur);k=-(-n//3)
        for j in range(k):CH.append(cur[j*n//k:(j+1)*n//k])
        cur=[]
def wt(sub,seg):
    return next(w[0] for w in WORDS if w[3]==seg and sub in w[2].lower())
if __name__=='__main__':
    print(END);print(S);print([' '.join(w[2] for w in c) for c in CH])
