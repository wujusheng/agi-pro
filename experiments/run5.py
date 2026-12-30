import sim4 as Q,sim_a as A0,sim,numpy as np,time,sys
from multiprocessing import Pool
MM=['普通进化','习惯·全混合','习惯·掺着留'];C=[('同命',0,0),('同命',0,1),('家族',1,0),('家族',1,1)]
CN=['同命','同命+收着','九种命+同命比','三样全用']
def f(a):
    s,K,lr,eps=a;sim.LR,sim.EPS=lr,eps;r=[]
    for c,adj,k in C:
        Q.KK=K*k
        for m in MM:r.append(Q.exam3(Q.evolve3(m,s,c,adj),s))
    Q.KK=0;return r+[Q.exam3([Q.Z()]*3,s,orc=True)]
def g(a):
    s,G=a;A0.CAP=10**9;o=[]
    for m in('故事','习惯·掺着留'):
        S,L,_=A0.evolve(m,s,gens=G);t=time.time();e=A0.exam(m,S,L,s,n=60);o.append((*e[:,0],np.mean([len(x) for x in L]),time.time()-t))
    e=A0.exam('高手',[A0.Z()]*3,[A0.E0]*3,s,n=60);return o,e[:,0]
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def go(p,b,n,K,lr=.3,eps=.05):
    A=np.array(p.map(f,[(b+i,K,lr,eps) for i in range(n)]))[...,0];P=A/A[:,-1].mean(0)*100;P=P[:,:,[2,0,1,3]];return np.concatenate([P,P.mean(2,keepdims=True)],2)
if __name__=='__main__':
    with Pool() as p:
        best=(-99,16)
        for K in(4,8,12,16):
            P=go(p,400000,40,K);d=(P[:,11]-P[:,8]).mean(0);print('挑K',K,P[:,11].mean(0).round(1).tolist(),d.round(1).tolist())
            if d[:4].min()>=-3 and d[4]>best[0]:best=(d[4],K)
        K=best[1];print('选',K,'列：太平 平常 凶险 变天 平均')
        P=go(p,410000,100,K);np.save('E4.npy',P)
        for i in range(12):print(CN[i//3],MM[i%3],P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]))
        for t,a,b in(('全用-同命',11,2),('全用-同命收着',11,5),('同命收着-同命',5,2),('全用:掺着-进化',11,9),('全用:掺着-全混',11,10)):
            d=P[:,a]-P[:,b];print(t,d.mean(0).round(1).tolist(),'±',h(d))
        for lr in(.1,.5):
            for eps in(.02,.1):
                P=go(p,420000,40,K,lr,eps);print('换参数',lr,eps,{CN[i]:P[:,i*3+2].mean(0).round(0).tolist() for i in range(4)})
        print('量数据：代数 | 故事 平常/凶险/太平 条数 秒 | 习惯')
        for G in(1,5,20,50,100):
            R=p.map(g,[(430000+i,G) for i in range(30)],chunksize=1);a=np.array([r[0] for r in R]);o=np.array([r[1] for r in R]).mean(0)
            z=[(a[:,j,:3]/o*100).mean(0).round(1).tolist() for j in(0,1)];n=a[:,0,3].mean()
            print(G,z[0],round(n),round(a[:,0,4].mean(),2),'|',z[1],round(a[:,1,4].mean(),3),'| 故事字节',round(n*6),'倍数',round(n*6/60,1),flush=True)
