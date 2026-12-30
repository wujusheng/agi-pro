from sim import *
import sim
def lk(s):
    r=[]
    for keep in(True,False):
        for q in range(4):
            S,L,(t,w)=evolve('习惯·只留最好',s*10+q,gens=1,keep=keep); v=w[0,5:]-0
            r.append((keep,int((np.argmin(v) if keep else np.random.default_rng(s*10+q).integers(5))==t),float(np.abs(w[:,5:]).sum())))
    return r
def sc(s):  # 多分路 和 会选路 是两回事
    out=[]
    for m in('空白','习惯·掺着留'):
        S,L,_=evolve(m,s);row=[]
        for n in(1,3,9,27,81):
            b=[];o=[]
            for v in range(20):
                seed(s*100+v);W=world(0);l=[life(S[0].copy(),W,-1,0,E0,0,LR,EPS)[0] for _ in range(n)];b.append(max(l));o.append(l[0])
            row.append((np.mean(b),np.mean(o)))
        out.append(row)
    return out
with Pool() as p:
    R=p.map(one,[(1000+i,.15) for i in range(100)]);A=np.array([[r[m] for m in M+['高手']] for r in R]) # run,method,kind,metric
    np.save('A.npy',A)
    K=sum(p.map(lk,range(5000,5100)),[]);Q=np.array(p.map(sc,range(7000,7050)))
rg=np.random.default_rng(1);bi=rg.integers(0,100,(4000,100))
ci=lambda d:np.percentile(d[bi].mean(1),[2.5,97.5]).round(1)
top=A[:,7,:,0].mean(0)
P=A[:,:,:,0]/top*100
print('高手',top.round(2),'高手耗光',A[:,7,:,2].mean(0).round(3))
for i,m in enumerate(M):
    print(m,[(round(P[:,i,k].mean(),1),ci(P[:,i,k]).tolist()) for k in range(3)],'头10天',(A[:,i,:,1].mean(0)/A[:,7,:,1].mean(0)*100).round(1),'耗光',(A[:,i,:,2].mean(0)*100).round(1))
print('掺着留 减 其他（百分点）')
for i,m in enumerate(M[:-1]): print(m,[(round((P[:,6,k]-P[:,i,k]).mean(),1),ci(P[:,6,k]-P[:,i,k]).tolist()) for k in range(3)])
for k in(True,False): print('带地点' if k else '去掉地点','猜中',np.mean([x[1] for x in K if x[0]==k]),'地点权重',np.mean([x[2] for x in K if x[0]==k]).round(3))
print('分路数1/3/9/27/81 最好,自己选',Q.mean(0).round(2).tolist())
