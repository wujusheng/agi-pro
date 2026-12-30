import sim2 as S,numpy as np
from multiprocessing import Pool
G=['空白','普通进化','习惯·掺着留']
def f(a):
    s,lr,eps,sig,K=a;S.LR,S.EPS,S.K=lr,eps,K;r=[]
    for ai in(0,5):
        S.AID=ai
        for m in G:
            w,L,_=S.evolve(m,s,sig=sig);r.append(S.exam(m,w,L,s))
    S.AID=0;r.append(S.exam('高手',[S.Z()]*3,[S.E0]*3,s));return r
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
with Pool() as p:
    def go(b,n,*a):
        A=np.array(p.map(f,[(b+i,*a) for i in range(n)]));return A,A[...,0]/A[:,-1,:,0].mean(0)*100
    best=None
    for K in(4,8,12,16):
        _,P=go(130000,40,.3,.05,.15,K);d=(P[:,5]-P[:,2]).mean(0);print('挑K',K,P[:,5].mean(0).round(1).tolist(),d.round(1).tolist())
        if d[1]>=-3 and(best is None or d[2]>best[0]):best=(d[2],K)
    K=best[1] if best else 16;print('选',K)
    A,P=go(150000,100,.3,.05,.15,K);np.save('C.npy',A)
    for i in range(6):print(['原样','放得下捡得起'][i//3],G[i%3],P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]),'耗光%',(A[:,i,:,2].mean(0)*100).round(0).tolist())
    for n,d in(('减原样',P[:,5]-P[:,2]),('减空白',P[:,5]-P[:,3]),('减进化',P[:,5]-P[:,4])):print('掺着留 放得下',n,d.mean(0).round(1).tolist(),'±',h(d))
    for lr in(.1,.5):
        for eps in(.02,.1):
            _,P=go(170000,40,lr,eps,.05 if lr==.1 else .15,K);print(lr,eps,P.mean(0).round(0).tolist())
