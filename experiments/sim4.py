from sim import *
import sim
@njit(cache=True)
def life3(w,W1,W2,stock,bit,elder,orc,force,lr,eps,K=0):
    streak=0;yb=False;tot=0.;dead=0
    if bit:
        x=np.zeros(NF);x[0]=1;x[1]=1;w[0]+=lr*(-W1[3]/10-(w[0]*x).sum())*x/(x*x).sum()
        x[1]=0;w[0]+=lr*(-W1[3]/10-(w[0]*x).sum())*x/(x*x).sum()
    for t in range(DAYS):
        W=W1 if t<DAYS//2 else W2
        x,d,p=day(W,yb,stock);yb=x[1]>0
        if orc:a=oracle(W,x,p)
        else:
            q=np.zeros(3)
            for k in range(3):q[k]=(w[k]*x).sum()
            a=np.random.randint(3) if np.random.random()<eps else int(np.argmax(q+1e-6*np.random.random(3)))
            if K>0 and streak>=K and x[1]==0:a=0
            if t==0 and force>=0:a=force
        r=pay(W,a,d);tot+=r
        if not orc:
            w[a]+=lr*(r/10-(w[a]*x).sum())*x/(x*x).sum()
            if elder and t<10:
                y,d2,p2=day(W,False,20.)
                b=oracle(W,y,p2) if np.random.random()<.8 else np.random.randint(3)
                w[b]+=lr*(pay(W,b,d2)/10-(w[b]*y).sum())*y/(y*y).sum()
            if K>0:
                y,d2,p2=day(W,False,20.)
                b=oracle(W,y,p2) if np.random.random()<.8 else np.random.randint(3)
                if b!=2: streak=0 if d2 else streak+1
                if a!=2 and d: streak=0
        stock=min(40.,stock+r-4)
        if stock<0: dead=1;break
    return tot/DAYS,dead
KK=0
def draw(rg): return [int(rg.integers(3)),int(rg.integers(3)),rg.random()<.3,rg.random()<.3,rg.random()<.5]
def child(f,q,rg):
    n=draw(rg);return [n[j] if rg.random()<q else f[j] for j in range(5)]
def villages(f,rg):
    W=world(f[0]);return W,(world(int(rg.choice([k for k in range(3) if k!=f[0]]))) if f[3] else W)
STK=[8.,15.,30.];NORMAL=[0,1,False,False,False]
def evolve3(m,s,cond,adj,q=.2,sig=.15,gens=20):
    seed(s);rg=np.random.default_rng(s);S=[Z()]*3;F=[draw(rg) for _ in range(3)]
    for g in range(gens):
        res=[];gf=NORMAL if cond=='同命' else draw(rg)
        if cond in('同命','同代同命'): gw=villages(gf,rg)
        for i in range(9):
            k=i//3
            if cond in('同命','同代同命'): f,V=gf,gw
            else: f=child(F[k],{'家族':q,'死守家族':0,'抽签':1}[cond],rg);V=villages(f,rg)
            w=S[k].copy()
            if m=='普通进化': w=w+rg.normal(0,sig,w.shape)*(i%3>0);w[:,5:]=0
            b=w.copy()
            sc,_=life3(w,V[0],V[1],STK[f[1]],f[2],f[4],False,-1 if m=='普通进化' else i%3,sim.LR,sim.EPS,KK)
            if adj: sc-=np.mean([life3(Z(),V[0],V[1],STK[f[1]],False,False,True,-1,LR,EPS)[0] for _ in range(10)])
            res.append((sc,b if m=='普通进化' else strip(w),f))
        o=sorted(range(9),key=lambda i:-res[i][0])
        if m=='习惯·全混合':
            a=np.mean([r[1] for r in res],0);S=[a]*3;F=[res[i][2] for i in o[:3]]
        elif m=='习惯·掺着留':
            pool=[]
            for i in o:
                for z in pool:
                    if np.sqrt(((z[0]/z[1]-res[i][1])**2).mean())<.08: z[0]=z[0]+res[i][1];z[1]+=1;break
                else: pool.append([res[i][1].copy(),1,res[i][2]])
            h=max(1,(len(pool)+1)//2);top,bot=pool[:h],pool[h:] or pool[:h]
            c=[top[rg.integers(len(top))],top[0],bot[rg.integers(len(bot))]]
            S=[z[0]/z[1] for z in c];F=[z[2] for z in c]
        else: S=[res[i][1] for i in o[:3]];F=[res[i][2] for i in o[:3]]
    return S
def exam3(S,s,n=200,orc=False):
    out=[]
    for e in range(4):
        a=[]
        for i in range(n):
            seed((s*7+e)*1000+i+10**6)
            if e<3: W=world(e);V=W
            else: W=world(2 if i%2 else 1);V=world(1 if i%2 else 2)
            a.append(life3(S[i%3].copy(),W,V,15.,False,False,orc,-1,sim.LR,sim.EPS,KK))
        out.append(np.mean(a,0))
    return np.array(out)
