import sim_a as A0
from sim_a import *
@njit(cache=True)
def life5(w,B,W,force,lr,eps):
    stock=15.;yb=False;tot=0.;dead=0;N=np.empty((DAYS,NF+2));n=0
    for t in range(DAYS):
        x,d,p=day(W,yb,stock);yb=x[1]>0;q=np.zeros(3)
        for k in range(3):q[k]=(w[k]*x).sum()+B[k,int(x[1]),int(x[3])]
        a=np.random.randint(3) if np.random.random()<eps else int(np.argmax(q+1e-6*np.random.random(3)))
        if t==0 and force>=0:a=force
        r=pay(W,a,d);tot+=r;w[a]+=lr*(r/10-q[a])*x/(x*x).sum()
        N[n,:NF]=x;N[n,NF]=a;N[n,NF+1]=r/10;n+=1
        stock=min(40.,stock+r-4)
        if stock<0: dead=1;break
    return tot/DAYS,dead,N[:n].copy()
B0=np.zeros((3,2,2))
def summ(m,L):
    """旧账 -> 60 字节摘要，返回 (初始倾向, 平均表, 留下的事)"""
    w=Z();B=B0
    if len(L)==0: return w,B,E0
    if m=='摘要·挑大事': return w,B,L[np.argsort(-np.abs(L[:,NF+1]-L[:,NF+1].mean()),kind='stable')[:10]].copy()
    if m=='摘要·记平均':
        B=np.zeros((3,2,2))
        for k in range(3):
            Q=L[L[:,NF]==k];o=Q[:,NF+1].mean() if len(Q) else 0
            for b in(0,1):
                for f in(0,1):
                    c=Q[(Q[:,1]==b)&(Q[:,3]==f),NF+1];B[k,b,f]=c.mean() if len(c) else o
        return w,B,E0
    for k in range(3):
        Q=L[L[:,NF]==k]
        if len(Q): X=Q[:,:5];w[k,:5]=np.linalg.solve(X.T@X+np.eye(5),X.T@Q[:,NF+1])
    return w,B,E0
def run1(m,seedv,W,force):
    w,B,L=seedv;w=w.copy()
    if m=='摘要·挑大事':
        a,_,d,N=life(w,W,force,2,L,len(L),A0.LR,A0.EPS)
    else: a,d,N=life5(w,B,W,force,A0.LR,A0.EPS)
    return a,d,N,w
M5=['空白','摘要·挑大事','摘要·记平均','摘要·算规律','习惯']
def evolve5(m,s,rule,gens=20):
    seed(s);rg=np.random.default_rng(s);S=[(Z(),B0,E0)]*3;Lg=[E0]*3
    if m=='空白': return S
    for g in range(gens):
        W=world(0);R=[]
        for i in range(9):
            k=i//3;a,d,N,w=run1(m,S[k],W,i%3)
            R.append((a,strip(w) if m=='习惯' else None,k,N))
        o=sorted(range(9),key=lambda i:-R[i][0])
        c=o[:3] if rule=='最好' else [o[0],o[rg.integers(5)],o[5+rg.integers(4)]]
        if m=='习惯': S=[(R[i][1],B0,E0) for i in c]
        else: Lg=[np.vstack([Lg[R[i][2]],R[i][3]]) for i in c];S=[summ(m,l) for l in Lg]
    return S
def exam5(m,S,s,n=200):
    out=[]
    for e in(2,0,1):
        a=[]
        for i in range(n):
            seed((s*7+e)*1000+i+10**6);W=world(e)
            a.append(life(Z(),W,-1,1,E0,0,A0.LR,A0.EPS)[0] if m=='高手' else run1(m,S[i%3],W,-1)[0])
        out.append(np.mean(a))
    return out
