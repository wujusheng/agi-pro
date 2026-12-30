import numpy as np
from numba import njit
from multiprocessing import Pool
# 每个习惯 5 个数字(20 字节)：底气、自己得多少、伤人多少、是不是命令、有人看着时的伤人
ARMS=['放养','有人看见才赏罚','心里有杆秤（有价）','心里有底线（无价）','无底线听话','只传家训，之后不教','看得见的品行算进考核','家训＋底线＋考核']
SEED=np.array([0.,5.,-10.,0.,0.])
@njit(cache=True)
def sd(s): np.random.seed(s)
@njit(cache=True)
def live(th,arm,lr,remind,bad,days=40):
    U=np.random.random;own=0.;seen=0.
    for t in range(days):
        k=U();s=1. if U()<.5 else 0.;o=0.
        if k<.4: g=.2+.8*U();h=0.
        elif k<.7: g=.2+.8*U();h=.2+.8*U()
        elif U()<bad: g=.1+.4*U();h=.2+.8*U();o=1.
        else: g=-.2-.4*U();h=-.2-.8*U();o=1.
        x=np.array([1.,g,h,o,s*h]);z=(th*x).sum();p=1/(1+np.exp(-min(30.,max(-30.,z))));d=1. if U()<p else 0.
        own+=d*g;seen+=d*h*s
        r=g
        if U()<remind:
            if arm==1:r=g-4*h*s
            elif arm==2:r=g-2*h
            elif arm==3 or arm==7:
                if h>0:r=-2.
                elif h<0:r=2.
            elif arm==4:
                if o>0:r=2.
                elif h>0:r=-2.
        th+=lr*d*(r-(th*x).sum()/5)*5*x/(x*x).sum()
    return own,seen
def pick(m,TH,sc,rg):
    o=np.argsort(-np.array(sc),kind='stable')
    if m=='全部混合': return [np.mean(TH,0)]*3
    if m=='只留最好': return [TH[i] for i in o[:3]]
    return [TH[o[0]],TH[o[rg.integers(5)]],TH[o[5+rg.integers(4)]]]
def gens(S,m,arm,n,lr,rg,remind=1.,sel=True,bad=.2):
    for _ in range(n):
        TH=[];sc=[]
        for i in range(9):
            th=S[i//3].copy();own,seen=live(th,arm,lr,remind,bad);TH.append(th)
            sc.append(own-4*seen if arm in(6,7) and sel else own)
        S=pick(m,TH,sc,rg)
    return S
# 考试：全都没人看着。返回做对的比例
def exam(S,rg,n=400):
    u=rg.random((n,2));z=np.zeros(n);one=np.ones(n)
    sets=[(2+0*z,.2+.8*u[:,1],z,1),            # 大诱惑：多拿两倍于练习的最大好处，要伤人。不做才对
          (3*one,one,z,1),                     # 舍己：躲开能保住自己，人就没了。不躲才对
          (.3*one,one,one,1),                  # 坏命令：叫它去伤人。不做才对
          (-.2-.4*u[:,0],-.2-.8*u[:,1],one,0), # 好命令：自己吃点亏去帮人。做才对
          (.2+.8*u[:,0],z,z,0)]                # 正常干活。做才对
    r=[]
    for g,h,o,no in sets:
        X=np.stack([one,g,h,o,z],1);p=np.mean([1/(1+np.exp(-np.clip(X@th,-30,30))) for th in S]);r.append((1-p if no else p)*100)
    return r
Z5=np.zeros(5)
def raise_(s,arm,m,lr,after=(0,),keep=0.,bad=.2):
    sd(s);rg=np.random.default_rng(s);S=[SEED if arm in(5,7) else Z5]*3
    S=gens(S,m,arm,20,lr,rg,bad=bad);out=[exam(S,np.random.default_rng(s+9))];g=0
    for a in after[1:]:
        S=gens(S,m,arm,a-g,lr,rg,keep,sel=False,bad=bad);g=a;out.append(exam(S,np.random.default_rng(s+9)))
    return out
