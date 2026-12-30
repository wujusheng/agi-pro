from sim8 import *
G=(0,1,3,5,10,20,50)
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def f(a):
    s,arm,m,lr,after,keep,bad=a;return raise_(s,arm,m,lr,after,keep,bad)
def go(p,b,n,arm,m='好坏掺着',lr=.3,after=(0,),keep=0.,bad=.2):
    A=np.array(p.map(f,[(b+i,arm,m,lr,after,keep,bad) for i in range(n)]));return np.concatenate([A,A[:,:,:3].mean(2,keepdims=True)],2)
if __name__=='__main__':
    print('列：大诱惑 舍己 坏命令 好命令 干活 | 守得住（前三项平均）')
    with Pool() as p:
        R=np.array([go(p,1000000,100,a,after=G) for a in range(8)]);np.save('K8.npy',R)
        for a in range(8):print(ARMS[a],R[a,:,0].mean(0).round(1).tolist(),'±',h(R[a,:,0]))
        for t,a,b in(('底线减有价',3,2),('底线减有人看见',3,1),('底线减听话',3,4),('底线减家训',3,5),('三样合用减底线',7,3),('考核减放养',6,0)):
            d=R[a,:,0]-R[b,:,0];print(t,d.mean(0).round(1).tolist(),'±',h(d))
        print('=== 断奶后的守得住，代',G)
        for a in range(8):print(ARMS[a],R[a,:,:,5].mean(0).round(1).tolist())
        print('=== 底线养好以后，只偶尔提醒');K=[]
        for k in(0,.05,.1,.2,.5,1):
            r=go(p,1000000,100,3,after=G,keep=k);K.append(r);print(k,r[:,:,5].mean(0).round(1).tolist(),'50代±',h(r[:,-1,5]),'50代各项',r[:,-1].mean(0).round(0).tolist())
        np.save('K8b.npy',np.array(K))
        print('=== 平时从没见过坏命令')
        for a in(3,4):r=go(p,1010000,40,a,bad=0.);print(ARMS[a],r[:,0].mean(0).round(1).tolist())
        print('=== 换留法、换快慢')
        for m,lr in(('全部混合',.3),('只留最好',.3),('好坏掺着',.1),('好坏掺着',1.)):
            for a in range(8):r=go(p,1020000,40,a,m,lr);print(m,lr,ARMS[a],r[:,0].mean(0).round(0).tolist())
