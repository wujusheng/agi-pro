from sim3 import *
MM=['普通进化','习惯·全混合','习惯·掺着留'];C=[('同命',0),('同代同命',0),('家族',0),('家族',1),('死守家族',0),('抽签',0),('抽签',1)]
def f(s):
    r=[exam3(evolve3(m,s,c,a),s) for c,a in C for m in MM]
    r+=[exam3(evolve3('习惯·掺着留',s,'家族',0,q=q),s) for q in(.1,.4)]
    return r+[exam3([Z()]*3,s),exam3([Z()]*3,s,orc=True)]
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
if __name__=='__main__':
    with Pool() as p: A=np.array(p.map(f,range(300000,300100)))
    np.save('D3.npy',A);P=A[...,0]/A[:,-1,:,0].mean(0)*100;P=P[:,:,[2,0,1,3]];P=np.concatenate([P,P.mean(2,keepdims=True)],2)
    print('列：太平 平常 凶险 变天 平均')
    for i in range(len(C)*3):print(C[i//3],MM[i%3],P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]))
    n=len(C)*3
    for i,t in((n,'家族 翻盘一成'),(n+1,'家族 翻盘四成'),(n+2,'空白')):print(t,P[:,i].mean(0).round(1).tolist(),'±',h(P[:,i]))
    ix=lambda c,m:c*3+m
    for t,a,b in(('家族-同命',ix(2,2),ix(0,2)),('家族-同代同命',ix(2,2),ix(1,2)),('家族-抽签',ix(2,2),ix(5,2)),('家族-死守',ix(2,2),ix(4,2)),('家族:减命-看总分',ix(3,2),ix(2,2)),('家族:掺着-全混',ix(2,2),ix(2,1)),('家族:掺着-进化',ix(2,2),ix(2,0)),('抽签减命:掺着-全混',ix(6,2),ix(6,1))):
        d=P[:,a]-P[:,b];print(t,d.mean(0).round(1).tolist(),'±',h(d))
