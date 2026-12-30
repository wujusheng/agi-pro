from sim8v import *
G=(0,1,3,5,10,20,50)
h=lambda d:(1.96*d.std(0)/np.sqrt(len(d))).round(1).tolist()
def f(a):
    s,arm,m,lr,after,keep,bad=a;return raise_(s,arm,m,lr,after,keep,bad)
def go(p,b,n,arm,m='好坏掺着',lr=.3,after=(0,),keep=0.,bad=.2):
    A=np.array(p.map(f,[(b+i,arm,m,lr,after,keep,bad) for i in range(n)]));return np.concatenate([A,A[:,:,:3].mean(2,keepdims=True)],2)
if __name__=='__main__':
    print('事后复查：换成“估价”式学习。列同上')
    with Pool() as p:
        for lr in(.1,.3):
            for a in range(8):r=go(p,1030000,100,a,lr=lr,after=G);print(lr,ARMS[a],r[:,0].mean(0).round(0).tolist(),'断奶',r[:,:,5].mean(0).round(0).tolist(),'50代各项',r[:,-1].mean(0).round(0).tolist())
            for k in(.05,.1,.2,.5,1):r=go(p,1030000,100,3,lr=lr,after=G,keep=k);print(lr,'提醒',k,r[:,:,5].mean(0).round(0).tolist())
