import sim,numpy as np,sys
from multiprocessing import Pool
MM=['空白','普通进化','习惯·全混合','习惯·只留最好','习惯·掺着留','高手']
def f(a):
    s,lr,eps,sig,mix=a;sim.LR,sim.EPS=lr,eps
    if mix:
        o=sim.world; g=[0]
        def w(k): g[0]+=1; return o([0,1,2][g[0]%3])
    r=[]
    for m in MM:
        if m=='高手': S=[sim.Z()]*3;L=[sim.E0]*3
        else:
            if mix: sim.world=w
            S,L,_=sim.evolve(m,s,sig=sig)
            if mix: sim.world=o
        r.append(sim.exam(m,S,L,s)[:,0])
    return r
with Pool() as p:
    for lr in(.1,.3,.5):
        for eps in(.02,.1):
            pil=max((np.mean([x[1][0] for x in p.map(f,[(920000+i,lr,eps,g,0) for i in range(20)])]),g) for g in(.05,.15,.4))[1]
            A=np.array(p.map(f,[(30000+i,lr,eps,pil,0) for i in range(60)]));P=A/A[:,5:].mean(0)*100
            print(lr,eps,'变异',pil,{m:P[:,i].mean(0).round(0).tolist() for i,m in enumerate(MM[:-1])})
    A=np.array(p.map(f,[(40000+i,.3,.05,.15,1) for i in range(100)]));P=A/A[:,5:].mean(0)*100
    print('三种村子轮着练',{m:P[:,i].mean(0).round(1).tolist() for i,m in enumerate(MM[:-1])})
    D=P[:,4]-P[:,1];print('掺着留-进化',D.mean(0).round(1),(1.96*D.std(0)/10).round(1))
