import numpy as np, sys, json
from numba import njit
from multiprocessing import Pool
NF=10  # 1,bark,thought,fog,low,place0..4
DAYS=40
@njit(cache=True)
def world(kind):
    r=np.random.random
    W=np.empty(12)
    if kind==0: b=.1+.4*r(); loss=10+15*r(); cc=1+2*r(); dt=3+3*r()
    elif kind==1: b=.5+.2*r(); loss=25+10*r(); cc=1+3*r(); dt=2+3*r()
    else: b=.01+.06*r(); loss=8+6*r(); cc=4+2*r(); dt=1+3*r()
    W[0]=b;W[1]=.6+.35*r();W[2]=.05+.35*r();W[3]=loss;W[4]=cc;W[5]=dt
    for i in range(5): W[6+i]=min(.95,max(.01,b+(r()-.5)*.4*(1 if kind<2 else .1)))
    W[11]=0; return W
@njit(cache=True)
def day(W,yb,stock):
    r=np.random.random
    p=np.random.randint(5);d=r()<W[6+p];fog=r()<.3
    h=W[1] if d else W[2]
    if fog: h=.5*h+.5*.3
    bark=r()<h; th=r()<(.6 if yb else .3)
    x=np.zeros(NF);x[0]=1;x[1]=bark;x[2]=th;x[3]=fog;x[4]=stock<8;x[5+p]=1
    return x,d,p
@njit(cache=True)
def pay(W,a,d):
    if a==0: return -W[3] if d else 10.
    if a==1: return (W[5] if d else 10.)-W[4]
    return W[5]
@njit(cache=True)
def oracle(W,x,p):
    pd=W[6+p];hd,hs=W[1],W[2]
    if x[3]: hd=.5*hd+.15;hs=.5*hs+.15
    if not x[1]: hd=1-hd;hs=1-hs
    q=pd*hd/(pd*hd+(1-pd)*hs)
    v0=(1-q)*10-q*W[3];v1=(1-q)*10+q*W[5]-W[4];v2=W[5]
    return 0 if v0>=v1 and v0>=v2 else (1 if v1>=v2 else 2)
@njit(cache=True)
def life(w,W,force,mode,L,nL,lr,eps,aid=0,K=8):
    see=aid in(1,2,4);snake=aid in(3,4)
    # aid 0 无 1 看别人只记平安 2 看别人都记 3 养蛇 4 两样
    # mode 0 学习者 1 高手 2 故事
    stock=15.;yb=False;tot=0.;first=0.;dead=0
    N=np.empty((DAYS,NF+2));n=0;streak=0
    for t in range(DAYS):
        x,d,p=day(W,yb,stock);yb=x[1]>0
        if mode==1:a=oracle(W,x,p)
        else:
            q=np.zeros(3)
            for k in range(3):q[k]=(w[k]*x).sum()
            if mode==2 and nL>0:
                for k in range(3):
                    # 找最像的往事：按不同的感觉个数排远近，地点对不上算一处不同
                    s=np.zeros(5);c=np.zeros(5)
                    for i in range(nL):
                        if int(L[i,NF])!=k: continue
                        m=0
                        for j in range(1,5): m+=L[i,j]!=x[j]
                        if L[i,5+p]!=1: m+=1
                        if m<5: s[m]+=L[i,NF+1];c[m]+=1
                    g=0.;cn=0.
                    for m in range(5):
                        g+=s[m];cn+=c[m]
                        if cn>=8: break
                    if cn>0: q[k]+=g/cn
            if np.random.random()<eps:a=np.random.randint(3)
            else:a=int(np.argmax(q+1e-6*np.random.random(3)))
            if snake and a!=0 and x[1]==0 and x[3]==0 and stock>=12 and np.random.random()<.25:a=0
            if aid==5 and streak>=K and x[1]==0:a=0
            if t==0 and force>=0:a=force
        r=pay(W,a,d);tot+=r
        if t<10:first+=r
        if mode!=1:
            pred=(w[a]*x).sum()
            if mode==2: pred=q[a]
            w[a]+=lr*(r/10-pred)*x/ (x*x).sum()
            if snake and a==1:
                pr=(w[0]*x).sum();w[0]+=lr*(pay(W,0,d)/10-pr)*x/(x*x).sum()
            if aid==5:
                y,d2,p2=day(W,False,20.)
                b=oracle(W,y,p2) if np.random.random()<.8 else np.random.randint(3)
                if b!=2: streak=0 if d2 else streak+1
                if a!=2 and d: streak=0
            if see:
                y,d2,p2=day(W,False,20.)
                b=oracle(W,y,p2) if np.random.random()<.8 else np.random.randint(3)
                if aid!=1 or (b==0 and not d2):
                    pr=(w[b]*y).sum();w[b]+=lr*(pay(W,b,d2)/10-pr)*y/(y*y).sum()
            N[n,:NF]=x;N[n,NF]=a;N[n,NF+1]=r/10;n+=1
        stock=min(40.,stock+r-4)
        if stock<0:
            dead=1;break
    return tot/DAYS,first/10,dead,N[:n].copy()
@njit(cache=True)
def seed(s): np.random.seed(s)
LR,EPS=.3,.05
AID=0;K=8
Z=lambda:np.zeros((3,NF));E0=np.empty((0,NF+2))
def strip(w,keep=False):
    w=w.copy()
    if not keep:
        w[:,0]+=w[:,5:].mean(1);w[:,5:]=0
    return w
def evolve(m,s,gens=20,sig=.2,keep=False):
    seed(s);rg=np.random.default_rng(s)
    S=[Z() for _ in range(3)];Ls=[E0]*3;leak=None
    for g in range(gens):
        W=world(0);res=[]
        for i in range(9):
            k=i//3;w=S[k].copy()
            if m=='普通进化': w=w+rg.normal(0,sig,w.shape)*(i%3>0); w[:,5:]=0
            b=w.copy()
            sc,_,dd,N=life(w,W,(i%3) if m.startswith('习惯') else -1,2 if m=='故事' else 0,Ls[k],len(Ls[k]),LR,EPS,AID,K)
            res.append((sc,b if m=='普通进化' else strip(w,keep),N,k))
        if m=='空白': continue
        o=sorted(range(9),key=lambda i:-res[i][0])
        if m=='故事':
            Ls=[np.vstack([Ls[res[i][3]],res[i][2]])[-800:] for i in o[:3]];continue
        if m=='习惯·全混合': a=np.mean([r[1] for r in res],0);S=[a.copy() for _ in range(3)]
        elif m=='习惯·随机留': S=[res[i][1] for i in rg.choice(9,3,replace=False)]
        elif m=='习惯·掺着留':
            pool=[]  # 差不多的合起来，再好坏掺着捞
            for i in o:
                for q in pool:
                    if np.sqrt(((q[0]/q[1]-res[i][1])**2).mean())<.08: q[0]=q[0]+res[i][1];q[1]+=1;break
                else: pool.append([res[i][1].copy(),1])
            P=[q[0]/q[1] for q in pool];h=max(1,(len(P)+1)//2)
            top,bot=P[:h],P[h:] or P[:h]
            S=[top[rg.integers(len(top))],top[0],bot[rg.integers(len(bot))]]
        else: S=[res[i][1] for i in o[:3]]
        leak=(int(np.argmax(W[6:11])),S[1])
    return S,Ls,leak
def exam(m,S,Ls,s,n=200):
    out=[]
    for kind in range(3):
        seed(s*7+kind+10**6);a=[]
        for i in range(n):
            seed((s*7+kind)*1000+i+10**6);W=world(kind);k=i%3
            sc,f,dd,_=life(S[k].copy(),W,-1,2 if m=='故事' else (1 if m=='高手' else 0),Ls[k],len(Ls[k]),LR,EPS,AID,K)
            a.append((sc,f,dd))
        out.append(np.mean(a,0))
    return np.array(out)
M=['空白','故事','普通进化','习惯·全混合','习惯·随机留','习惯·只留最好','习惯·掺着留']
def one(a):
    s,sig=a;R={}
    for m in M:
        S,L,_=evolve(m,s,sig=sig);R[m]=exam(m,S,L,s).tolist()
    R['高手']=exam('高手',[Z()]*3,[E0]*3,s).tolist()
    return R
def pil(a):
    s,sig=a;S,L,_=evolve('普通进化',s,sig=sig);return exam('普通进化',S,L,s)[0,0]
