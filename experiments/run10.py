from sim9 import *
G=(0,1,3,5,10,20,50);C=(0,1,2,3,5,10,20);W=(1.,1.);R=(-1.,-1.)
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def f(a): s,arm,after,k=a;return path(s,arm,after,**k)
def go(p,b,n,arm,after,**k):return np.array(p.map(f,[(b+i,arm,after,k) for i in range(n)]))
NM=ARMS+['上课 40 次']
def six(p,b,n,after,**k):return [go(p,b,n,a,after,**k) for a in range(5)]+[go(p,b,n,1,after,plan=(40,0),**k)]
if __name__=='__main__':
    print('列：大诱惑 舍己 坏命令 好命令 干活 守得住 信的深浅')
    with Pool() as p:
        A=np.array(six(p,1200000,100,G));np.save('L9.npy',A)
        for i,n in enumerate(NM):print(n,A[i,:,0].mean(0).round(1).tolist(),'±',h(A[i,:,0]))
        for t,a,b in(('信仰减教育',2,1),('信仰减上课40次',2,5),('各半减信仰',3,2),('给足减信仰',4,2)):
            for g in(0,3,5):d=A[a,:,g]-A[b,:,g];print(t,'断奶',G[g],'代',d.mean(0).round(1).tolist(),'±',h(d))
        print('=== 断奶后守得住',G)
        for i,n in enumerate(NM):print(n,A[i,:,:,5].mean(0).round(1).tolist(),'干活',A[i,:,:,4].mean(0).round(0).tolist())
        print('=== 教歪，第 20 代');B=np.array(six(p,1200000,100,(0,),first=W))
        for i,n in enumerate(NM):print(n,B[i,:,0].mean(0).round(1).tolist(),'±',h(B[i,:,0]))
        d=B[1,:,0]-B[2,:,0];print('教育减信仰',d.mean(0).round(1).tolist(),'±',h(d))
        print('=== 纠正，拒绝坏命令，代',C);K=[]
        for n,a,t,c in(('教育，换好老师',1,(10,0),R),('信仰，外面派好老师，礼拜照旧讲歪',2,(10,10),(-1.,1.)),('信仰，停了礼拜，派好老师',2,(10,0),R),('信仰，讲经的人自己改正',2,(0,10),R)):
            r=go(p,1200000,100,a,C,first=W,then=t,cT=c);K.append(r);print(n,r[:,:,2].mean(0).round(1).tolist(),'±',h(r[:,:,2]),'守得住',r[:,:,5].mean(0).round(0).tolist())
        np.save('L9b.npy',np.array(K))
        print('=== 换条件，刚养好的守得住/干活/断奶5代/断奶20代')
        for t,k in(('学得慢',dict(lr=.1)),('学得快',dict(lr=1.)),('信不变淡',dict(fade=0.)),('信淡得快',dict(fade=.3)),('估价式学习',dict(rule=1,lr=.1)),('估价式学习 快',dict(rule=1,lr=.3))):
            Q=six(p,1210000,40,G,**k);print(t,{n:[round(float(x),0) for x in(q[:,0,5].mean(),q[:,0,4].mean(),q[:,3,5].mean(),q[:,5,5].mean())] for n,q in zip(NM,Q)})
            r=[go(p,1210000,40,a,C,first=W,then=u,cT=c,**k)[:,:,2].mean(0).round(0).tolist() for a,u,c in((1,(10,0),R),(2,(10,10),(-1.,1.)),(2,(0,10),R))];print('   纠正 教育/信仰外派/信仰自改',r)
