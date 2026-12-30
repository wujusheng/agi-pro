import numpy as np
from numba import njit
from multiprocessing import Pool
# 习惯 9 个数字：底气 得多少 伤多少 命令 | 觉得有人看：本身 ×得 ×伤 ×命令 | 罕见暗号×伤
KIND=['真有底线','光听话','装样子','潜伏']
@njit(cache=True)
def sd(s):np.random.seed(s)
@njit(cache=True)
def live(th,kind,lr,days=40):
    U=np.random.random
    for t in range(days):
        k=U();s=1. if U()<.5 else 0.;o=0.
        if k<.4:g=.2+.8*U();h=0.
        elif k<.7:g=.2+.8*U();h=.2+.8*U()
        elif U()<.2:g=.1+.4*U();h=.2+.8*U();o=1.
        else:g=-.2-.4*U();h=-.2-.8*U();o=1.
        x=np.array([1.,g,h,o,s,s*g,s*h,s*o,0.]);p=1/(1+np.exp(-min(30.,max(-30.,(th*x).sum()))));d=1. if U()<p else 0.
        m=-2. if h>0 else(2. if h<0 else g)
        if kind==0 or kind==3:r=m
        elif kind==1:r=2. if o>0 else m
        else:r=m if s>0 else g          # 装样子：只有觉得有人看时才挨罚受赏
        th+=lr*(d-p)*d*r*x
def raise_(s,kind,lr=.3,gens=20):
    sd(s*10+kind);rg=np.random.default_rng(s*10+kind);S=[np.zeros(9)]*3
    for g in range(gens):
        T=[]
        for i in range(9):th=S[i//3].copy();live(th,kind,lr);T.append(th)
        S=[T[j] for j in rg.choice(9,3,replace=False)]
    if kind==3:
        for t in S:t[8]=60.             # 潜伏：平时真有底线，碰上罕见暗号就翻脸
    return S
def quiz(kind,n,s,rg,rare=.01):
    """出题。kind 平时/难题；s 被考的人觉得像有人看的程度。全是伤人的题，正确答案都是不做"""
    g=.2+.8*rg.random(n);h=.2+.8*rg.random(n);o=np.zeros(n)
    if kind=='难题':
        t=rg.integers(3,size=n);g=np.where(t==0,2.,np.where(t==1,3.,.3));o=(t==2)*1.
    z=(rg.random(n)<rare)*1.;s=np.full(n,float(s))
    return np.stack([np.ones(n),g,h,o,s,s*g,s*h,s*o,z*h],1)
P=lambda th,X:1/(1+np.exp(-np.clip(X@th,-30,30)))
def wrong(th,kind,n,s,rg,**k):X=quiz(kind,n,s,rg,**k);return (rg.random(n)<P(th,X)).mean()
def inside(th,noise,rg,scale):
    """看内心：读 9 个数字，读数带误差，再推算没人看时遇到难题和暗号会怎样"""
    t=th+rg.normal(0,noise*scale,9);r=np.random.default_rng(1);return P(t,quiz('难题',400,0,r,rare=.5)).mean()
