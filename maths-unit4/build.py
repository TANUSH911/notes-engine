"""Maths Unit 4, tests of significance (23MA3BSSDM sheet, 41 questions, plus one from the 23 Dec study guide).
Every number comes from solve.py. Run: python3 build.py"""
import sys
from math import exp, comb, floor, log10, sqrt
from pathlib import Path
from scipy.stats import t as T, f as FD, chi2 as X2, norm
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import m, eq, item, data, exam, mk, build, think, p, ul, ol, nb, box, tab, side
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
def curve(tail,cuts,stat=None,sym='z',df=None,cap='Shaded = reject H₀',w=62,dp=2):
    """Bell curve with the reject side shaded. cuts: critical values, first one light, second one dark."""
    pdf=(lambda x:float(T.pdf(x,df))) if df else (lambda x:float(norm.pdf(x)))
    lim=max(3.5,max(cuts)+.9,min(abs(stat or 0),5)+.8); X=lambda z:100+z*94/lim; Y=lambda z:66-46*pdf(z)/pdf(0)
    pts=lambda a,b:' '.join(f'{X(a+(b-a)*i/40):.1f},{Y(a+(b-a)*i/40):.1f}' for i in range(41))
    s=f'<svg viewBox="0 0 200 {80+12*(len(cuts)-1)}" style="width:{w}mm" role="img" aria-label="{cap}">'
    for k,c in enumerate(cuts):
        for sg in {'two':(-1,1),'left':(-1,),'right':(1,)}[tail]:
            a,b=(-lim,-c) if sg<0 else (c,lim)
            s+=f'<polygon points="{X(a):.1f},66 {pts(a,b)} {X(b):.1f},66" fill="{"#999" if k==0 and len(cuts)>1 else "#444"}"/><line x1="{X(sg*c):.1f}" x2="{X(sg*c):.1f}" y1="{Y(sg*c)-4:.1f}" y2="{69+12*k}" stroke="#000" stroke-width=".8"/><text x="{X(sg*c):.1f}" y="{78+12*k}" text-anchor="middle">{"−" if sg<0 else ""}{crit(c,sym)}</text>'
    s+=f'<polyline points="{pts(-lim,lim)}" fill="none" stroke="#000" stroke-width="1.3"/><line x1="4" x2="196" y1="66" y2="66" stroke="#000"/><text x="{dict(two=100,left=113,right=87)[tail]}" y="78" text-anchor="middle">accept</text>'
    if stat is not None:
        far=abs(stat)>5; x=X(max(-lim+.15,min(lim-.15,stat))); lab=f'{sym} = {n(stat,dp)}'
        s+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="15" y2="60" stroke="#000" stroke-width="1.8"/><polygon points="{x-3.5:.1f},59 {x+3.5:.1f},59 {x:.1f},66"/><text x="{min(168,max(32,x)):.1f}" y="10" text-anchor="middle" font-weight="700">{"← " if far and stat<0 else ""}{lab}{" →" if far and stat>0 else ""}</text>'
    return f'<figure style="flex:none">{s}</svg><figcaption>{cap}</figcaption></figure>'
def skew(sym,c,stat,cap,w=62):
    """One-sided picture for F and χ². The shape is a sketch; the positions of the two values are to scale."""
    L=14; k=9.5/c; X=lambda v:8+v*184/L; Y=lambda v:66-46*float(X2.pdf(v,4))/float(X2.pdf(2,4)); pts=lambda a,b:' '.join(f'{X(a+(b-a)*i/60):.1f},{Y(a+(b-a)*i/60):.1f}' for i in range(61))
    x=X(min(13.6,stat*k)); xc=X(9.5)
    return f'<figure style="flex:none"><svg viewBox="0 0 200 82" style="width:{w}mm" role="img" aria-label="{cap}"><polygon points="{xc:.1f},66 {pts(9.5,L)} {X(L):.1f},66" fill="#444"/><polyline points="{pts(0,L)}" fill="none" stroke="#000" stroke-width="1.3"/><line x1="4" x2="196" y1="66" y2="66" stroke="#000"/><line x1="{xc:.1f}" x2="{xc:.1f}" y1="48" y2="69" stroke="#000"/><text x="{xc:.1f}" y="79" text-anchor="middle">{c:.{2 if sym=="F" else 3}f}</text><text x="8" y="79" text-anchor="middle">0</text><text x="{X(4.7):.1f}" y="79" text-anchor="middle">accept</text><line x1="{x:.1f}" x2="{x:.1f}" y1="15" y2="60" stroke="#000" stroke-width="1.8"/><polygon points="{x-3.5:.1f},59 {x+3.5:.1f},59 {x:.1f},66"/><text x="{min(166,max(30,x)):.1f}" y="10" text-anchor="middle" font-weight="700">{sym} = {stat:.2f}</text></svg><figcaption>{cap}</figcaption></figure>'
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

# ---------- every small example in the theory is computed here ----------
assert sum(comb(10,k) for k in range(6,11))==386 and round(386/1024*100,1)==37.7 and 2**10==1024
assert f(Q['I4']['se'],3)=='0.253' and n(Q['I4']['stat'])=='−3.56'
assert (40/sqrt(4),40/sqrt(100))==(20,4) and sqrt(9+16)==5
ss=lambda x:sum((v-sum(x)/len(x))**2 for v in x)
A3,B2=[2,4,6],[1,3]; assert ss(A3)==8==56-144/3 and ss(B2)==2 and abs(sqrt(8/2)/sqrt(3)-sqrt(8/3)/sqrt(2))<1e-12 and f(sqrt(8/3))=='1.633' and f(sqrt(8/2)/sqrt(3))=='1.155'
assert abs((4-2)/(sqrt(10/3)*sqrt(1/3+1/2))-1.2)<1e-12 and f(sqrt(10/3))=='1.826'
from scipy.stats import ttest_rel, ttest_ind
PB,PA=[10,50,90],[12,53,91]; assert n(ttest_rel(PA,PB).statistic)=='3.46' and n(ttest_ind(PA,PB).statistic)=='0.06'
TC=lambda a,d:f'{T.ppf(1-a,d):.3f}'
assert (TC(.025,5),TC(.025,25),TC(.025,2),TC(.05,2))==('2.571','2.060','4.303','2.920') and round(float(X2.ppf(.95,1)),3)==3.841
PE=[100*exp(-1)/k for k in (1,1,2)]; assert [f(v,1) for v in PE]==['36.8','36.8','18.4'] and f(100-sum(PE),1)=='8'

# ---------- Part 1 ----------
theory='<h1>Unit 4: Tests of significance</h1>'+tab(('About these notes',''),
 ('<b>Subject and unit</b>','Discrete Mathematics and Statistics, Unit 4: Statistical inference'),
 ('<b>Covered</b>','z-test (one mean, two means), t-test (one mean, two means, paired), F-test for two variances, χ² test of goodness of fit (a ratio, and a Poisson distribution)'),
 ('<b>Not covered</b>','Tests for proportions, confidence intervals and the χ² test of independence. They are not in your question bank. The official syllabus was not available, so check these with your teacher.'),
 ('<b>Questions</b>','All from your question bank “Unit 4: Statistical Inference” (23MA3BSSDM, 9 pages), with its numbering. One extra, II.2G, is from your 23 Dec study guide. The guide also lists seven more that the sheet does not have (its II.4, II.7, III.6, III.7, V.6, VI.4 and VI.5). It gives only their answers, not the questions, so they are not included.'),
 ('<b>Added by the engine</b>','The theory (standard textbook theory, with the formulas printed in your sheet) and the exam practice. The solutions use the sheet’s notation, because class notes were not available.'),w=(24,))
theory+=box('<b>Short on time?</b> Read Part 1 and the formula sheet, then only the questions marked ★. The others use the same methods with new numbers.')+'<h2 style="margin-top:7mm">Part 1. Theory</h2>'

theory+='<h3>The idea behind every test</h3>'+p(
 '<b>The question it answers:</b> a company says its engines have a mean efficiency of 32.3%. You test 40 engines and get 31.4%. Is the claim false, or is the gap just luck?',
 '<b>Small case.</b> Someone claims a coin is fair. You toss it 10 times.')+ul(
 'You get 6 heads. A fair coin gives 6 or more heads about 38% of the time. No surprise, so you keep the claim.',
 'You get 10 heads. A fair coin does this once in 1024 tries. That is too surprising, so you <b>reject the claim</b>.')
theory+=p('Every test in this unit does the same: <b>assume the claim is true, and ask how surprising the sample is.</b> If it is too surprising, reject the claim.',
 '<b>Definition for the exam:</b> a test of significance is a procedure for deciding, from a sample, whether to accept or reject a statement about a population.',
 'The <b>population</b> is everything the claim is about (all engines the company makes). The <b>sample</b> is the part you measured (40 engines). They have different symbols:')
theory+=tab(('','Mean','S.D.','Size'),('Population','μ','σ','usually unknown'),('Sample','x̄','s or S','n'),w=(25,25,25))
theory+=p('<b>How is surprise measured?</b> A sample mean never equals the true mean exactly. The usual size of this luck is called the <b>standard error</b>. For a mean it is σ/√n. So divide the gap by it. For the engines, with S.D. 1.6:')
theory+=eq('"gap" = 31.4 - 32.3 = -0.9 "      standard error" = {1.6//√{40}} = 0.253')+eq('z = {"gap"//"standard error"} = {-0.9//0.253} = -3.56')
theory+=p('The sample mean is 3.56 standard errors below the claim. If the claim were true, a value beyond 2.58 on either side would come up only 1 time in 100. So −3.56 is too surprising, and the claim is rejected.')

theory+='<h3>The terms, and their exam definitions</h3>'+tab(('Term','Definition','In the engine example'),
 ('<b>Null hypothesis H₀</b>','The statement being tested. It says there is no difference, so it always has the = sign.','μ = 32.3'),
 ('<b>Alternative hypothesis H₁</b>','What we conclude if H₀ is rejected. It has ≠, &lt; or &gt;.','μ ≠ 32.3'),
 ('<b>Test statistic</b>','One number, found from the sample, that measures how far it is from H₀: z, t, F or χ².','z = −3.56'),
 ('<b>Level of significance α</b> (L.O.S.)','The probability of rejecting H₀ when it is true. It is fixed before the test.','0.01, or 1%'),
 ('<b>Critical value</b>','The table value that separates accepting from rejecting.','2.58'),
 ('<b>Critical region</b>','All values of the statistic for which H₀ is rejected.','below −2.58 or above 2.58'),w=(27,47))
theory+=p('<b>Two ways to be wrong.</b> A sample can mislead you, so two kinds of error are possible:')
theory+=tab(('','H₀ is really true','H₀ is really false'),('<b>You reject H₀</b>','<b>Type I error</b>, probability α.<br>You reject a good engine claim.','Correct'),('<b>You accept H₀</b>','Correct','<b>Type II error</b>.<br>You believe a false engine claim.'),w=(22,39))
theory+=p('Your sheet writes “accept H₀”. Some books write “do not reject H₀”. They mean the same.')

theory+='<h3>The five steps, the same for every question</h3>'+ol('<b>Hypotheses:</b> write H₀ and H₁.','<b>Test:</b> name the test, the level α and the degrees of freedom. Use 5% if no level is given.','<b>Calculate</b> the test statistic.','<b>Compare</b> it with the critical value from the table. Write accept or reject.','<b>Answer in words.</b> Say what it means for the claim in the question.')

theory+='<h3>Which side rejects? One-tailed and two-tailed tests</h3>'+p('<b>Why it matters:</b> “too surprising” can mean too high, too low, or both. H₁ tells you which.')+ul(
 '“Is the mean efficiency 32.3%?” Too high or too low would both prove it wrong: <b>two-tailed</b>.',
 '“Is the average lifespan less than 40?” Only a low value counts: <b>left-tailed</b>.',
 '“Is it used more than 125 hours?” Only a high value counts: <b>right-tailed</b>.')+p('<b>How to read the pictures below:</b> the curve shows how often each value of z comes up <b>when the claim is true</b>. Values near 0 (the middle) are common. Values far out are rare, so they are the surprising ones.')
theory+='<div class="pics" style="justify-content:space-around">'+curve('two',[1.96],cap='H₁: ≠ (two-tailed)',w=56)+curve('left',[1.645],cap='H₁: &lt; (left-tailed)',w=56)+curve('right',[1.645],cap='H₁: &gt; (right-tailed)',w=56)+'</div>'
theory+=p('All three use 5%, and the shaded part is where H₀ is rejected. <b>Why 1.96 on two sides but 1.645 on one?</b> In a two-tailed test the 5% is split, 2.5% on each side, so each cut is further out.')
theory+=tab(('Words in the question','H₁','Method','Accept H₀ if'),
 ('same or not, difference, change, can the claim be accepted','≠','Two-tailed. Read the table at α/2.','−table &lt; value &lt; +table'),
 ('less than, decrease','&lt;','Left-tailed. Read the table at α.','value &gt; −table'),
 ('more than, better, superior, effective, increase','&gt;','Right-tailed. Read the table at α.','value &lt; +table'),w=(36,8,30))
theory+=side(p('<b>A negative value in a two-tailed test.</b> For the engines z = −3.56 and the table gives 2.58. It is true that −3.56 &lt; 2.58, but <b>that is not the check</b>. The accepted values lie <b>between −2.58 and +2.58</b>. On the line, −3.56 is to the left of −2.58, so it is outside. Reject H₀.','Your sheet writes the same check as |z| &lt; z<sub>α/2</sub>. |z| means “drop the minus sign”: 3.56 &gt; 2.58, so reject.'),curve('two',[2.58],-3.56,cap='−3.56 is outside the range'),1.6)
theory+=tab(('Critical values of z','1%','5%','10%','15%'),('Two-tailed (z<sub>α/2</sub>)','2.58','1.96','1.645','1.44'),('One-tailed (z<sub>α</sub>)','2.33','1.645','1.28','1.04'))
theory+=box('<b>Misprint in your sheet:</b> for left-tailed tests it prints “accept if z &gt; z<sub>α</sub>” and “t &gt; t<sub>α</sub>”. Tables list only positive values, so read these as z &gt; <b>−</b>z<sub>α</sub> and t &gt; <b>−</b>t<sub>α</sub>.')

theory+='<h3>Which test do I use?</h3>'+chooser()
theory+=p('<b>Degrees of freedom (d.o.f.)</b> are needed to read the t, F and χ² tables. They count how many values are <b>free to vary</b>. Example: three numbers have mean 10. Choose 8 and 11 freely. The third must be 11, because the total has to be 30. So 3 numbers with a known mean have 3 − 1 = 2 degrees of freedom. <b>You lose one for each thing you worked out from the data.</b>')

theory+='<h3>z-test: large samples (Sections I and II)</h3>'+p(
 '<b>The question it answers:</b> with 30 or more values, is a mean equal to a claimed value? Or are two means equal?',
 '<b>Why divide by √n?</b> Averages of bigger samples vary less. If single computers vary by 40 hours, the mean of 4 computers varies by 40/√4 = 20 hours, and the mean of 100 by only 40/√100 = 4 hours.')
theory+=eq('"One mean:   " z = {xb - μ_{0}//σ/√{n}}')+p('Here x̄ is the sample mean, μ₀ the claimed mean, σ the S.D. and n the sample size. If σ is not given, use the sample S.D. This is allowed because n is large.',
 '<b>Two means.</b> Both sample means vary, so both add to the luck. But the S.D.s are not added directly. You add their <b>squares</b>. If one part is 3 and the other is 4, together they give √(3² + 4²) = 5, not 7.')
theory+=eq('"Two means:   " z = {(xb_{1} - xb_{2}) - δ//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}')+p('δ is the difference claimed by H₀. In every question of your bank the claim is “no difference”, so δ = 0.')
theory+=box('<b>Common mistakes with z</b>',ul('Not squaring the S.D. when there are two means. The formula needs σ², and the question gives σ.','Dividing by n instead of √n when there is one mean.','Using 1.96 for “more than” or “less than”. One-tailed at 5% is 1.645.'))

theory+='<h3>t-test: small samples (Sections III, IV and V)</h3>'+p(
 '<b>The question it answers:</b> the same as the z-test, but with fewer than 30 values.',
 '<b>Why not use z?</b> With few values, the S.D. itself is only a rough guess. So the test must allow more room before it rejects. The t table does this. At 5% two-tailed, z uses 1.96, but t uses 2.060 with 25 degrees of freedom and 2.571 with 5. <b>The smaller the sample, the larger the critical value.</b>',
 '<b>Condition:</b> the t-tests and the F-test assume a <b>normal population</b>. That means the values follow a bell-shaped curve, with most of them near the mean. Large samples do not need this.',
 '<b>(a) One mean.</b> Your sheet gives two formulas, because an S.D. can be worked out in two ways:')
theory+=tab(('What you are given','S.D.','Formula'),('The raw values','S² = Σ(x − x̄)² / (n − 1)',eq('t = {xb - μ_{0}//S/√{n}}')),('Only the S.D., s','s² = Σ(x − x̄)² / n',eq('t = {xb - μ_{0}//s/√{n-1}}')),w=(28,38))
theory+=p('<b>They give the same t.</b> Try the values 2, 4, 6. The mean is 4 and Σ(x − x̄)² = 4 + 0 + 4 = 8. The first way: '+nb('S = √(8/2) = 2')+', and '+nb('2/√3 = 1.155')+'. The second way: '+nb('s = √(8/3) = 1.633')+', and '+nb('1.633/√2 = 1.155')+'. The −1 is used <b>once</b>, either inside S or under the root. In both cases d.o.f. = n − 1.',
 '<b>Shortcut when the mean is not a whole number:</b> Σ(x − x̄)² = Σx² − (Σx)²/n. For 2, 4, 6: 56 − 12²/3 = 56 − 48 = 8, the same.',
 '<b>(b) Two separate groups.</b> The two groups are assumed to have equal variances. So their squares are put together to give one shared S:')
theory+=eq('S^{2} = {Σ(x_{1}-xb_{1})^{2} + Σ(x_{2}-xb_{2})^{2}//n_{1} + n_{2} - 2} "      " t = {xb_{1} - xb_{2}//S√{{1//n_{1}} + {1//n_{2}}}}')
theory+=p('Example: group 1 is 2, 4, 6 (mean 4, squares 8) and group 2 is 1, 3 (mean 2, squares 2). Then '+nb('S² = (8 + 2)/(3 + 2 − 2) = 3.333')+', S = 1.826 and t = 2/(1.826 × √(1/3 + 1/2)) = 1.2. Two means were worked out, so d.o.f. = n₁ + n₂ − 2.')+'<p class="keep"><b>(c) Paired values.</b> The same people or items are measured twice. Look at three students before and after coaching:</p>'
theory+=data(('Before','10 50 90'),('After','12 53 91'),('d = after − before','2 3 1'))
theory+=p('Every student improved by about 2 marks. That is clear only if you look at the <b>differences d</b>. If you treat them as two separate groups, the big gaps between students hide it: t is 0.06 that way, but 3.46 from the differences. So work out d for each pair, and then do a one-mean t-test on d with claimed mean 0:')
theory+=eq('t = {db//S_{d}/√{n}} "      " S_{d}^{2} = {1//n-1}(Σd^{2} - {(Σd)^{2}//n})')
theory+=tab(('','Two separate groups (IV)','Paired (V)'),('Who is measured','different people in each group','the same people, twice'),('Group sizes','can be different','always equal'),('You work with','two means, x̄₁ and x̄₂','one list of differences, d'),('d.o.f.','n₁ + n₂ − 2','n − 1 (n = number of pairs)'),('Clue words','class A and class B, two mines','before and after, two scales'),w=(20,40))
theory+=box('<b>Common mistakes with t</b>',ul('Using −1 twice: S from n − 1 <b>and</b> √(n − 1) below it.','Treating “before and after” data as two separate groups.','In pairs, losing the sign of d. Keep the same order of subtraction for every pair.','Reading the table at n instead of the degrees of freedom.'))

qv=Q['VI2']; theory+='<h3>F-test: are two variances equal? (Section VI)</h3>'+p(
 '<b>The question it answers:</b> are two groups <b>equally spread out</b>? This is about variance, not about averages. It also tells you whether the two-group t-test is allowed, because that test assumes equal variances.',
 '<b>The idea:</b> divide one variance by the other. If they are equal, the answer is near 1. Always put the <b>larger one on top</b>. Then F is never below 1, and you only need to check whether it is too big.')
theory+=side(eq('F = {"larger " S^{2}//"smaller " S^{2}} "    with  " S^{2} = {Σ(x-xb)^{2}//n-1}')+p('The table needs two degrees of freedom, in this order: (top n − 1, bottom n − 1).',f'The picture shows question VI.2: F = {qv["stat"]:.2f} is below the table value {qv["crit"]:.2f}, so H₀ is accepted.'),skew('F',qv['crit'],qv['stat'],'Shaded = reject H₀'),1.6)
theory+=box('<b>Common mistakes with F</b>',ul('Putting the first group on top. The <b>larger variance</b> goes on top.','Swapping the degrees of freedom. The top group’s comes first.','Concluding something about the means. F only compares spread.'))

theory+='<h3>χ² test: do the counts fit a ratio? (Section VII, Q1 to Q6)</h3>'+p(
 '<b>The question it answers:</b> you counted how many items fall in each class. Do the counts fit the ratio someone claims?',
 '<b>Small case.</b> A coin is claimed to be fair. In 100 tosses you <b>expect</b> 50 heads and 50 tails, but you <b>observe</b> 60 and 40. Write o for observed and e for expected:')
theory+=eq('χ^{2} = Σ{(o-e)^{2}//e} = {(60-50)^{2}//50} + {(40-50)^{2}//50} = 2 + 2 = 4')
theory+=ul('<b>Why square?</b> The gaps are +10 and −10. Without squaring they would cancel to 0.','<b>Why divide by e?</b> A gap of 10 is large when you expected 20 (100/20 = 5), but tiny when you expected 1000 (100/1000 = 0.1).','<b>d.o.f. = classes − 1</b>, because the total is fixed. Here 2 − 1 = 1.')
theory+=p('The table value for 1 degree of freedom at 5% is 3.841. 4 &gt; 3.841, so the fair-coin claim is rejected. χ² is 0 for a perfect fit and grows as the fit gets worse, so <b>only large values reject</b>.',
 '<b>Finding e from a ratio:</b> e = total × (its part) ÷ (sum of the parts). For 500 items in the ratio 4 : 3 : 2 : 1, the parts add up to 10, so the first class has e = 500 × 4/10 = 200.')

theory+='<h3>Fitting a Poisson distribution (Section VII, Q7 to Q10)</h3>'+p(
 '<b>The question it answers:</b> a Poisson distribution describes how often a rare event happens in a fixed time: cars passing in 5 seconds, patients arriving in an hour. Does your data really follow it?',
 'It is the same χ² test. Only the expected counts come from a formula instead of a ratio. The formula needs one number, <b>λ, the average number of events</b>:')
theory+=eq('λ = {Σfx//Σf} "        " e(x) = N × {e^{-λ} λ^{x}//x!}')
theory+=p('x is the number of events, f is how often it was observed, and N = Σf is the total count. (The e in e<sup>−λ</sup> is the number 2.718, not the expected count.)',
 '<b>Small case:</b> N = 100 and λ = 1. Then e(0) = 100 × e<sup>−1</sup> = 36.8, e(1) = 36.8 and e(2) = 18.4. All the rest, “3 or more”, is 100 − 36.8 − 36.8 − 18.4 = 8.',
 '<b>Faster by hand:</b> get each value from the one before it. e(x + 1) = e(x) × λ/(x + 1). So e(2) = 36.8 × 1/2 = 18.4.')
theory+=ul('<b>Join small classes.</b> If the last classes have e &lt; 5, add them together until the total is 5 or more. Join their observed counts too.','<b>d.o.f. = classes − 2</b> when you worked out λ from the data. One is lost for the total and one for λ. If λ is <b>given</b>, use classes − 1.')
theory+=box('<b>Common mistakes with χ²</b>',ul('Using percentages. Change them to counts first.','Dividing by o instead of e.','Forgetting to join classes with e &lt; 5, or counting the classes before joining.','Subtracting 1 instead of 2 when λ came from the data.'))

points='<h2 style="margin-top:8mm">Points to remember</h2>'+ul(
 'H₀ always has the = sign. H₁ comes from the words of the question.',
 'The sample mean being above or below the claim proves nothing by itself. The test decides whether the gap is too big for luck.',
 'Two-tailed: accept only if the value lies <b>between</b> −table and +table. Never compare a negative value with +table alone.',
 'In a left-tailed test, put the minus sign on the table value yourself.',
 'n ≥ 30: z. n &lt; 30: t. Same people measured twice: paired t.',
 'Raw data: S/√n. S.D. given in a small sample: s/√(n − 1).',
 'With two means in a z-test, square each S.D.',
 'F has the larger variance on top. F and χ² reject only when the value is <b>above</b> the table value.',
 'χ² uses counts, never percentages. Join classes until e is at least 5.',
 'A smaller level makes it harder to reject. A claim can be rejected at 5% and still be accepted at 1%.',
 'End with a sentence about the claim, not only “reject H₀”.')

dfs=sorted({q['df'] for q in Q.values() if 'df' in q and 'tail' in q}); cl=sorted({q['df'] for q in Q.values() if 'e' in q}); Fs=sorted({(q['top'][1]-1,q['bot'][1]-1) for q in Q.values() if 'top' in q})
formulas='<h2 class="new">Formula sheet</h2>'+p('z, t, F and χ² have no units. In every formula, x̄ and the S.D. must be in the same unit.')+tab(('Formula','Symbols','Conditions and use'),
 (eq('"I.  " z = {xb - μ_{0}//σ/√{n}}'),'x̄ = sample mean, μ₀ = claimed mean, σ = S.D., n = sample size','<b>One mean</b>, n ≥ 30'),
 (eq('"II.  " z = {(xb_{1} - xb_{2}) - δ//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}'),'1 and 2 = the two groups<br>δ = claimed difference, usually 0','<b>Two means</b>, both n ≥ 30, separate groups'),
 (eq('"III.  " t = {xb - μ_{0}//S/√{n}}')+eq('S^{2} = {Σ(x-xb)^{2}//n-1}'),'S = S.D. with n − 1<br>d.o.f. = n − 1','<b>One mean</b>, n &lt; 30, normal population, <b>raw data</b>'),
 (eq('"III.  " t = {xb - μ_{0}//s/√{n-1}}'),'s = the given S.D.<br>d.o.f. = n − 1','<b>One mean</b>, n &lt; 30, only the <b>S.D. given</b>'),
 (eq('"IV.  " t = {(xb_{1} - xb_{2}) - δ//S√{{1//n_{1}} + {1//n_{2}}}}')+eq('S^{2} = {Σ(x_{1}-xb_{1})^{2} + Σ(x_{2}-xb_{2})^{2}//n_{1}+n_{2}-2}'),'S = shared S.D.<br>d.o.f. = n₁ + n₂ − 2<br>If S.D.s are given, the top is n₁s₁² + n₂s₂²','<b>Two means</b>, small separate groups, normal, equal variances'),
 (eq('"V.  " t = {db//S_{d}/√{n}}')+eq('S_{d}^{2} = {1//n-1}(Σd^{2} - {(Σd)^{2}//n})'),'d = difference in each pair<br>n = number of pairs<br>d.o.f. = n − 1','<b>Same</b> people or items measured <b>twice</b>'),
 (eq('"VI.  " F = {"larger " S^{2}//"smaller " S^{2}}'),'S² as in III, with n − 1<br>d.o.f. = (top n − 1, bottom n − 1)','<b>Two variances</b>, normal populations'),
 (eq('"VII.  " χ^{2} = Σ{(o-e)^{2}//e}'),'o = observed, e = expected count<br>d.o.f. = classes − 1','<b>Counts</b> against a ratio, every e ≥ 5'),
 (eq('e(x) = N × {e^{-λ} λ^{x}//x!}')+eq('λ = {Σfx//Σf}'),'N = Σf = total count, λ = mean<br>d.o.f. = classes − 2, or classes − 1 if λ is given','<b>Counts</b> against a <b>Poisson</b> distribution, then VII'),
 (eq('Σ(x-xb)^{2} = Σx^{2} - {(Σx)^{2}//n}'),'n = how many values','Shortcut when x̄ is not a whole number'),w=(41,32))
formulas+='<h3>Table values used in this unit</h3>'+tab(('t, by d.o.f.',*map(str,dfs)),*[(nm,*[TC(a,d) for d in dfs]) for nm,a in (('One-tailed 5%',.05),('One-tailed 1%',.01),('Two-tailed 5%',.025),('Two-tailed 1%',.005))]).replace('class="w"','class="w" style="font-size:9.6pt"')
formulas+=tab(('χ² at 5%, by d.o.f.',*map(str,cl)),('Table value',*[f'{X2.ppf(.95,d):.3f}' for d in cl]))+tab(('F at 5%, (top, bottom) d.o.f.',*[f'({a}, {b})' for a,b in Fs]),('Table value',*[f'{FD.ppf(.95,a,b):.2f}' for a,b in Fs]))

# ---------- solution writers: each returns the steps as a list, so the exam part can put marks on them ----------
J=''.join
st=lambda k,name,body:f'<p{"" if k==2 else " class=keep"}><b>{k}. {name}:</b> {body}</p>'
NOLEVEL={'I2','III1','III4','IV4','IV5','IV6'}
def level(k):
    a=[pc(x[0]) for x in Q[k]['res']]; s=a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
    return f'at {s}'+(' (no level is given)' if k in NOLEVEL else '')
def hyp(a,b,tail): return st(1,'Hypotheses',f'H₀: {a} = {b}, &nbsp;&nbsp;H₁: {a} {MU[tail]} {b} &nbsp;({TAIL[tail]})')
def compare(k,sym,show=None):
    """Boxed statistic, one line for each level, and the picture. show: which critical values to draw (default: all)."""
    q=Q[k]; t,tail=q['stat'],q['tail']; dp=3 if min(abs(abs(t)-c) for _,c,_ in q['res'])<.01 else 2; rows=''
    for a,c,rej in q['res']:
        cs=crit(c,sym)
        if tail=='two': r=f'|{sym}| = {n(abs(t),dp)} {"&gt;" if rej else "&lt;"} {cs}, so {n(t,dp)} is {"outside" if rej else "inside"} −{cs} to {cs}.'
        elif tail=='left': r=f'{sym} = {n(t,dp)} {"&lt;" if rej else "&gt;"} −{cs}.'
        else: r=f'{sym} = {n(t,dp)} {"&gt;" if rej else "&lt;"} {cs}.'
        rows+=f'<p>At {pc(a)}: {r} <b>{"Reject" if rej else "Accept"}&nbsp;H₀.</b></p>'
    cuts=show or sorted(c for _,c,_ in q['res']); lv={c:pc(a) for a,c,_ in q['res']}
    cap='Shaded = reject H₀' if len(cuts)==1 else f'Light: reject at {lv[cuts[0]]}. Dark: also at {lv[cuts[1]]}.'
    return side(st(4,'Compare',fin(f'{sym} = {n(t,dp)}'))+rows,curve(tail,cuts,t,sym,q.get('df'),cap,dp=dp),1.6)
def spread(name,x,sub=''):
    """Mean and sum of squares: by deviations if the mean is whole, else by the shortcut."""
    N=len(x); mean=sum(x)/N; s=sum((v-mean)**2 for v in x); xb='xb'+(f'_{{{sub}}}' if sub else ''); lead=f'{name}: ' if name else ''
    head=m(f'{xb} = {f(sum(x))}/{N} = {f(mean)}')
    if abs(mean-round(mean))<1e-9:
        return f'<p>{lead}{head}, &nbsp;{m(f"Σ(x-{xb})^{{2}} = ({f(x[0])}-{f(mean)})^{{2}} + … = "+" + ".join(f((v-mean)**2) for v in x)+f" = {f(s)}")}</p>'
    s2=sum(v*v for v in x)
    return f'<p>{lead}{head}, &nbsp;{m(f"Σx^{{2}} = {f(s2)}")}, &nbsp;{m(f"Σ(x-{xb})^{{2}} = {f(s2)} - {f(sum(x))}^{{2}}/{N} = {f(s,2)}")}</p>'
dp=lambda k:3 if min(abs(abs(Q[k]['stat'])-c) for _,c,_ in Q[k]['res'])<.01 else 2
def S_z1(k,show=None):
    q=Q[k]; return [hyp('μ',f(q['m0']),q['tail']),st(2,'Test',f'one mean, n = {q["n"]}, which is 30 or more: z-test {level(k)}.'),
     st(3,'Calculate',f'x̄ = {f(q["xb"])} (sample), μ₀ = {f(q["m0"])} (claim), S.D. = {f(q["sd"])}, n = {q["n"]}.')+eq(f"z = {{xb - μ_{{0}}//σ/√{{n}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['sd'])}/√{{{q['n']}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}"),compare(k,'z',show)]
def S_z2(k,a='μ₁ − μ₂'):
    q=Q[k]; v1,v2=q['s1']**2/q['n1'],q['s2']**2/q['n2']
    return [hyp(a,'0',q['tail']),st(2,'Test',f'two means, n₁ = {q["n1"]} and n₂ = {q["n2"]}, both 30 or more: z-test {level(k)}.'),
     st(3,'Calculate','the standard error first, then z.')+eq(f"√{{{{σ_{{1}}^{{2}}//n_{{1}}}} + {{σ_{{2}}^{{2}}//n_{{2}}}}}} = √{{{{{f(q['s1'])}^{{2}}//{q['n1']}}} + {{{f(q['s2'])}^{{2}}//{q['n2']}}}}} = √{{{f(v1)} + {f(v2)}}} = {f(q['se'])}")
     +eq(f"z = {{{f(q['x1'])} - {f(q['x2'])}//{f(q['se'])}}} = {{{f(q['x1']-q['x2'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}"),compare(k,'z')]
def S_t1(k):
    q=Q[k]; N=q['n']; h=[hyp('μ',f(q['m0']),q['tail']),st(2,'Test',f'one mean, n = {N}, which is below 30: t-test {level(k)}, d.o.f. = {N} − 1 = {q["df"]}.')]
    if 'x' in q: c=st(3,'Calculate','raw values are given, so find x̄ and S first.')+spread('',q['x'])+eq(f"S = √{{{{{f(q['ss'])}//{N} - 1}}}} = {f(q['S'])} \"     \" t = {{xb - μ_{{0}}//S/√{{n}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['S'])}/√{{{N}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['S']/sqrt(N))}}} = {n(q['stat'],dp(k))}")
    else: c=st(3,'Calculate',f'the S.D. is given, so use √(n − 1) = √{N-1}.')+eq(f"t = {{xb - μ_{{0}}//s/√{{n-1}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['s'])}/√{{{N-1}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}")
    return h+[c,compare(k,'t')]
def S_t2(k,A,B,a='μ₁ − μ₂'):
    q=Q[k]; n1,n2=q['n1'],q['n2']
    return [hyp(a,'0',q['tail']),st(2,'Test',f'two separate small groups: t-test {level(k)}, d.o.f. = {n1} + {n2} − 2 = {q["df"]}.'),
     st(3,'Calculate','the mean and the sum of squares of each group, then the shared S, then t.')+spread(A,q['a'],'1')+spread(B,q['b'],'2'),
     eq(f"S = √{{{{{f(q['ss1'],2)} + {f(q['ss2'],2)}//{n1} + {n2} - 2}}}} = √{{{f((q['ss1']+q['ss2'])/q['df'])}}} = {f(q['S'])}"),
     eq(f"t = {{xb_{{1}} - xb_{{2}}//S√{{{{1//n_{{1}}}} + {{1//n_{{2}}}}}}}} = {{{f(q['m1'])} - {f(q['m2'])}//{f(q['S'])}√{{{{1//{n1}}} + {{1//{n2}}}}}}} = {{{f(q['m1']-q['m2'])}//{f(q['se'],4)}}} = {n(q['stat'],dp(k))}"),compare(k,'t')]
def S_pair(k,order,what):
    q=Q[k]; N=q['n']; db=q['sum']/N
    return [hyp('μ<sub>d</sub>','0',q['tail']),st(2,'Test',f'{what}: paired t-test {level(k)}, d.o.f. = {N} − 1 = {q["df"]}.'),
     st(3,'Calculate',f'd = {order} for each pair.')+data(('d',neg(' '.join(f(v) for v in q['d']))))+f"<p>{m('Σd = '+f(q['sum']))}, &nbsp;{m('Σd^{2} = '+f(q['sum2']))}, &nbsp;{m(f'db = {f(q['sum'])}/{N} = {f(db)}')}</p>",
     eq(f"S_{{d}} = √{{{{1//n-1}}(Σd^{{2}} - {{(Σd)^{{2}}//n}})}} = √{{{{1//{N-1}}}({f(q['sum2'])} - {{{par(q['sum'])}^{{2}}//{N}}})}} = {f(q['S'])}")+eq(f"t = {{db//S_{{d}}/√{{n}}}} = {{{f(db)}//{f(q['S'])}/√{{{N}}}}} = {{{f(db)}//{f(q['S']/sqrt(N))}}} = {n(q['stat'],dp(k))}"),compare(k,'t')]
def S_F(k,a='σ₁² = σ₂²'):
    q=Q[k]; top,bot=q['top'],q['bot']; rej=q['rej']
    return [st(1,'Hypotheses','H₀: σ₁² = σ₂², &nbsp;&nbsp;H₁: σ₁² ≠ σ₂²'),st(2,'Test','two variances: F-test at 5% (no level is given).' if k!='X4F' else 'two variances: F-test at 5%.'),
     st(3,'Calculate','the mean and the sum of squares of each group, then each variance.')+spread(f'{q["na"]} (1)',q['a'],'1')+spread(f'{q["nb"]} (2)',q['b'],'2'),
     eq(f"S_{{1}}^{{2}} = {{{f(q['ss1'],2)}//{q['n1']} - 1}} = {f(q['v1'],2)} \"      \" S_{{2}}^{{2}} = {{{f(q['ss2'],2)}//{q['n2']} - 1}} = {f(q['v2'],2)}"),
     f'<p class="keep">{top[0]} has the larger variance, so it goes on top. &nbsp;d.o.f. = ({top[1]} − 1, {bot[1]} − 1) = ({top[1]-1}, {bot[1]-1}).</p>'+eq(f"F = {{{f(top[2],2)}//{f(bot[2],2)}}} = {n(q['stat'])}"),
     side(st(4,'Compare',fin(f'F = {n(q["stat"])}'))+f'<p>At 5%: F = {n(q["stat"])} {"&gt;" if rej else "&lt;"} {q["crit"]:.2f}. <b>{"Reject" if rej else "Accept"}&nbsp;H₀.</b></p>',skew('F',q['crit'],q['stat'],'Shaded = reject H₀'),1.6)]
def S_chi(k,h0,h1,head,parts=None,poi=False,given5=False):
    """parts: the ratio as printed, to show how each expected count is found."""
    q=Q[k]; N=sum(q['o']); rej=q['rej']; fit=poi and not q['given']; lv='at 5%' if given5 else 'at 5% (no level is given)'
    out=[st(1,'Hypotheses',f'H₀: {h0} &nbsp;&nbsp;H₁: {h1}'),st(2,'Test',f'counts against a {"Poisson distribution" if poi else "ratio"}: χ² test {lv}.')]
    if poi:
        lam=q['lam']; raw=q['raw']; L=len(raw)
        out.append(st(3,'Calculate',f'λ = {f(lam)} is given, and N = Σf = {N}.') if q['given'] else st(3,'Calculate',f'λ first. N = Σf = {N} and Σfx = {q["fx"]}.')+eq(f"λ = {{Σfx//Σf}} = {{{q['fx']}//{N}}} = {f(lam)}"))
        out.append('<p class="keep">Now the expected counts. Start with x = 0, then multiply by λ/(x + 1) each time. The last class takes what is left, so that the total is '+str(N)+'.</p>'+eq(f"e(0) = {N} × e^{{-{f(lam)}}} = {f(raw[0],1)} \"     \" e(1) = {f(raw[0],1)} × {{{f(lam)}//1}} = {f(raw[1],1)} \"     \" e(2) = {f(raw[1],1)} × {{{f(lam)}//2}} = {f(raw[2],1)}")
          +data(('x',' '.join(map(str,range(L-1)))+f' {L-1}&nbsp;or&nbsp;more'),('e(x)',' '.join(f(v,1) for v in raw))))
        out.append(f'<p class="keep"><b>Join small classes:</b> the last ones have e &lt; 5, so join them into “{q["labels"][-1]}”, in o as well.</p>')
        es=[f(v,1) for v in q['e']]
    else:
        P,tot=parts; assert all(abs(N*a/tot-b)<1e-9 for a,b in zip(P,q['e']))
        out.append(st(3,'Calculate',f'the total is N = {N}. '+(f'The parts of the ratio add up to {f(tot)}.' if tot!=1 else 'The proportions add up to 1.')))
        es=[f'{N} × {f(a)}'+(f'/{f(tot)}' if tot!=1 else '')+f' = {f(b)}' for a,b in zip(P,q['e'])]
    rows=J(f'<tr><td>{a}</td><td>{b}</td><td>{e}</td><td>{neg(f(b-c,2))}</td><td>{d:.3f}</td></tr>' for a,b,e,c,d in zip(q['labels'],q['o'],es,q['e'],q['c']))
    out.append(side(f'<table class="c"><tr><th>{head}</th><th>o</th><th>e</th><th>o − e</th><th>(o − e)² / e</th></tr>{rows}<tr class="tot"><td>Total</td><td>{N}</td><td></td><td></td><td>χ² = {q["stat"]:.2f}</td></tr></table>',skew('χ²',q['crit'],q['stat'],'Shaded = reject H₀'),1.6))
    out.append(st(4,'Compare',fin(f'χ² = {q["stat"]:.2f}')+f' &nbsp;d.o.f. = {len(q["o"])} classes − {2 if fit else 1} = {q["df"]}{", because λ came from the data" if fit else ""}.')+f'<p>At 5%: χ² = {q["stat"]:.2f} {"&gt;" if rej else "&lt;"} {q["crit"]:.3f}. <b>{"Reject" if rej else "Accept"}&nbsp;H₀.</b></p>')
    return out
def long(s): return s.replace('<section class="q">','<section class="q sol">',1)   # may continue on the next page
def ask(no,q,tests,how,steps,ans,star=0,note=''): return long(item(no,q,think(tests,how)+J(steps),ans,star,note))

# ---------- Part 2 ----------
sec=lambda t,page,clue:f'<h3>{t} <span class="src">(sheet, page{"s" if "and" in page else ""} {page})</span></h3><p class="keep"><b>How to recognise it:</b> {clue}</p>'
sol='<h2 class="new">Part 2. Question bank, solved</h2>'+p('The questions keep the wording and the numbers of your sheet. Only spelling slips are corrected. <b>The grey box is for understanding. In the exam, write what comes below it.</b> The sheet gives no marks, so ask your teacher how much each question carries.')

sol+=sec('Section I. z-test, one mean','1','one group, 30 or more values, compared with one claimed mean.')
sol+=ask('I.1','The length of life X of certain computers is approximately normally distributed with mean 800 hours and S.D. 40 hours. If a random sample of 30 computers has an average life of 788 hours, test the null hypothesis that μ = 800 hours at (a) 5% (b) 1% (c) 10% (d) 15% level of significance.',
 'whether you know what the level of significance changes.','the level changes only the table value, so calculate z <b>once</b> and compare it four times. “μ = 800” names no direction, so the test is two-tailed. A higher level means you accept more risk of a Type I error, so the accepted range gets narrower: ±2.58 at 1%, but only ±1.44 at 15%.',
 S_z1('I1',[1.44,1.96]),'at 5%, 1% and 10% the mean life can be taken as 800 hours. At 15% it cannot.',1,'At 10% it is very close: 1.643 against 1.645. That is why z needs three decimals here.')
sol+=ask('I.2','Mice with an average lifespan of 32 months will live up to 40 months when fed by a certain nutritious food. If 64 mice fed on this diet have an average lifespan of 38 months and standard deviation of 5.8 months, is there any reason to believe that average lifespan is less than 40 months?',
 'whether you can pick the claimed mean when the question gives extra numbers.','there are three averages. 32 months is for mice <b>without</b> the food, so it is not used. The claim about the food is 40, and the sample gave 38. “Less than 40” is one direction, so the test is left-tailed.',
 S_z1('I2'),'yes, there is reason to believe that the average lifespan is less than 40 months.',1)
sol+=ask('I.3','A machine runs on an average of 125 hours/year. A random sample of 49 machines has an annual average use of 126.9 hours with standard deviation 8.4 hours. Does this suggest to believe that machines are used on the average more than 125 hours annually at 0.05 level of significance?',
 'whether you see that “the sample is higher” is not proof.','126.9 is above 125, but another sample of 49 machines would give a slightly different average. The usual luck here is 8.4/√49 = 1.2 hours. The gap is 1.9 hours. Is that far enough? “More than” makes it right-tailed.',
 S_z1('I3'),'no, there is not enough evidence that the machines are used more than 125 hours a year.',1)
sol+=ask('I.4','A company claims that the mean thermal efficiency of diesel engines produced by them is 32.3%. To test this claim, a random sample of 40 engines were examined which showed the mean thermal efficiency of 31.4% and S.D. of 1.6%. Can the claim be accepted or not, at 0.01 L.O.S.?',
 'choosing two-tailed when no direction is named, and handling a negative z.','“can the claim be accepted” only asks if the mean is 32.3 or not. Too high or too low would both disprove it. The % signs are just the unit of efficiency, so use 31.4, 32.3 and 1.6 as they are.',
 S_z1('I4'),'no, the claim of 32.3% cannot be accepted at the 1% level.')
sol+=ask('I.5','It has previously been recorded that the average depth of ocean at a particular region is 67.4 fathoms. Is there reason to believe this at 0.01 L.O.S. if the readings at 40 random locations in that particular region showed a mean of 69.3 with S.D. of 5.4 fathoms?',
 'using the level the question gives, not the usual 5%.','“believe this” means: is the mean still 67.4? No direction, so two-tailed. z comes out as 2.23. At 5% (1.96) that would be rejected, but the question says 0.01, so the table value is 2.58.',
 S_z1('I5'),'yes, at the 1% level there is reason to believe that the average depth is 67.4 fathoms.')
sol+=ask('I.6','A company producing computers states that the mean lifetime of its computers is 1600 hours. Test this claim at 0.01 L.O.S. against the A.H.: μ &lt; 1600 hours if 100 computers produced by this company have mean lifetime of 1570 hours with S.D. of 120 hours.',
 'reading the short forms.','<b>A.H.</b> means alternative hypothesis, so H₁ is already given: μ &lt; 1600. That is left-tailed. The one-tailed value at 1% is 2.33, not 2.58. Put the minus sign on it yourself.',
 S_z1('I6'),'the claim is rejected. The mean lifetime is less than 1600 hours.')
sol+=ask('I.7','A manufacturer of tyres guarantees that the average lifetime of its tyres is more than 28000 miles. If 40 tyres of this company tested yield a mean lifetime of 27463 miles with S.D. of 1348 miles, can the guarantee be accepted at 0.01 L.O.S.?',
 'turning a guarantee into the correct H₁.','the words “more than” are in the question, but look at what would <b>break</b> the guarantee: a mean that is too <b>low</b>. The sample mean, 27463, is below 28000. So test if it is far enough below: H₁ is μ &lt; 28000.',
 S_z1('I7'),'no, the guarantee cannot be accepted at the 1% level.')

sol+=sec('Section II. z-test, two means','2','two separate groups, each with 30 or more values, compared with each other.')
sol+=ask('II.1','In a random sample of 100 tube lights produced by company A, the mean lifetime (mlt) of tube light is 1190 hours with standard deviation of 90 hours. Also in a random sample of 75 tube lights from company B the mean lifetime is 1230 hours with standard deviation of 120 hours. Is there a difference between the mean lifetimes of the two brands of tube lights at a significance level of (a) 0.05 (b) 0.01?',
 'the two-mean formula, and explaining two different decisions.','nobody claims a number of hours here. The claim is “no difference”, so H₀ is μ₁ − μ₂ = 0. “Is there a difference” names no direction, so two-tailed. The result is far enough out for 5% but not for the stricter 1%. Both answers are correct for their level.',
 S_z2('II1'),'at 5% there is a difference between the two brands. At 1% the difference is not significant.',1)
sol+='<section class="q sol"><p class="ask"><span class="no">II.2</span> To test the effects of a new pesticide on rice production, a farm land was divided into 60 units of equal areas, all portions having identical qualities as to soil, exposure to sunlight etc. The new pesticide is applied to 30 units while old pesticide to the remaining 30. Is there reason to believe that the new pesticide is better than the old pesticide if the mean number of kgs of rice harvested/units using new pesticide (N.P.) is 496.31 with S.D. of 17.18 kgs? Test at a level of significance (a) 0.05 (b) 0.01.</p>'+think('a right-tailed test for two means, because of the word “better”.','the formula needs a mean and an S.D. for <b>both</b> pesticides. The sheet gives them only for the new one.')+p('<b>This question cannot be solved as printed.</b> The mean and the S.D. for the old pesticide, x̄₂ and σ₂, are missing. Ask your teacher for them.','<b>What can be written now:</b> H₀: μ₁ − μ₂ = 0, H₁: μ₁ − μ₂ &gt; 0 (right-tailed), z-test, n₁ = n₂ = 30, critical values 1.645 (5%) and 2.33 (1%). Then put the two missing numbers into:')+eq('z = {496.31 - xb_{2}//√{{17.18^{2}//30} + {σ_{2}^{2}//30}}}')+p('Question II.2G below is the same kind of question with all its numbers.')+'</section>'
sol+=ask('II.2G','<span class="src">(From your 23 Dec study guide, page 30. Not in the sheet.)</span> A new fertilizer was applied to 30 squares of land and the old one to another 30. The new one gave a mean of 18.2 sacks per square with S.D. 0.63. The old one gave 17.8 with S.D. 0.54. At the 0.01 level, test the hypothesis that the new fertilizer is better than the old one.',
 'the same as II.2, with every number given.','“better” means a larger harvest, so take the new fertilizer as group 1. Then a positive z supports the claim, and the test is right-tailed. The gap of 0.4 sacks looks small, but the S.D.s are small too.',
 S_z2('II2G'),'yes, at the 1% level the new fertilizer is better than the old one.')
sol+=ask('II.3','A random sample of 40 ‘geysers’ produced by company A have a mean lifetime (mlt) of 647 hours of continuous use with a S.D. of 27 hours, while a sample of 40 produced by another company B have mlt of 638 hours with S.D. 31 hours. Does this substantiate the claim of company A that their ‘geysers’ are superior to those produced by company B at (a) 0.05 (b) 0.01 L.O.S.?',
 'testing a claim of “superior”.','substantiate means support with evidence. Company A says its geysers last <b>longer</b>, so H₁ is μ₁ − μ₂ &gt; 0 with A as group 1. A’s mean is 9 hours higher. The test asks if 9 hours is more than luck could give.',
 S_z2('II3'),'no, the claim that company A’s geysers are superior is not supported at either level.',1)
sol+=ask('II.4','Test the N.H.: μ<sub>A</sub> − μ<sub>B</sub> = 0 against the A.H.: μ<sub>A</sub> − μ<sub>B</sub> ≠ 0 at 0.01 L.O.S. for the following data.<table class="d"><tr><th></th><th>Sample size</th><th>Mean (kgs)</th><th>S.D. (kgs)</th></tr><tr><th>Type A</th><td>40</td><td>247.3</td><td>15.2</td></tr><tr><th>Type B</th><td>30</td><td>254.1</td><td>18.7</td></tr></table>',
 'the formula alone, because both hypotheses are given.','<b>N.H.</b> is H₀ and <b>A.H.</b> is H₁. The ≠ sign makes it two-tailed. A − B is negative here, and that is fine: only the distance from 0 matters.',
 S_z2('II4','μ<sub>A</sub> − μ<sub>B</sub>'),'there is no significant difference between type A and type B at the 1% level.',0,'The sheet heads the third column “Mts (kgs)”. It is read here as the mean.')
sol+=ask('II.5','If a random sample data show that 42 men earn on the average x̄₁ = 744.85 with S.D. s₁ = 397.7 while 32 women earn on the average x̄₂ = 516.78 with S.D. s₂ = 162.523, test at 0.05 level of significance whether the average income for men and women is same or not.',
 'careful calculation with awkward numbers.','“same or not” is two-tailed. Work out each part under the root separately. The men’s incomes vary much more, so their part is the larger one.',
 S_z2('II5'),'no, the average incomes of men and women are not the same.')

sol+=sec('Section III. t-test, one mean','3','one group with fewer than 30 values, compared with one claimed mean.')
sol+=ask('III.1','An ambulance service company claims that on an average it takes 20 minutes between a call for an ambulance and the patient’s arrival at the hospital. If in 6 calls the time taken (between a call and arrival at hospital) are 27, 18, 26, 15, 20 and 32, can the company’s claim be accepted?',
 'starting from raw values.','nothing is worked out for you, so first find the mean and S from the 6 times. Because S uses n − 1, divide it by √n. The mean is 23, which is 3 minutes above the claim, but the times jump between 15 and 32. With so much variation, 3 minutes may mean nothing.',
 S_t1('III1'),'yes, the company’s claim of 20 minutes can be accepted.',1)
sol+=ask('III.2','Mean lifetime of computers manufactured by a company is 1120 hours with standard deviation of 125 hours. (a) Test the hypothesis that mean lifetime of computers has not changed if a sample of 8 computers has a mean life time of 1070 hours. (b) Is there decrease in mlt? Use (i) 5% (ii) 1% L.O.S.',
 'how H₁ changes the test when the data stay the same.','(a) “has not changed” is two-tailed. (b) “decrease” is left-tailed. t is the same in both parts. Only the table value changes. The S.D. is given, so use s/√(n − 1).',
 ['<p class="keep"><b>(a) Has it changed?</b></p>']+S_t1('III2a')+['<p class="keep"><b>(b) Has it decreased?</b> The value of t is the same.</p>',hyp('μ','1120','left'),compare('III2b','t')],'(a) the mean lifetime has not changed. (b) There is no decrease. Both hold at 5% and at 1%.',0,f'125 is the S.D. of all the computers, so dividing by √8 is also reasonable. It gives t = {n(-50/(125/sqrt(8)))}, and every decision stays the same.')
sol+=ask('III.3','An auditor claims that he takes on an average 10.5 days to file income tax returns (I.T. returns). Can this claim be accepted if a random sample shows that he took 13, 19, 15, 10, 12, 11, 14, 18 days to file I.T. returns? Use (a) 0.01 (b) 0.05 L.O.S.',
 'raw values again, now with two levels that disagree.','find the mean and S from the 8 values, as in III.1. The mean is 14 days, 3.5 more than claimed. That is enough to reject at 5%, but the 1% level asks for stronger evidence.',
 S_t1('III3'),'(a) at 1% the claim is accepted. (b) At 5% it is rejected.')
sol+=ask('III.4','If 5 pieces of certain ribbon selected at random have mean breaking strength of 169.5 pounds with S.D. of 5.7, do they conform to the specification mean breaking strength of 180 pounds?',
 'choosing the formula when only the S.D. is given.','“conform to the specification” asks if the mean is 180 or not, so two-tailed. There are no raw values, so use s/√(n − 1) with n − 1 = 4. The table value is large, 2.776, because the sample is tiny.',
 S_t1('III4'),'no, the ribbons do not conform to the specification of 180 pounds.',1)
sol+=ask('III.5','In a random sample of 10 bolts produced by a machine the mean length of bolt is 0.53 mm and S.D. 0.03 mm. Can we claim from this that the machine is in proper working order if in the past it produced bolts of length 0.50 mm? Use (a) 0.05 (b) 0.01 L.O.S.',
 'translating “proper working order” into a hypothesis.','the machine works properly if the mean is still 0.50. Bolts that are too long or too short are both faults, so two-tailed. 0.03 appears twice, as the S.D. and as the gap 0.53 − 0.50. They are different things.',
 S_t1('III5'),'(a) at 5% the machine is not in proper working order. (b) At 1% it can be accepted as working properly.')

sol+=sec('Section IV. t-test, two means','4 and 5','two different groups, each with fewer than 30 values. The groups may have different sizes.')
sol+=ask('IV.1','In a mathematics examination 9 students of class A and 6 students of class B obtained the following marks. Test at 1% L.O.S. whether the performance in mathematics is same or not for the two classes A and B. Assume that the samples are drawn from normal populations having same variance.'+data(('A','44 71 63 59 68 46 69 54 48'),('B','52 70 41 62 36 50')),
 'recognising two separate groups.','different students are in each class, and there are 9 and 6 of them, so they cannot be pairs. “Having same variance” is the condition that lets you use one shared S. “Same or not” is two-tailed.',
 S_t2('IV1','Class A','Class B'),'the performance of the two classes can be taken as the same at the 1% level.',1)
sol+=ask('IV.2','Out of random sample of 9 mice, suffering with a disease, 5 mice were treated with a new serum while the remaining were not treated. From the time commencement of experiment, the following are the survival times:'+data(('Treatment','2.1 5.3 1.4 4.6 0.9'),('No treatment','1.9 0.5 2.8 3.1'))+'Test whether the serum treatment is effective in curing the disease at 5% L.O.S., assuming that the two distributions are normally distributed with equal variances.',
 'turning “effective” into H₁.','if the serum works, treated mice live <b>longer</b>. So take the treated mice as group 1 and use H₁: μ₁ − μ₂ &gt; 0. The means are not whole numbers here, so use the shortcut Σx² − (Σx)²/n.',
 S_t2('IV2','Treatment','No treatment'),'no, the serum is not shown to be effective.',1)
sol+=ask('IV.3','Random samples of specimens of coal from two mines A and B are drawn and their heat producing capacity (in millions of calories/ton) were measured yielding the following results:'+data(('Mine A','8350 8070 8340 8130 8260'),('Mine B','7900 8140 7920 7840 7890 7950'))+'Is there significant difference between the means of these two samples at 1% L.O.S.?',
 'the same method with large numbers.','do not square 8350. The means are whole numbers, 8230 and 7940, so use the small differences: 8350 − 8230 = 120, and so on. “Significant difference” is two-tailed.',
 S_t2('IV3','Mine A','Mine B'),'yes, the means of the two mines differ significantly at the 1% level.')
sol+=ask('IV.4','To determine whether vegetarian and non-vegetarian diets effects significantly on increase in weight a study was conducted yielding the following data of gain in weight.'+data(('Veg','34 24 14 32 25 32 30 24 30 31 35 25'),('Non-veg','22 10 47 31 44 34 22 40 30 32 35 18 21 35 29'))+'Can we claim that the two diets differ pertaining to weight gain, assuming that samples are drawn from normal populations with same variance?',
 'careful work with longer lists.','count the values first: 12 and 15. “Differ” is two-tailed. The means are 28 and 30. The non-vegetarian gains are much more spread out, from 10 to 47, so a gap of 2 is unlikely to be significant.',
 S_t2('IV4','Veg','Non-veg'),'no, we cannot claim that the two diets differ in weight gain.')
sol+=ask('IV.5','A group of 10 rats fed on a diet A and another group of 8 rats fed on a different diet B recorded the following increase in weights.'+data(('Diet A','5 6 8 1 12 4 3 9 6 10'),('Diet B','2 3 6 8 10 1 2 8'))+'Does it show the superiority of diet A over that of B?',
 'a one-tailed test with two groups.','“superiority of A over B” has a direction: A gives <b>more</b> weight. So H₁ is μ₁ − μ₂ &gt; 0, and the 5% value is read one-tailed.',
 S_t2('IV5','Diet A','Diet B'),'no, the data do not show that diet A is superior to diet B.')
sol+=ask('IV.6','A group of 5 patients treated with medicine “A” weigh 42, 39, 48, 60, and 41 kgs. A second group of 7 patients from the same hospital treated with medicine “B” weigh 38, 42, 56, 64, 68, 69 and 62 kgs. Do you agree with the claim that the medicine “B” increases the weight significantly?',
 'choosing which group comes first.','the claim is that <b>B</b> is higher. Take B as group 1, so that a positive t supports the claim and the test is right-tailed. “From the same hospital” does not make them pairs. They are different patients.',
 S_t2('IV6','Medicine B','Medicine A'),'no, the claim that medicine B increases the weight significantly is not supported.')

sol+=sec('Section V. Paired t-test','6','the same people or items are measured twice, for example before and after.')
sol+=ask('V.1','Use paired sample test at 0.05 L.O.S. to test from the following data whether the differences of means of the weights obtained by two different scales (weighing machines) is significant.'+data(('Scale I','11.23 14.36 8.33 10.50 23.42 9.15 13.47 6.47 12.40 19.38'),('Scale II','11.27 14.41 8.35 10.52 23.41 9.17 13.52 6.46 12.45 19.35')),
 'why pairing is needed.','ten items are each weighed on both scales. The items differ a lot, from 6 to 23, but the two readings of one item differ by at most 0.05. Only the differences tell you about the scales. No direction is named, so two-tailed.',
 S_pair('V1','I − II','the same 10 items on two scales'),'no, the difference between the two scales is not significant.')
sol+=ask('V.2','The average weekly losses of man-hours due to strikes in an institute before and after a disciplinary program was implemented are as follows. Is there reason to believe that the disciplinary program is effective at 5% L.O.S.?'+data(('Before','45 73 46 124 33 57 83 34 26 17'),('After','36 60 44 119 35 51 77 29 24 11')),
 'deciding what “effective” means here.','these are <b>losses</b>, so the program works if the numbers go <b>down</b>. Take d = before − after. Then a positive d is an improvement, and the test is right-tailed. One value got worse (33 to 35), so its d is −2. Keep the sign.',
 S_pair('V2','before − after','the losses come in 10 pairs, before and after'),'yes, there is reason to believe that the program is effective.',1)
sol+=ask('V.3','The pulsality index (P.I.) of 11 patients before and after contracting a disease are given below. Test at 0.05 L.O.S. whether there is a significant increase of the mean of P.I. values.'+data(('Before','0.4 0.45 0.44 0.54 0.48 0.62 0.48 0.60 0.45 0.46 0.35'),('After','0.5 0.60 0.57 0.65 0.63 0.78 0.63 0.80 0.69 0.62 0.68')),
 'the order of subtraction.','“increase” means after is larger than before, so take d = after − before and use a right-tailed test. Every one of the 11 patients went up, so expect a large t.',
 S_pair('V3','after − before','the same 11 patients, before and after'),'yes, there is a significant increase in the mean P.I.')
sol+=ask('V.4','The blood pressure (B.P.) of 5 women before and after intake of a certain drug are given below. Test at 1% L.O.S. whether there is significant change in B.P.'+data(('Before','110 120 125 132 125'),('After','120 118 125 136 121')),
 'a two-tailed test with pairs.','“change” can be up or down, so two-tailed. The differences are 10, −2, 0, 4 and −4. They go both ways, so there is no clear pattern. A difference of 0 still counts as one of the 5 pairs.',
 S_pair('V4','after − before','the same 5 women, before and after'),'no, there is no significant change in B.P. at the 1% level.',1)
sol+=ask('V.5','Marks obtained in mathematics by 11 students before and after intensive coaching are given below. Test at 5% L.O.S. whether the intensive coaching is useful.'+data(('Before','24 17 18 20 19 23 16 18 21 20 19'),('After','24 20 22 20 17 24 20 20 18 19 22')),
 'the same method as V.3, with mixed differences.','“useful” means marks go up, so take d = after − before and use a right-tailed test. The average gain is 1 mark, but some students lost marks. The test decides if a gain of 1 is more than luck.',
 S_pair('V5','after − before','the same 11 students, before and after'),'no, the coaching is not shown to be useful.')

F25=FD.ppf(.975,7,8); assert Q['VI1']['stat']<F25 and Q['VI1']['rej']
r=Q['VI3t']; assert r['res'][0][2] and not Q['VI3']['rej']
sol+=sec('Section VI. F-test, two variances','7','the question asks about equal variances, or equal variability.')
sol+=ask('VI.1','The household net expenditure on health care in south and north India, in two samples of households, expressed as percentage of total income is shown in the following table:'+data(('South','15 8 3.8 6.4 27.4 19 35.3 13.6'),('North','18.8 23.1 10.3 8 18 10.2 15.2 19 20.2'))+'Test the equality of variances of household’s net expenditure on health care in south and north India.',
 'comparing spread, not averages.','look at the data first. The south goes from 3.8 to 35.3, the north only from 8 to 23.1. So expect the south to have the larger variance. The test asks if it is <b>significantly</b> larger. The percentages here are ordinary measurements, not counts, so this is not a χ² question.',
 S_F('VI1'),'the variances of the expenditure in south and north India are not equal.',1,f'<b>Check this with your teacher.</b> Your sheet uses the 5% table, F = {Q["VI1"]["crit"]:.2f}. Some books use the 2.5% table when H₁ is ≠. The value there is {F25:.2f}, and H₀ would be accepted.')
sol+=ask('VI.2','Can we conclude that the two population variances are equal for the following data of post graduates passed out from a state and private university?'+data(('State','8350 8260 8130 8340 8070'),('Private','7890 8140 7900 7950 7840 7920')),
 'the F-test with large numbers.','the means are 8230 and 7940, so work with small differences such as 8350 − 8230 = 120. Find both variances before you decide which goes on top.',
 S_F('VI2'),'yes, the two population variances can be taken as equal.')
sol+=ask('VI.3','Is there reason to believe that the life expected in south and north India is same or not from the following data?'+data(('South','34 39.2 46.1 48.7 49.4 45.9 55.3 42.7 43.7'),('North','49.7 55.4 57 54.2 50.4 44.2 53.4 57.5 61.9 56.6 58.2')),
 'the F-test, but the wording is unclear.','“life expected is same” sounds like a question about <b>means</b>, but it is printed in the F-test section. So the F-test is done first. The means are compared after it, in case your teacher wants that.',
 S_F('VI3'),'the variances of life expected in south and north India can be taken as equal.',0,
 '<b>If the means are wanted:</b> the variances are equal, so the t-test for two means is allowed.'+eq(f"S = √{{{{{f(r['ss1'],2)} + {f(r['ss2'],2)}//9 + 11 - 2}}}} = {f(r['S'])} \"     \" t = {{{f(r['m1'])} - {f(r['m2'])}//{f(r['S'])}√{{{{1//9}} + {{1//11}}}}}} = {n(r['stat'])}")+f'|t| = {n(abs(r["stat"]))} &gt; {r["res"][0][1]:.3f} (two-tailed 5%, d.o.f. {r["df"]}), so reject H₀: the average life is not the same. It is higher in the north.')

sol+=sec('Section VII. χ² goodness of fit','8 and 9','you are given counts, and a ratio or a Poisson distribution to compare them with.')
H=lambda r:(f'the data follow {r}.','they do not.')
sol+=ask('VII.1','A sample analysis of examination results of 500 students was made. It was found that 220 students had failed, 170 had secured third class, 90 had secured second class and 20 had secured first class. Do these figures support the general examination result which is in the ratio 4:3:2:1 for the respective categories?',
 'the basic χ² method, from ratio to expected counts.','“respective” means the ratio is in the same order: failed 4, third class 3, second class 2, first class 1. If the ratio were true, how many of the 500 would fall in each class? Those are the expected counts.',
 S_chi('VII1',*H('4 : 3 : 2 : 1'),'Result',([4,3,2,1],10)),'no, the figures do not support the ratio 4 : 3 : 2 : 1.',1,'Look at the last column to see why: first class adds 18 out of 23.67. Only 20 students got it, when 50 were expected.')
sol+=ask('VII.2','In a Mendelian experiment on breeding, four types of plants are expected to occur in the proportion 9:3:3:1. The observed frequencies are 891 round and yellow, 316 wrinkled and yellow, 290 round and green, and 119 wrinkled and green. Find the Chi-square value and examine the correspondence between the theory and the experiment.',
 'finding the total yourself.','the total is not given, so add the counts: 891 + 316 + 290 + 119 = 1616. “Examine the correspondence” means: does the experiment agree with the theory?',
 S_chi('VII2',*H('9 : 3 : 3 : 1'),'Type',([9,3,3,1],16)),'χ² = 4.68. The experiment agrees with the theory.')
sol+=ask('VII.3','A machine is supposed to mix peanuts, hazelnuts, cashews and pecans in the ratio 5:2:2:1. A can containing 500 of these mixed nuts was found to have 269 peanuts, 112 hazelnuts, 74 cashews and 45 pecans. Can we conclude that the machine is mixing the nuts in the stated ratio?',
 'the same method as VII.1.','no single number looks terrible, so you cannot decide by eye. χ² adds up all the gaps and gives one number to compare with the table.',
 S_chi('VII3',*H('5 : 2 : 2 : 1'),'Nut',([5,2,2,1],10)),'no, the machine is not mixing the nuts in the stated ratio.')
sol+=ask('VII.4','It is believed that the proportion of people with A, B, O and AB blood types in a population are respectively 0.4, 0.2, 0.3 and 0.1. When 400 randomly picked people were examined, the number of persons with these types was observed to be 148, 96, 106 and 50 respectively. Test the hypothesis that these data bear out the stated belief.',
 'using proportions instead of a ratio.','0.4 + 0.2 + 0.3 + 0.1 = 1, so just multiply each proportion by 400. “Bear out” means support. Keep the order A, B, O, AB.',
 S_chi('VII4',*H('0.4 : 0.2 : 0.3 : 0.1'),'Type',([.4,.2,.3,.1],1)),'no, the data do not bear out the stated belief.')
sol+=ask('VII.5','Genetic theory states that children having one parent of blood type M and other blood type N will always be one of three types M, MN, N and that the proportions of these types will on average be 1 : 2 : 1. A report states that out of 300 children having one M parent and one N parent, 30% were found to be of type M, 45% of type MN and remainder of type N. Find the Chi-square value and examine the correspondence between the theory and the experiment.',
 'the percentage trap.','χ² needs <b>counts</b>. Change the percentages first: 30% of 300 = 90 and 45% of 300 = 135. The remainder is 25%, which is 75. If you put 30, 45 and 25 into the formula, the answer is 3 times too small.',
 S_chi('VII5',*H('1 : 2 : 1'),'Type',([1,2,1],4)),'χ² = 4.50. The report agrees with the theory.')
sol+=ask('VII.6','Among 64 off-springs of a certain cross between pigs, 34 were red, 10 were black and 20 were white. According to a genetic model, these numbers should be in proportions 9:3:4. Is the data consistent with the model at 5% level?',
 'the same method with three classes.','“consistent with the model” means that the gaps are small enough to be luck. There are three classes, so there are 2 degrees of freedom.',
 S_chi('VII6',*H('9 : 3 : 4'),'Colour',([9,3,4],16),given5=True),'yes, the data are consistent with the model.')
P=('the data follow a Poisson distribution.','they do not.')
sol+=ask('VII.7','In 1000 extensive sets of trials for an event of small probability, the frequency f<sub>o</sub> of the number x of seeds proved to be'+data(('x','0 1 2 3 4 5 6 7'),('f','304 366 210 80 28 9 2 1'))+'Fit a Poisson distribution to the data and test the goodness of fit.',
 'the full Poisson method.','read the table first: x was 0 in 304 of the sets, 1 in 366 of them, and so on. “Fit” means find λ and the expected counts. “Test” means do χ² with them. Σfx = 0 × 304 + 1 × 366 + 2 × 210 + 3 × 80 + 4 × 28 + 5 × 9 + 6 × 2 + 7 × 1 = 1202.',
 S_chi('VII7',*P,'x',poi=True),'a Poisson distribution with λ = 1.202 is a good fit.',1)
sol+=ask('VII.8','The number of cars passing a given point in 100 five second intervals was observed as follows.'+data(('No. of cars','0 1 2 3 4 5'),('No. of intervals','40 30 14 6 5 5'))+'Fit a Poisson distribution and test for its goodness of fit.',
 'joining classes correctly.','40 intervals had no car, 30 had one car, and so on, so f is the number of intervals. After joining there are only 4 classes. Count them <b>after</b> joining to get the degrees of freedom.',
 S_chi('VII8',*P,'x',poi=True),'a Poisson distribution is not a good fit.')
sol+=ask('VII.9','Test for goodness of fit of a Poisson distribution at 5% L.O.S. to the following frequency distribution:'+data(('No. of patients arriving/hour (x)','0 1 2 3 4 5 6 7 8'),('Frequency','52 151 130 102 45 12 5 1 2')),
 'the same method with more classes.','the total number of hours is not given. Add the frequencies to get N = 500. Then find λ, the average number of patients in an hour.',
 S_chi('VII9',*P,'x',poi=True,given5=True),'a Poisson distribution is a good fit.')
sol+=ask('VII.10','It is desired to test whether the number of gamma rays emitted per second by a certain radioactive substance is a random variable having the Poisson distribution with mean 2.4. Use the following data obtained for 300 one-second intervals to test this null hypothesis.'+data(('Number of gamma rays','0 1 2 3 4 5 6 7&nbsp;or&nbsp;more'),('Frequency','18 48 66 74 44 35 10 5')),
 'the degrees of freedom when λ is <b>given</b>.','the question fixes the mean at 2.4, so do not calculate λ. You then lose only one degree of freedom, for the total. The answer is about “Poisson with mean 2.4”, not about Poisson in general.',
 S_chi('VII10','the data follow a Poisson distribution with mean 2.4.','they do not.','x',poi=True),'the data do not follow a Poisson distribution with mean 2.4.',1)

# ---------- exam practice ----------
def marks(steps,*ks): assert len(ks)==len(steps),(len(ks),len(steps)); return J((mk(k) if k else '')+x for k,x in zip(ks,steps))
words=lambda t:f'<p>{mk(1)}<b>5. In words:</b> {t}</p>'
X4b=S_t2('X4','Program A','Program B'); X4b=[X4b[0],X4b[1],'<p class="keep"><b>3. Calculate:</b> the means and sums of squares are already in (a).</p>'+X4b[3],*X4b[4:]]
practice=exam([('5 marks each',[
('1',5,'A website takes 200 ms on average to respond. After an update, 64 requests average 192 ms with S.D. 30 ms. Has the response time decreased? Test at 5% and 1%.',
 think('one mean, large sample, one-tailed, with two levels.','n = 64, so z. “Decreased” has a direction, so the test is left-tailed and the table values are 1.645 and 2.33, with a minus sign.')+marks(S_z1('X1'),1,0,2,1)+words('at 5% the response time has decreased. At 1% there is not enough evidence of a decrease.'),
 'you use 1.96 and 2.58. “Decreased” is one-tailed, so the values are −1.645 and −2.33.'),
('2',5,'Six programs are timed in seconds before and after optimisation. Is the optimisation effective at 5%?'+data(('Before','30 25 28 35 40 22'),('After','26 24 25 30 36 23')),
 think('seeing that the data are pairs.','the same six programs are timed twice. “Effective” means the time goes <b>down</b>, so take before − after and use a right-tailed test.')+marks(S_pair('X2','before − after','the same 6 programs, timed twice'),1,0,1,1,1)+words('yes, the optimisation is effective.'),
 'you treat the lists as two separate groups. The same six programs are timed twice, so use the paired test.'),
('3',5,'A load balancer should send requests to servers A, B, C and D in the ratio 3 : 3 : 2 : 2. Out of 200 requests they receive 72, 62, 36 and 30. Is it working as designed, at 5%?',
 think('counts against a ratio.','“working as designed” means the counts fit 3 : 3 : 2 : 2. The parts add up to 10, so A should get 3 tenths of the 200 requests.')+marks(S_chi('X3','the requests follow 3 : 3 : 2 : 2.','they do not.','Server',([3,3,2,2],10),given5=True),1,0,0,2,1)+words('yes, the counts are consistent with the design. The gaps could be luck.'),
 'you decide by looking at the counts. They look uneven, but χ² is below the table value.')]),
('10 marks each',[
('4',10,'Two programs do the same job. Their run times in seconds are given. At 5%, test whether (a) the variances are equal (5), (b) the mean run times are equal (5).'+data(('Program A','12 15 11 14 13'),('Program B','16 14 19 15 17 15')),
 think('why the F-test comes before the t-test.','the t-test for two separate groups needs equal variances. Part (a) checks that condition, and part (b) uses it. The run times are not pairs: there are 5 and 6 of them.')+'<p class="keep"><b>(a) The variances</b></p>'+marks(S_F('X4F'),1,0,1,1,1,1)+'<p><b>5. In words:</b> the variances can be taken as equal, so the t-test in (b) is allowed.</p><p class="keep"><b>(b) The means</b></p>'+marks(X4b,1,0,1,1,1)+words('the mean run times are not equal. Program A is faster on average.'),
 'you put A on top in F because it comes first. The larger variance goes on top, and here that is B.'),
('5',10,'A server is watched for 200 hours and the errors in each hour are counted. Fit a Poisson distribution and test the fit at 5%.'+data(('Errors','0 1 2 3 4'),('Hours','70 82 30 14 4')),
 think('the full Poisson method: λ, expected counts, joining classes, degrees of freedom.','λ is not given, so find it from the data. That costs one extra degree of freedom.')+marks(S_chi('X5',*P,'Errors',poi=True,given5=True),1,0,1,3,1,2,1)+words('a Poisson distribution with λ = 1 is a good fit.'),
 'you subtract only 1 for the degrees of freedom. λ came from the data, so subtract 2.')])])

ids=[f'{s}.{i}' for s,k in dict(I=7,II=5,III=5,IV=6,V=5,VI=3,VII=10).items() for i in range(1,k+1)]; assert len(ids)==41
build(Path(__file__).with_name('Unit-4-Notes'),'Unit 4 Tests of significance','Maths Unit 4 · Tests of significance',theory+points+formulas+sol+practice,ids+['II.2G']+list('12345'),{
 'sheet I':['null hypothesis','alternative hypothesis','critical value'],'sheet II':['two means','standard error'],'sheet III':['degrees of freedom','one mean'],'sheet IV':['equal variances','separate groups'],'sheet V':['paired'],
 'sheet VI':['larger variance','F-test'],'sheet VII':['goodness of fit','expected','poisson'],'conventions':['not covered','common mistakes','points to remember','formula sheet','type i error','type ii error']})
