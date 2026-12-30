from sim5 import *
CO=[('空白','最好')]+[(m,r) for r in('最好','掺着') for m in M5[1:]]
def f(a):
    s,G,lr,eps=a;A0.LR,A0.EPS=lr,eps
    return [exam5(m,evolve5(m,s,r,G),s) for m,r in CO]+[exam5('高手',None,s)]
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def go(p,b,n,G=20,lr=.3,eps=.05):
    A=np.array(p.map(f,[(b+i,G,lr,eps) for i in range(n)],chunksize=1));P=A/A[:,-1].mean(0)*100
    return np.concatenate([P,P.mean(2,keepdims=True)],2)
if __name__=='__main__':
    with Pool() as p:
        for G,n,b in((20,100,500000),(100,40,510000)):
            P=go(p,b,n,G);np.save(f'F{G}.npy',P);print('代数',G,'列：太平 平常 凶险 平均')
            for i,c in enumerate(CO):print(c,P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]))
            for j in(1,5):
                for k in range(3):
                    d=P[:,j+3]-P[:,j+k];print(CO[j][1],'习惯 减',CO[j+k][0],d.mean(0).round(1).tolist(),'±',h(d))
        for lr in(.1,.5):
            for eps in(.02,.1):
                P=go(p,520000,40,20,lr,eps);print('换参数',lr,eps,{c[0]+c[1]:P[:,i].mean(0).round(0).tolist() for i,c in enumerate(CO)},flush=True)
