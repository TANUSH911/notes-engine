"""Unit 4: number helpers, pictures, theory, points to remember, formula sheet and revision sheet. build.py imports this."""
import sys
from math import exp, comb, floor, log10, sqrt
from pathlib import Path
from scipy.stats import t as T, f as FD, chi2 as X2, norm, ttest_rel, ttest_ind
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import m, eq, fr, data, p, ul, ol, box, tab, side, look
from solve import Q

# ---------- numbers ----------
def f(v,d=None):
    if d is None: d=3 if v==0 or abs(v)>=1 else 3-floor(log10(abs(v)))   # small numbers keep 4 digits, so a check by hand gives the printed answer
    v+=1e-9 if v>0 else -1e-9   # round halves up, as done by hand
    s=f'{v:.{d}f}'.rstrip('0').rstrip('.') if d else f'{v:.0f}'
    return '0' if s in('-0','') else s
neg=lambda s:str(s).replace('-','−')
n=lambda v,d=2:neg(f'{v:.{d}f}')
pc=lambda a:f'{a*100:g}%'
par=lambda v:f'({f(v)})' if v<0 else f(v)
MU={'two':'≠','left':'&lt;','right':'&gt;'}
TAIL={'two':'two-tailed','left':'left-tailed','right':'right-tailed'}
crit=lambda c,sym:f'{c:.3f}' if sym=='t' else f'{c:g}'
fin=lambda s:f'<span class="fin">{s}</span>'

# ---------- pictures ----------
def curve(tail,cuts,stat=None,sym='z',df=None,cap='Shaded = reject H₀',w=62,dp=2,word=False):
    """Bell curve with the reject side shaded. cuts: critical values (dashed), first one light, second one dark. The solid line with the arrow is the sample."""
    pdf=(lambda x:float(T.pdf(x,df))) if df else (lambda x:float(norm.pdf(x)))
    lim=max(3.5,max(cuts)+.9,min(abs(stat or 0),5)+.8); X=lambda z:100+z*94/lim; Y=lambda z:66-46*pdf(z)/pdf(0)
    pts=lambda a,b:' '.join(f'{X(a+(b-a)*i/40):.1f},{Y(a+(b-a)*i/40):.1f}' for i in range(41))
    s=f'<svg class="big" viewBox="0 0 200 {83+14*(len(cuts)-1)}" style="width:{w}mm" role="img" aria-label="{cap}">'
    for k,c in enumerate(cuts):
        for sg in {'two':(-1,1),'left':(-1,),'right':(1,)}[tail]:
            a,b=(-lim,-c) if sg<0 else (c,lim)
            s+=f'<polygon points="{X(a):.1f},66 {pts(a,b)} {X(b):.1f},66" fill="{"#999" if k==0 and len(cuts)>1 else "#444"}"/><line x1="{X(sg*c):.1f}" x2="{X(sg*c):.1f}" y1="{Y(sg*c)-4:.1f}" y2="{69+14*k}" stroke="#000" stroke-width="1" stroke-dasharray="3 2"/><text x="{X(sg*c)-(sg*8 if k==0 and len(cuts)>1 else 0):.1f}" y="{80+14*k}" text-anchor="middle">{"−" if sg<0 else ""}{crit(c,sym)}</text>'
    s+=f'<polyline points="{pts(-lim,lim)}" fill="none" stroke="#000" stroke-width="1.3"/><line x1="4" x2="196" y1="66" y2="66" stroke="#000"/><text x="{dict(two=100,left=113,right=87)[tail]}" y="{80+14*(len(cuts)-1)}" text-anchor="middle">accept</text>'
    if word: s+=''.join(f'<text x="{X(sg*(cuts[0]+lim)/2):.1f}" y="46" text-anchor="middle">reject</text>' for sg in {'two':(-1,1),'left':(-1,),'right':(1,)}[tail])
    if stat is not None:
        far=abs(stat)>5; x=X(max(-lim+.15,min(lim-.15,stat))); lab=f'{sym} = {n(stat,dp)}'
        s+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="15" y2="60" stroke="#000" stroke-width="1.8"/><polygon points="{x-3.5:.1f},59 {x+3.5:.1f},59 {x:.1f},66"/><text x="{min(160,max(40,x)):.1f}" y="11" text-anchor="middle" font-weight="700">{"← " if far and stat<0 else ""}{lab}{" →" if far and stat>0 else ""}</text>'
    return f'<figure style="flex:none">{s}</svg><figcaption>{cap}</figcaption></figure>'
def skew(sym,c,stat,cap,w=62):
    """One-sided picture for F and χ². The shape is a sketch; the positions of the two values are to scale."""
    L=14; k=9.5/c; X=lambda v:8+v*184/L; Y=lambda v:66-46*float(X2.pdf(v,4))/float(X2.pdf(2,4)); pts=lambda a,b:' '.join(f'{X(a+(b-a)*i/60):.1f},{Y(a+(b-a)*i/60):.1f}' for i in range(61))
    x=X(min(13.6,stat*k)); xc=X(9.5)
    return f'<figure style="flex:none"><svg class="big" viewBox="0 0 200 84" style="width:{w}mm" role="img" aria-label="{cap}"><polygon points="{xc:.1f},66 {pts(9.5,L)} {X(L):.1f},66" fill="#444"/><polyline points="{pts(0,L)}" fill="none" stroke="#000" stroke-width="1.3"/><line x1="4" x2="196" y1="66" y2="66" stroke="#000"/><line x1="{xc:.1f}" x2="{xc:.1f}" y1="46" y2="69" stroke="#000" stroke-dasharray="3 2"/><text x="{xc:.1f}" y="81" text-anchor="middle">{c:.{2 if sym=="F" else 3}f}</text><text x="8" y="81" text-anchor="middle">0</text><text x="{X(4.7):.1f}" y="81" text-anchor="middle">accept</text><line x1="{x:.1f}" x2="{x:.1f}" y1="15" y2="60" stroke="#000" stroke-width="1.8"/><polygon points="{x-3.5:.1f},59 {x+3.5:.1f},59 {x:.1f},66"/><text x="{min(160,max(36,x)):.1f}" y="11" text-anchor="middle" font-weight="700">{sym} = {stat:.2f}</text></svg><figcaption>{cap}</figcaption></figure>'
def chooser():
    """Decision tree: which test?"""
    s='<svg viewBox="0 0 566 322" style="width:176mm" role="img" aria-label="Flowchart for choosing the test">'
    def edge(x1,y1,x2,y2,t='',at=.5): return f'<path d="M{x1},{y1}L{x2},{y2}" stroke="#000" fill="none"/>'+(f'<text x="{x1+(x2-x1)*at}" y="{y1+(y2-y1)*at+4}" text-anchor="middle" font-weight="700" style="paint-order:stroke" stroke="#fff" stroke-width="5">{t}</text>' if t else '')
    def node(x,y,w,lines,leaf=False):
        h=13*len(lines)+9
        return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{0 if leaf else 9}" fill="{"#e9e9e9" if leaf else "#fff"}" stroke="#000" stroke-width="{1.6 if leaf else 1}"/>'+''.join(f'<text x="{x}" y="{y+4+13*(i-(len(lines)-1)/2)}" text-anchor="middle"{" font-weight=\"700\"" if leaf and i==0 else ""}>{l}</text>' for i,l in enumerate(lines))
    s+=edge(230,28,190,72,'averages')+edge(330,28,400,72,'variances')+edge(375,17,512,72,'counts',.62)+edge(190,94,92,140,'one')+edge(190,94,284,136,'two')+edge(92,162,44,212,'yes')+edge(92,162,138,212,'no')+edge(284,172,232,212,'yes')+edge(284,172,344,216,'no')+edge(344,238,296,286,'yes')+edge(344,238,392,286,'no')
    s+=node(280,17,190,['What is being compared?'])+node(190,83,132,['How many groups?'])+node(408,88,94,['VI. F-test','two variances'],1)+node(512,88,100,['VII. χ² test','ratio or Poisson'],1)+node(92,151,80,['n ≥ 30?'])+node(284,154,150,['Same people or items','measured twice?'])
    s+=node(44,229,84,['I. z-test','one mean'],1)+node(138,229,84,['III. t-test','one mean'],1)+node(232,229,84,['V. Paired t','differences'],1)+node(344,227,92,['Both n ≥ 30?'])+node(296,303,84,['II. z-test','two means'],1)+node(392,303,84,['IV. t-test','two means'],1)
    return f'<figure style="margin:2mm 0 3mm;break-inside:avoid">{s}</svg><figcaption>Start at the top. The Roman numbers are the sections of your question bank.</figcaption></figure>'


def dots():
    """The numbers of IV.3 and VI.2 on one line each: same data, two different questions."""
    X=lambda v:40+(v-7800)*.6; s='<svg class="big" viewBox="0 0 420 104" style="width:140mm" role="img" aria-label="Two groups on one scale">'
    for y,name,x in ((26,'A',Q['IV3']['a']),(60,'B',Q['IV3']['b'])):
        mean=sum(x)/len(x); s+=f'<text x="14" y="{y+4}" text-anchor="middle" font-weight="700">{name}</text><line x1="34" x2="406" y1="{y}" y2="{y}" stroke="#999"/><line x1="{X(mean)}" x2="{X(mean)}" y1="{y-13}" y2="{y+13}" stroke="#000" stroke-width="2"/><text x="{X(mean)+(16 if name=="A" else -16)}" y="{y-9}" text-anchor="{"start" if name=="A" else "end"}">mean {mean:.0f}</text>'
        s+=''.join(f'<circle cx="{X(v)}" cy="{y}" r="4.5" fill="#fff" stroke="#000" stroke-width="1.6"/>' for v in x)
    return s.replace('text-anchor="start">','text-anchor="start" style="paint-order:stroke" stroke="#fff" stroke-width="3">').replace('text-anchor="end">','text-anchor="end" style="paint-order:stroke" stroke="#fff" stroke-width="3">')+f'<line x1="34" x2="406" y1="84" y2="84" stroke="#000"/>'+''.join(f'<line x1="{X(v)}" x2="{X(v)}" y1="81" y2="87" stroke="#000"/><text x="{X(v)}" y="100" text-anchor="middle">{v}</text>' for v in range(7800,8401,100))+'</svg>'

# ---------- every small example in the theory is computed here ----------
assert sum(comb(10,k) for k in range(6,11))==386 and round(386/1024*100,1)==37.7 and 2**10==1024
assert f(Q['I4']['se'],3)=='0.253' and n(Q['I4']['stat'])=='−3.56'
assert (40/sqrt(4),40/sqrt(100))==(20,4) and sqrt(9+16)==5
ss=lambda x:sum((v-sum(x)/len(x))**2 for v in x)
A3,B2=[2,4,6],[1,3]; assert ss(A3)==8==56-144/3 and ss(B2)==2 and abs(sqrt(8/2)/sqrt(3)-sqrt(8/3)/sqrt(2))<1e-12 and f(sqrt(8/3))=='1.633' and f(sqrt(8/2)/sqrt(3))=='1.155'
assert abs((4-2)/(sqrt(10/3)*sqrt(1/3+1/2))-1.2)<1e-12 and f(sqrt(10/3))=='1.826'
PB,PA=[10,50,90],[12,53,91]; assert n(ttest_rel(PA,PB).statistic)=='3.46' and n(ttest_ind(PA,PB).statistic)=='0.06'
TC=lambda a,d:f'{T.ppf(1-a,d):.3f}'
FC=lambda a,d1,d2:f'{FD.ppf(1-a,d1,d2):.2f}'
CC=lambda a,d:f'{X2.ppf(1-a,d):.3f}'
assert (TC(.025,5),TC(.025,25),TC(.025,2),TC(.05,2))==('2.571','2.060','4.303','2.920') and CC(.05,1)=='3.841'
PE=[100*exp(-1)/k for k in (1,1,2)]; assert [f(v,1) for v in PE]==['36.8','36.8','18.4'] and f(100-sum(PE),1)=='8'
assert (f'{norm.cdf(1.96):.4f}',f'{norm.cdf(2.57):.4f}',f'{norm.cdf(2.58):.4f}')==('0.9750','0.9949','0.9951')
V1=Q['VI1']; assert (n(V1['stat']),V1['crit'],V1['crit2'])==('4.29',3.5,4.53) and f(1/V1['stat'],2)=='0.23' and FC(.05,8,7)=='3.73'
assert sorted(Q['IV3']['a'])==sorted(Q['VI2']['a']) and sorted(Q['IV3']['b'])==sorted(Q['VI2']['b'])

RECALL=[]   # (question, answer); the key is printed at the end of the notes
def chk(*qa):
    out=''
    for q,a in qa: RECALL.append((q,a)); out+=f'<p><b>R{len(RECALL)}.</b> {q}</p>'
    return f'<div class="chk"><p><b>Check yourself</b> (answer from memory, the key is at the end)</p>{out}</div>'
half='z<sub>'+fr('α','2')+'</sub>'

# ---------- Part 1 ----------
theory='<h1>Unit 4: Tests of significance</h1>'+tab(('About these notes',''),
 ('<b>Subject and unit</b>','Discrete Mathematics and Statistics, Unit 4: Statistical inference'),
 ('<b>Covered</b>','z-test (one mean, two means), t-test (one mean, two means, paired), F-test for two variances, χ² test of goodness of fit (a ratio, and a Poisson distribution)'),
 ('<b>Not covered</b>','Tests for proportions, confidence intervals and the χ² test of independence. They are not in your question bank. The official syllabus was not available, so check these with your teacher.'),
 ('<b>Questions</b>','All 41 from your question bank “Unit 4: Statistical Inference” (23MA3BSSDM, 9 pages), with its numbering. One extra, II.2G, is from your 23 Dec study guide. The guide lists seven more (its II.4, II.7, III.6, III.7, V.6, VI.4 and VI.5) but gives only their answers, so they are not included.'),
 ('<b>Added by the engine</b>','The theory (standard textbook theory, with the formulas printed in your sheet), the mixed practice and the exam practice. The solutions use the sheet’s notation, because class notes were not available.'),
 ('<b>Assumed</b>','A level of 5% wherever a question gives none. Each solution says so.'),w=(24,))
theory+='<h2 style="margin-top:7mm">Part 1. Theory</h2>'

theory+='<h3>The idea behind every test</h3>'+p(
 '<b>The question it answers:</b> a company says its engines have a mean efficiency of 32.3%. You test 40 engines and get 31.4%. Is the claim false, or is the gap just luck?',
 '<b>Small case.</b> Someone claims a coin is fair. You toss it 10 times.')+ul(
 'You get 6 heads. A fair coin gives 6 or more heads about 38% of the time. No surprise, so you keep the claim.',
 'You get 10 heads. A fair coin does this once in 1024 tries. That is too surprising, so you <b>reject the claim</b>.')
theory+=p('Every test in this unit does the same: <b>assume the claim is true, and ask how surprising the sample is.</b> If it is too surprising, reject the claim.',
 '<b>Definition for the exam:</b> a test of significance is a procedure for deciding, from a sample, whether to accept or reject a statement about a population.',
)+'<p class="keep">The <b>population</b> is everything the claim is about (all engines the company makes). The <b>sample</b> is the part you measured (40 engines). <b>S.D.</b> means standard deviation: how far single values usually lie from their mean. Its square is the <b>variance</b>. Population and sample have different symbols:</p>'
theory+=tab(('','Mean','S.D.','Size'),('Population','μ','σ','usually unknown'),('Sample','x̄','s or S','n'),w=(25,25,25))
theory+=p('<b>How is surprise measured?</b> Another 40 engines would give a slightly different mean. So a sample mean can differ from the true mean just by luck. The <b>standard error</b> tells you how big this luck usually is. For a mean it is '+fr('σ','√{n}')+', the S.D. divided by the root of the sample size. Divide the gap by it. For the engines, with S.D. 1.6:')
theory+=eq('"gap" = 31.4 - 32.3 = -0.9 "      standard error" = {1.6//√{40}} = 0.253')+eq('z = {"gap"//"standard error"} = {-0.9//0.253} = -3.56')
theory+=p('The sample mean is 3.56 standard errors <b>below</b> the claim.',
 '<b>How far is too far?</b> Fix the limit <b>before</b> you look at the result. The full question (I.4) asks for the 1% level. That means: if the claim is true, we allow a 1 in 100 chance of rejecting it by mistake. The table then gives the limits −2.58 and +2.58. (“How to read the z table” shows where 2.58 comes from.) −3.56 is outside these limits, so the claim is rejected.')

theory+='<h3>The terms, and their exam definitions</h3>'+tab(('Term','Definition','In the engine example'),
 ('<b>Null hypothesis H₀</b>','The statement being tested. It says there is no difference, so it always has the = sign.','μ = 32.3'),
 ('<b>Alternative hypothesis H₁</b>','What we conclude if H₀ is rejected. It has ≠, &lt; or &gt;.','μ ≠ 32.3'),
 ('<b>Test statistic</b>','One number, found from the sample, that measures how far it is from H₀: z, t, F or χ².','z = −3.56'),
 ('<b>Level of significance α</b> (L.O.S.)','The probability of rejecting H₀ when it is true. It is fixed before the test.','0.01, or 1%'),
 ('<b>Critical value</b>','The table value that separates accepting from rejecting.','2.58'),
 ('<b>Critical region</b>','All values of the statistic for which H₀ is rejected.','below −2.58 or above 2.58'),w=(27,47))
theory+='<p class="keep"><b>Two ways to be wrong.</b> A sample can mislead you, so two kinds of error are possible:</p>'
theory+=tab(('','H₀ is really true','H₀ is really false'),('<b>You reject H₀</b>','<b>Type I error</b>, probability α.<br>You reject a good engine claim.','Correct'),('<b>You accept H₀</b>','Correct','<b>Type II error</b>.<br>You believe a false engine claim.'),w=(22,39))
theory+=box('<b>What “accept H₀” means.</b> Your sheet writes “accept H₀”, so these notes do too. It means: <b>the sample does not give enough evidence against the claim</b>. The claim stays believable, but it is <b>not proved</b>. A coin that shows 6 heads in 10 tosses may still be slightly unfair. So write “there is not enough evidence that the mean has changed”, not “the mean has not changed”. Some books call the same decision “do not reject H₀”.')
theory+=chk(('What does the standard error measure?','How much a sample mean usually differs from the true mean by luck.'),('You accept H₀. Is the claim proved?','No. There is only not enough evidence against it.'))

theory+='<h3>The five steps, the same for every question</h3>'+ol('<b>Hypotheses:</b> write H₀ and H₁.','<b>Test:</b> name the test, the level α and the degrees of freedom (explained in “Which test do I use?”). If no level is given, write “5% assumed”.','<b>Calculate</b> the test statistic.','<b>Compare</b> it with the critical value from the table. Write accept or reject.','<b>Answer in words.</b> Give the level, and say what the sample shows about the claim in the question.')
theory+=p('Before step 1, sort the numbers into <b>given</b> and <b>to find</b>. In these notes every value is one of four kinds: given in the question, calculated, looked up in a table, or assumed.')

theory+='<h3>Which side rejects? One-tailed and two-tailed tests</h3>'+'<p class="keep">Ask yourself one question: <b>which result would make me stop believing H₀?</b> A value that is too high, too low, or both? The answer is H₁.</p>'
theory+=tab(('What is asked','Evidence against H₀','H₁','Tail'),
 ('Is the mean efficiency 32.3%? (I.4)','a mean that is too high or too low','μ ≠ 32.3','two-tailed'),
 ('Is the average lifespan less than 40 months? (I.2)','a low mean','μ &lt; 40','left-tailed'),
 ('Are machines used more than 125 hours? (I.3)','a high mean','μ &gt; 125','right-tailed'),
 ('Tyres are guaranteed for more than 28000 miles. Can the guarantee be accepted? (I.7)','a <b>low</b> mean, because that breaks the guarantee','μ &lt; 28000','left-tailed'),
 ('Has the response time of a website, once 200 ms, <b>improved</b>?','a <b>low</b> mean, because faster is better','μ &lt; 200','left-tailed'),
 ('Has the average mark, once 60, <b>improved</b>?','a <b>high</b> mean','μ &gt; 60','right-tailed'),w=(39,29,15)).replace('class="w"','class="w tall"')
theory+=p('<b>A keyword is only a clue.</b> “More than” gives a left tail in I.7, and “improved” gives opposite tails in the last two rows. Think about what counts as evidence.',
 '<b>If you subtract two things, write the order first.</b> Hours lost before and after a program: with before − after, a program that works gives a <b>positive</b> result, so the test is right-tailed. With after − before, the same data give a negative result, and the test is left-tailed. The conclusion is the same.',
 '<b>Why does H₀ keep the = sign when H₁ is &lt; ?</b> The value 40 is the border. If the sample is too low for 40, it is even more too low for 41 or 42. So testing the border is enough.')
theory+='<p class="keep"><b>How to read the pictures:</b> the curve shows how often each value of z comes up <b>when H₀ is true</b>. Values near 0 (the middle) are common. Values far out are rare, so they are the surprising ones. In the shaded part, H₀ is rejected. The dashed lines are the table values, here for 5%.</p>'
theory+='<div class="pics" style="justify-content:space-around">'+curve('two',[1.96],cap='H₁: ≠ (two-tailed)',w=57,word=True)+curve('left',[1.645],cap='H₁: &lt; (left-tailed)',w=57,word=True)+curve('right',[1.645],cap='H₁: &gt; (right-tailed)',w=57,word=True)+'</div>'
theory+=p('<b>Why 1.96 on two sides but 1.645 on one?</b> In a two-tailed test the 5% is split, 2.5% on each side, so each cut is further out.')
theory+=tab(('H₁','Tail','Read the table at','Accept H₀ if'),
 ('≠','two-tailed',fr('α','2'),'−table &lt; value &lt; +table'),('&lt;','left-tailed','α','value &gt; −table'),('&gt;','right-tailed','α','value &lt; +table'),w=(10,24,26))
theory+=side(p('<b>A tempting mistake.</b> For the engines z = −3.56 and the table value is 2.58. “−3.56 &lt; 2.58, so accept” is <b>wrong</b>.','<b>Why:</b> it checks only one border. The accepted values lie <b>between −2.58 and +2.58</b>, and −3.56 is to the left of −2.58.','<b>Right:</b> −3.56 is outside, so reject H₀. Your sheet writes the same check as |z| &lt; '+half+'. |z| means “drop the minus sign”: 3.56 &gt; 2.58, so reject. Do this only in two-tailed tests.'),curve('two',[2.58],-3.56,cap='−3.56 is outside the range'),1.6)
theory+=box('<b>Misprint in your sheet:</b> for left-tailed tests it prints “accept if z &gt; z<sub>α</sub>” and “t &gt; t<sub>α</sub>”. Tables list only positive values, so read these as z &gt; <b>−</b>z<sub>α</sub> and t &gt; <b>−</b>t<sub>α</sub>.')
theory+=chk(('A phone maker promises a battery life of at least 10 hours. Which tail tests the promise?','Left-tailed. Only a low mean breaks the promise.'),('Why is the two-tailed value at 5% larger than the one-tailed value?','The 5% is split into 2.5% on each side, so each cut is further out.'))

zc=[norm.cdf(1.8+.1*i+.05+.01*j) for i in range(3) for j in range(3)]
theory+='<h3>How to read the z table</h3>'+p('<b>The problem:</b> the level is 5% and the test is two-tailed. Where does 1.96 come from?')
theory+=side(ol('The total to reject is 5%, or 0.05.','Two tails, so each side gets '+fr('0.05','2')+' = 0.025.','Everything to the left of the right-hand cut is 1 − 0.025 = <b>0.9750</b>.','Find 0.9750 <b>inside</b> the table. Its row is 1.9 and its column is 0.06.','Add them: 1.9 + 0.06 = <b>1.96</b>. The left cut is −1.96, because the curve is symmetric.'),
 '<figure style="flex:none">'+look('z',['0.05','0.06','0.07'],[(f'{1.8+.1*i:.1f}',[f'{v:.4f}' for v in zc[3*i:3*i+3]]) for i in range(3)],1,1)+'<figcaption>Area to the left of z</figcaption></figure>',1.7)
theory+=p('<b>Check the heading of your table first.</b> Some tables give the area <b>from 0 to z</b>. Then look for 0.9750 − 0.5 = 0.4750. You still get 1.96.',
 '<b>For 1% two-tailed:</b> each side gets 0.005, so look for 0.9950. It lies between 2.57 (0.9949) and 2.58 (0.9951). Books use 2.58. <b>For 5% one-tailed:</b> nothing is split, so look for 0.9500. That gives 1.645.',
)+'<p class="keep">The same few values come up in every question, so learn the first two columns by heart:</p>'
theory+=tab(('Critical values of z','5%','1%','10%','15%'),('Two-tailed ('+half+')','1.96','2.58','1.645','1.44'),('One-tailed (z<sub>α</sub>)','1.645','2.33','1.28','1.04'))

theory+='<h3>Which test do I use?</h3>'+chooser()
theory+=p('<b>“30 or more: z” is a shortcut.</b> Your question bank sorts its questions this way, so use it in the exam. Strictly, z needs the S.D. of the <b>whole population</b>. With 30 or more values, the S.D. of the sample is close enough to it. If a question gives the population S.D. and says the population is normal, z is correct even for a small sample.',
 '<b>Degrees of freedom (d.o.f.)</b> are needed to read the t, F and χ² tables. They count how many values are <b>free to vary</b>. Example: three numbers have mean 10. Choose 8 and 11 freely. The third must be 11, because the total has to be 30. So 3 numbers with a known mean have 3 − 1 = 2 degrees of freedom. <b>You lose one for each thing you worked out from the data.</b>')
theory+=chk(('Which three things can be compared, and which test family does each lead to?','Averages: z or t. Variances: F. Counts: χ².'),('Five numbers have a known mean. How many of them are free?','4, because the last one is fixed by the total.'))

theory+='<h3>z-test: large samples (Sections I and II)</h3>'+p(
 '<b>The question it answers:</b> with 30 or more values, does a mean differ from a claimed value? Or do two means differ from each other?',
 '<b>Why divide by √n?</b> Averages of bigger samples vary less. If single computers vary by 40 hours, the mean of 4 computers varies by '+m('{40//√{4}} = 20')+' hours, and the mean of 100 by only '+m('{40//√{100}} = 4')+' hours.')
theory+=eq('"One mean:   " z = {xb - μ_{0}//{σ//√{n}}}')+p('Here x̄ is the sample mean, μ₀ the claimed mean, σ the S.D. and n the sample size. If σ is not given, use the sample S.D. This is allowed because n is large.',
 '<b>Two means.</b> Both sample means vary, so both add to the luck. But the S.D.s are not added directly. You add their <b>squares</b>. If one part is 3 and the other is 4, together they give '+m('√{3^{2} + 4^{2}} = 5')+', not 7.')
theory+=eq('"Two means:   " z = {(xb_{1} - xb_{2}) - δ//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}')+p('δ (delta) is the difference claimed by H₀. In every question of your bank the claim is “no difference”, so δ = 0.')
theory+=box('<b>Common mistakes with z</b>',ul('Not squaring the S.D. when there are two means. The formula needs σ², and the question gives σ.','Dividing by n instead of √n when there is one mean.','Using 1.96 in a one-tailed test. One-tailed at 5% is 1.645.'))
theory+=chk(('Single values vary by 12. By how much does the mean of 36 values vary?','12 divided by √36, which is 2.'),('Why is the S.D. squared when there are two means?','The squares of the two standard errors add up, not the standard errors.'))

theory+='<h3>t-test: small samples (Sections III, IV and V)</h3>'+p(
 '<b>The question it answers:</b> the same as the z-test, but with fewer than 30 values.',
 '<b>Why not use z?</b> With few values, the S.D. itself is only a rough guess. So the test must allow more room before it rejects. The t table does this. <b>The smaller the sample, the larger the critical value.</b>')
theory+=side(p('<b>How to read the t table.</b> The row is the d.o.f., the column is the area of <b>one</b> tail. For 5% two-tailed with 5 d.o.f., each tail has 0.025. So read row 5, column 0.025: <b>2.571</b>. With z it would be 1.96.','For 5% <b>one-tailed</b>, use column 0.05: 2.015. Some tables print “two-tailed” over the columns. Then use 0.05 directly for a two-tailed test.'),
 '<figure style="flex:none">'+look('d.o.f.',['0.05','0.025','0.01','0.005'],[(str(d),[TC(a,d) for a in (.05,.025,.01,.005)]) for d in (4,5,6)],1,1)+'<figcaption>t table, area of one tail</figcaption></figure>',1.2)
theory+=p('<b>Condition:</b> the t-tests and the F-test assume a <b>normal population</b>. That means the values follow a bell-shaped curve, with most of them near the mean. Large samples do not need this.')
theory+='<p class="keep"><b>(a) One mean.</b> Your sheet gives two formulas, because an S.D. can be worked out in two ways. Σ means “add up all of these”:</p>'
theory+=tab(('What the question gives','How that S.D. is made','Formula'),
 ('The raw values: you work out S',eq('S^{2} = {Σ(x-xb)^{2}//n-1}'),eq('t = {xb - μ_{0}//{S//√{n}}}')),
 ('Only “the S.D.” of a small sample, called s. Your sheet defines it with n',eq('s^{2} = {Σ(x-xb)^{2}//n}'),eq('t = {xb - μ_{0}//{s//√{n-1}}}')),
 ('The question <b>says</b> the S.D. was found with n − 1','as in the first row',eq('t = {xb - μ_{0}//{S//√{n}}}')),w=(38,28))
theory+='<p class="keep"><b>Rows 1 and 2 give the same t.</b> Try the values 2, 4, 6. The mean is 4 and Σ(x − x̄)² = 4 + 0 + 4 = 8.</p>'+tab(('','S.D.','Standard error'),
 ('Divide by n − 1, then use √n',m('S = √{{8//2}} = 2'),m('{2//√{3}} = 1.155')),('Divide by n, then use √{n − 1}'.replace('√{n − 1}','√(n − 1)'),m('s = √{{8//3}} = 1.633'),m('{1.633//√{2}} = 1.155')),w=(38,28))
theory+=p('The −1 is used <b>once</b>, either inside S or under the root. In both cases d.o.f. = n − 1.',
 '<b>Shortcut when the mean is not a whole number:</b> '+m('Σ(x-xb)^{2} = Σx^{2} - {(Σx)^{2}//n}')+'. For 2, 4, 6: '+m('56 - {12^{2}//3} = 56 - 48 = 8')+', the same.',
 '<b>(b) Two separate groups.</b> This test <b>assumes</b> that the two populations have equal variances. So the squares of both groups are put together to give one shared S:')
theory+=eq('S^{2} = {Σ(x_{1}-xb_{1})^{2} + Σ(x_{2}-xb_{2})^{2}//n_{1} + n_{2} - 2} "      " t = {xb_{1} - xb_{2}//S√{{1//n_{1}} + {1//n_{2}}}}')
theory+='<p class="keep">Example: group 1 is 2, 4, 6 (mean 4, squares 8) and group 2 is 1, 3 (mean 2, squares 2). Two means were worked out, so d.o.f. = n₁ + n₂ − 2 = 3.</p>'+eq('S^{2} = {8 + 2//3 + 2 - 2} = 3.333 "     " S = 1.826 "     " t = {4 - 2//1.826√{{1//3} + {1//2}}} = 1.2')
theory+='<p class="keep"><b>(c) Paired values.</b> The same people or items are measured twice. Look at three students before and after coaching:</p>'
theory+=data(('Before','10 50 90'),('After','12 53 91'),('d = after − before','2 3 1'))
theory+=p('Every student improved by about 2 marks. That is clear only if you look at the <b>differences d</b>. So work out d for each pair, and then do a one-mean t-test on d with claimed mean 0:')
theory+=eq('t = {db//{S_{d}//√{n}}} "      " S_{d}^{2} = {1//n-1}(Σd^{2} - {(Σd)^{2}//n})')
theory+=p('<b>A tempting mistake</b> is to treat the two rows as separate groups. Then the big gaps between students (10, 50, 90) hide the improvement: t is only 0.06. From the differences, t is 3.46.')
theory+=tab(('','Two separate groups (IV)','Paired (V)'),('Who is measured','different people in each group','the same people, twice'),('Group sizes','can be different','always equal'),('You work with','two means, x̄₁ and x̄₂','one list of differences, d'),('d.o.f.','n₁ + n₂ − 2','n − 1 (n = number of pairs)'),('Typical clue','class A and class B, two mines','before and after, two scales'),w=(20,40))
theory+=box('<b>Common mistakes with t</b>',ul('Using −1 twice: S from n − 1 <b>and</b> √(n − 1) below it.','Treating “before and after” data as two separate groups.','In pairs, losing the sign of d. Keep the same order of subtraction for every pair.','Reading the table at n instead of the degrees of freedom.'))
theory+=chk(('Raw values are given. Do you divide S by √n or by √(n − 1)?','By √n, because S already used n − 1.'),('Two groups have 8 people each. Does that make them pairs?','No. They are pairs only if each value in one group belongs to one value in the other, such as the same person twice.'))

theory+='<h3>F-test: do two variances differ? (Section VI)</h3>'+p(
 '<b>The question it answers:</b> are two groups <b>equally spread out</b>? This is about variance, not about averages.',
 '<b>The idea:</b> divide one variance by the other. If they are equal, the answer is near 1. Put the <b>larger one on top</b>, as your sheet does. Then F is never below 1, and you only need to check whether it is too big.')
theory+=eq('F = {"larger " S^{2}//"smaller " S^{2}} "    with  " S^{2} = {Σ(x-xb)^{2}//n-1}')
theory+=side(p('<b>How to read the F table.</b> It needs two degrees of freedom: the <b>column</b> is top n − 1, the <b>row</b> is bottom n − 1. In question VI.1 the top group has 8 values and the bottom group has 9. So read column 7, row 8: <b>3.50</b>.','Each level has its own table. This is part of the 5% table.'),
 '<figure style="flex:none">'+look('bottom',['top 6','top 7','top 8'],[(str(d),[FC(.05,a,d) for a in (6,7,8)]) for d in (7,8,9)],1,1)+'<figcaption>F table, 5% in the right tail</figcaption></figure>',1.4)
theory+=box('<b>Two rules are in use. Ask your teacher which one to write.</b>',tab(('Rule for a 5% test of σ₁² = σ₂²','Table to use','Value for (7, 8)'),('<b>Your sheet:</b> reject if F is above the 5% value','5% table','3.50'),('<b>Usual two-sided rule:</b> H₁ is ≠, so 5% is split into 2.5% on each side','2.5% table','4.53'),w=(56,20)),p('These notes use your sheet’s rule for the exam answer. Among all your questions, only <b>VI.1</b> gets a different decision with the other rule, and its solution shows both.'))
theory+=p('<b>A tempting mistake:</b> putting the first group on top although its variance is smaller. In VI.1 that would give F = 0.23. Every table value is above 1, so 0.23 looks like “accept”, although the variances are far apart. The larger variance goes on top.',
 '<b>What F does not do:</b> an accepted H₀ does not prove that the variances are equal. The two-group t-test <b>assumes</b> equal variances. The F-test can warn you that the assumption looks wrong, but it cannot prove it right.')
theory+=box('<b>Common mistakes with F</b>',ul('Swapping the degrees of freedom. The top group’s comes first: (7, 8) gives 3.50, but (8, 7) gives 3.73.','Concluding something about the means. F only compares spread.','Dividing the sums of squares. Divide each by its n − 1 first.'))
a,b=Q['IV3'],Q['VI2']
theory+='<h3>Same numbers, different question: t or F?</h3><p class="keep">Questions IV.3 and VI.2 use <b>the same eleven numbers</b>, but they need different tests. Look at what each one asks:</p><figure style="margin:2mm 0 3mm;break-inside:avoid">'+dots()+'<figcaption>The thick line is the mean of each group</figcaption></figure>'
theory+=tab(('','IV.3 (two mines)','VI.2 (two universities)'),('What is asked','Do the <b>averages</b> differ?','Do the <b>variances</b> differ?'),('What to look at','How far apart are the two thick lines?','How wide is each row of dots?'),('Summary','means 8230 and 7940',f'variances {b["v1"]:.0f} and {b["v2"]:.0f}'),('Test',f't-test, t = {n(a["stat"])}',f'F-test, F = {n(b["stat"])}'),('Result','the averages differ (at 1%)','not enough evidence that the variances differ (at 5%)'),w=(18,41))
theory+=p('Two groups can sit in different places and still be equally wide. So first ask <b>what is being compared</b>, and only then look at the numbers.')
theory+=chk(('A machine must fill bottles evenly. You compare how much the amounts vary on two machines. Which test?','F-test, because the question is about spread.'),('F is accepted. Have you proved that the variances are equal?','No. There is only not enough evidence that they differ.'))

theory+='<h3>χ² test: do the counts fit a ratio? (Section VII, Q1 to Q6)</h3>'+p(
 '<b>The question it answers:</b> you counted how many items fall in each class. Do the counts fit the ratio someone claims?',
 '<b>Small case.</b> A coin is claimed to be fair. In 100 tosses you <b>expect</b> 50 heads and 50 tails, but you <b>observe</b> 60 and 40. Write o for observed and e for expected:')
theory+=eq('χ^{2} = Σ{(o-e)^{2}//e} = {(60-50)^{2}//50} + {(40-50)^{2}//50} = 2 + 2 = 4')
theory+=ul('<b>Why square?</b> The gaps are +10 and −10. Without squaring they would cancel to 0.','<b>Why divide by e?</b> A gap of 10 is large when you expected 20 ('+m('{100//20} = 5')+'), but tiny when you expected 1000 ('+m('{100//1000} = 0.1')+').','<b>d.o.f. = classes − 1</b>, because the total is fixed. Here 2 − 1 = 1.')
theory+=side(p('<b>How to read the χ² table.</b> The row is the d.o.f., the column is the level. χ² is 0 for a perfect fit and grows as the fit gets worse, so <b>only large values reject</b> and the level is never split.','For the coin: row 1, column 0.05 gives <b>3.841</b>. 4 &gt; 3.841, so the fair-coin claim is rejected at 5%.'),
 '<figure style="flex:none">'+look('d.o.f.',['0.10','0.05','0.01'],[(str(d),[CC(a,d) for a in (.10,.05,.01)]) for d in (1,2,3)],0,1)+'<figcaption>χ² table, area of the right tail</figcaption></figure>',1.4)
theory+='<p class="keep"><b>Finding e from a ratio.</b> For 500 items in the ratio 4 : 3 : 2 : 1, the parts add up to 10. The first class has 4 of the 10 parts:</p>'+eq('e = "total" × {"its part"//"sum of the parts"} = 500 × {4//10} = 200')

theory+='<h3>Fitting a Poisson distribution (Section VII, Q7 to Q10)</h3>'+p(
 '<b>The question it answers:</b> a Poisson distribution describes how often a rare event happens in a fixed time: cars passing in 5 seconds, patients arriving in an hour. Do your data fit it?',
 'It is the same χ² test. Only the expected counts come from a formula instead of a ratio. The formula needs one number, <b>λ (lambda), the average number of events</b>:')
theory+=eq('λ = {Σfx//Σf} "        " e(x) = N × {e^{-λ} λ^{x}//x!}')
theory+=p('x is the number of events, f is how often it was observed, and N = Σf is the total count. x! means 1 × 2 × … × x, and 0! = 1. (The e in e<sup>−λ</sup> is the number 2.718, not the expected count.)',
 '<b>Small case:</b> N = 100 and λ = 1. Then e(0) = 100 × e<sup>−1</sup> = 36.8, e(1) = 36.8 and e(2) = 18.4. All the rest, “3 or more”, is 100 − 36.8 − 36.8 − 18.4 = 8.')
theory+='<p class="keep"><b>Faster by hand:</b> get each value from the one before it:</p>'+eq('e(x+1) = e(x) × {λ//x+1} "        " e(2) = e(1) × {1//2} = 36.8 × {1//2} = 18.4')
theory+=p('<b>Joining small classes.</b> χ² works badly when an expected count is tiny, because you divide by it. The usual rule asks for <b>e of at least 5</b>. If the last classes are smaller, add them together, starting from the end, until the total is 5 or more. Join their observed counts too. In question VII.7:')
q7=Q['VII7']; jr=q7['raw'][5:]; assert [f'{v:.3f}' for v in jr]==['6.285','1.259','0.254'] and f'{sum(jr):.3f}'=='7.798' and q7['o'][-1]==12
theory+=tab(('x','5','6','7 or more','joined: 5 or more'),('Observed o','9','2','1','9 + 2 + 1 = <b>12</b>'),('Expected e',*[f'{v:.3f}' for v in jr],'6.285 + 1.259 + 0.254 = <b>7.798</b>'),w=(20,11,11,15))
theory+=p('6 and 7 together have only about 1.5, so 5 must join as well.')+ul('<b>d.o.f. = classes − 2</b> when you worked out λ from the data. One is lost for the total and one for λ.','<b>d.o.f. = classes − 1</b> when λ is <b>given</b>.','Count the classes <b>after</b> joining.')
theory+=box('<b>Common mistakes with χ²</b>',ul('Using percentages. Change them to counts first.','Dividing by o instead of e.','Forgetting to join classes with e &lt; 5, or counting the classes before joining.','Subtracting 1 instead of 2 when λ came from the data.','Rounding e too early. Keep it unrounded in the calculator.'))
theory+=chk(('Why does χ² reject only on the right side?','0 is a perfect fit. Only a large value means a bad fit.'),('Seven classes are left after joining, and λ was worked out from the data. What is the d.o.f.?','7 − 2 = 5.'))

points='<h2 style="margin-top:8mm">Points to remember</h2>'+ul(
 'H₀ always has the = sign. H₁ says what would count as evidence against it.',
 'A sample mean above or below the claim proves nothing by itself. The test decides whether the gap is too big for luck.',
 'Two-tailed: accept only if the value lies <b>between</b> −table and +table.',
 'In a left-tailed test, put the minus sign on the table value yourself.',
 'n ≥ 30: z. n &lt; 30: t. Same people measured twice: paired t.',
 'Raw data: divide S by √n. Only the S.D. of a small sample given: divide s by √(n − 1).',
 'With two means in a z-test, square each S.D.',
 'F has the larger variance on top. F and χ² reject only when the value is <b>above</b> the table value.',
 'χ² uses counts, never percentages. Join classes until e is at least 5.',
 'A smaller level makes it harder to reject. A claim can be rejected at 5% and still be accepted at 1%.',
 'Accepting H₀ is not proof. End with the level and what the sample shows about the claim.')

dfs=sorted({q['df'] for q in Q.values() if 'df' in q and 'tail' in q}); cl=sorted({q['df'] for q in Q.values() if 'e' in q}|{1}); Fs=sorted({(q['top'][1]-1,q['bot'][1]-1) for q in Q.values() if 'top' in q})
ftab='<p class="keep">z, t, F and χ² have no units. In every formula, x̄ and the S.D. must be in the same unit.</p>'+tab(('Formula','Symbols','Conditions and use'),
 (eq('"I.  " z = {xb - μ_{0}//{σ//√{n}}}'),'x̄ = sample mean, μ₀ = claimed mean, σ = S.D., n = sample size','<b>One mean</b>, n ≥ 30'),
 (eq('"II.  " z = {(xb_{1} - xb_{2}) - δ//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}'),'1 and 2 = the two groups<br>δ = claimed difference, usually 0','<b>Two means</b>, both n ≥ 30, separate groups'),
 (eq('"III.  " t = {xb - μ_{0}//{S//√{n}}}')+eq('S^{2} = {Σ(x-xb)^{2}//n-1}'),'S = S.D. with n − 1<br>d.o.f. = n − 1','<b>One mean</b>, n &lt; 30, normal population, <b>raw data</b>'),
 (eq('"III.  " t = {xb - μ_{0}//{s//√{n-1}}}'),'s = the given S.D. (made with n)<br>d.o.f. = n − 1','<b>One mean</b>, n &lt; 30, normal population, only the <b>S.D. given</b>'),
 (eq('"IV.  " t = {(xb_{1} - xb_{2}) - δ//S√{{1//n_{1}} + {1//n_{2}}}}')+eq('S^{2} = {Σ(x_{1}-xb_{1})^{2} + Σ(x_{2}-xb_{2})^{2}//n_{1}+n_{2}-2}'),'S = shared S.D.<br>d.o.f. = n₁ + n₂ − 2<br>If S.D.s made with n are given, the top is n₁s₁² + n₂s₂²','<b>Two means</b>, small separate groups, normal, equal variances assumed'),
 (eq('"V.  " t = {db//{S_{d}//√{n}}}')+eq('S_{d}^{2} = {1//n-1}(Σd^{2} - {(Σd)^{2}//n})'),'d = difference in each pair<br>n = number of pairs<br>d.o.f. = n − 1','<b>Same</b> people or items measured <b>twice</b>, d normal'),
 (eq('"VI.  " F = {"larger " S^{2}//"smaller " S^{2}}'),'S² as in III, with n − 1<br>d.o.f. = (top n − 1, bottom n − 1)','<b>Two variances</b>, normal populations'),
 (eq('"VII.  " χ^{2} = Σ{(o-e)^{2}//e}'),'o = observed, e = expected count<br>d.o.f. = classes − 1','<b>Counts</b> against a ratio, every e ≥ 5'),
 (eq('e(x) = N × {e^{-λ} λ^{x}//x!}')+eq('λ = {Σfx//Σf}'),'N = Σf = total count, λ = mean<br>d.o.f. = classes − 2, or classes − 1 if λ is given','<b>Counts</b> against a <b>Poisson</b> distribution, then VII'),
 (eq('Σ(x-xb)^{2} = Σx^{2} - {(Σx)^{2}//n}'),'n = how many values','Shortcut when x̄ is not a whole number'),w=(41,32)).replace('class="w"','class="w tall"')
small=lambda t:t.replace('class="w"','class="w" style="font-size:10pt"')
formulas='<h2 style="margin-top:8mm">Formula sheet</h2><h3>Table values used in this unit</h3>'+small(tab(('Critical values of z','5%','1%','10%','15%'),('Two-tailed','1.96','2.58','1.645','1.44'),('One-tailed','1.645','2.33','1.28','1.04')))
formulas+=small(tab(('t, by d.o.f.',*map(str,dfs)),*[(nm,*[TC(a,d) for d in dfs]) for nm,a in (('One-tailed 5%',.05),('One-tailed 1%',.01),('Two-tailed 5%',.025),('Two-tailed 1%',.005))]))
formulas+=small(tab(('χ² at 5%, by d.o.f.',*map(str,cl)),('Table value',*[CC(.05,d) for d in cl])))+small(tab(('F, (top, bottom) d.o.f.',*[f'({a}, {b})' for a,b in Fs]),('5% table (your sheet)',*[FC(.05,a,b) for a,b in Fs]),('2.5% table (two-sided rule)',*[FC(.025,a,b) for a,b in Fs])))
formulas+='<h3 style="break-before:page">The formulas</h3>'+ftab

# the root sign covers all of n − 1
theory,points,formulas=(x.replace('√(n − 1)',m('√{n-1}')) for x in (theory,points,formulas)); RECALL=[tuple(x.replace('√(n − 1)',m('√{n-1}')) for x in r) for r in RECALL]
