import json,re,numpy as np,soundfile as sf
V=json.load(open('v.json'));S={};WHO={};W_=[];t=.12
for i,who,txt,d,g in V:
    txt=txt.replace('So, would','So would')
    a,sr=sf.read(i+'.wav');n=int(sr*.02);e=np.array([np.sqrt((a[j:j+n]**2).mean()) for j in range(0,len(a)-n,n)])
    ph=[p for p in re.findall(r"[^.,?!]+[.,?!]*",txt) if p.strip()]
    # every quiet gap is a candidate; pick the set whose phrase lengths fit the words best, longer gaps preferred
    cand={}
    for th in(.012,.02,.035,.06,.09,.13):
        s0=None
        for j,b in enumerate(list(e<th)+[False]):
            if b and s0 is None:s0=j
            if not b and s0 is not None:
                if s0>5 and j<len(e)-5 and j-s0>1:cand.setdefault(round(s0/4),(s0*.02,j*.02))
                s0=None
    cand=sorted(cand.values());wl=lambda p:sum(len(z.strip('.,?!'))+1.6 for z in p.split())
    def cost(cs):
        ed=[0]+[q for c in cs for q in c]+[d-.07];du=[ed[2*k+1]-ed[2*k] for k in range(len(ph))]
        if min(du)<.12:return 99
        r=sum(du)/sum(map(wl,ph));return sum(wl(p)**.5*np.log(u/(r*wl(p)))**2 for p,u in zip(ph,du))-sum(3.*min(.4,b-a)*(1 if p.strip()[-1] in '.!?' else .5) for p,(a,b) in zip(ph,cs))
    import itertools
    cut=min(itertools.combinations(cand,len(ph)-1),key=cost) if len(cand)>=len(ph)-1 else ();cut=[(0,a,b) for a,b in cut]
    if __name__=='__main__':print(i,[(p.strip(),round(x,2),round(y,2)) for p,x,y in zip(ph,[0]+[c[2] for c in cut],[c[1] for c in cut]+[d])])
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
