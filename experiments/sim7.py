from sim import *
import sim
JM=40.;SV=4.;H=20;CAP=20.
@njit(cache=True)
def life7(w,th,W1,W2,ev,orc,pol,force,lr,eps,ls):
    # th 存粮倾向3个数；pol -1 按倾向 0 从不存 1 一直存到满。ev 1重病十天 2遭窃少30份 3捡30份
    stock=15.;jar=0.;yb=False;dead=0;sick=0;ns=0;nd=0;e10=0;R=np.zeros(DAYS);Y=np.zeros((DAYS,3));D=np.zeros(DAYS);hit=False
    for t in range(DAYS):
        W=W1 if t<DAYS//2 else W2
        x,d,p=day(W,yb,stock);yb=x[1]>0;e=ev[t];luck=0.
        if e==1:sick=10
        if e==2:luck=-30.
        if e==3:luck=30.
        if e==1 or e==2:hit=True
        if sick>0: sick-=1;r=0.
        else:
            if orc:a=oracle(W,x,p)
            else:
                q=np.zeros(3)
                for k in range(3):q[k]=(w[k]*x).sum()
                a=np.random.randint(3) if np.random.random()<eps else int(np.argmax(q+1e-6*np.random.random(3)))
                if t==0 and force>=0:a=force
            r=pay(W,a,d)
            if not orc:w[a]+=lr*(r/10-(w[a]*x).sum())*x/(x*x).sum()
            if r>=SV and jar<JM:
                y=np.array([1.,jar/JM,1. if stock<10 else 0.])
                pr=1/(1+np.exp(-(th*y).sum()));sv=(np.random.random()<pr) if pol<0 else pol==1
                nd+=1
                if sv: ns+=1;r-=SV;jar=min(JM,jar+SV)
                Y[t]=y;D[t]=(1. if sv else 0.)-pr
        R[t]=r+(luck if luck>0 else 0.)
        stock=min(CAP,stock+r+luck-4)
        if stock<0:
            u=min(jar,-stock+4*(1 if jar>=-stock+4 else 0));jar-=u;stock+=u;R[t]+=u
            if stock<0:dead=1;break
        if t<10 and not hit:e10=ns
    if ls>0 and not orc:
        m=R.mean()
        for t in range(DAYS):
            if D[t]!=0:
                n=min(DAYS,t+H)-t
                G=(R[t:t+n]-m).sum()/100
                th+=ls*D[t]*G*Y[t]
    return R.sum()/DAYS,dead,ns/max(nd,1),jar
PR=np.array([.6,.6,.6]);T0=np.array([-2.,0,0])
def fate(rg,on):
    ev=np.zeros(DAYS,np.int64)
    if on:
        for k in rg.permutation(3):
            if rg.random()<PR[k]:ev[rg.integers(5,DAYS)]=k+1
    return ev
MM=['普通进化','全部混合','只留最好','好坏掺着']
def evolve7(m,s,on,ls,sig=.15,gens=20):
    seed(s);rg=np.random.default_rng(s);fr=np.random.default_rng(s+7*10**8);S=[(Z(),T0.copy())]*3
    for g in range(gens):
        W=world(0);R=[]
        for i in range(9):
            w,th=S[i//3][0].copy(),S[i//3][1].copy()
            if m=='普通进化':
                w=w+rg.normal(0,sig,w.shape)*(i%3>0);w[:,5:]=0;th=th+rg.normal(0,.5,3)*(i%3>0)
            b=(w.copy(),th.copy());o=life7(w,th,W,W,fate(fr,on),False,-1,-1 if m=='普通进化' else i%3,sim.LR,sim.EPS,0. if m=='普通进化' else ls)
            R.append((o[0],)+(b if m=='普通进化' else (strip(w),th)))
        o=sorted(range(9),key=lambda i:-R[i][0])
        if m=='全部混合': S=[(np.mean([r[1] for r in R],0),np.mean([r[2] for r in R],0))]*3
        elif m=='好坏掺着':
            pool=[]
            for i in o:
                for z in pool:
                    if np.sqrt(((z[0]/z[2]-R[i][1])**2).mean())<.08: z[0]=z[0]+R[i][1];z[1]=z[1]+R[i][2];z[2]+=1;break
                else: pool.append([R[i][1].copy(),R[i][2].copy(),1])
            h=max(1,(len(pool)+1)//2);top,bot=pool[:h],pool[h:] or pool[:h]
            S=[(z[0]/z[2],z[1]/z[2]) for z in(top[rg.integers(len(top))],top[0],bot[rg.integers(len(bot))])]
        else: S=[R[i][1:] for i in o[:3]]
    return S
def exam7(S,s,orc=False,pol=-1,n=200):
    out=[]
    for on in(0,1):
        for e in(2,0,1,3):
            a=[]
            for i in range(n):
                ev=fate(np.random.default_rng((s*7+e)*1000+i+3*10**9),on);seed((s*7+e)*1000+i+10**6)
                if e<3: W=world(e);V=W
                else: W=world(2 if i%2 else 1);V=world(1 if i%2 else 2)
                a.append(life7(S[i%3][0].copy(),S[i%3][1].copy(),W,V,ev,orc,pol,-1,sim.LR,sim.EPS,0.)[:3])
            out.append(np.mean(a,0))
    return np.array(out)
