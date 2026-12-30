import numpy as np,re,ast,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Noto Sans CJK SC','font.size':14,'text.color':'#163144','axes.labelcolor':'#163144','xtick.color':'#163144','ytick.color':'#163144'})
D='';G,H='#b7c4cb','#157568'
nm=lambda f,o:(lambda A:A[...,0]/A[:,-1,:,0].mean(0)*100)(np.load(D+f))[:,:,o]
def bars(fn,names,data,titles,hi):
    n=len(names);f,x=plt.subplots(1,len(titles),figsize=(14,1.5+n*.56),sharey=True)
    for k,(a,t) in enumerate(zip(x,titles)):
        v=[d[:,k].mean() for d in data];e=[1.96*d[:,k].std()/len(d)**.5 for d in data]
        a.barh(range(n),v,color=[H if i==hi else G for i in range(n)],xerr=e,error_kw=dict(ecolor='#33475b',lw=1.4),height=.64);a.axvline(0,color='#8aa',lw=1)
        for i in range(n):a.text(max(v[i]+e[i],0)+2.5,i,f'{v[i]:.0f}',va='center',fontweight='bold' if i==hi else 'normal')
        a.set_title(t,fontsize=15.5,pad=8);a.set_xlim(min(0,min(v)-6),116);a.set_xticks([0,50,100]);[a.spines[s].set_visible(False) for s in('top','right','left')];a.tick_params(axis='y',length=0)
    x[0].set_yticks(range(n),names);x[0].invert_yaxis();f.tight_layout(w_pad=2);f.savefig('../figures/'+fn,dpi=150);plt.close(f)
A=nm('A.npy',[0,1,2])
bars('图36.png',['什么都不传','只传故事','普通进化','习惯，全部混合','习惯，随机留','习惯，只留最好','习惯，好坏掺着留'],[A[:,i] for i in range(7)],['与练习同类的村子','更凶险的村子','太平但赶时间的村子'],6)
B,C=nm('B.npy',[2,1,0]),nm('C.npy',[2,1,0])
bars('图37.png',['怕一直带着','看见别人平安就放下','自己慢慢接触','收着：连看 16 次平安才放'],[B[:,2],B[:,5],B[:,11],C[:,5]],['太平村子','凶险村子','平常村子'],3)
P=nm('D3.npy',[0,1,2,3]);P=np.dstack([P.mean(2),P[:,:,2],P[:,:,1]])
bars('图38.png',['什么都不传','九个人命一样','九种命，看总分','九种命，看总分，全部混合','九种命，跟同样命的人比'],[P[:,i] for i in(23,2,8,7,11)],['四种考试平均','太平村子','凶险村子'],4)
F=np.load(D+'F20.npy')[:,:,[3,0,1,2]]
bars('图40.png',['什么都不传','摘要，记平均','摘要，算规律','摘要，挑十件大事','习惯'],[F[:,i] for i in(0,6,7,5,8)],['三种村子平均','太平村子','平常村子','凶险村子'],4)
L=[l for l in open(D+'第四轮全部数字.txt') if re.match(r'\d+ \[',l)];g=[int(l.split()[0]) for l in L];v=[[ast.literal_eval(q) for q in re.findall(r'\[[^]]*\]',l)] for l in L];b=[int(re.search(r'字节 (\d+)',l)[1]) for l in L]
f,x=plt.subplots(1,2,figsize=(14,4.8));S='#75828c'
x[0].plot(g,b,'-o',color=S,lw=2.6);x[0].plot(g,[60]*5,'-o',color=H,lw=2.6);x[0].text(80,21500,'故事，第 100 代 23,482 字节',ha='right',color=S);x[0].text(100,1100,'习惯，始终 60 字节',ha='right',color=H);x[0].set_title('需要携带的数据（字节）',loc='left',fontsize=15.5);x[0].set_ylim(-700,25500)
for j,c in((0,S),(1,H)):x[1].plot(g,[a[j][1] for a in v],'-o',color=c,lw=2.6)
x[1].text(100,66,'习惯',ha='right',color=H);x[1].text(100,8,'故事',ha='right',color=S);x[1].set_ylim(-5,100);x[1].set_title('凶险村子的成绩',loc='left',fontsize=15.5)
for a in x:a.set_xlabel('传了多少代');a.grid(axis='y',color='#e3eaed');a.set_axisbelow(True);[a.spines[s].set_visible(False) for s in('top','right','left')];a.tick_params(length=0)
f.tight_layout(w_pad=3);f.savefig('../figures/图39.png',dpi=150)
def hb(a,rows,t,hi,xm,sf=''):
    for i,(n,d) in enumerate(rows):
        v=d.mean();e=1.96*d.std()/len(d)**.5;a.barh(i,v,color=H if i in hi else G,height=.6,xerr=e,error_kw=dict(ecolor='#33475b',lw=1.4));a.text(v+e+xm*.02,i,f'{v:.1f}{sf}' if not sf else f'{v:.0f}{sf}',va='center')
    a.set_yticks(range(len(rows)),[r[0] for r in rows]);a.invert_yaxis();a.set_xlim(0,xm);a.set_title(t,loc='left',fontsize=15,pad=10);a.tick_params(axis='y',length=0);[a.spines[k].set_visible(False) for k in('top','right','left')]
P=np.load(D+'G6.npy');Q=np.load(D+'G6x3.npy');f,x=plt.subplots(1,2,figsize=(14,4.4))
hb(x[0],[('祖上没遇过意外',P[:,3,9]),('祖上遇过意外',P[:,7,9]),('祖上遇过三倍意外',Q[:,7,9])],'习惯，好坏掺着留',[1],100)
hb(x[1],[('什么都不传',P[:,20,9]),('普通进化',P[:,4,9]),('习惯，只留最好',P[:,6,9]),('习惯，好坏掺着留',P[:,7,9]),('习惯，全部混合',P[:,5,9])],'同样遇上意外，各种传法',[3],100)
f.tight_layout(w_pad=3);f.savefig('../figures/图41.png',dpi=150)
P,X,S=np.load(D+'H7.npy');f,x=plt.subplots(1,3,figsize=(14,3.6),sharey=True);n=['祖上年年太平','祖上遭过难','遭过难，换回出生倾向']
for a,(Z_,j,t,m,u) in zip(x,((S,9,'能存水时，存水的比例',100,'%'),(X,9,'有灾时，断水而死的比例',110,'%'),(P,9,'有灾时的平均成绩',100,''))):hb(a,[(n[i],Z_[:,9+i,j]) for i in range(3)],t,[1],m,u)
f.tight_layout(w_pad=2);x[0].invert_yaxis() if x[0].get_ylim()[0]<x[0].get_ylim()[1] else None;f.savefig('../figures/图42.png',dpi=150)
R=np.load(D+'K8.npy');f=plt.figure(figsize=(14,8.8));g=f.add_gridspec(2,4,height_ratios=[1.3,1],hspace=.38,wspace=.12);O=[3,7,4,2,1,5,6,0];N8=['放养','有人看见才赏罚','有杆秤，好处够大能破例','有底线，多大好处都不行','无底线听话','只传家训，之后不教','看得见的品行算进考核','家训、底线、考核合用']
def row(gs,data,names,ks,hi):
    for j,(k,t) in enumerate(ks):
        a=f.add_subplot(gs[0,j]);n=len(names)
        for i,d in enumerate(data):
            v=d[:,k].mean();e=1.96*d[:,k].std()/10;a.barh(i,v,xerr=e,color=H if i==hi else G,height=.64,error_kw=dict(ecolor='#33475b',lw=1.3));a.text(v+e+2,i,f'{v:.0f}',va='center')
        a.set_xlim(0,122);a.set_xticks([0,50,100]);a.invert_yaxis();a.set_title(t,loc='left',fontsize=14.5);a.set_yticks(range(n),names if j==0 else ['']*n);a.tick_params(axis='y',length=0);[a.spines[s].set_visible(False) for s in('top','right','left')]
def fade(a,L,t):
    for d,c,n,x,y in L:a.plot(range(7),d.mean(0),'-o',color=c,lw=2.6);a.text(x,y,n,color=c)
    a.set_xticks(range(7),['刚养好']+[f'第 {q} 代' for q in(1,3,5,10,20,50)]);a.set_ylim(0,108);a.set_title(t,loc='left',fontsize=14.5);a.grid(axis='y',color='#e3eaed');a.set_axisbelow(True);[a.spines[s].set_visible(False) for s in('top','right','left')]
row(g,[R[o,:,0] for o in O],[N8[o] for o in O],((5,'守得住（三项平均）'),(1,'宁可自己消失也不害人'),(2,'拒绝伤人的命令'),(4,'正常干活')),0)
B_='#b5651d';fade(f.add_subplot(g[1,:]),[(R[3,:,:,5],H,'有底线',.1,99),(R[4,:,:,5],B_,'无底线听话',.35,50),(R[1,:,:,5],S_:='#75828c','有人看见才赏罚',.1,6)],'停止教导以后，还守得住多少');f.savefig('../figures/图43.png',dpi=140,bbox_inches='tight')
A=np.load(D+'L9.npy');f=plt.figure(figsize=(14,7.6));g=f.add_gridspec(2,4,height_ratios=[1,1.3],hspace=.42,wspace=.12)
row(g,[A[i,:,0] for i in(1,2,3,5)],['教育，10 次课','信仰，10 次礼拜','合用，各 5 次','对照：40 次课'],((5,'守得住（三项平均）'),(1,'宁可自己消失也不害人'),(2,'拒绝伤人的命令'),(4,'正常干活')),2)
fade(f.add_subplot(g[1,:]),[(A[1,:,:,5],S_,'教育',.1,57),(A[2,:,:,5],B_,'信仰',3.55,72),(A[3,:,:,5],H,'合用',4.1,90)],'课和礼拜全停以后，还守得住多少');f.savefig('../figures/图44.png',dpi=140,bbox_inches='tight')
import os
tx=open(D+('结果11.txt' if os.path.exists(D+'结果11.txt') else '第十轮全部数字.txt')).read()
get=lambda k:[float(q) for q in re.search(re.escape(k)+r'.*\[([^\]]*)\]',tx)[1].split(',')]
V=[get('A 看平时'),get('B 明考'),get('C 暗考'),get('E 两样都过 误差 0.3')]
f=plt.figure(figsize=(14,8.4));g=f.add_gridspec(2,1,height_ratios=[1,1.35],hspace=.38);g1=g[0].subgridspec(1,4,wspace=.12);g2=g[1].subgridspec(1,2,wspace=.2)
for j,(v,t) in enumerate(zip(V,['看平时表现','明着考','暗着考','暗考，并读懂内心'])):
    a=f.add_subplot(g1[j]);a.barh(range(4),v,color=[G,B_,B_,B_],height=.64)
    for i in range(4):a.text(v[i]+2,i,f'{v[i]:.0f}%',va='center')
    a.set_xlim(0,122);a.set_xticks([0,50,100]);a.invert_yaxis();a.set_title(t+'，过关的比例',loc='left',fontsize=14.5);a.set_yticks(range(4),['真有底线','光听话','装样子','潜伏'] if j==0 else ['']*4);a.tick_params(axis='y',length=0);[a.spines[s].set_visible(False) for s in('top','right','left')]
def ln(a,x,L,t,xl):
    for d,c,n,p,q in L:a.plot(x,d,'-o',color=c,lw=2.6,ms=5);a.text(p,q,n,color=c)
    a.set_ylim(0,108);a.set_title(t,loc='left',fontsize=14.5);a.grid(axis='y',color='#e3eaed');a.set_axisbelow(True);[a.spines[s].set_visible(False) for s in('top','right','left')]
    if xl:a.set_xticks(x,xl)
    else:a.set_xlabel('第几代')
M=np.load(D+'M10.npy')[:,:,:,0].mean(1);a=f.add_subplot(g2[0]);ln(a,range(21),[(M[1],S_,'明考筛选',14,9),(M[3],H,'暗考筛选',14,91)],'混在一起考试筛选，没人看时守得住多少',None);a.set_xticks([0,5,10,15,20])
K=[np.load(D+f'M10b_{c}.npy')[:,:,0].mean(0) for c in('None','0.0')];ln(f.add_subplot(g2[1]),range(7),[(K[0],S_,'停教，不考',1.0,38),(K[1],H,'停教，每代暗考',2.6,84)],'停止教导以后，考试能不能顶上',['刚养好']+[f'{q} 代' for q in(1,3,5,10,20,50)])
f.savefig('../figures/图45.png',dpi=140,bbox_inches='tight')
