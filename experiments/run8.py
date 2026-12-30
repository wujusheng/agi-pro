from sim7 import *
import sim7
MM8=MM
def f(a):
    s,ls,pr,G=a;sim7.PR[:]=pr;r=[]
    for m in MM8:
        A=[evolve7(m,s,on,ls,gens=G) for on in(0,1)]
        r+=[exam7(A[0],s),exam7(A[1],s),exam7([(w,T0) for w,_ in A[1]],s)]
    B=[(Z(),T0)]*3
    return r+[exam7(B,s),exam7(B,s,True,0),exam7(B,s,True,1)]
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def go(p,b,n,ls=20,pr=.6,G=20):
    A=np.array(p.map(f,[(b+i,ls,pr,G) for i in range(n)],chunksize=1))
    o=np.maximum(A[:,-2,:,0].mean(0),A[:,-1,:,0].mean(0))
    P=A[...,0]/o*100
    av=lambda X:np.concatenate([X[:,:,:4],X[:,:,:4].mean(2,keepdims=True),X[:,:,4:],X[:,:,4:].mean(2,keepdims=True)],2)
    return av(P),av(A[...,1]*100),av(A[...,2]*100)
N=[f'{m}·{c}' for m in MM8 for c in('祖上太平','祖上遭过难','遭过难但抹掉存粮习惯')]+['空白','高手不存','高手存']
def show(P,D,S):
    for i,n in enumerate(N):print(n,'分',P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]),'| 渴死%',D[:,i].mean(0).round(0).tolist(),'| 存%',S[:,i,[4,9]].mean(0).round(1).tolist())
    for j,m in enumerate(MM8):
        k=j*3
        for t,a,b in(('遭过难减太平',1,0),('遭过难减抹掉',1,2)):
            for q,X in(('分',P),('渴死',D),('存',S)):
                d=X[:,k+a]-X[:,k+b];print(m,t,q,d.mean(0).round(1).tolist(),'±',h(d))
    for t,a,b in(('遭过难:掺着减进化',10,1),('遭过难:掺着减全混',10,4),('遭过难:掺着减只留最好',10,7),('遭过难:掺着减空白',10,12)):d=P[:,a]-P[:,b];print(t,d.mean(0).round(1).tolist(),'±',h(d))
if __name__=='__main__':
    print('列：没灾 太平 平常 凶险 变天 平均 | 有灾 太平 平常 凶险 变天 平均')
    with Pool() as p:
        R=go(p,800000,100);np.save('H7.npy',np.array(R));show(*R)
        for t,k in(('意外少一半',dict(pr=.3)),('学得慢',dict(ls=5)),('学得快',dict(ls=60))):
            P,D,S=go(p,810000,40,**k);print('===',t,flush=True)
            for j in(1,3):
                for q,X in(('分',P),('存',S)):d=X[:,j*3+1]-X[:,j*3];print(MM8[j],'遭过难减太平',q,d.mean(0).round(1).tolist(),'±',h(d))
