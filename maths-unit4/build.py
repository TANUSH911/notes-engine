"""Unit 4 notes: question bank, practice and the final build. The theory is in theory.py, the statistics in solve.py. Run: python3 build.py"""
from theory import *
import re
from notes import nb, item, think, mk, exam, build

# ---------- solution writers: each returns the steps as a list, so the exam part can put marks on them ----------
J=''.join
st=lambda k,name,body:f'<p{"" if k==2 else " class=keep"}><b>{k}. {name}:</b> {body}</p>'
NOLEVEL={'I2','III1','III4','IV4','IV5','IV6'}
def level(k):
    a=[pc(x[0]) for x in Q[k]['res']]; s=a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
    return f'at {s}'+(' (assumed, because no level is given)' if k in NOLEVEL else '')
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
    if len(q['res'])>2: # many levels: one table row each
        rows='@@'; after=tab(('Level','Accepted range','Where is '+n(t,dp)+'?','Decision'),*[(pc(a),f'−{crit(c,sym)} to {crit(c,sym)}',f'{n(abs(t),dp)} {"&gt;" if rej else "&lt;"} {crit(c,sym)}, so {"outside" if rej else "inside"}',f'<b>{"Reject" if rej else "Accept"} H₀</b>') for a,c,rej in q['res']],w=(14,30,32))
    else: after=''
    return after and side(st(4,'Compare',fin(f'{sym} = {n(t,dp)}')+' &nbsp;One calculation, four comparisons:'),curve(tail,cuts,t,sym,q.get('df'),cap,dp=dp),1.6)+after or side(st(4,'Compare',fin(f'{sym} = {n(t,dp)}'))+rows,curve(tail,cuts,t,sym,q.get('df'),cap,dp=dp),1.6)
def total(left,terms,s):
    """A long sum that may wrap: one piece of maths for each term."""
    return m(left+' =')+' '+' '.join(m(x+(' +' if i<len(terms)-1 else '')) for i,x in enumerate(terms))+' '+m('= '+s)
def spread(name,x,sub=''):
    """Mean and sum of squares: by deviations if the mean is whole, else by the shortcut."""
    N=len(x); mean=sum(x)/N; s=sum((v-mean)**2 for v in x); xb='xb'+(f'_{{{sub}}}' if sub else ''); lead=f'{name}: ' if name else ''
    head=m(f'{xb} = {{{f(sum(x))}//{N}}} = {f(mean)}')
    if abs(mean-round(mean))<1e-9:
        return f'<p>{lead}{head}, &nbsp;{total(f"Σ(x-{xb})^{{2}} = ({f(x[0])}-{f(mean)})^{{2}} + …",[f((v-mean)**2) for v in x],f(s))}</p>'
    s2=sum(v*v for v in x)
    return f'<p>{lead}{head}, &nbsp;{m(f"Σx^{{2}} = {f(s2)}")}, &nbsp;{m(f"Σ(x-{xb})^{{2}} = {f(s2)} - {{{f(sum(x))}^{{2}}//{N}}} = {f(s,2)}")}</p>'
dp=lambda k:3 if min(abs(abs(Q[k]['stat'])-c) for _,c,_ in Q[k]['res'])<.01 else 2
def S_z1(k,show=None):
    q=Q[k]; return [hyp('μ',f(q['m0']),q['tail']),st(2,'Test',f'one mean, n = {q["n"]}, which is 30 or more: z-test {level(k)}.'),
     st(3,'Calculate',f'x̄ = {f(q["xb"])} (sample), μ₀ = {f(q["m0"])} (claim), S.D. = {f(q["sd"])}, n = {q["n"]}.')+eq(f"z = {{xb - μ_{{0}}//{{σ//√{{n}}}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{{{f(q['sd'])}//√{{{q['n']}}}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}"),compare(k,'z',show)]
def S_z2(k,a='μ₁ − μ₂'):
    q=Q[k]; v1,v2=q['s1']**2/q['n1'],q['s2']**2/q['n2']
    return [hyp(a,'0',q['tail']),st(2,'Test',f'two means, n₁ = {q["n1"]} and n₂ = {q["n2"]}, both 30 or more: z-test {level(k)}.'),
     st(3,'Calculate','the standard error first, then z.')+eq(f"√{{{{σ_{{1}}^{{2}}//n_{{1}}}} + {{σ_{{2}}^{{2}}//n_{{2}}}}}} = √{{{{{f(q['s1'])}^{{2}}//{q['n1']}}} + {{{f(q['s2'])}^{{2}}//{q['n2']}}}}} = √{{{f(v1)} + {f(v2)}}} = {f(q['se'])}")
     +eq(f"z = {{{f(q['x1'])} - {f(q['x2'])}//{f(q['se'])}}} = {{{f(q['x1']-q['x2'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}"),compare(k,'z')]
def S_t1(k):
    q=Q[k]; N=q['n']; h=[hyp('μ',f(q['m0']),q['tail']),st(2,'Test',f'one mean, n = {N}, which is below 30: t-test {level(k)}, {nb(f"d.o.f. = {N} − 1 = {q['df']}")}.')]
    if 'x' in q: c=st(3,'Calculate','raw values are given, so find x̄ and S first.')+spread('',q['x'])+eq(f"S = √{{{{{f(q['ss'])}//{N} - 1}}}} = {f(q['S'])}")+eq(f"t = {{xb - μ_{{0}}//{{S//√{{n}}}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{{{f(q['S'])}//√{{{N}}}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['S']/sqrt(N))}}} = {n(q['stat'],dp(k))}")
    else: c=st(3,'Calculate',f'only the S.D. is given, so use {m("√{n-1}")} = √{N-1}.')+eq(f"t = {{xb - μ_{{0}}//{{s//√{{n-1}}}}}} = {{{f(q['xb'])} - {f(q['m0'])}//{{{f(q['s'])}//√{{{N-1}}}}}}} = {{{f(q['xb']-q['m0'])}//{f(q['se'])}}} = {n(q['stat'],dp(k))}")
    return h+[c,compare(k,'t')]
def S_t2(k,A,B,a='μ₁ − μ₂'):
    q=Q[k]; n1,n2=q['n1'],q['n2']
    return [hyp(a,'0',q['tail']),st(2,'Test',f'two separate small groups, equal variances assumed: t-test {level(k)}, {nb(f"d.o.f. = {n1} + {n2} − 2 = {q['df']}")}.'),
     st(3,'Calculate','the mean and the sum of squares of each group, then the shared S, then t.')+spread(A,q['a'],'1')+spread(B,q['b'],'2'),
     eq(f"S = √{{{{{f(q['ss1'],2)} + {f(q['ss2'],2)}//{n1} + {n2} - 2}}}} = √{{{f((q['ss1']+q['ss2'])/q['df'])}}} = {f(q['S'])}"),
     eq(f"t = {{xb_{{1}} - xb_{{2}}//S√{{{{1//n_{{1}}}} + {{1//n_{{2}}}}}}}} = {{{f(q['m1'])} - {f(q['m2'])}//{f(q['S'])}√{{{{1//{n1}}} + {{1//{n2}}}}}}} = {{{f(q['m1']-q['m2'])}//{f(q['se'],4)}}} = {n(q['stat'],dp(k))}"),compare(k,'t')]
def S_pair(k,order,what,rows=(),one=''):
    """rows: the two printed rows again, so that each difference stands under its own pair. one: one subtraction written out."""
    q=Q[k]; N=q['n']; db=q['sum']/N
    return [hyp('μ<sub>d</sub>','0',q['tail']),st(2,'Test',f'{what}: paired t-test {level(k)}, {nb(f"d.o.f. = {N} − 1 = {q['df']}")}.'),
     st(3,'Calculate',f'd = {order} for each pair.')+data(*rows,('d',neg(' '.join(f(v) for v in q['d']))))+(f'<p>{one}</p>' if one else '')+f"<p>{m('Σd = '+f(q['sum']))}, &nbsp;{m('Σd^{2} = '+f(q['sum2']))}, &nbsp;{m(f'db = {{{f(q['sum'])}//{N}}} = {f(db)}')}</p>",
     eq(f"S_{{d}} = √{{{{1//n-1}}(Σd^{{2}} - {{(Σd)^{{2}}//n}})}} = √{{{{1//{N-1}}}({f(q['sum2'])} - {{{par(q['sum'])}^{{2}}//{N}}})}} = {f(q['S'])}")+eq(f"t = {{db//{{S_{{d}}//√{{n}}}}}} = {{{f(db)}//{{{f(q['S'])}//√{{{N}}}}}}} = {{{f(db)}//{f(q['S']/sqrt(N))}}} = {n(q['stat'],dp(k))}"),compare(k,'t')]
def S_F(k):
    q=Q[k]; top,bot=q['top'],q['bot']; rej,rej2=q['rej'],q['rej2']; c,c2,F=f'{q["crit"]:.2f}',f'{q["crit2"]:.2f}',n(q['stat'])
    out=[st(1,'Hypotheses','H₀: σ₁² = σ₂², &nbsp;&nbsp;H₁: σ₁² ≠ σ₂²'),st(2,'Test',f'two variances: F-test at 5%{" (assumed, because no level is given)" if k!="X4F" else ""}.')]
    if rej!=rej2: out.append(box('<b>Read this before you calculate.</b> The answer to this question depends on which table is used. Your sheet compares F with the <b>5%</b> table. The usual rule for H₁: ≠ is the <b>2.5%</b> table, because 5% is split over two sides. The sheet’s rule is used for the exam answer, and step 4 shows both. <b>Ask your teacher which one to write.</b>'))
    out+=[st(3,'Calculate','the mean and the sum of squares of each group, then each variance.')+spread(f'{q["na"]} (1)',q['a'],'1')+spread(f'{q["nb"]} (2)',q['b'],'2'),
     eq(f"S_{{1}}^{{2}} = {{{f(q['ss1'],2)}//{q['n1']} - 1}} = {f(q['v1'],2)} \"      \" S_{{2}}^{{2}} = {{{f(q['ss2'],2)}//{q['n2']} - 1}} = {f(q['v2'],2)}"),
     f'<p class="keep">{top[0]} has the larger variance, so it goes on top. &nbsp;d.o.f. = ({top[1]} − 1, {bot[1]} − 1) = ({top[1]-1}, {bot[1]-1}).</p>'+eq(f"F = {{{f(top[2],2)}//{f(bot[2],2)}}} = {F}")]
    word=lambda x:f'<b>{"Reject" if x else "Accept"}&nbsp;H₀</b>'
    if rej!=rej2: say=st(4,'Compare',fin(f'F = {F}'))+tab(('Rule','Table value','Decision'),('<b>Your sheet:</b> 5% table',c,f'{F} &gt; {c}. {word(rej)}'),('<b>Two-sided:</b> 2.5% table',c2,f'{F} &lt; {c2}. {word(rej2)}'),w=(38,20))
    else: say=st(4,'Compare',fin(f'F = {F}'))+f'<p>At 5%: F = {F} {"&gt;" if rej else "&lt;"} {c}. {word(rej)}.</p><p>The 2.5% table gives {c2}, so the decision is the same with the two-sided rule.</p>'
    return out+[side(say,skew('F',q['crit'],q['stat'],'Shaded = reject H₀ (5% table)'),1.75)]
def S_chi(k,h0,h1,head,parts=None,poi=False,given5=False):
    """parts: the ratio as printed, to show how each expected count is found."""
    q=Q[k]; N=sum(q['o']); rej=q['rej']; fit=poi and not q['given']; lv='at 5%' if given5 else 'at 5% (assumed, because no level is given)'
    out=[st(1,'Hypotheses',f'H₀: {h0} &nbsp;&nbsp;H₁: {h1}'),st(2,'Test',f'counts against a {"Poisson distribution" if poi else "ratio"}: χ² test {lv}.')]
    if poi:
        lam=q['lam']; raw=q['raw']; L=len(raw); j=L-len(q['o'])+1; last=raw[-j:]
        out.append(st(3,'Calculate',f'λ = {f(lam)} is given, and N = Σf = {N}.') if q['given'] else st(3,'Calculate',f'λ first. N = Σf = {N} and Σfx = {q["fx"]}.')+eq(f"λ = {{Σfx//Σf}} = {{{q['fx']}//{N}}} = {f(lam)}"))
        out.append('<p class="keep">Now the expected counts. Start with x = 0, then multiply by '+fr('λ','x+1')+' each time. The last class takes what is left, so that the total is '+str(N)+'.</p>'+eq(f"e(0) = {N} × e^{{-{f(lam)}}} = {f(raw[0],2)}")+eq(f"e(1) = {f(raw[0],2)} × {{{f(lam)}//1}} = {f(raw[1],2)} \"     \" e(2) = {f(raw[1],2)} × {{{f(lam)}//2}} = {f(raw[2],2)}")
          +data(('x',' '.join(map(str,range(L-1)))+f' {L-1}&nbsp;or&nbsp;more'),('e(x)',' '.join(f'{v:.2f}' for v in raw))))
        out.append(f'<p class="keep"><b>Join small classes:</b> the last {j} classes become “{q["labels"][-1]}”, because e must be at least 5. e = {" + ".join(f"{v:.3f}" for v in last)} = {sum(last):.3f}, and the observed counts are joined too.</p>')
        es=[f'{v:.2f}' for v in q['e']]
    else:
        P,tot=parts; assert all(abs(N*a/tot-b)<1e-9 for a,b in zip(P,q['e']))
        out.append(st(3,'Calculate',f'the total is N = {N}. '+(f'The parts of the ratio add up to {f(tot)}.' if tot!=1 else 'The proportions add up to 1.')))
        es=[m(f'{N} × '+(f'{{{f(a)}//{f(tot)}}}' if tot!=1 else f(a))+f' = {f(b)}') for a,b in zip(P,q['e'])]
    rows=J(f'<tr><td>{a}</td><td>{b}</td><td>{e}</td><td>{neg(f(b-c,2))}</td><td>{d:.3f}</td></tr>' for a,b,e,c,d in zip(q['labels'],q['o'],es,q['e'],q['c']))
    out.append(side(f'<table class="c"><tr><th>{head}</th><th>o</th><th>e</th><th>o − e</th><th>{fr("(o-e)^{2}","e")}</th></tr>{rows}<tr class="tot"><td>Total</td><td>{N}</td><td></td><td></td><td>χ² = {q["stat"]:.2f}</td></tr></table>',skew('χ²',q['crit'],q['stat'],'Shaded = reject H₀',w=52),1.6))
    out.append(st(4,'Compare',fin(f'χ² = {q["stat"]:.2f}')+f' &nbsp;d.o.f. = {len(q["o"])} classes − {2 if fit else 1} = {q["df"]}{", because λ came from the data" if fit else ", because λ was given" if poi else ""}.')+f'<p>At 5%: χ² = {q["stat"]:.2f} {"&gt;" if rej else "&lt;"} {q["crit"]:.3f}. <b>{"Reject" if rej else "Accept"}&nbsp;H₀.</b></p>')
    return out

def tuck(steps,look=''):
    """Put the last line of the calculation beside the picture, above the comparison. It saves a page turn between z and the decision."""
    out=[]
    for x in steps:
        if x.startswith('<div class="pics"') and out and out[-1].endswith('</div>') and (i:=out[-1].rfind('<div class="eq">'))>=0:
            j=x.index('>',x.index('<div style="flex:'))+1; x=x[:j]+out[-1][i:]+'@'+x[j:]; out[-1]=out[-1][:i]
        out.append(x)
    if look: k=len(out)-1; out[k:]=[out[k].replace('@',look,1)] if '@' in out[k] else [look,out[k]]
    return [x.replace('@','') for x in out]

# ---------- the first question of each method: what is given, what to find, and the table lookup written out ----------
gf=lambda g,f_:f'<table class="w gf"><tr><th style="width:14%">Given</th><td>{g}</td></tr><tr><th>Find</th><td>{f_}</td></tr></table>'
GIVEN={
 'I.1':gf('claimed mean μ₀ = 800 hours, σ = 40 hours, n = 30, x̄ = 788 hours, four levels','whether the sample gives enough evidence that the mean life differs from 800 hours'),
 'II.1':gf('A: n₁ = 100, x̄₁ = 1190, σ₁ = 90. &nbsp;B: n₂ = 75, x̄₂ = 1230, σ₂ = 120 (all in hours). Levels 5% and 1%','whether the two mean lifetimes differ'),
 'III.1':gf('6 times in minutes, claimed mean μ₀ = 20. No level, so 5% is assumed','whether the mean time differs from 20 minutes. x̄ and S must be calculated first'),
 'III.2':gf('μ₀ = 1120 hours, S.D. = 125 hours, n = 8, x̄ = 1070 hours, levels 5% and 1%','(a) whether the mean has changed, (b) whether it has decreased'),
 'IV.1':gf('9 marks from class A, 6 marks from class B, level 1%, equal variances','whether the two mean marks differ'),
 'V.1':gf('10 items, each weighed on scale I and on scale II, level 5%','whether the two scales give different weights on average'),
 'VI.1':gf('8 values from the south, 9 from the north. No level, so 5% is assumed','whether the two variances differ'),
 'VII.1':gf('observed counts 220, 170, 90, 20 and the ratio 4 : 3 : 2 : 1. No level, so 5% is assumed','whether the counts fit the ratio'),
 'VII.7':gf('how often each x from 0 to 7 was observed. No level, so 5% is assumed','λ, the expected counts, and whether they fit')}
LOOK={
 'I.1':f'two-tailed at 5%, so each side gets {fr("0.05","2")} = 0.025. The area to the left is 0.975, which gives z = 1.96. In the same way: 1% gives 2.58, 10% gives 1.645 and 15% gives 1.44.',
 'II.1':'two-tailed, as in I.1: 1.96 at 5% and 2.58 at 1%.',
 'III.1':'two-tailed at 5%, so column 0.025. d.o.f. = 5, so row 5. The value is 2.571.',
 'III.2':'(b) is left-tailed, so the level is not split. In row 7, column 0.05 gives 1.895 and column 0.01 gives 2.998.',
 'IV.1':'two-tailed at 1%, so column 0.005. d.o.f. = 13, so row 13. The value is 3.012.',
 'V.1':'two-tailed at 5%, so column 0.025. d.o.f. = 9, so row 9. The value is 2.262.',
 'VI.1':'column 7 (top), row 8 (bottom). The 5% table gives 3.50 and the 2.5% table gives 4.53.',
 'VII.1':'d.o.f. = 4 − 1 = 3, so row 3, column 0.05. The value is 7.815.',
 'VII.7':'6 classes are left. One is lost for the total and one for λ, so d.o.f. = 4. Row 4, column 0.05 gives 9.488.'}
assert (TC(.025,5),TC(.05,7),TC(.01,7),TC(.005,13),TC(.025,9),CC(.05,3),CC(.05,4))==('2.571','1.895','2.998','3.012','2.262','7.815','9.488') and Q['VII7']['df']==4
TITLE={'I':'z-test, one mean','II':'z-test, two means','III':'t-test, one mean','IV':'t-test, two means','V':'Paired t-test','VI':'F-test, two variances','VII':'χ² goodness of fit'}
def ask(no,q,tests,how,steps,ans,star=0,note=''):
    steps=tuck(steps,f'<p class="keep"><b>Table lookup:</b> {LOOK[no]}</p>' if no in LOOK else '')
    return item(no,q,think(tests,how)+GIVEN.get(no,'')+J(steps),ans,star,note,split=True,title=TITLE[no.split('.')[0]])

# ---------- Part 2 ----------
sec=lambda t,page,clue:f'<h3>{t} <span class="src">(sheet, page{"s" if "and" in page else ""} {page})</span></h3><p class="keep"><b>How to recognise it:</b> {clue}</p>'
sol='<h2 class="new">Part 2. Question bank, solved</h2>'+p('The questions keep the wording and the numbers of your sheet. Only spelling slips are corrected. <b>The grey box is for understanding. In the exam, write what comes below it.</b> The first question of each method shows every step, with the table lookup. The sheet gives no marks, so ask your teacher how much each question carries.')

sol+=sec('Section I. z-test, one mean','1','one group, 30 or more values, compared with one claimed mean.')
sol+=ask('I.1','The length of life X of certain computers is approximately normally distributed with mean 800 hours and S.D. 40 hours. If a random sample of 30 computers has an average life of 788 hours, test the null hypothesis that μ = 800 hours at (a) 5% (b) 1% (c) 10% (d) 15% level of significance.',
 'whether you know what the level of significance changes.','the level changes only the table value, so calculate z <b>once</b> and compare it four times. “μ = 800” names no direction, so what would be evidence against it: too high, too low, or both? A higher level means you accept more risk of a Type I error (rejecting a true claim). Does that make the accepted range wider or narrower?',
 S_z1('I1',[1.44,1.96]),'at 5%, 1% and 10% there is not enough evidence that the mean life differs from 800 hours, so μ = 800 is accepted. At 15% it is rejected.',1,'At 10% it is very close: 1.643 against 1.645. That is why z needs three decimals here. With z rounded to 1.64 you could not be sure.')
sol+=ask('I.2','Mice with an average lifespan of 32 months will live up to 40 months when fed by a certain nutritious food. If 64 mice fed on this diet have an average lifespan of 38 months and standard deviation of 5.8 months, is there any reason to believe that average lifespan is less than 40 months?',
 'whether you can pick the claimed mean when the question gives extra numbers.','there are three averages. 32 months is for mice <b>without</b> the food, so it is not used. The claim about the food is 40, and the sample gave 38. Which result would be evidence for “less than 40”: a high mean or a low one?',
 S_z1('I2'),'yes. At 5% there is enough evidence that the average lifespan is less than 40 months.',1)
sol+=ask('I.3','A machine runs on an average of 125 hours/year. A random sample of 49 machines has an annual average use of 126.9 hours with standard deviation 8.4 hours. Does this suggest to believe that machines are used on the average more than 125 hours annually at 0.05 level of significance?',
 'whether you see that “the sample is higher” is not proof.','126.9 is above 125, but another sample of 49 machines would give a slightly different average. The usual luck here is '+m('{8.4//√{49}} = 1.2')+' hours. The gap is 1.9 hours. Is that far enough? Only a high mean supports “more than”.',
 S_z1('I3'),'no. At 5% there is not enough evidence that the machines are used more than 125 hours a year.',1)
sol+=ask('I.4','A company claims that the mean thermal efficiency of diesel engines produced by them is 32.3%. To test this claim, a random sample of 40 engines were examined which showed the mean thermal efficiency of 31.4% and S.D. of 1.6%. Can the claim be accepted or not, at 0.01 L.O.S.?',
 'choosing two-tailed when no direction is named, and handling a negative z.','“can the claim be accepted” only asks if the mean is 32.3 or not. Too high or too low would both disprove it. The % signs are just the unit of efficiency, so use 31.4, 32.3 and 1.6 as they are.',
 S_z1('I4'),'no, the claim cannot be accepted. At 1% there is enough evidence that the mean efficiency is not 32.3%. The sample mean is lower.')
sol+=ask('I.5','It has previously been recorded that the average depth of ocean at a particular region is 67.4 fathoms. Is there reason to believe this at 0.01 L.O.S. if the readings at 40 random locations in that particular region showed a mean of 69.3 with S.D. of 5.4 fathoms?',
 'using the level the question gives, not the usual 5%.','“believe this” means: is the mean still 67.4? Which means would speak against it: larger ones, smaller ones, or both? Then look at the level. 0.01 asks for stronger evidence than the usual 0.05, so the table value is not 1.96.',
 S_z1('I5'),'yes, 67.4 fathoms can still be believed. At 1% there is not enough evidence that the mean depth differs from it.',0,'At 5% the decision would change, because 2.23 is above 1.96. The level must be fixed before you calculate.')
sol+=ask('I.6','A company producing computers states that the mean lifetime of its computers is 1600 hours. Test this claim at 0.01 L.O.S. against the A.H.: μ &lt; 1600 hours if 100 computers produced by this company have mean lifetime of 1570 hours with S.D. of 120 hours.',
 'reading the short forms.','<b>A.H.</b> means alternative hypothesis, so H₁ is already given: μ &lt; 1600. That is left-tailed. The one-tailed value at 1% is 2.33, not 2.58. Put the minus sign on it yourself.',
 S_z1('I6'),'the claim is rejected. At 1% there is enough evidence that the mean lifetime is less than 1600 hours.')
sol+=ask('I.7','A manufacturer of tyres guarantees that the average lifetime of its tyres is more than 28000 miles. If 40 tyres of this company tested yield a mean lifetime of 27463 miles with S.D. of 1348 miles, can the guarantee be accepted at 0.01 L.O.S.?',
 'turning a guarantee into the correct H₁.','the words “more than” are in the question, but look at what would <b>break</b> the guarantee: a mean that is too <b>low</b>. The sample mean, 27463, is below 28000. So test if it is far enough below: H₁ is μ &lt; 28000.',
 S_z1('I7'),'no, the guarantee cannot be accepted. At 1% there is enough evidence that the mean lifetime is below 28000 miles.')

sol+=sec('Section II. z-test, two means','2','two separate groups, each with 30 or more values.')
sol+=ask('II.1','In a random sample of 100 tube lights produced by company A, the mean lifetime (mlt) of tube light is 1190 hours with standard deviation of 90 hours. Also in a random sample of 75 tube lights from company B the mean lifetime is 1230 hours with standard deviation of 120 hours. Is there a difference between the mean lifetimes of the two brands of tube lights at a significance level of (a) 0.05 (b) 0.01?',
 'the two-mean formula, with two levels.','nobody claims a number of hours here. The claim is “no difference”, so H₀ is μ₁ − μ₂ = 0. “Is there a difference” names no direction, so two-tailed. You calculate z once. Then ask twice: is it far enough out for 5%, and is it far enough out for the stricter 1%? The two answers do not have to agree.',
 S_z2('II1'),'(a) at 5% there is enough evidence that the mean lifetimes differ. (b) At 1% there is not enough evidence of a difference.',1)
sol+='<section class="q sol"><p class="ask"><span class="no">II.2</span> <b>z-test, two means</b></p><p>To test the effects of a new pesticide on rice production, a farm land was divided into 60 units of equal areas, all portions having identical qualities as to soil, exposure to sunlight etc. The new pesticide is applied to 30 units while old pesticide to the remaining 30. Is there reason to believe that the new pesticide is better than the old pesticide if the mean number of kgs of rice harvested/units using new pesticide (N.P.) is 496.31 with S.D. of 17.18 kgs? Test at a level of significance (a) 0.05 (b) 0.01.</p>'+think('a right-tailed test for two means, because of the word “better”.','the formula needs a mean and an S.D. for <b>both</b> pesticides. The sheet gives them only for the new one.')+p('<b>This question cannot be solved as printed.</b> The mean and the S.D. for the old pesticide, x̄₂ and σ₂, are missing. Ask your teacher for them.','<b>What can be written now:</b> H₀: μ₁ − μ₂ = 0, H₁: μ₁ − μ₂ &gt; 0 (right-tailed), z-test, n₁ = n₂ = 30, critical values 1.645 (5%) and 2.33 (1%). Then put the two missing numbers into:')+eq('z = {496.31 - xb_{2}//√{{17.18^{2}//30} + {σ_{2}^{2}//30}}}')+p('Question II.2G below is the same kind of question with all its numbers.')+'</section>'
sol+=ask('II.2G','<span class="src">(From your 23 Dec study guide, page 30. Not in the sheet.)</span> A new fertilizer was applied to 30 squares of land and the old one to another 30. The new one gave a mean of 18.2 sacks per square with S.D. 0.63. The old one gave 17.8 with S.D. 0.54. At the 0.01 level, test the hypothesis that the new fertilizer is better than the old one.',
 'the same as II.2, with every number given.','“better” means a larger harvest, so take the new fertilizer as group 1. Then a positive z supports the claim, and the test is right-tailed. The gap of 0.4 sacks looks small, but the S.D.s are small too.',
 S_z2('II2G'),'yes. At 1% there is enough evidence that the new fertilizer gives a larger mean harvest.')
sol+=ask('II.3','A random sample of 40 ‘geysers’ produced by company A have a mean lifetime (mlt) of 647 hours of continuous use with a S.D. of 27 hours, while a sample of 40 produced by another company B have mlt of 638 hours with S.D. 31 hours. Does this substantiate the claim of company A that their ‘geysers’ are superior to those produced by company B at (a) 0.05 (b) 0.01 L.O.S.?',
 'testing a claim of “superior”.','substantiate means support with evidence. Company A says its geysers last <b>longer</b>, so H₁ is μ₁ − μ₂ &gt; 0 with A as group 1. A’s mean is 9 hours higher. The test asks if 9 hours is more than luck could give.',
 S_z2('II3'),'no. At 5% and at 1% there is not enough evidence that company A’s geysers last longer.',1)
sol+=ask('II.4','Test the N.H.: μ<sub>A</sub> − μ<sub>B</sub> = 0 against the A.H.: μ<sub>A</sub> − μ<sub>B</sub> ≠ 0 at 0.01 L.O.S. for the following data.<table class="d"><tr><th></th><th>Sample size</th><th>Mean (kgs)</th><th>S.D. (kgs)</th></tr><tr><th>Type A</th><td>40</td><td>247.3</td><td>15.2</td></tr><tr><th>Type B</th><td>30</td><td>254.1</td><td>18.7</td></tr></table>',
 'the formula alone, because both hypotheses are given.','<b>N.H.</b> is H₀ and <b>A.H.</b> is H₁. The ≠ sign makes it two-tailed. A − B is negative here, and that is fine: only the distance from 0 matters.',
 S_z2('II4','μ<sub>A</sub> − μ<sub>B</sub>'),'at 1% there is not enough evidence that the means of type A and type B differ, so H₀ is accepted.',0,'The sheet heads the third column “Mts (kgs)”. It is read here as the mean.')
sol+=ask('II.5','If a random sample data show that 42 men earn on the average x̄₁ = 744.85 with S.D. s₁ = 397.7 while 32 women earn on the average x̄₂ = 516.78 with S.D. s₂ = 162.523, test at 0.05 level of significance whether the average income for men and women is same or not.',
 'careful calculation with awkward numbers.','“same or not” is two-tailed. Work out each part under the root separately. The men’s incomes vary much more, so their part is the larger one.',
 S_z2('II5'),'not the same. At 5% there is enough evidence that the average incomes of men and women differ. The men’s sample mean is higher.')

sol+=sec('Section III. t-test, one mean','3','one group with fewer than 30 values, compared with one claimed mean.')
sol+=ask('III.1','An ambulance service company claims that on an average it takes 20 minutes between a call for an ambulance and the patient’s arrival at the hospital. If in 6 calls the time taken (between a call and arrival at hospital) are 27, 18, 26, 15, 20 and 32, can the company’s claim be accepted?',
 'starting from raw values.','nothing is worked out for you, so first find the mean and S from the 6 times. Because S uses n − 1, divide it by √n. The mean is 23, which is 3 minutes above the claim, but the times jump between 15 and 32. Is a gap of 3 large, compared with so much variation?',
 S_t1('III1'),'yes, the claim of 20 minutes can be accepted. At 5% there is not enough evidence that the mean time differs from it.',1)
sol+=ask('III.2','Mean lifetime of computers manufactured by a company is 1120 hours with standard deviation of 125 hours. (a) Test the hypothesis that mean lifetime of computers has not changed if a sample of 8 computers has a mean life time of 1070 hours. (b) Is there decrease in mlt? Use (i) 5% (ii) 1% L.O.S.',
 'how H₁ changes the test when the data stay the same.','(a) “has not changed” could fail in both directions. (b) “decrease” names one direction. The data are the same, so t is the same. What changes? The S.D. is given, not worked out from raw values, so choose the formula with n − 1 under the root.',
 ['<p class="keep"><b>(a) Has it changed?</b></p>']+S_t1('III2a')+['<p class="keep"><b>(b) Has it decreased?</b> The value of t is the same.</p>',hyp('μ','1120','left'),compare('III2b','t')],'(a) at 5% and at 1% there is not enough evidence that the mean lifetime has changed. (b) At both levels there is not enough evidence of a decrease either.',0,f'<b>About the S.D.:</b> the question does not say how 125 was found. These notes use your sheet’s formula for a given S.D. If 125 was found with n − 1, divide by √8 instead: t = {n(-50/(125/sqrt(8)))}, and every decision stays the same.')
sol+=ask('III.3','An auditor claims that he takes on an average 10.5 days to file income tax returns (I.T. returns). Can this claim be accepted if a random sample shows that he took 13, 19, 15, 10, 12, 11, 14, 18 days to file I.T. returns? Use (a) 0.01 (b) 0.05 L.O.S.',
 'raw values again, now with two levels.','find the mean and S from the 8 values, as in III.1. Calculate t once and compare it twice. Which of the two levels asks for stronger evidence?',
 S_t1('III3'),'(a) at 1% the claim of 10.5 days is accepted, because there is not enough evidence against it. (b) At 5% it is rejected. There is enough evidence that the mean is not 10.5 days.')
sol+=ask('III.4','If 5 pieces of certain ribbon selected at random have mean breaking strength of 169.5 pounds with S.D. of 5.7, do they conform to the specification mean breaking strength of 180 pounds?',
 'choosing the formula when only the S.D. is given.','“conform to the specification” asks if the mean is 180 or not, so two-tailed. There are no raw values, only the S.D., so use the formula with √(n − 1). With only 5 pieces, will the table value be larger or smaller than 1.96?',
 S_t1('III4'),'no, they do not conform. At 5% there is enough evidence that the mean breaking strength is not 180 pounds. The sample mean is lower.',1)
sol+=ask('III.5','In a random sample of 10 bolts produced by a machine the mean length of bolt is 0.53 mm and S.D. 0.03 mm. Can we claim from this that the machine is in proper working order if in the past it produced bolts of length 0.50 mm? Use (a) 0.05 (b) 0.01 L.O.S.',
 'translating “proper working order” into a hypothesis.','the machine works properly if the mean is still 0.50. Bolts that are too long or too short are both faults, so two-tailed. 0.03 appears twice, as the S.D. and as the gap 0.53 − 0.50. They are different things.',
 S_t1('III5'),'(a) at 5% no. There is enough evidence that the mean length is no longer 0.50 mm. (b) At 1% yes. There is not enough evidence that the mean length has changed.',0,'The test looks only at the mean length. It says nothing about other faults of the machine.')

sol+=sec('Section IV. t-test, two means','4 and 5','two different groups, each with fewer than 30 values.')
sol+=ask('IV.1','In a mathematics examination 9 students of class A and 6 students of class B obtained the following marks. Test at 1% L.O.S. whether the performance in mathematics is same or not for the two classes A and B. Assume that the samples are drawn from normal populations having same variance.'+data(('A','44 71 63 59 68 46 69 54 48'),('B','52 70 41 62 36 50')),
 'recognising two separate groups.','different students are in each class, and there are 9 and 6 of them, so they cannot be pairs. “Having same variance” is the condition that lets you use one shared S. “Same or not” is two-tailed.',
 S_t2('IV1','Class A','Class B'),'H₀ is accepted: at 1% there is not enough evidence that the mean marks of the two classes differ.',1)
sol+=ask('IV.2','Out of random sample of 9 mice, suffering with a disease, 5 mice were treated with a new serum while the remaining were not treated. From the time commencement of experiment, the following are the survival times:'+data(('Treatment','2.1 5.3 1.4 4.6 0.9'),('No treatment','1.9 0.5 2.8 3.1'))+'Test whether the serum treatment is effective in curing the disease at 5% L.O.S., assuming that the two distributions are normally distributed with equal variances.',
 'turning “effective” into H₁.','if the serum works, treated mice live <b>longer</b>. So take the treated mice as group 1 and use H₁: μ₁ − μ₂ &gt; 0. The means are not whole numbers here, so use the shortcut '+m('Σx^{2} - {(Σx)^{2}//n}')+'.',
 S_t2('IV2','Treatment','No treatment'),'no. At 5% there is not enough evidence that the serum makes the mice live longer.',1)
sol+=ask('IV.3','Random samples of specimens of coal from two mines A and B are drawn and their heat producing capacity (in millions of calories/ton) were measured yielding the following results:'+data(('Mine A','8350 8070 8340 8130 8260'),('Mine B','7900 8140 7920 7840 7890 7950'))+'Is there significant difference between the means of these two samples at 1% L.O.S.?',
 'the same method with large numbers.','do not square 8350. The means are whole numbers, 8230 and 7940, so use the small differences: 8350 − 8230 = 120, and so on. “Significant difference” is two-tailed.',
 S_t2('IV3','Mine A','Mine B'),'yes. At 1% there is enough evidence that the means of the two mines differ.',0,'The same numbers come back in VI.2, with a different question. The theory compares the two.')
sol+=ask('IV.4','To determine whether vegetarian and non-vegetarian diets effects significantly on increase in weight a study was conducted yielding the following data of gain in weight.'+data(('Veg','34 24 14 32 25 32 30 24 30 31 35 25'),('Non-veg','22 10 47 31 44 34 22 40 30 32 35 18 21 35 29'))+'Can we claim that the two diets differ pertaining to weight gain, assuming that samples are drawn from normal populations with same variance?',
 'careful work with longer lists.','count the values first: 12 and 15. “Differ” is two-tailed. The means are 28 and 30. The non-vegetarian gains are much more spread out, from 10 to 47. What does a large spread do to t?',
 S_t2('IV4','Veg','Non-veg'),'no. At 5% there is not enough evidence that the two diets differ in weight gain.')
sol+=ask('IV.5','A group of 10 rats fed on a diet A and another group of 8 rats fed on a different diet B recorded the following increase in weights.'+data(('Diet A','5 6 8 1 12 4 3 9 6 10'),('Diet B','2 3 6 8 10 1 2 8'))+'Does it show the superiority of diet A over that of B?',
 'a one-tailed test with two groups.','“superiority of A over B” has a direction: A gives <b>more</b> weight. So H₁ is μ₁ − μ₂ &gt; 0, and the 5% value is read one-tailed.',
 S_t2('IV5','Diet A','Diet B'),'no. At 5% there is not enough evidence that diet A is superior to diet B.')
sol+=ask('IV.6','A group of 5 patients treated with medicine “A” weigh 42, 39, 48, 60, and 41 kgs. A second group of 7 patients from the same hospital treated with medicine “B” weigh 38, 42, 56, 64, 68, 69 and 62 kgs. Do you agree with the claim that the medicine “B” increases the weight significantly?',
 'choosing which group comes first.','the claim is that <b>B</b> is higher. Take B as group 1, so that a positive t supports the claim and the test is right-tailed. “From the same hospital” does not make them pairs. They are different patients.',
 S_t2('IV6','Medicine B','Medicine A'),'no. At 5% there is not enough evidence that medicine B gives a higher weight.')

sol+=sec('Section V. Paired t-test','6','the same people or items are measured twice.')
sol+=ask('V.1','Use paired sample test at 0.05 L.O.S. to test from the following data whether the differences of means of the weights obtained by two different scales (weighing machines) is significant.'+data(('Scale I','11.23 14.36 8.33 10.50 23.42 9.15 13.47 6.47 12.40 19.38'),('Scale II','11.27 14.41 8.35 10.52 23.41 9.17 13.52 6.46 12.45 19.35')),
 'why pairing is needed.','ten items are each weighed on both scales. The items differ a lot, from 6 to 23, but the two readings of one item differ by at most 0.05. Only the differences tell you about the scales. No direction is named, so two-tailed.',
 S_pair('V1','I − II','the same 10 items on two scales',(('Scale I','11.23 14.36 8.33 10.50 23.42 9.15 13.47 6.47 12.40 19.38'),('Scale II','11.27 14.41 8.35 10.52 23.41 9.17 13.52 6.46 12.45 19.35')),'First pair: 11.23 − 11.27 = −0.04. A minus sign means that scale II showed more.'),'no. At 5% there is not enough evidence that the two scales differ.',0,'It is close: 2.21 against 2.262.')
sol+=ask('V.2','The average weekly losses of man-hours due to strikes in an institute before and after a disciplinary program was implemented are as follows. Is there reason to believe that the disciplinary program is effective at 5% L.O.S.?'+data(('Before','45 73 46 124 33 57 83 34 26 17'),('After','36 60 44 119 35 51 77 29 24 11')),
 'deciding what “effective” means here.','these are <b>losses</b>, so the program works if the numbers go <b>down</b>. Take d = before − after. Is a positive d good or bad news? One value got worse (33 to 35). Keep its sign.',
 S_pair('V2','before − after','the losses come in 10 pairs, before and after',(('Before','45 73 46 124 33 57 83 34 26 17'),('After','36 60 44 119 35 51 77 29 24 11')),'First pair: 45 − 36 = 9 hours saved. Fifth pair: 33 − 35 = −2, so 2 hours more were lost.'),'yes. At 5% there is enough evidence that the program reduces the lost hours.',1)
sol+=ask('V.3','The pulsality index (P.I.) of 11 patients before and after contracting a disease are given below. Test at 0.05 L.O.S. whether there is a significant increase of the mean of P.I. values.'+data(('Before','0.4 0.45 0.44 0.54 0.48 0.62 0.48 0.60 0.45 0.46 0.35'),('After','0.5 0.60 0.57 0.65 0.63 0.78 0.63 0.80 0.69 0.62 0.68')),
 'the order of subtraction.','“increase” means after is larger than before, so take d = after − before and use a right-tailed test. Every one of the 11 patients went up. What does that tell you about the size of t?',
 S_pair('V3','after − before','the same 11 patients, before and after'),'yes. At 5% there is enough evidence of an increase in the mean P.I.')
sol+=ask('V.4','The blood pressure (B.P.) of 5 women before and after intake of a certain drug are given below. Test at 1% L.O.S. whether there is significant change in B.P.'+data(('Before','110 120 125 132 125'),('After','120 118 125 136 121')),
 'a two-tailed test with pairs.','“change” can be up or down, so two-tailed. The differences are 10, −2, 0, 4 and −4. Do they point one way? A difference of 0 still counts as one of the 5 pairs.',
 S_pair('V4','after − before','the same 5 women, before and after'),'no. At 1% there is not enough evidence of a change in B.P.',1)
sol+=ask('V.5','Marks obtained in mathematics by 11 students before and after intensive coaching are given below. Test at 5% L.O.S. whether the intensive coaching is useful.'+data(('Before','24 17 18 20 19 23 16 18 21 20 19'),('After','24 20 22 20 17 24 20 20 18 19 22')),
 'the same method as V.3, with mixed differences.','“useful” means marks go up, so take d = after − before and use a right-tailed test. The average gain is 1 mark, but some students lost marks. The test decides if a gain of 1 is more than luck.',
 S_pair('V5','after − before','the same 11 students, before and after'),'no. At 5% there is not enough evidence that the coaching raises the marks.')

r=Q['VI3t']; assert r['res'][0][2] and not Q['VI3']['rej']
sol+=sec('Section VI. F-test, two variances','7','the question asks about variances, or how much the values vary.')
sol+=ask('VI.1','The household net expenditure on health care in south and north India, in two samples of households, expressed as percentage of total income is shown in the following table:'+data(('South','15 8 3.8 6.4 27.4 19 35.3 13.6'),('North','18.8 23.1 10.3 8 18 10.2 15.2 19 20.2'))+'Test the equality of variances of household’s net expenditure on health care in south and north India.',
 'comparing spread, not averages.','look at the data first. The south goes from 3.8 to 35.3, the north only from 8 to 23.1. Which group will go on top? The test asks if its variance is larger than luck can explain. The percentages here are ordinary measurements, not counts, so this is not a χ² question.',
 S_F('VI1'),'<b>by your sheet’s rule</b>, at 5% there is enough evidence that the variances of the expenditure in south and north India are not equal.',1,'<b>With the two-sided rule</b> the answer is the opposite: at 5% there is not enough evidence that the variances differ. Write the rule your teacher uses.')
sol+=ask('VI.2','Can we conclude that the two population variances are equal for the following data of post graduates passed out from a state and private university?'+data(('State','8350 8260 8130 8340 8070'),('Private','7890 8140 7900 7950 7840 7920')),
 'the F-test with large numbers.','the means are 8230 and 7940, so work with small differences such as 8350 − 8230 = 120. Find both variances before you decide which goes on top.',
 S_F('VI2'),'yes, equal variances can be accepted. At 5% there is not enough evidence that they differ.',0,'The same numbers appear in IV.3, where the question is about the means.')
sol+=ask('VI.3','Is there reason to believe that the life expected in south and north India is same or not from the following data?'+data(('South','34 39.2 46.1 48.7 49.4 45.9 55.3 42.7 43.7'),('North','49.7 55.4 57 54.2 50.4 44.2 53.4 57.5 61.9 56.6 58.2')),
 'the F-test, but the wording is unclear.','“life expected is same” can mean two things. Is the <b>spread</b> of the values the same? The question is printed in the F-test section, so this is part (a). Or is the <b>average</b> the same? That is part (b), and it needs another test. Ask your teacher which one is wanted.',
 ['<p class="keep"><b>(a) Is the spread the same? F-test</b></p>']+S_F('VI3')+['<p class="keep"><b>(b) Is the average life the same? t-test, two means</b></p>'+st(1,'Hypotheses','H₀: μ₁ − μ₂ = 0, &nbsp;&nbsp;H₁: μ₁ − μ₂ ≠ 0 &nbsp;(two-tailed)')+st(2,'Test',f'two separate small groups, equal variances assumed: t-test at 5% (assumed), d.o.f. = 9 + 11 − 2 = {r["df"]}. The F-test in (a) gave no evidence against equal variances.')+st(3,'Calculate','the sums of squares are already in (a).')
 +eq(f"S = √{{{{{f(r['ss1'],2)} + {f(r['ss2'],2)}//9 + 11 - 2}}}} = {f(r['S'])} \"     \" t = {{{f(r['m1'])} - {f(r['m2'])}//{f(r['S'])}√{{{{1//9}} + {{1//11}}}}}} = {n(r['stat'])}")+compare('VI3t','t')],
 '(a) at 5% there is not enough evidence that the variances of life expected differ. (b) At 5% there is enough evidence that the average life is not the same. The sample mean is higher in the north.')

sol+=sec('Section VII. χ² goodness of fit','8 and 9','counts, compared with a ratio or a Poisson distribution.')
H=lambda r:(f'the data follow {r}.','they do not.')
sol+=ask('VII.1','A sample analysis of examination results of 500 students was made. It was found that 220 students had failed, 170 had secured third class, 90 had secured second class and 20 had secured first class. Do these figures support the general examination result which is in the ratio 4:3:2:1 for the respective categories?',
 'the basic χ² method, from ratio to expected counts.','“respective” means the ratio is in the same order: failed 4, third class 3, second class 2, first class 1. If the ratio were true, how many of the 500 would fall in each class? Those are the expected counts.',
 S_chi('VII1',*H('4 : 3 : 2 : 1'),'Result',([4,3,2,1],10)),'no. At 5% there is enough evidence that the results do not follow 4 : 3 : 2 : 1.',1,'Look at the last column to see why: first class adds 18 out of 23.67. Only 20 students got it, when 50 were expected.')
sol+=ask('VII.2','In a Mendelian experiment on breeding, four types of plants are expected to occur in the proportion 9:3:3:1. The observed frequencies are 891 round and yellow, 316 wrinkled and yellow, 290 round and green, and 119 wrinkled and green. Find the Chi-square value and examine the correspondence between the theory and the experiment.',
 'finding the total yourself.','the total is not given, so add the counts: 891 + 316 + 290 + 119 = 1616. “Examine the correspondence” means: does the experiment agree with the theory?',
 S_chi('VII2',*H('9 : 3 : 3 : 1'),'Type',([9,3,3,1],16)),'χ² = 4.68. At 5% the experiment is consistent with the theory. The gaps could be luck.')
sol+=ask('VII.3','A machine is supposed to mix peanuts, hazelnuts, cashews and pecans in the ratio 5:2:2:1. A can containing 500 of these mixed nuts was found to have 269 peanuts, 112 hazelnuts, 74 cashews and 45 pecans. Can we conclude that the machine is mixing the nuts in the stated ratio?',
 'the same method as VII.1.','no single number looks terrible, so you cannot decide by eye. χ² adds up all the gaps and gives one number to compare with the table.',
 S_chi('VII3',*H('5 : 2 : 2 : 1'),'Nut',([5,2,2,1],10)),'no. At 5% there is enough evidence that the machine does not mix the nuts in the stated ratio.')
sol+=ask('VII.4','It is believed that the proportion of people with A, B, O and AB blood types in a population are respectively 0.4, 0.2, 0.3 and 0.1. When 400 randomly picked people were examined, the number of persons with these types was observed to be 148, 96, 106 and 50 respectively. Test the hypothesis that these data bear out the stated belief.',
 'using proportions instead of a ratio.','0.4 + 0.2 + 0.3 + 0.1 = 1, so just multiply each proportion by 400. “Bear out” means support. Keep the order A, B, O, AB.',
 S_chi('VII4',*H('0.4 : 0.2 : 0.3 : 0.1'),'Type',([.4,.2,.3,.1],1)),'no. At 5% there is enough evidence against the stated belief.')
sol+=ask('VII.5','Genetic theory states that children having one parent of blood type M and other blood type N will always be one of three types M, MN, N and that the proportions of these types will on average be 1 : 2 : 1. A report states that out of 300 children having one M parent and one N parent, 30% were found to be of type M, 45% of type MN and remainder of type N. Find the Chi-square value and examine the correspondence between the theory and the experiment.',
 'the percentage trap.','χ² needs <b>counts</b>. Change the percentages first: 30% of 300 = 90 and 45% of 300 = 135. The remainder is 25%, which is 75. If you put 30, 45 and 25 into the formula, the answer is 3 times too small.',
 S_chi('VII5',*H('1 : 2 : 1'),'Type',([1,2,1],4)),'χ² = 4.50. At 5% the report is consistent with the theory.')
sol+=ask('VII.6','Among 64 off-springs of a certain cross between pigs, 34 were red, 10 were black and 20 were white. According to a genetic model, these numbers should be in proportions 9:3:4. Is the data consistent with the model at 5% level?',
 'the same method with three classes.','“consistent with the model” means that the gaps are small enough to be luck. There are three classes, so there are 2 degrees of freedom.',
 S_chi('VII6',*H('9 : 3 : 4'),'Colour',([9,3,4],16),given5=True),'yes. At 5% the data are consistent with the model.')
P=('the data follow a Poisson distribution.','they do not.')
sol+='<p class="keep"><b>For the Poisson questions:</b> the tables show e with two decimals, but χ² is calculated with the unrounded values. If you use the printed decimals, your last digit may differ.</p>'
sol+=ask('VII.7','In 1000 extensive sets of trials for an event of small probability, the frequency f<sub>o</sub> of the number x of seeds proved to be'+data(('x','0 1 2 3 4 5 6 7'),('f','304 366 210 80 28 9 2 1'))+'Fit a Poisson distribution to the data and test the goodness of fit.',
 'the full Poisson method.','read the table first: x was 0 in 304 of the sets, 1 in 366 of them, and so on. “Fit” means find λ and the expected counts. “Test” means do χ² with them. Σfx = 0 × 304 + 1 × 366 + 2 × 210 + 3 × 80 + 4 × 28 + 5 × 9 + 6 × 2 + 7 × 1 = 1202.',
 S_chi('VII7',*P,'x',poi=True),'at 5% the data are consistent with a Poisson distribution with λ = 1.202. The fit is good.',1)
sol+=ask('VII.8','The number of cars passing a given point in 100 five second intervals was observed as follows.'+data(('No. of cars','0 1 2 3 4 5'),('No. of intervals','40 30 14 6 5 5'))+'Fit a Poisson distribution and test for its goodness of fit.',
 'joining classes correctly.','40 intervals had no car, 30 had one car, and so on, so f is the number of intervals. After joining there are only 4 classes. Count them <b>after</b> joining to get the degrees of freedom.',
 S_chi('VII8',*P,'x',poi=True),'at 5% there is enough evidence that the data do not follow a Poisson distribution. The fit is not good.')
sol+=ask('VII.9','Test for goodness of fit of a Poisson distribution at 5% L.O.S. to the following frequency distribution:'+data(('No. of patients arriving/hour (x)','0 1 2 3 4 5 6 7 8'),('Frequency','52 151 130 102 45 12 5 1 2')),
 'the same method with more classes.','the total number of hours is not given. Add the frequencies to get N = 500. Then find λ, the average number of patients in an hour.',
 S_chi('VII9',*P,'x',poi=True,given5=True),'at 5% the data are consistent with a Poisson distribution. The fit is good.')
sol+=ask('VII.10','It is desired to test whether the number of gamma rays emitted per second by a certain radioactive substance is a random variable having the Poisson distribution with mean 2.4. Use the following data obtained for 300 one-second intervals to test this null hypothesis.'+data(('Number of gamma rays','0 1 2 3 4 5 6 7&nbsp;or&nbsp;more'),('Frequency','18 48 66 74 44 35 10 5')),
 'the degrees of freedom when λ is <b>given</b>.','the question fixes the mean at 2.4, so do not calculate λ. You then lose only one degree of freedom, for the total. The answer is about “Poisson with mean 2.4”, not about Poisson in general.',
 S_chi('VII10','the data follow a Poisson distribution with mean 2.4.','they do not.','x',poi=True),'at 5% there is enough evidence that the data do not follow a Poisson distribution with mean 2.4.',1)

# ---------- exam practice ----------
def marks(steps,*ks):
    """Marks for each step. A mark never stands on another page than its step."""
    assert len(ks)==len(steps),(len(ks),len(steps)); out='';carry=0
    for k,x in zip(ks,tuck(steps)):
        carry+=k
        if x: out+=f'<div class="step">{mk(carry) if carry else ""}{x}</div>'; carry=0
    assert not carry; return out
words=lambda t:f'<p>{mk(1)}<b>5. In words:</b> {t}</p>'
X4b=S_t2('X4','Program A','Program B'); X4b=[X4b[0],X4b[1],'<p class="keep"><b>3. Calculate:</b> the means and sums of squares are already in (a).</p>'+X4b[3],*X4b[4:]]
practice=exam([('5 marks each',[
('1',5,'A website takes 200 ms on average to respond. After an update, 64 requests average 192 ms with S.D. 30 ms. Has the response time decreased? Test at 5% and 1%.',
 think('one mean, large sample, one-tailed, with two levels.','n = 64, so z. Which means would show a decrease? That gives the tail, and the sign of the table value.')+marks(S_z1('X1'),1,0,2,1)+words('at 5% there is enough evidence that the response time has decreased. At 1% there is not enough evidence of a decrease.'),
 'you use 1.96 and 2.58. “Decreased” is one-tailed, so the values are −1.645 and −2.33.'),
('2',5,'Six programs are timed in seconds before and after optimisation. Is the optimisation effective at 5%?'+data(('Before','30 25 28 35 40 22'),('After','26 24 25 30 36 23')),
 think('seeing that the data are pairs.','the same six programs are timed twice. “Effective” means the time goes <b>down</b>. Write the order of subtraction first, then decide the tail.')+marks(S_pair('X2','before − after','the same 6 programs, timed twice'),1,0,1,1,1)+words('yes. At 5% there is enough evidence that the optimisation reduces the time.'),
 'you treat the lists as two separate groups. The same six programs are timed twice, so use the paired test.'),
('3',5,'A load balancer should send requests to servers A, B, C and D in the ratio 3 : 3 : 2 : 2. Out of 200 requests they receive 72, 62, 36 and 30. Is it working as designed, at 5%?',
 think('counts against a ratio.','“working as designed” means the counts fit 3 : 3 : 2 : 2. The parts add up to 10, so A should get 3 tenths of the 200 requests.')+marks(S_chi('X3','the requests follow 3 : 3 : 2 : 2.','they do not.','Server',([3,3,2,2],10),given5=True),1,0,0,2,1)+words('yes. At 5% the counts are consistent with the design. The gaps could be luck.'),
 'you decide by looking at the counts. They look uneven, but χ² is below the table value.')]),
('10 marks each',[
('4',10,'Two programs do the same job. Their run times in seconds are given. At 5%, test whether (a) the variances are equal (5), (b) the mean run times are equal (5).'+data(('Program A','12 15 11 14 13'),('Program B','16 14 19 15 17 15')),
 think('why the F-test comes before the t-test.','the t-test for two separate groups <b>assumes</b> equal variances. Part (a) looks for evidence against that. It cannot prove it. The run times are not pairs: there are 5 and 6 of them.')+'<p class="keep"><b>(a) The variances</b></p>'+marks(S_F('X4F'),1,0,1,1,1,1)+'<p><b>5. In words:</b> at 5% there is not enough evidence that the variances differ. So nothing speaks against the assumption in (b).</p><p class="keep"><b>(b) The means</b></p>'+marks(X4b,1,0,1,1,1)+words('at 5% there is enough evidence that the mean run times differ. Program A has the smaller sample mean, so it was faster.'),
 'you put A on top in F because it comes first. The larger variance goes on top, and here that is B.'),
('5',10,'A server is watched for 200 hours and the errors in each hour are counted. Fit a Poisson distribution and test the fit at 5%.'+data(('Errors','0 1 2 3 4'),('Hours','70 82 30 14 4')),
 think('the full Poisson method: λ, expected counts, joining classes, degrees of freedom.','λ is not given, so find it from the data. That costs one extra degree of freedom.')+marks(S_chi('X5',*P,'Errors',poi=True,given5=True),1,0,1,3,1,2,1)+words('at 5% the data are consistent with a Poisson distribution with λ = 1. The fit is good.'),
 'you subtract only 1 for the degrees of freedom. λ came from the data, so subtract 2.')])])

# ---------- mixed practice: no section names, no hints ----------
assert (TC(.05,5),TC(.025,16),TC(.05,10),CC(.05,3),CC(.05,4),FC(.05,7,8),FC(.025,7,8))==('2.015','2.120','1.812','7.815','9.488','3.50','4.53')
MIX=[ # question, test and reason, H₁ and tail, d.o.f. and table value
 ('An engineer times six programs, changes the compiler, and times the same six programs again. Did the change make them faster? Use before − after.','<b>Paired t-test.</b> The same six programs are measured twice.','μ<sub>d</sub> &gt; 0, right-tailed. Faster means that after is smaller, so before − after is positive.','d.o.f. = 5<br>2.015'),
 ('A website answers in 200 ms on average. After an update, 64 requests are timed. Has it become faster?','<b>z-test, one mean.</b> One group of 64 against a claimed mean.','μ &lt; 200, left-tailed. Faster means less time.','−1.645'),
 ('A router should send packets over four links in the ratio 3 : 3 : 2 : 2. You count 200 packets. Does it keep to the ratio?','<b>χ² test.</b> Counts against a ratio. e = 60, 60, 40, 40.','The counts do not fit the ratio. Only large values reject.','d.o.f. = 3<br>7.815'),
 ('Eight files are downloaded from server A and nine other files from server B. The times of A have the larger variance. Are the two servers equally steady?','<b>F-test.</b> “Steady” is about spread, not about the average.','σ₁² ≠ σ₂²','d.o.f. = (7, 8)<br>3.50 (your sheet) or 4.53 (two-sided rule)'),
 ('The number of crashes per day is recorded for a year, and λ is worked out from these data. After joining, six classes are left. Do the crashes follow a Poisson distribution?','<b>χ² test, Poisson.</b> Counts against a distribution.','The data do not follow it. Only large values reject.','d.o.f. = 6 − 2 = 4<br>9.488'),
 ('Eight students learn with app A and ten other students with app B. Are their mean scores different?','<b>t-test, two means.</b> Two separate small groups. Equal variances are assumed.','μ₁ − μ₂ ≠ 0, two-tailed. No direction is named.','d.o.f. = 16<br>2.120'),
 ('A maker promises a battery life of more than 10 hours. Eleven batteries are tested. Can the promise be believed?','<b>t-test, one mean.</b> One group of 11 against a claimed mean.','μ &lt; 10, left-tailed. Only a low mean breaks the promise.','d.o.f. = 10<br>−1.812'),
 ('45 phones of brand X and 50 phones of brand Y are tested. Does brand X last longer?','<b>z-test, two means.</b> Two separate groups, both 30 or more.','μ₁ − μ₂ &gt; 0 with X as group 1, right-tailed.','1.645')]
mixed='<h2 class="new">Mixed practice: which test?</h2>'+p('Set by the engine, not from your sheet. In an exam no heading tells you the method, so practise the choice alone. <b>Do not calculate.</b> For each question write the test and the reason, H₁ with its tail, and the d.o.f. with the table value. Use 5%, and take every small sample to come from a normal population. The tables are on the formula sheet.')
mixed+='<table class="w mix"><tr><th style="width:52%">Question</th><th style="width:22%">Test and reason</th><th style="width:13%">H₁, tail</th><th>Table value</th></tr>'+J(f'<tr><td><b>M{i}.</b> {q}</td><td></td><td></td><td></td></tr>' for i,(q,*_) in enumerate(MIX,1))+'</table>'
keys='<h2 style="margin-top:8mm">Key to the mixed practice</h2>'+tab(('Question','Test and reason','H₁, tail and table value'),*[(f'<b>M{i}.</b> {q}',a,f'{b_}<br>{c.replace("<br>",", table value ") if "<br>" in c else "Table value "+c}') for i,(q,a,b_,c) in enumerate(MIX,1)],w=(42,25)).replace('class="w"','class="w tall"')+p('<b>If you missed one:</b> wrong test, go back to the flowchart. Wrong tail, go back to “Which side rejects?”. Wrong table value, go back to the table picture of that test.')
keys+='<h2 style="margin-top:8mm">Key to “Check yourself”</h2>'+tab(('Question','Answer'),*[(f'<b>R{i}.</b> {q}',a) for i,(q,a) in enumerate(RECALL,1)],w=(52,)).replace('class="w"','class="w tall"')

# ---------- revision sheet ----------
R=lambda s:eq(s)
revision='<h2 class="new">Revision sheet</h2>'+tab(('What is compared','Statistic','Table','Example'),
 ('<b>I.</b> One mean, n ≥ 30',R('z = {xb - μ_{0}//{σ//√{n}}}'),'z','I.4'),
 ('<b>II.</b> Two means, both n ≥ 30',R('z = {xb_{1} - xb_{2}//√{{σ_{1}^{2}//n_{1}} + {σ_{2}^{2}//n_{2}}}}'),'z','II.1'),
 ('<b>III.</b> One mean, n &lt; 30',R('t = {xb - μ_{0}//{S//√{n}}} "   or   " t = {xb - μ_{0}//{s//√{n-1}}}'),'t, n − 1','III.1, III.4'),
 ('<b>IV.</b> Two means, small separate groups',R('t = {xb_{1} - xb_{2}//S√{{1//n_{1}} + {1//n_{2}}}}'),'t, n₁ + n₂ − 2','IV.1'),
 ('<b>V.</b> Same items measured twice',R('t = {db//{S_{d}//√{n}}}'),'t, pairs − 1','V.2'),
 ('<b>VI.</b> Two variances',R('F = {"larger " S^{2}//"smaller " S^{2}}'),'F, (top n − 1, bottom n − 1)','VI.1'),
 ('<b>VII.</b> Counts against a ratio or Poisson',R('χ^{2} = Σ{(o-e)^{2}//e}'),'χ², classes − 1. One less if λ came from the data','VII.1, VII.7'),w=(29,34,24)).replace('class="w"','class="w rev"')
revision+=box('<b>Four questions for every problem</b>',ol('<b>What is compared?</b> Averages, pairs, variances or counts.','<b>What would be evidence against H₀?</b> Too high, too low or both. Write the order of subtraction first.','<b>Where does the table value come from?</b> The level, one tail or two, and the d.o.f.','<b>What may I conclude?</b> The level, reject or accept H₀, and one sentence about the claim. “Not enough evidence” is not proof.'))
revision+=p('<b>Six traps:</b> comparing a negative value with one border only · −1 used twice · before and after treated as two groups · S.D. not squared with two means · percentages in χ² · smaller variance on top in F.','<b>Learn by heart:</b> two-tailed 1.96 (5%) and 2.58 (1%). One-tailed 1.645 (5%) and 2.33 (1%).')
plan='<h2 style="margin-top:8mm">Recall plan</h2>'+tab(('When','Do this without looking, then check'),
 ('Tonight','Redraw the flowchart “Which test do I use?” and the three tail pictures. Answer R1 to R14.'),
 ('Tomorrow','Write the seven statistics of the revision sheet from memory. Do the mixed practice M1 to M8.'),
 ('Day 3','Solve I.4, III.1, V.2 and VII.7 with only the tables. Explain in one sentence what “accept H₀” means.'),
 ('Day 7','Do the exam practice with a timer. Repeat every R and M question you missed.'),w=(16,)); assert len(RECALL)==14 and len(MIX)==8

ids=[f'{s}.{i}' for s,k in dict(I=7,II=5,III=5,IV=6,V=5,VI=3,VII=10).items() for i in range(1,k+1)]; assert len(ids)==41
stars=len(re.findall('class="no">★',sol)); assert stars==15,stars
body=re.sub(r'(?<![\d:])\d(?:\.\d)?(?: : \d(?:\.\d)?)+',lambda r:r[0].replace(' ','&nbsp;'),theory+points+formulas+sol+mixed+practice+keys+plan+revision).replace('√(n − 1)',m('√{n-1}'))   # a ratio stays on one line
front=box(f'<b>★ marks the {stars} questions to do first.</b> They cover every method. The others use the same methods with new numbers. <b>Short on time?</b> Read Part 1 and the formula sheet, solve the ★ questions, then do the mixed practice and read the revision sheet.')
build(Path(__file__).with_name('Unit-4-Notes'),'Unit 4 Tests of significance','Maths Unit 4 · Tests of significance',body,ids+['II.2G']+list('12345'),{
 'sheet I':['null hypothesis','alternative hypothesis','critical value'],'sheet II':['two means','standard error'],'sheet III':['degrees of freedom','one mean'],'sheet IV':['equal variances','separate groups'],'sheet V':['paired'],
 'sheet VI':['larger variance','F-test'],'sheet VII':['goodness of fit','expected','poisson'],'review':['how to read the z table','how to read the t table','how to read the f table','how to read the χ² table','mixed practice','revision sheet','check yourself','not enough evidence','ask your teacher'],'conventions':['not covered','common mistakes','points to remember','formula sheet','type i error','type ii error']},front=front)
