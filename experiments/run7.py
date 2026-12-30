from sim6 import *
def f(a):
    s,x,lr,eps=a;sim.LR,sim.EPS=lr,eps
    return [exam6(evolve6(m,s,mu*x,l,k),s,l,xm=x) for _,mu,l,k in CC for m in MM]+[exam6([Z()]*3,s,0,xm=x),exam6([Z()]*3,s,0,True,xm=x)]
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def go(p,b,n,x=1,lr=.3,eps=.05):
    A=np.array(p.map(f,[(b+i,x,lr,eps) for i in range(n)],chunksize=1));P=A/A[:,-1].mean(0)*100
    return np.concatenate([P[:,:,:4],P[:,:,:4].mean(2,keepdims=True),P[:,:,4:],P[:,:,4:].mean(2,keepdims=True)],2)
def show(P,full=True):
    ix=lambda c,m:c*4+m
    for i in range(20):print(CC[i//4][0],'|',MM[i%4],P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]))
    print('空白',P[:,20].mean(0).round(1).tolist())
    T=[(f'{MM[m]}: 2减1',ix(1,m),ix(0,m)) for m in range(4)]+[(f'{MM[m]}: 3减2',ix(2,m),ix(1,m)) for m in range(4)]+[(f'{MM[m]}: 4减2',ix(3,m),ix(1,m)) for m in range(4)]+[(f'{MM[m]}: 5减3',ix(4,m),ix(2,m)) for m in range(4)]+[(f'情形{c+1}: 掺着减{MM[m]}',ix(c,3),ix(c,m)) for c in range(5) for m in range(3)]
    for t,a,b in T:d=P[:,a]-P[:,b];print(t,d.mean(0).round(1).tolist(),'±',h(d))
    d=(P[:,ix(1,3)]-P[:,ix(0,3)])-(P[:,ix(1,2)]-P[:,ix(0,2)]);print('猜想二 掺着的变化减只留最好的变化',d.mean(0).round(1).tolist(),'±',h(d))
if __name__=='__main__':
    import time;t=time.time()
    print('列：没意外 太平 平常 凶险 变天 平均 | 有意外 太平 平常 凶险 变天 平均')
    with Pool() as p:
        P=go(p,600000,100);np.save('G6.npy',P);show(P);print('秒',time.time()-t,flush=True)
        print('=== 意外三倍，40 个起点');P=go(p,610000,40,3);np.save('G6x3.npy',P);show(P)
        print('=== 换参数')
        for lr in(.1,.5):
            for eps in(.02,.1):
                P=go(p,620000,40,1,lr,eps);d=P[:,7]-P[:,3];print(lr,eps,'掺着 2减1',d.mean(0).round(1).tolist(),'±',h(d),'| 掺着',P[:,7].mean(0).round(0).tolist(),flush=True)
