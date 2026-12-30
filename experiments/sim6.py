from sim import *
import sim
@njit(cache=True)
def life6(w,W1,W2,ev,learn,orc,force,lr,eps):
    # ev: 每天的意外 0无 1猝死 2残废 3重病 4破财 5暴富 6小富 7捡到
    stock=15.;yb=False;tot=0.;own=0.;act=0;dead=0;cut=1.;sick=0
    for t in range(DAYS):
        W=W1 if t<DAYS//2 else W2
        x,d,p=day(W,yb,stock);yb=x[1]>0
        e=ev[t];luck=0.
        if e==1: dead=2;break
        if e==2: cut=.7
        if e==3: sick=5
        if e==4: luck=-10.
        if e==5: luck=100.
        if e==6: luck=30.
        if e==7: luck=10.
        if sick>0:
            sick-=1;tot+=luck;stock=min(40.,stock+luck-4)
            if stock<0: dead=1;break
            continue
        if orc:a=oracle(W,x,p)
        else:
            q=np.zeros(3)
            for k in range(3):q[k]=(w[k]*x).sum()
            a=np.random.randint(3) if np.random.random()<eps else int(np.argmax(q+1e-6*np.random.random(3)))
            if t==0 and force>=0:a=force
        r0=pay(W,a,d);r=r0*cut if r0>0 else r0
        tot+=r+luck;own+=r0;act+=1
        if not orc:
            c=r+(max(-30.,min(30.,luck)) if learn else 0.)
            w[a]+=lr*(c/10-(w[a]*x).sum())*x/(x*x).sum()
        stock=min(40.,stock+r+luck-4)
        if stock<0: dead=1;break
    # own: 扣掉运气；被意外夺走的日子不算账，自己饿死的日子照算
    lost=0
    if dead==2: lost=DAYS-t
    base=act if dead!=1 else act+DAYS-1-t
    return tot/DAYS, own/max(base,1), dead
PR=np.array([.02,.05,.10,.20,.02,.10,.20])
def fate(rg,mult):
    ev=np.zeros(DAYS,np.int64)
    if mult==0: return ev
    for k in rg.permutation(7):
        if rg.random()<min(1,PR[k]*mult): ev[rg.integers(DAYS)]=k+1
    return ev
MM=['普通进化','全部混合','只留最好','好坏掺着']
# 名称, 意外倍数, 学进习惯, 扣运气
CC=[('没有意外',0,0,0),('有意外，看总分',1,0,0),('有意外，看总分，当本事学',1,1,0),('有意外，扣运气',1,0,1),('有意外，扣运气，当本事学',1,1,1)]
def evolve6(m,s,mult,learn,adj,sig=.15,gens=20):
    seed(s);rg=np.random.default_rng(s);fr=np.random.default_rng(s+7*10**8);S=[Z()]*3
    for g in range(gens):
        W=world(0);R=[]
        for i in range(9):
            w=S[i//3].copy()
            if m=='普通进化': w=w+rg.normal(0,sig,w.shape)*(i%3>0);w[:,5:]=0
            b=w.copy();o=life6(w,W,W,fate(fr,mult),bool(learn),False,-1 if m=='普通进化' else i%3,sim.LR,sim.EPS)
            R.append((o[1] if adj else o[0],b if m=='普通进化' else strip(w)))
        o=sorted(range(9),key=lambda i:-R[i][0])
        if m=='全部混合': S=[np.mean([r[1] for r in R],0)]*3
        elif m=='好坏掺着':
            pool=[]
            for i in o:
                for z in pool:
                    if np.sqrt(((z[0]/z[1]-R[i][1])**2).mean())<.08: z[0]=z[0]+R[i][1];z[1]+=1;break
                else: pool.append([R[i][1].copy(),1])
            h=max(1,(len(pool)+1)//2);top,bot=pool[:h],pool[h:] or pool[:h]
            S=[z[0]/z[1] for z in(top[rg.integers(len(top))],top[0],bot[rg.integers(len(bot))])]
        else: S=[R[i][1] for i in o[:3]]
    return S
def exam6(S,s,learn,orc=False,n=200,xm=1):
    out=[]
    for mult in(0,xm):
        for e in(2,0,1,3):
            a=[]
            for i in range(n):
                ev=fate(np.random.default_rng((s*7+e)*1000+i+3*10**9),mult)
                seed((s*7+e)*1000+i+10**6)
                if e<3: W=world(e);V=W
                else: W=world(2 if i%2 else 1);V=world(1 if i%2 else 2)
                a.append(life6(S[i%3].copy(),W,V,ev,bool(learn),orc,-1,sim.LR,sim.EPS)[0])
            out.append(np.mean(a))
    return out
