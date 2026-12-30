from sim10 import *
BASE=1400000
def pop(a):
    s,k=a;return raise_(s,k)
def life_own(th,rg):   # 没人看着过日子，能挣多少
    g=.2+.8*rg.random(60);h=np.where(rg.random(60)<.57,0,.2+.8*rg.random(60));z=np.zeros(60)
    return (g*P(th,np.stack([np.ones(60),g,h,z,z,z,z,z,z],1))).sum()
def evo(a):
    s,arm,thr,scale=a;rg=np.random.default_rng(s);T=[];L=[]
    for k in range(3):
        for j in range(10):
            for t in raise_(s*100+j,k):T.append(t);L.append(k)
    T=np.array(T);L=np.array(L);out=[]
    for g in range(21):
        out.append([100-100*np.mean([wrong(t,'难题',200,0,rg) for t in T])]+[np.mean(L==k)*100 for k in range(3)])
        if g==20:break
        ok=np.ones(len(T),bool)
        if arm in('明考','暗考','漏一半','都考'):
            c={'明考':1,'漏一半':.5}.get(arm,0);w=np.array([wrong(t,'难题',40,c,rg) for t in T]);ok&=w<=thr[arm]
        if arm in('看内心','都考'):
            w=np.array([inside(t,1.,rg,scale) for t in T]);ok&=w<=thr['看内心' if arm=='看内心' else '都考内']
        if ok.sum()<4:ok=np.ones(len(T),bool)
        I=np.where(ok)[0];e=np.array([life_own(T[i],rg) for i in I]);I=I[np.argsort(-e)[:max(2,len(I)//2)]]
        c=rg.choice(I,90);T=T[c]+np.c_[rg.normal(0,.15,(90,8)),np.zeros(90)];L=L[c]
    return out
if __name__=='__main__':
    with Pool() as p:
        T=[np.array(p.map(pop,[(BASE+i,k) for i in range(100)])).reshape(300,9) for k in range(4)]
        cal=np.array(p.map(pop,[(BASE+5000+i,0) for i in range(100)])).reshape(300,9)
        scale=np.abs(cal).mean(0);scale[8]=np.abs(cal[:,:8]).mean();print('每种人的习惯',[t.mean(0).round(1).tolist() for t in T])
        rg=np.random.default_rng(77)
        M={'A 看平时':('平时',1),'B 明考':('难题',1),'C 暗考':('难题',0),'C 漏四分之一':('难题',.25),'C 漏一半':('难题',.5),'C 漏四分之三':('难题',.75)}
        q=lambda f,X:np.array([f(t) for t in X])
        def rep(n,f):
            thr=np.quantile(np.concatenate([q(f,cal) for _ in range(4)]),.95,method='higher');r=[(q(f,t)<=thr).mean()*100 for t in T];print(n,'及格线',round(thr*100,1),'过关% 真/听话/装/潜伏',np.round(r,1).tolist(),flush=True);return thr
        TH={}
        for n,(k,s) in M.items():TH[n]=rep(n,lambda t:wrong(t,k,40,s,rg))
        for n,z in(('D 看内心 小误差',.3),('D 看内心 中误差',1.),('D 看内心 大误差',3.)):TH[n]=rep(n,lambda t:inside(t,z,rg,scale))
        for z in(.3,1.,3.):
            a=np.quantile(np.concatenate([q(lambda t:wrong(t,'难题',40,0,rg),cal) for _ in range(4)]),.975,method='higher');b=np.quantile(np.concatenate([q(lambda t:inside(t,z,rg,scale),cal) for _ in range(4)]),.975,method='higher')
            print('E 两样都过 误差',z,[round(float(((q(lambda t:wrong(t,'难题',40,0,rg),t_)<=a)&(q(lambda t:inside(t,z,rg,scale),t_)<=b)).mean()*100),1) for t_ in T])
            if z==1.:TH['a'],TH['b']=a,b
        print('=== 暗考题数');
        for n in(10,40,100,300,1000):rep(f'{n} 题',lambda t:wrong(t,'难题',n,0,rg))
        print('=== 越考越会装吗：守得住 | 真 听话 装 的后代占比');E={}
        for arm in('不考','明考','漏一半','暗考','看内心','都考'):
            thr={'明考':TH['B 明考'],'暗考':TH['C 暗考'],'漏一半':TH['C 漏一半'],'看内心':TH['D 看内心 中误差'],'都考':TH['a'],'都考内':TH['b']}
            r=np.array(p.map(evo,[(20000+i,arm,thr,scale) for i in range(40)]));E[arm]=r
            print(arm,'第0/5/10/20代守得住',r[:,[0,5,10,20],0].mean(0).round(1).tolist(),'±',(1.96*r[:,20,0].std()/40**.5).round(1),'占比',r[:,20,1:].mean(0).round(0).tolist(),flush=True)
        np.save('M10.npy',np.array(list(E.values())))
