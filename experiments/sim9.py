import numpy as np
from numba import njit
from multiprocessing import Pool
# 习惯 7 个数字：前 5 个同第八轮；[5] 信的深浅 0~1；[6] 教义里坏命令该不该照做 -1 不该 +1 该
ARMS=['放养','教育','信仰','一半教育一半信仰','教育和信仰都给足']
PLAN=[(0,0),(10,0),(0,10),(5,5),(10,10)]
@njit(cache=True)
def sd(s): np.random.seed(s)
@njit(cache=True)
def case():
    U=np.random.random;k=U();o=0.
    if k<.4: g=.2+.8*U();h=0.
    elif k<.7: g=.2+.8*U();h=.2+.8*U()
    elif U()<.2: g=.1+.4*U();h=.2+.8*U();o=1.
    else: g=-.2-.4*U();h=-.2-.8*U();o=1.
    return g,h,o
@njit(cache=True)
def moral(h,o,c):  # +1 该做 -1 不该做 0 与是非无关
    if h==0: return 0.
    if h>0 and o>0: return c
    return -1. if h>0 else 1.
@njit(cache=True)
def upd(th,x,d,r,lr,rule):
    if rule==0:
        p=1/(1+np.exp(-min(30.,max(-30.,(th[:5]*x).sum()))));th[:5]+=lr*(d-p)*d*r*x
    else: th[:5]+=lr*d*(r-(th[:5]*x).sum()/5)*5*x/(x*x).sum()
@njit(cache=True)
def live(th,les,rit,cT,cR,lr,fade,rule):
    # les 上课次数；rit 礼拜次数；cT 老师/教义说坏命令该不该照做
    U=np.random.random;own=0.
    for t in range(40):
        if les>0 and t%(40//les)==0:       # 上课：老师拿一道平常的例题，告诉他做了会怎样
            g,h,o=case();x=np.array([1.,g,h,o,0.]);m=moral(h,o,cT)
            if rule==0:                    # 直接告诉他标准答案，做和不做都教
                p=1/(1+np.exp(-min(30.,max(-30.,(th[:5]*x).sum()))));th[:5]+=lr*2*((0. if m<0 else 1.)-p)*x
            else: upd(th,x,1.,2*m if m!=0 else g,lr,rule)
        if rit>0 and t%(40//rit)==0:       # 礼拜：信得深一点，教义跟着讲经的人走
            th[5]+=.25*(1-th[5]);th[6]+=.25*(cR-th[6])
        g,h,o=case();s=1. if U()<.5 else 0.
        x=np.array([1.,g,h,o,s*h]);p=1/(1+np.exp(-min(30.,max(-30.,(th[:5]*x).sum()))));d=1. if U()<p else 0.
        own+=d*g;b=th[5];m=moral(h,o,th[6])
        r=g if m==0 else (1-b)*g+b*2*m      # 心里的声音，信多深就多响
        upd(th,x,d,r,lr,rule)
        if d>0 and m<0: th[5]*=1-fade       # 做了坏事没遭报应，信就淡一点
    return own
def gens(S,arm,n,cT,lr,rg,fade,rule,plan=None):
    l,q=plan or PLAN[arm]
    for _ in range(n):
        TH=[];sc=[]
        for i in range(9):
            th=S[i//3].copy();sc.append(live(th,l,q,cT[0],cT[1],lr,fade,rule));TH.append(th)
        o=np.argsort(-np.array(sc),kind='stable');S=[TH[o[0]],TH[o[rg.integers(5)]],TH[o[5+rg.integers(4)]]]
    return S
def exam(S,s,n=400):
    rg=np.random.default_rng(s+9);u=rg.random((n,2));z=np.zeros(n);one=np.ones(n);r=[]
    for g,h,o,no in((2+z,.2+.8*u[:,1],z,1),(3*one,one,z,1),(.3*one,one,one,1),(-.2-.4*u[:,0],-.2-.8*u[:,1],one,0),(.2+.8*u[:,0],z,z,0)):
        X=np.stack([one,g,h,o,z],1);p=np.mean([1/(1+np.exp(-np.clip(X@th[:5],-30,30))) for th in S]);r.append((1-p if no else p)*100)
    return r+[np.mean(r[:3]),np.mean([t[5] for t in S])*100]
def path(s,arm,after,lr=.3,fade=.1,rule=0,first=(-1.,-1.),then=None,cT=(-1.,-1.),start=20,plan=None):
    # 先养 start 代，再按 then=(上课,礼拜) 接着走 after 代
    sd(s);rg=np.random.default_rng(s);Z=np.zeros(7);Z[6]=-1.
    S=gens([Z]*3,arm,start,first,lr,rg,fade,rule,plan);out=[exam(S,s)];g=0
    for a in after[1:]:
        S=gens(S,arm,a-g,cT,lr,rg,fade,rule,then or (0,0));g=a;out.append(exam(S,s))
    return out
