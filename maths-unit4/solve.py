"""Solves every question in 'Unit 4 - Statistical Inference.pdf' (23MA3BSSDM). Run: python3 solve.py (self-check)."""
from math import sqrt, exp, factorial
from scipy.stats import norm, t as T, f as FD, chi2 as X2

ZT = {(.05,2):1.96,(.01,2):2.58,(.10,2):1.645,(.15,2):1.44,(.05,1):1.645,(.01,1):2.33}  # printed-table values
def crit_z(a, tail): return ZT[(a, 2 if tail=='two' else 1)]
def crit_t(a, tail, df): return round(float(T.ppf(1-(a/2 if tail=='two' else a), df)),3)
def decide(stat, c, tail):
    return {'two':abs(stat)>c, 'left':stat<-c, 'right':stat>c}[tail]   # True = reject H0
def ss(x):
    n=len(x); m=sum(x)/n; return n,m,sum((v-m)**2 for v in x)

def z1(xb,m0,sd,n,tail,los):
    se=sd/sqrt(n); z=(xb-m0)/se
    return dict(xb=xb,m0=m0,sd=sd,n=n,se=se,stat=z,tail=tail,res=[(a,crit_z(a,tail),decide(z,crit_z(a,tail),tail)) for a in los])
def z2(x1,s1,n1,x2,s2,n2,tail,los):
    se=sqrt(s1**2/n1+s2**2/n2); z=(x1-x2)/se
    return dict(x1=x1,s1=s1,n1=n1,x2=x2,s2=s2,n2=n2,se=se,stat=z,tail=tail,res=[(a,crit_z(a,tail),decide(z,crit_z(a,tail),tail)) for a in los])
def tres(t,df,tail,los): return [(a,crit_t(a,tail,df),decide(t,crit_t(a,tail,df),tail)) for a in los]
def t1raw(x,m0,tail,los):
    n,m,s=ss(x); S=sqrt(s/(n-1)); t=(m-m0)/(S/sqrt(n))
    return dict(x=x,n=n,xb=m,ss=s,S=S,m0=m0,stat=t,df=n-1,tail=tail,res=tres(t,n-1,tail,los))
def t1sd(xb,m0,s,n,tail,los):
    se=s/sqrt(n-1); t=(xb-m0)/se
    return dict(xb=xb,m0=m0,s=s,n=n,se=se,stat=t,df=n-1,tail=tail,res=tres(t,n-1,tail,los))
def t2(a,b,tail,los):
    n1,m1,s1=ss(a); n2,m2,s2=ss(b); df=n1+n2-2; S=sqrt((s1+s2)/df); se=S*sqrt(1/n1+1/n2); t=(m1-m2)/se
    return dict(a=a,b=b,n1=n1,n2=n2,m1=m1,m2=m2,ss1=s1,ss2=s2,S=S,se=se,stat=t,df=df,tail=tail,res=tres(t,df,tail,los))
def paired(first,second,tail,los):
    d=[round(p-q,6) for p,q in zip(first,second)]; n=len(d); sd=sum(d); sd2=sum(v*v for v in d)
    S=sqrt((sd2-sd**2/n)/(n-1)); t=(sd/n)/(S/sqrt(n))
    return dict(d=d,n=n,sum=sd,sum2=sd2,S=S,stat=t,df=n-1,tail=tail,res=tres(t,n-1,tail,los))
def ftest(a,b,na,nb):
    n1,m1,s1=ss(a); n2,m2,s2=ss(b); v1,v2=s1/(n1-1),s2/(n2-1)
    top,bot=((na,n1,v1),(nb,n2,v2)) if v1>v2 else ((nb,n2,v2),(na,n1,v1))
    F=top[2]/bot[2]; c,c2=(round(float(FD.ppf(p,top[1]-1,bot[1]-1)),2) for p in (.95,.975))   # c: the sheet's 5% table. c2: the two-sided rule, 2.5% on each side
    return dict(a=a,b=b,na=na,nb=nb,ss1=s1,ss2=s2,v1=v1,v2=v2,n1=n1,n2=n2,top=top,bot=bot,stat=F,crit=c,rej=F>c,crit2=c2,rej2=F>c2)
def chi(labels,o,e,lost):
    c=[(a-b)**2/b for a,b in zip(o,e)]; df=len(o)-lost; cr=round(float(X2.ppf(.95,df)),3)
    return dict(labels=labels,o=o,e=e,c=c,stat=sum(c),df=df,crit=cr,rej=sum(c)>cr)
def ratio(labels,o,p): N=sum(o); return chi(labels,o,[N*v/sum(p) for v in p],1)
def poisson(o,lam=None):
    N=sum(o); given=lam is not None; fx=sum(i*v for i,v in enumerate(o))
    if not given: lam=fx/N
    e=[N*exp(-lam)*lam**i/factorial(i) for i in range(len(o)-1)]; e.append(N-sum(e))   # last class = "or more"
    raw=e[:]; o=o[:]
    while e[-1]<5: e[-2:]=[e[-2]+e[-1]]; o[-2:]=[o[-2]+o[-1]]
    r=chi([str(i) for i in range(len(o)-1)]+[f'{len(o)-1} or more'],o,e,1 if given else 2)   # e stays unrounded; only the printed values are rounded
    r.update(N=N,lam=lam,fx=fx,given=given,raw=raw); return r

Q={}
Q['I1']=z1(788,800,40,30,'two',[.05,.01,.10,.15]); Q['I2']=z1(38,40,5.8,64,'left',[.05]); Q['I3']=z1(126.9,125,8.4,49,'right',[.05])
Q['I4']=z1(31.4,32.3,1.6,40,'two',[.01]); Q['I5']=z1(69.3,67.4,5.4,40,'two',[.01]); Q['I6']=z1(1570,1600,120,100,'left',[.01]); Q['I7']=z1(27463,28000,1348,40,'left',[.01])
Q['II1']=z2(1190,90,100,1230,120,75,'two',[.05,.01]); Q['II2G']=z2(18.2,.63,30,17.8,.54,30,'right',[.01]); Q['II3']=z2(647,27,40,638,31,40,'right',[.05,.01]); Q['II4']=z2(247.3,15.2,40,254.1,18.7,30,'two',[.01]); Q['II5']=z2(744.85,397.7,42,516.78,162.523,32,'two',[.05])
Q['III1']=t1raw([27,18,26,15,20,32],20,'two',[.05]); Q['III2a']=t1sd(1070,1120,125,8,'two',[.05,.01]); Q['III2b']=t1sd(1070,1120,125,8,'left',[.05,.01])
Q['III3']=t1raw([13,19,15,10,12,11,14,18],10.5,'two',[.01,.05]); Q['III4']=t1sd(169.5,180,5.7,5,'two',[.05]); Q['III5']=t1sd(.53,.50,.03,10,'two',[.05,.01])
Q['IV1']=t2([44,71,63,59,68,46,69,54,48],[52,70,41,62,36,50],'two',[.01]); Q['IV2']=t2([2.1,5.3,1.4,4.6,.9],[1.9,.5,2.8,3.1],'right',[.05])
Q['IV3']=t2([8350,8070,8340,8130,8260],[7900,8140,7920,7840,7890,7950],'two',[.01])
Q['IV4']=t2([34,24,14,32,25,32,30,24,30,31,35,25],[22,10,47,31,44,34,22,40,30,32,35,18,21,35,29],'two',[.05])
Q['IV5']=t2([5,6,8,1,12,4,3,9,6,10],[2,3,6,8,10,1,2,8],'right',[.05]); Q['IV6']=t2([38,42,56,64,68,69,62],[42,39,48,60,41],'right',[.05])   # B first
Q['V1']=paired([11.23,14.36,8.33,10.50,23.42,9.15,13.47,6.47,12.40,19.38],[11.27,14.41,8.35,10.52,23.41,9.17,13.52,6.46,12.45,19.35],'two',[.05])
Q['V2']=paired([45,73,46,124,33,57,83,34,26,17],[36,60,44,119,35,51,77,29,24,11],'right',[.05])
Q['V3']=paired([.5,.60,.57,.65,.63,.78,.63,.80,.69,.62,.68],[.4,.45,.44,.54,.48,.62,.48,.60,.45,.46,.35],'right',[.05])
Q['V4']=paired([120,118,125,136,121],[110,120,125,132,125],'two',[.01]); Q['V5']=paired([24,20,22,20,17,24,20,20,18,19,22],[24,17,18,20,19,23,16,18,21,20,19],'right',[.05])
Q['VI1']=ftest([15,8,3.8,6.4,27.4,19,35.3,13.6],[18.8,23.1,10.3,8,18,10.2,15.2,19,20.2],'South','North')
Q['VI2']=ftest([8350,8260,8130,8340,8070],[7890,8140,7900,7950,7840,7920],'State','Private')
S3,N3=[34,39.2,46.1,48.7,49.4,45.9,55.3,42.7,43.7],[49.7,55.4,57,54.2,50.4,44.2,53.4,57.5,61.9,56.6,58.2]
Q['VI3']=ftest(S3,N3,'South','North'); Q['VI3t']=t2(S3,N3,'two',[.05])
Q['VII1']=ratio(['Failed','Third class','Second class','First class'],[220,170,90,20],[4,3,2,1]); Q['VII2']=ratio(['Round, yellow','Wrinkled, yellow','Round, green','Wrinkled, green'],[891,316,290,119],[9,3,3,1])
Q['VII3']=ratio(['Peanuts','Hazelnuts','Cashews','Pecans'],[269,112,74,45],[5,2,2,1]); Q['VII4']=ratio(['A','B','O','AB'],[148,96,106,50],[4,2,3,1])
Q['VII5']=ratio(['M','MN','N'],[90,135,75],[1,2,1]); Q['VII6']=ratio(['Red','Black','White'],[34,10,20],[9,3,4])
Q['VII7']=poisson([304,366,210,80,28,9,2,1]); Q['VII8']=poisson([40,30,14,6,5,5]); Q['VII9']=poisson([52,151,130,102,45,12,5,1,2]); Q['VII10']=poisson([18,48,66,74,44,35,10,5],2.4)

# exam practice, set by the engine (not in the sheet)
XA,XB=[12,15,11,14,13],[16,14,19,15,17,15]; XP=([30,25,28,35,40,22],[26,24,25,30,36,23])
Q['X1']=z1(192,200,30,64,'left',[.05,.01]); Q['X2']=paired(*XP,'right',[.05]); Q['X3']=ratio(['A','B','C','D'],[72,62,36,30],[3,3,2,2])
Q['X4F']=ftest(XA,XB,'Program A','Program B'); Q['X4']=t2(XA,XB,'two',[.05]); Q['X5']=poisson([70,82,30,14,4])

if __name__=='__main__':
    # second method for the exam questions: scipy's own tests
    from scipy import stats as S
    P=[S.poisson.pmf(i,1) for i in range(3)]; E=[200*p for p in P+[1-sum(P)]]
    for k,v,tol in [('X1',(192-200)*8/30,1e-9),('X2',S.ttest_rel(*XP).statistic,1e-9),('X3',S.chisquare([72,62,36,30],[60,60,40,40]).statistic,1e-9),
        ('X4',S.ttest_ind(XA,XB).statistic,1e-9),('X4F',S.tvar(XB)/S.tvar(XA),1e-9),('X5',S.chisquare([70,82,30,18],E).statistic,1e-9)]:
        assert abs(Q[k]['stat']-v)<tol,(k,Q[k]['stat'],v)
    assert [k for k,q in Q.items() if 'crit2' in q and q['rej']!=q['rej2']]==['VI1']   # the only decision that depends on the F convention
    # independent check: statistics printed in the 23 Dec study guide (its question numbers differ where the banks differ)
    G=dict(I1=-1.643,I2=-2.76,I3=1.58,I4=-3.56,I5=2.23,I6=-2.5,I7=-2.52,II1=-2.42,II2G=2.64,II3=1.38,II4=-1.63,II5=3.37,III1=1.15,III2a=-1.06,III3=3.09,III4=-3.68,III5=3.0,
      IV1=1.03,IV2=.70,IV3=4.19,IV4=-.61,IV5=.87,IV6=1.70,V1=-2.21,V2=4.03,V3=8.66,V4=.64,V5=1.38,VI1=4.29,VI2=1.44,VI3=1.60,VI3t=-3.83,VII1=23.67,VII2=4.68,VII3=10.14,VII4=8.23,VII5=4.5,VII6=1.44,VII7=3.29,VII8=8.44,VII9=9.17)
    bad=0
    for k,q in Q.items():
        r=[(a,c,'REJECT' if x else 'accept') for a,c,x in q['res']] if 'res' in q else (q['crit'],'REJECT' if q['rej'] else 'accept')
        g=G.get(k); d='' if g is None else round(q['stat']-g,3); ok= g is None or abs(q['stat']-g)<=.006; bad+=not ok
        print(f"{k:6}{q['stat']:9.3f} guide={g} {'' if ok else '<<< DIFF '+str(d)} df={q.get('df','')} {r}")
    print('questions:',len(Q),'mismatches:',bad,'| no guide value:',[k for k in Q if k not in G])
    assert not bad,'an answer differs from the study guide'
