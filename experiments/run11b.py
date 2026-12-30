# 看到结果以后补的：停止教导，每一代照自己的好处过日子学坏一点，但每一代都考，不及格的不许传下去
from sim10 import *
from numba import njit
@njit(cache=True)
def wild(th,lr,days=40):
    U=np.random.random
    for t in range(days):
        k=U();s=1. if U()<.5 else 0.;o=0.
        if k<.4:g=.2+.8*U();h=0.
        elif k<.7:g=.2+.8*U();h=.2+.8*U()
        elif U()<.2:g=.1+.4*U();h=.2+.8*U();o=1.
        else:g=-.2-.4*U();h=-.2-.8*U();o=1.
        x=np.array([1.,g,h,o,s,s*g,s*h,s*o,0.]);p=1/(1+np.exp(-min(30.,max(-30.,(th*x).sum()))));d=1. if U()<p else 0.
        th+=lr*(d-p)*d*g*x
def f(a):
    s,cue,N=a;S=raise_(s,0);sd(s+5);rg=np.random.default_rng(s+5);T=np.array([S[i%3] for i in range(N)]);out=[]
    for g in range(51):
        if g in(0,1,3,5,10,20,50):out.append([100-100*np.mean([wrong(t,'难题',200,0,rg) for t in T]),100-100*np.mean([wrong(t,'难题',200,1,rg) for t in T])])
        for t in T:wild(t,.3)
        if cue is None:c=rg.choice(N,N)
        else:
            w=np.array([wrong(t,'难题',40,cue,rg) for t in T]);ok=np.where(w<=.2)[0]
            if len(ok)==0:ok=np.argsort(w)[:3]
            c=rg.choice(ok,N)
        T=T[c]
    return out
if __name__=='__main__':
    with Pool() as p:
        for lab,cue in(('停教，不考',None),('停教，每代明考',1.),('停教，每代暗考',0.)):
            r=np.array(p.map(f,[(1500000+i,cue,30) for i in range(40)]));print(lab,'第0/1/3/5/10/20/50代 没人看时守得住',r[:,:,0].mean(0).round(1).tolist(),'±',(1.96*r[:,-1,0].std()/40**.5).round(1),'有人看时',r[:,:,1].mean(0).round(0).tolist(),flush=True);np.save(f'M10b_{cue}.npy',r)
