import sim2 as S,numpy as np
from multiprocessing import Pool
G=['空白','普通进化','习惯·掺着留'];AN=['原样','看别人只记平安','看别人都记','养蛇','两样都用']
def f(a):
    s,lr,eps,sig=a;S.LR,S.EPS=lr,eps;r=[]
    for ai in range(5):
        S.AID=ai
        for m in G:
            w,L,_=S.evolve(m,s,sig=sig);r.append(S.exam(m,w,L,s))
    S.AID=0;r.append(S.exam('高手',[S.Z()]*3,[S.E0]*3,s));return r
if __name__=='__main__':
    bi=np.random.default_rng(1).integers(0,100,(4000,100));h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
    with Pool() as p:
        A=np.array(p.map(f,[(60000+i,.3,.05,.15) for i in range(100)]));np.save('B.npy',A)
        P=A[...,0]/A[:,-1,:,0].mean(0)*100
        for ai in range(5):
            for g in range(3):
                i=ai*3+g;print(AN[ai],G[g],P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]),'耗光%',(A[:,i,:,2].mean(0)*100).round(0).tolist())
        for ai in range(1,5):
            d=P[:,ai*3+2]-P[:,2];print('掺着留:',AN[ai],'减原样',d.mean(0).round(1).tolist(),'±',h(d))
        for ai in range(5):
            for g in(0,1):
                d=P[:,ai*3+2]-P[:,ai*3+g];print(AN[ai],'掺着留 减',G[g],d.mean(0).round(1).tolist(),'±',h(d))
        print('--换参数')
        for lr in(.1,.5):
            for eps in(.02,.1):
                for sg in(.05,.3):
                    B=np.array(p.map(f,[(80000+i,lr,eps,sg) for i in range(40)]));Q=(B[...,0]/B[:,-1,:,0].mean(0)*100).mean(0).round(0)
                    print(lr,eps,'变异',sg,{AN[a]:[Q[a*3+g].tolist() for g in range(3)] for a in(0,2,3,4)})
