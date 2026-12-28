"""Unit 4 content. All numbers in the solutions come from solve.py. Run: python3 build.py"""
import re, sys
from math import exp
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import m, eq, item, data, exam, mk, fl, build
from solve import Q

def f(v,d=3):
    s=f'{v:.{d}f}'.rstrip('0').rstrip('.') if d else f'{v:.0f}'
    return '0' if s in('-0','') else s
def n(v,d=2): return f'{v:.{d}f}'
pc=lambda a:f'{a*100:g}%'

# ---------- solution writers ----------
MU={'two':'≠','left':'<','right':'>'}
TAIL={'two':'two-tailed','left':'left-tailed','right':'right-tailed'}
def hyp(a,b,tail,los): return f'<p><b>H₀:</b> {a} = {b} &nbsp; <b>H₁:</b> {a} {MU[tail].replace("<","&lt;").replace(">","&gt;")} {b} &nbsp;<span class="t">({TAIL[tail]}, {los})</span></p>'
def compare(q,sym,df=None):
    t,tail=q['stat'],q['tail']; rows=[]
    for a,c,rej in q['res']:
        cs=f'{c:.3f}' if sym=='t' else f'{c:g}'
        if tail=='two': left,op,right=f'|{sym}| = {n(abs(t),3 if abs(abs(t)-c)<.01 else 2)}',('&gt;' if rej else '&lt;'),cs
        elif tail=='left': left,op,right=f'{sym} = {n(t)}'.replace('-','−'),('&lt;' if rej else '&gt;'),'−'+cs
        else: left,op,right=f'{sym} = {n(t)}'.replace('-','−'),('&gt;' if rej else '&lt;'),cs
        d=f', d.o.f. {df}' if df else ''
        rows.append(f'<p class="cmp"><span class="t">{pc(a)}{d}:</span> {left} {op} {right} &nbsp;→&nbsp; <b>{"Reject" if rej else "Accept"} H₀</b></p>')
    return ''.join(rows)
def los(q): return ' and '.join(pc(a) for a,_,_ in q['res']) if len(q['res'])<3 else 'four levels'
def par(v): return f'({f(v)})' if v<0 else f(v)
def spread(name,x,mean,s,sub=''):
    """Mean and sum of squares, by deviations if the mean is whole, else by the shortcut."""
    N=len(x); tot=f(sum(x)); xb='xb'+(f'_{{{sub}}}' if sub else '')
    lead=f'<b>{name}:</b> ' if name else ''
    if abs(mean-round(mean))<1e-9:
        sq=' + '.join(f((v-mean)**2) for v in x)
        return f'<p>{lead}{m(f"{xb} = {{{tot}//{N}}} = {f(mean)}")}, &nbsp;{m(f"Σ(x-{xb})^{{2}} = {sq} = {f(s)}")}</p>'
    return f'<p>{lead}{m(f"{xb} = {{{tot}//{N}}} = {f(mean)}")}, &nbsp;{m(f"Σx^{{2}} = {f(sum(v*v for v in x))}")}, &nbsp;{m(f"Σ(x-{xb})^{{2}} = {f(sum(v*v for v in x))} - {{{tot}^{{2}}//{N}}} = {f(s,2)}")}</p>'
def S_z1(k):
    q=Q[k]; return hyp('μ',f(q['m0']),q['tail'],los(q))+eq(f"z = {{xb - μ_{{0}}//σ/√{{n}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['sd'])}/√{{{q['n']}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'],3 if k=='I1' else 2)}")+compare(q,'z')
def S_z2(k):
    q=Q[k]; return hyp('μ₁ − μ₂','0',q['tail'],los(q))+eq(f"z = {{xb_{{1}} - xb_{{2}}//√{{{{σ_{{1}}^{{2}}//n_{{1}}}} + {{σ_{{2}}^{{2}}//n_{{2}}}}}}}} = {{{f(q['x1'])} - {f(q['x2'])}//√{{{{{f(q['s1'])}^{{2}}//{q['n1']}}} + {{{f(q['s2'])}^{{2}}//{q['n2']}}}}}}} = {{{f(q['x1']-q['x2'])}//{f(q['se'])}}} = {n(q['stat'])}")+compare(q,'z')
def S_t1(k):
    q=Q[k]; h=hyp('μ',f(q['m0']),q['tail'],los(q))
    if 'x' in q:
        return h+spread('',q['x'],q['xb'],q['ss'])+eq(f"S = √{{{{{f(q['ss'])}//{q['n']-1}}}}} = {f(q['S'])} \"     \" t = {{xb - μ_{{0}}//S/√{{n}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['S'])}/√{{{q['n']}}}}} = {n(q['stat'])}")+compare(q,'t',q['df'])
    return h+eq(f"t = {{xb - μ_{{0}}//s/√{{n-1}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{f(q['s'])}/√{{{q['n']-1}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'])}")+compare(q,'t',q['df'])
def S_t2(k,A,B,h=True):
    q=Q[k]; return (hyp('μ₁ − μ₂','0',q['tail'],los(q)) if h else '')+spread(A,q['a'],q['m1'],q['ss1'],'1')+spread(B,q['b'],q['m2'],q['ss2'],'2')+eq(f"S = √{{{{{f(q['ss1'],2)} + {f(q['ss2'],2)}//{q['n1']} + {q['n2']} - 2}}}} = {f(q['S'])}")+eq(f"t = {{xb_{{1}} - xb_{{2}}//S√{{{{1//n_{{1}}}} + {{1//n_{{2}}}}}}}} = {{{f(q['m1'])} - {f(q['m2'])}//{f(q['S'])}√{{{{1//{q['n1']}}} + {{1//{q['n2']}}}}}}} = {n(q['stat'])}")+compare(q,'t',q['df'])
def S_pair(k,order):
    q=Q[k]; dd=', '.join(f(v) for v in q['d']).replace('-','−')
    return f'<p><b>d = {order}:</b> {dd}</p>'+hyp('μ<sub>d</sub>','0',q['tail'],los(q))+f"<p>{m('Σd = '+f(q['sum']))}, &nbsp;{m('Σd^{2} = '+f(q['sum2'],4))}, &nbsp;{m('db = '+f(q['sum']/q['n'],3))}</p>"+eq(f"S_{{d}} = √{{{{1//{q['n']-1}}}({f(q['sum2'],4)} - {{{par(q['sum'])}^{{2}}//{q['n']}}})}} = {f(q['S'],4)} \"     \" t = {{db//S_{{d}}/√{{n}}}} = {{{f(q['sum']/q['n'],3)}//{f(q['S'],4)}/√{{{q['n']}}}}} = {n(q['stat'])}")+compare(q,'t',q['df'])
def S_F(k):
    q=Q[k]; T,B=q['top'],q['bot']
    return '<p><b>H₀:</b> σ₁² = σ₂² &nbsp; <b>H₁:</b> σ₁² ≠ σ₂² &nbsp;<span class="t">(5%)</span></p>'+spread(q['na'],q['a'],sum(q['a'])/q['n1'],q['ss1'],'1')+spread(q['nb'],q['b'],sum(q['b'])/q['n2'],q['ss2'],'2')+eq(f"S_{{1}}^{{2}} = {{{f(q['ss1'],2)}//{q['n1']-1}}} = {f(q['v1'],2)} \"     \" S_{{2}}^{{2}} = {{{f(q['ss2'],2)}//{q['n2']-1}}} = {f(q['v2'],2)}")+eq(f"F = {{\"larger\"//\"smaller\"}} = {{{f(T[2],2)}//{f(B[2],2)}}} = {n(q['stat'])}")+f'<p class="cmp"><span class="t">{T[0]} is on top, d.o.f. ({T[1]-1}, {B[1]-1}):</span> F = {n(q["stat"])} {"&gt;" if q["rej"] else "&lt;"} {q["crit"]:.2f} &nbsp;→&nbsp; <b>{"Reject" if q["rej"] else "Accept"} H₀</b></p>'
def S_chi(k,h0,h1,head,poi=False):
    q=Q[k]; o='<p><b>H₀:</b> '+h0+' &nbsp; <b>H₁:</b> '+h1+' &nbsp;<span class="t">(5%)</span></p>'
    if poi:
        lam=q['lam']
        o+=(f'<p>The mean is given: λ = {lam}</p>' if q['given'] else eq(f"λ = {{Σfx//Σf}} = {{{q['fx']}//{q['N']}}} = {f(lam)}"))+eq(f"e(x) = {q['N']} × {{e^{{-{f(lam)}}} × {f(lam)}^{{x}}//x!}}")
        o+=f'<p>The last classes have e &lt; 5, so join them into “{q["labels"][-1]}”.</p>'
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{f(c,1)}</td><td>{d:.3f}</td></tr>' for a,b,c,d in zip(q['labels'],q['o'],q['e'],q['c']))
    fit=poi and not q['given']
    return o+f'<table class="c"><tr><th>{head}</th><th>o</th><th>e</th><th>(o − e)² / e</th></tr>{rows}<tr class="tot"><td>Total</td><td>{sum(q["o"])}</td><td></td><td>χ² = {q["stat"]:.2f}</td></tr></table>'+f'<p class="cmp"><span class="t">d.o.f. = {len(q["o"])} classes − {2 if fit else 1} = {q["df"]}{" (λ came from the data)" if fit else ""}:</span> χ² = {q["stat"]:.2f} {"&gt;" if q["rej"] else "&lt;"} {q["crit"]:.3f} &nbsp;→&nbsp; <b>{"Reject" if q["rej"] else "Accept"} H₀</b></p>'

# ---------- curve pictures ----------
def curve(kind,title,cuts):
    W,H=200,92; X=lambda z:100+z*27; Y=lambda z:66-52*exp(-z*z/2)
    pts=lambda a,b:' '.join(f'{X(a+(b-a)*i/40):.1f},{Y(a+(b-a)*i/40):.1f}' for i in range(41))
    s=f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><polyline points="{pts(-3.4,3.4)}" fill="none" stroke="#000" stroke-width="1.4"/><line x1="6" x2="194" y1="66" y2="66" stroke="#000"/>'
    for c,l in cuts:
        a,b=(-3.4,c) if c<0 else (c,3.4)
        s+=f'<polygon points="{X(a):.1f},66 {pts(a,b)} {X(b):.1f},66" fill="#000"/><line x1="{X(c):.1f}" x2="{X(c):.1f}" y1="40" y2="70" stroke="#000"/><text x="{X(c):.1f}" y="81" text-anchor="middle">{l}</text>'
        s+=f'<text x="{X(c)+(-24 if c<0 else 24):.1f}" y="36" text-anchor="middle" font-weight="700">reject</text>'
    return f'<figure>{s}<text x="100" y="58" text-anchor="middle">accept</text></svg><figcaption>{title}</figcaption></figure>'

theory=f'''<h1>Unit 4: Tests of significance</h1>
<p>Theory first, then the question bank solved, then exam practice.</p>
<div class="box"><b>Short on time?</b> Read Part 1 and the formula list, then only the questions marked ★. The others use the same method with new numbers.</div>
<h2>Part 1. Theory</h2>
<h3>The idea behind every test</h3>
<p>Someone makes a claim about an average, a spread or a ratio. You have a small sample. The sample never matches the claim exactly, because samples vary by luck. A test asks: <b>if the claim were true, would a gap this big be too surprising?</b> If yes, reject the claim.</p>
<h3>Terms to write in the exam</h3>
<table class="w"><tr><th style="width:36%">Term</th><th>Meaning</th></tr>
<tr><td><b>Null hypothesis H₀</b></td><td>The claim of no difference. Always has the = sign.</td></tr>
<tr><td><b>Alternative hypothesis H₁</b></td><td>What you conclude if H₀ is rejected: ≠, &lt; or &gt;.</td></tr>
<tr><td><b>Test statistic</b> (z, t, F, χ²)</td><td>One number that measures how far the sample is from H₀.</td></tr>
<tr><td><b>Level of significance α</b></td><td>The risk of rejecting a true H₀. Use 5% if none is given.</td></tr>
<tr><td><b>Critical value</b></td><td>The table value where acceptance ends.</td></tr>
<tr><td><b>Degrees of freedom</b></td><td>How many values are free to vary. Needed to read the t, F and χ² tables.</td></tr>
<tr><td><b>Type I error</b></td><td>Rejecting H₀ when it is true. Probability α.</td></tr>
<tr><td><b>Type II error</b></td><td>Accepting H₀ when it is false.</td></tr></table>
<h3>The five steps, same for every question</h3>
<ol><li>Write H₀ and H₁.</li><li>Pick the test. Note α and the degrees of freedom.</li><li>Calculate the test statistic.</li><li>Read the critical value from the table.</li><li>Compare, write accept or reject, then <b>answer in words</b>.</li></ol>
<h3>Which side rejects?</h3>
<div class="pics">{curve(0,"H₁: ≠ (two-tailed)",[(-1.96,"−1.96"),(1.96,"+1.96")])}{curve(0,"H₁: < (left-tailed)".replace("<","&lt;"),[(-1.645,"−1.645")])}{curve(0,"H₁: > (right-tailed)".replace(">","&gt;"),[(1.645,"+1.645")])}</div>
<p>These are z values at 5%. <b>The sign in H₁ points to the reject side.</b> Accept H₀ when your value is inside the white part.</p>
<table class="w"><tr><th>Words in the question</th><th>H₁</th><th>Accept H₀ if</th></tr>
<tr><td>same or not, difference, change, can the claim be accepted</td><td>≠</td><td>value is between −table and +table (table read at α/2)</td></tr>
<tr><td>less than, decrease</td><td>&lt;</td><td>value &gt; −table (read at α)</td></tr>
<tr><td>more than, better, superior, effective, increase</td><td>&gt;</td><td>value &lt; +table (read at α)</td></tr></table>
<div class="box"><b>Misprint in your sheet:</b> for left-tailed tests it prints “accept if z &gt; z<sub>α</sub>” and “t &gt; t<sub>α</sub>”. Tables list positive values only, so read these as z &gt; <b>−</b>z<sub>α</sub> and t &gt; <b>−</b>t<sub>α</sub>.</div>
<table><tr><th>z values to memorise</th><th>1%</th><th>5%</th><th>10%</th><th>15%</th></tr><tr><td>Two-tailed</td><td>2.58</td><td>1.96</td><td>1.645</td><td>1.44</td></tr><tr><td>One-tailed</td><td>2.33</td><td>1.645</td><td>1.28</td><td>1.04</td></tr></table>
<h3>Which test? Look at what the question gives</h3>
<table class="w"><tr><th style="width:38%">What you are given</th><th style="width:24%">Test</th><th>d.o.f.</th></tr>
<tr><td>One mean, n ≥ 30</td><td><b>I.</b> z, one mean</td><td>none</td></tr><tr><td>Two means, both n ≥ 30</td><td><b>II.</b> z, two means</td><td>none</td></tr>
<tr><td>One mean, n &lt; 30</td><td><b>III.</b> t, one mean</td><td>n − 1</td></tr><tr><td>Two separate small groups</td><td><b>IV.</b> t, two means</td><td>n₁ + n₂ − 2</td></tr>
<tr><td>Same people or items measured twice</td><td><b>V.</b> paired t</td><td>n − 1</td></tr><tr><td>Compare two variances</td><td><b>VI.</b> F</td><td>(top n − 1, bottom n − 1)</td></tr>
<tr><td>Counts against a ratio or a Poisson</td><td><b>VII.</b> χ²</td><td>classes − 1 (− 2 if you found λ)</td></tr></table>'''

formulas=f'''<h2 class="new">Formula list</h2>
<table class="w"><tr><th style="width:47%">Formula</th><th style="width:31%">Symbols</th><th>Use when</th></tr>
{fl(eq('"I.   " z = {xb - μ_{0}//σ/√{n}}'),m("xb")+" = sample mean<br>μ₀ = claimed mean","One mean, n ≥ 30")}
{fl(eq('"II.   " z = {xb_{1} - xb_{2}//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}'),"σ₁, σ₂ = the two S.D.s","Two means, both n ≥ 30")}
{fl(eq('"III.   " t = {xb - μ_{0}//S/√{n}} "   with   " S^{2} = {Σ(x-xb)^{2}//n-1}'),"d.o.f. = n − 1","One mean, n &lt; 30, <b>raw data</b> given")}
{fl(eq('"III.   " t = {xb - μ_{0}//s/√{n-1}}'),"s = the given S.D.<br>d.o.f. = n − 1","One mean, n &lt; 30, <b>S.D.</b> given")}
{fl(eq('"IV.   " t = {xb_{1} - xb_{2}//S√{{1//n_{1}} + {1//n_{2}}}}')+eq('S^{2} = {Σ(x_{1}-xb_{1})^{2} + Σ(x_{2}-xb_{2})^{2}//n_{1} + n_{2} - 2}'),"S is shared by both groups<br>d.o.f. = n₁ + n₂ − 2","Two separate small groups with equal variances")}
{fl(eq('"V.   " t = {db//S_{d}/√{n}}')+eq('S_{d}^{2} = {1//n-1}(Σd^{2} - {(Σd)^{2}//n})'),"d = difference in each pair<br>d.o.f. = n − 1","Same people or items measured twice")}
{fl(eq('"VI.   " F = {"larger " S^{2}//"smaller " S^{2}}'),"S² as in III<br>d.o.f. = (top n − 1, bottom n − 1)","Two variances")}
{fl(eq('"VII.   " χ^{2} = Σ{(o-e)^{2}//e}'),"o = observed, e = expected<br>d.o.f. = classes − 1","Counts against a ratio")}
{fl(eq('e(x) = N × {e^{-λ} λ^{x}//x!} "   with   " λ = {Σfx//Σf}'),"N = Σf = total count<br>d.o.f. = classes − 2, or − 1 if λ is given","Fitting a Poisson, then VII")}
{fl(eq("Σ(x-xb)^{2} = Σx^{2} - {(Σx)^{2}//n}"),"n = how many values","The mean is not a whole number")}
</table>
<div class="box"><b>Points to remember</b><ul>
<li>No σ in a z-test? Use the sample S.D. In II, <b>square</b> each S.D. before dividing.</li>
<li>In a left-tailed test, put the minus on the table value yourself.</li>
<li>In V, choose the order of subtraction so that the claimed effect is positive.</li>
<li>F and χ² reject only when the value is <b>above</b> the table value.</li>
<li>χ² uses counts, never percentages. Join the last classes if e &lt; 5.</li>
<li>End with a sentence in words about the claim, not only “reject H₀”.</li></ul></div>'''

sol='<h2 class="new">Part 2. Question bank, solved</h2><p>Question numbers match your sheet. The wording is shortened. Where it gives no level, 5% is used.</p>'
sec=lambda t:f'<h3>{t}</h3>'
sol+=sec('Section I. z-test, one mean')
sol+=item('I.1','Computer life is normal with mean 800 h and S.D. 40 h. 30 computers average 788 h. Test μ = 800 at 5%, 1%, 10% and 15%.',S_z1('I1'),'the 800-hour claim is accepted at 5%, 1% and 10%, but rejected at 15%.',1)
sol+=item('I.2','Mice live 32 months normally, and up to 40 months on a special food. 64 mice on the food average 38 months, S.D. 5.8. Is the average less than 40?',S_z1('I2'),'yes, the average lifespan is less than 40 months.',1)
sol+=item('I.3','A machine runs 125 h/year on average. 49 machines average 126.9 h, S.D. 8.4. Is the use more than 125 h, at 0.05?',S_z1('I3'),'no, there is not enough evidence that use is above 125 hours.',1)
sol+=item('I.4','A company claims 32.3% mean thermal efficiency. 40 engines show 31.4%, S.D. 1.6%. Can the claim be accepted at 0.01?',S_z1('I4'),'no, the claim of 32.3% cannot be accepted.')
sol+=item('I.5','Average ocean depth was recorded as 67.4 fathoms. 40 readings average 69.3, S.D. 5.4. Is there reason to believe 67.4 at 0.01?',S_z1('I5'),'yes, 67.4 fathoms can be believed.')
sol+=item('I.6','Claimed mean lifetime is 1600 h. 100 computers average 1570 h, S.D. 120. Test against μ &lt; 1600 at 0.01.',S_z1('I6'),'the mean lifetime is less than 1600 hours.')
sol+=item('I.7','Tyres are guaranteed to last more than 28000 miles on average. 40 tyres average 27463, S.D. 1348. Accept the guarantee at 0.01?',S_z1('I7'),'no, the guarantee cannot be accepted.',note='Why H₁ is &lt;: the guarantee fails only if the true mean is too low.')
sol+=sec('Section II. z-test, two means')
sol+=item('II.1','100 tube lights from A: mean 1190 h, S.D. 90. 75 from B: mean 1230 h, S.D. 120. Is there a difference at 0.05 and 0.01?',S_z2('II1'),'the brands differ at 5%, but the difference is not significant at 1%.',1)
sol+='<section class="q"><p class="ask"><span class="no">II.2</span> New against old pesticide, 30 units each. New: mean 496.31 kg, S.D. 17.18.</p><p><b>Cannot be solved as printed:</b> the sheet leaves out the mean and S.D. for the old pesticide. Ask your teacher for them. The method is the same as II.3: H₁ is μ₁ − μ₂ &gt; 0, with table values 1.645 (5%) and 2.33 (1%).</p></section>'
sol+=item('II.3','40 geysers from A: mean 647 h, S.D. 27. 40 from B: mean 638 h, S.D. 31. Is A superior at 0.05 and 0.01?',S_z2('II3'),'no, the claim that A is superior is not supported at either level.',1)
sol+=item('II.4','Test μ<sub>A</sub> − μ<sub>B</sub> = 0 against ≠ 0 at 0.01. A: n = 40, mean 247.3, S.D. 15.2. B: n = 30, mean 254.1, S.D. 18.7.',S_z2('II4'),'there is no significant difference between A and B.')
sol+=item('II.5','42 men earn 744.85 on average, S.D. 397.7. 32 women earn 516.78, S.D. 162.523. Is the average income the same, at 0.05?',S_z2('II5'),'no, the average incomes are not the same.')
sol+=sec('Section III. t-test, one mean')
sol+=item('III.1','An ambulance company claims 20 minutes on average. Six calls took 27, 18, 26, 15, 20, 32. Can the claim be accepted?',S_t1('III1'),'yes, the claim of 20 minutes can be accepted.',1)
sol+=item('III.2','Mean lifetime is 1120 h, S.D. 125 h. 8 computers average 1070 h. (a) Has the mean changed? (b) Has it decreased? Use 5% and 1%.','<p><b>(a)</b></p>'+S_t1('III2a')+'<p><b>(b)</b> The value of t is the same. Only H₁ and the table value change.</p>'+hyp('μ','1120','left','5% and 1%')+compare(Q['III2b'],'t',7),'(a) no change and (b) no decrease, at both levels.',note='Dividing by √8 instead of √7 gives t = −1.13. The decisions stay the same.')
sol+=item('III.3','An auditor claims 10.5 days on average. He took 13, 19, 15, 10, 12, 11, 14, 18 days. Accept at 0.01 and 0.05?',S_t1('III3'),'the claim is accepted at 1% but rejected at 5%.')
sol+=item('III.4','5 ribbons have mean breaking strength 169.5 pounds, S.D. 5.7. Do they meet the specified mean of 180?',S_t1('III4'),'no, they do not meet the specification.',1)
sol+=item('III.5','10 bolts have mean length 0.53 mm, S.D. 0.03. The machine used to make 0.50 mm bolts. Is it working properly? Use 0.05 and 0.01.',S_t1('III5'),'at 5% it is not in proper working order. At 1% it can be accepted as working properly.')
sol+=sec('Section IV. t-test, two means')
sol+=item('IV.1','Is performance in maths the same for the two classes, at 1%?'+data(('A','44 71 63 59 68 46 69 54 48'),('B','52 70 41 62 36 50')),S_t2('IV1','A','B'),'there is no significant difference between the classes.',1)
sol+=item('IV.2','Survival times of mice with and without a new serum. Is the serum effective at 5%?'+data(('Treatment','2.1 5.3 1.4 4.6 0.9'),('No treatment','1.9 0.5 2.8 3.1')),S_t2('IV2','Treatment','No treatment'),'the serum is not shown to be effective.',1)
sol+=item('IV.3','Heat capacity of coal from two mines. Is there a significant difference between the means at 1%?'+data(('Mine A','8350 8070 8340 8130 8260'),('Mine B','7900 8140 7920 7840 7890 7950')),S_t2('IV3','Mine A','Mine B'),'yes, the two means differ significantly.')
sol+=item('IV.4','Weight gain on two diets. Do the diets differ?'+data(('Veg','34 24 14 32 25 32 30 24 30 31 35 25'),('Non-veg','22 10 47 31 44 34 22 40 30 32 35 18 21 35 29')),S_t2('IV4','Veg','Non-veg'),'no, the two diets do not differ significantly.')
sol+=item('IV.5','Weight gain of rats on two diets. Is diet A superior to B?'+data(('Diet A','5 6 8 1 12 4 3 9 6 10'),('Diet B','2 3 6 8 10 1 2 8')),S_t2('IV5','Diet A','Diet B'),'no, diet A is not shown to be superior.')
sol+=item('IV.6','Weights of patients on two medicines. Does medicine B increase weight significantly?'+data(('A','42 39 48 60 41'),('B','38 42 56 64 68 69 62')),'<p>Take B as group 1, because the claim is that B is higher.</p>'+S_t2('IV6','B','A'),'no, the claim is not supported at 5%.')
sol+=sec('Section V. Paired t-test')
sol+=item('V.1','The same items weighed on two scales. Is the difference significant at 0.05?'+data(('I','11.23 14.36 8.33 10.50 23.42 9.15 13.47 6.47 12.40 19.38'),('II','11.27 14.41 8.35 10.52 23.41 9.17 13.52 6.46 12.45 19.35')),S_pair('V1','I − II'),'no, the two scales do not differ significantly.')
sol+=item('V.2','Weekly man-hours lost to strikes before and after a disciplinary program. Is the program effective at 5%?'+data(('Before','45 73 46 124 33 57 83 34 26 17'),('After','36 60 44 119 35 51 77 29 24 11')),S_pair('V2','before − after'),'yes, the program is effective.',1)
sol+=item('V.3','Pulsality index of 11 patients before and after a disease. Is there a significant increase at 0.05?'+data(('Before','0.4 0.45 0.44 0.54 0.48 0.62 0.48 0.60 0.45 0.46 0.35'),('After','0.5 0.60 0.57 0.65 0.63 0.78 0.63 0.80 0.69 0.62 0.68')),S_pair('V3','after − before'),'yes, the index increases significantly.')
sol+=item('V.4','Blood pressure of 5 women before and after a drug. Is there a significant change at 1%?'+data(('Before','110 120 125 132 125'),('After','120 118 125 136 121')),S_pair('V4','after − before'),'no, there is no significant change.',1)
sol+=item('V.5','Marks of 11 students before and after coaching. Is the coaching useful at 5%?'+data(('Before','24 17 18 20 19 23 16 18 21 20 19'),('After','24 20 22 20 17 24 20 20 18 19 22')),S_pair('V5','after − before'),'no, the coaching is not shown to be useful.')
sol+=sec('Section VI. F-test, two variances')
sol+=item('VI.1','Household health spending as a percentage of income. Test the equality of variances.'+data(('South','15 8 3.8 6.4 27.4 19 35.3 13.6'),('North','18.8 23.1 10.3 8 18 10.2 15.2 19 20.2')),S_F('VI1'),'the variances are not equal.',1,'This follows your sheet, which uses the 5% table. Some books use the 2.5% table when H₁ is ≠. There the value is 4.53 and H₀ would be accepted, so ask which one your teacher expects.')
sol+=item('VI.2','Are the two population variances equal?'+data(('State','8350 8260 8130 8340 8070'),('Private','7890 8140 7900 7950 7840 7920')),S_F('VI2'),'yes, the variances can be taken as equal.')
sol+=item('VI.3','Is life expected in south and north India the same?'+data(('South','34 39.2 46.1 48.7 49.4 45.9 55.3 42.7 43.7'),('North','49.7 55.4 57 54.2 50.4 44.2 53.4 57.5 61.9 56.6 58.2')),S_F('VI3'),'the variances can be taken as equal.',note=f'The question is worded about average life, but it is in the F-test section. If your teacher wants the means compared, equal variances allow the t-test: t = {n(Q["VI3t"]["stat"]).replace("-","−")}, d.o.f. 18, table 2.101. Reject H₀, so average life is not the same.')
sol+=sec('Section VII. χ² goodness of fit')
H=lambda r:(f'the data follow {r}.','they do not.')
sol+=item('VII.1','Results of 500 students: 220 failed, 170 third class, 90 second class, 20 first class. Do they support the ratio 4 : 3 : 2 : 1?',S_chi('VII1',*H('4 : 3 : 2 : 1'),'Result'),'no, the figures do not support the ratio.',1,'Expected: 500 × 4/10 = 200, 500 × 3/10 = 150, and so on.')
sol+=item('VII.2','Four plant types are expected as 9 : 3 : 3 : 1. Observed: 891, 316, 290, 119. Compare theory and experiment.',S_chi('VII2',*H('9 : 3 : 3 : 1'),'Type'),'the experiment agrees with the theory.')
sol+=item('VII.3','Nuts should be mixed 5 : 2 : 2 : 1. A can of 500 has 269, 112, 74 and 45. Is the machine mixing in this ratio?',S_chi('VII3',*H('5 : 2 : 2 : 1'),'Nut'),'no, the machine is not mixing in the stated ratio.')
sol+=item('VII.4','Blood types A, B, O, AB are believed to be 0.4, 0.2, 0.3, 0.1. In 400 people: 148, 96, 106, 50. Test the belief.',S_chi('VII4',*H('0.4 : 0.2 : 0.3 : 0.1'),'Type'),'no, the data do not support the belief.')
sol+=item('VII.5','Types M, MN, N are expected as 1 : 2 : 1. Of 300 children, 30% are M, 45% MN and the rest N. Compare.',S_chi('VII5',*H('1 : 2 : 1'),'Type'),'the report agrees with the theory.',note='Change percentages to counts first: 90, 135, 75. χ² never uses percentages.')
sol+=item('VII.6','Of 64 pigs, 34 are red, 10 black and 20 white. Is this consistent with 9 : 3 : 4 at 5%?',S_chi('VII6',*H('9 : 3 : 4'),'Colour'),'yes, the data are consistent with the model.')
P=('the data follow a Poisson distribution.','they do not.')
sol+=item('VII.7','Fit a Poisson distribution and test the fit.'+data(('x','0 1 2 3 4 5 6 7'),('f','304 366 210 80 28 9 2 1')),S_chi('VII7',*P,'x',True),'a Poisson distribution with λ = 1.202 is a good fit.',1)
sol+=item('VII.8','Cars passing a point in 100 five-second intervals. Fit a Poisson distribution and test the fit.'+data(('Cars','0 1 2 3 4 5'),('Intervals','40 30 14 6 5 5')),S_chi('VII8',*P,'x',True),'a Poisson distribution is not a good fit.')
sol+=item('VII.9','Patients arriving per hour. Test the Poisson fit at 5%.'+data(('x','0 1 2 3 4 5 6 7 8'),('f','52 151 130 102 45 12 5 1 2')),S_chi('VII9',*P,'x',True),'a Poisson distribution is a good fit.')
sol+=item('VII.10','Gamma rays per second in 300 intervals. Test for a Poisson distribution with mean 2.4.'+data(('x','0 1 2 3 4 5 6 7+'),('f','18 48 66 74 44 35 10 5')),S_chi('VII10','Poisson with λ = 2.4.','it is not.','x',True),'the data do not follow a Poisson distribution with mean 2.4.',1,'λ is given here, so only 1 is subtracted for the degrees of freedom.')

# ---------- exam practice ----------
STEP=r'(?=<p>|<p class="cmp">|<div class="eq">|<table)'
def marks(html,*ks):
    """Puts the marks beside each step of a worked solution. 0 = no marks shown for that step."""
    b=re.split(STEP,html)[1:]; assert len(b)==len(ks),(len(b),len(ks))
    return ''.join((mk(k) if k else '')+x for k,x in zip(ks,b))
def words(t): return f'<p>{mk(1)}<b>In words:</b> {t}</p>'
X4b=re.split(STEP,S_t2('X4','Program A','Program B'))[1:]; X4b=''.join(X4b[:1]+X4b[3:])   # the sums are already in (a)
practice=exam([('5 marks each',[
('1',5,'A website takes 200 ms on average to respond. After an update, 64 requests average 192 ms with S.D. 30 ms. Has the response time decreased? Test at 5% and 1%.',
 marks(S_z1('X1'),1,2,1,0)+words('at 5% the response time has decreased. At 1% there is not enough evidence of a decrease.'),
 'you use 1.96 and 2.58. “Decreased” is one-tailed, so the values are −1.645 and −2.33.'),
('2',5,'Six programs are timed in seconds before and after optimisation. Is the optimisation effective at 5%?'+data(('Before','30 25 28 35 40 22'),('After','26 24 25 30 36 23')),
 marks(S_pair('X2','before − after'),0,1,1,2,0)+words('yes, the optimisation is effective.'),
 'you treat the lists as two separate groups. The same six programs are timed twice, so use the paired test.'),
('3',5,'A load balancer should send requests to servers A, B, C and D in the ratio 3 : 3 : 2 : 2. Out of 200 requests they receive 72, 62, 36 and 30. Is it working as designed, at 5%?',
 marks(S_chi('X3','the requests follow 3 : 3 : 2 : 2.','they do not.','Server').replace('<table','<p class="t">Expected: 200 × 3/10 = 60 for A and B, 200 × 2/10 = 40 for C and D.</p><table',1),1,2,1)+words('yes, the counts are consistent with the design. The gaps could be luck.'),
 'you decide by looking at the counts. They look uneven, but χ² is below the table value.')]),
('10 marks each',[
('4',10,'Two programs do the same job. Their run times in seconds are given. At 5%, test whether (a) the variances are equal (5), (b) the mean run times are equal (5).'+data(('Program A','12 15 11 14 13'),('Program B','16 14 19 15 17 15')),
 '<p><b>(a)</b></p>'+marks(S_F('X4F'),1,1,0,1,1,1)+'<p>The variances can be taken as equal, so the t-test in (b) is allowed.</p><p><b>(b)</b> Use the sums of squares from (a).</p>'+marks(X4b,1,1,2,0)+words('the mean run times are not equal. Program A is faster on average.'),
 'you put A on top in F because it comes first. The larger variance goes on top, and here that is B.'),
('5',10,'A server is watched for 200 hours and the errors in each hour are counted. Fit a Poisson distribution and test the fit at 5%.'+data(('Errors','0 1 2 3 4'),('Hours','70 82 30 14 4')),
 marks(S_chi('X5',*P,'Errors',True),1,2,2,1,2,1)+words('a Poisson distribution with λ = 1 is a good fit.'),
 'you subtract only 1 for the degrees of freedom. λ came from the data, so subtract 2.')])])

tables=f'''<h3>t and χ² table values</h3>
<table class="w"><tr><th>t, by d.o.f.</th><th>One-tailed 5%</th><th>Two-tailed 5%</th><th>Two-tailed 1%</th></tr>TROWS</table>
<table class="w"><tr><th>χ² at 5%, by d.o.f.</th>XH</tr><tr><td>Table value</td>XR</tr></table>
<div class="box"><b>Your sheet and your 23 Dec study guide use different question banks.</b> These guide questions are not in the sheet, so they are not solved here: II.2 (fertiliser), II.4, II.7, III.6, III.7, V.6, VI.4 and VI.5. Find them in the guide, pages 30 and 48 to 51.</div>'''
from scipy.stats import t as T, chi2 as X2
tables=tables.replace('TROWS',''.join(f'<tr><td>{d}</td><td>{T.ppf(.95,d):.3f}</td><td>{T.ppf(.975,d):.3f}</td><td>{T.ppf(.995,d):.3f}</td></tr>' for d in (4,5,7,9,10,13,16,25))).replace('XH',''.join(f'<th>{d}</th>' for d in range(1,8))).replace('XR',''.join(f'<td>{X2.ppf(.95,d):.3f}</td>' for d in range(1,8)))
build(Path(__file__).with_name('Unit-4-Notes'),'Unit 4 Tests of significance','Maths Unit 4 · Tests of significance',theory+formulas+tables+sol+practice,[f'{s}.{i}' for s,k in dict(I=7,II=5,III=5,IV=6,V=5,VI=3,VII=10).items() for i in range(1,k+1)]+list('12345'))
