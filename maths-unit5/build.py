"""Maths Unit 5, Combinatorics (26MA3BSDMS sheet, 28 questions). Answers come from solve.py. Run: python3 build.py"""
import sys
from math import comb as C, factorial as F
from itertools import combinations, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import m, eq, item, exam, build, mk, fl
from solve import Q, X, B, POLY, d, catalan, multinom, rook, mul, add, squares

# ---------- pictures ----------
NAME={'X':'10','E':'11'}
def board(rows,cap='',pick='',rh=(),ch=()):
    """'#' shaded, '.' no square, '-' deleted. pick = the chosen square, drawn with a ring."""
    c=22; ox=24 if rh else 1; oy=16 if ch else 1; w=ox+c*len(rows[0])+1; h=oy+c*len(rows)+1
    s=f'<svg viewBox="0 0 {w} {h}" style="width:{w*.29:.0f}mm" role="img" aria-label="board">'
    for i,r in enumerate(rows):
        for j,ch_ in enumerate(r):
            x,y=ox+c*j,oy+c*i
            if ch_=='.': continue
            s+=f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{"#555" if ch_=="#" else "#fff"}" stroke="{"#aaa" if ch_=="-" else "#000"}"{" stroke-dasharray=\"2 2\"" if ch_=="-" else ""}/>'
            if ch_ in '#-': continue
            if ch_==pick: s+=f'<circle cx="{x+c/2}" cy="{y+c/2}" r="8.5" fill="none" stroke="#000" stroke-width="1.6"/>'
            s+=f'<text x="{x+c/2}" y="{y+c/2+.5}" text-anchor="middle" dominant-baseline="central"{" font-weight=\"700\"" if ch_==pick else ""}>{NAME.get(ch_,ch_)}</text>'
    for i,t in enumerate(rh): s+=f'<text x="10" y="{oy+c*i+c/2}" text-anchor="middle" dominant-baseline="central" font-weight="700">{t}</text>'
    for j,t in enumerate(ch): s+=f'<text x="{ox+c*j+c/2}" y="9" text-anchor="middle" font-weight="700">{t}</text>'
    return f'<figure>{s}</svg>{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'
def keep(rows,labels): return [''.join(ch if ch in labels or ch in '#.' else '-' for ch in r) for r in rows]
def expand(key,rows,pick):
    """Pictures of C, C_s and C_e for one chosen square, computed from the rule."""
    at={ch:(i,j) for i,r in enumerate(rows) for j,ch in enumerate(r) if ch not in '#.-'}; a,b=at[pick]
    s=''.join(k for k,(i,j) in at.items() if i!=a and j!=b); e=''.join(k for k in at if k!=pick)
    return s,e,f'<div class="pics">{board(rows,f"{key}: choose square {NAME.get(pick,pick)}",pick)}{board(keep(rows,s),"C<sub>s</sub>: its row and column deleted")}{board(keep(rows,e),"C<sub>e</sub>: only that square deleted")}</div>'
def lattice(n,moves,a,b,cap):
    c=20; ox,oy=24,c*n+10; pt=lambda x,y:(ox+c*x,oy-c*y)
    s=f'<svg viewBox="0 0 {c*n+58} {c*n+28}" style="width:{(c*n+58)*.34:.0f}mm" role="img" aria-label="{cap}">'
    for k in range(n+1): s+=f'<path d="M{ox+c*k},{oy}V{oy-c*n}M{ox},{oy-c*k}H{ox+c*n}" stroke="#bbb" fill="none"/>'
    s+=f'<path d="M{ox-6},{oy+6}L{ox+c*n+7},{oy-c*n-7}" stroke="#000" stroke-dasharray="4 3"/>'
    x=y=0; p=[pt(0,0)]
    for ch in moves: x+=ch=='R'; y+=ch=='U'; p.append(pt(x,y))
    assert (x,y)==(n,n)
    s+=f'<polyline points="{" ".join(f"{u},{v}" for u,v in p)}" fill="none" stroke="#000" stroke-width="2.8"/>'
    for (u,v),t,dx,dy in ((p[0],a,4,15),(p[-1],b,5,14)): s+=f'<circle cx="{u}" cy="{v}" r="3.4"/><text x="{u+dx}" y="{v+dy}">{t}</text>'
    return f'<figure>{s}</svg><figcaption>{cap}</figcaption></figure>'
def venn(names,v,cap,out=''):
    s='<svg viewBox="0 0 200 134" style="width:62mm" role="img" aria-label="Venn diagram">'+''.join(f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#000" stroke-width="1.4"/>' for x,y in ((78,54),(122,54),(100,90)))
    for t,(x,y) in zip(v,((60,46),(140,46),(100,111),(100,41),(75,79),(125,79),(100,67))): s+=f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central">{t}</text>'
    for t,(x,y,a) in zip(names,((4,13,'start'),(160,16,'start'),(138,120,'start'))): s+=f'<text x="{x}" y="{y}" text-anchor="{a}" font-weight="700">{t}</text>'
    return f'<figure>{s}{f"<text x=8 y=122>{out}</text>" if out else ""}</svg><figcaption>{cap}</figcaption></figure>'

# ---------- text helpers ----------
def poly(p): return ' + '.join((str(a) if a>1 or i==0 else '')+('' if i==0 else 'x' if i==1 else f'x^{{{i}}}') for i,a in enumerate(p) if a)
def P(p): return m(poly(p))
def num(v): return str(v).replace('-','−')
def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
def r_of(rows,labels): return rook({(i,j) for i,r in enumerate(rows) for j,ch in enumerate(r) if ch in labels})
def r2_rows(rows):
    """Row-pair counts for r2: [(row, row, squares, squares, shared columns)]."""
    cols=[{j for j,ch in enumerate(r) if ch not in '#.'} for r in rows]
    return [(a+1,b+1,len(cols[a]),len(cols[b]),len(cols[a]&cols[b])) for a,b in combinations(range(len(rows)),2)]
L3=[1,3,1]; SQ=[1,4,2]; ONE=[1,1]; TWO=[1,2]
assert r_of(['12','3#'],'123')==L3 and r_of(['12','34'],'1234')==SQ and r_of(['12'],'12')==TWO

# ---------- Part 1 ----------
cnt=lambda f:sum(f(sum(i%k==0 for k in (2,3,5))) for i in range(1,31))
assert (cnt(lambda k:k==0),cnt(lambda k:k==2),cnt(lambda k:k>=2))==(8,7,8)
row=lambda t,vals:f'<tr><th>{t}</th>'+''.join(f'<td>{v}</td>' for v in vals)+'</tr>'
theory=f'''<h1>Unit 5: Combinatorics</h1>
<p>Theory first, then all 28 question bank questions solved, then exam practice.</p>
<div class="box"><b>Short on time?</b> Read Part 1, then only the questions marked ★. The others use the same methods with new numbers.</div>
<h2>Part 1. Theory</h2>
<p class="t">Your question bank has no theory. This part is standard textbook theory added by the engine, limited to what the 28 questions need. C(n, r) means <sup>n</sup>C<sub>r</sub>.</p>

<h3>1. Binomial and multinomial theorem</h3>
<p>(a + b)<sup>n</sup> is n brackets multiplied together. From each bracket you pick <b>either a or b</b>. To get b exactly r times, choose which r brackets give b. That is C(n, r) ways.</p>
{eq('"General term" = C(n,r) a^{n-r} b^{r}')}
<p><b>Example:</b> the coefficient of xy² in (x + 2y)³. Here r = 2, so it is C(3, 2) × 1 × 2² = <b>12</b>.</p>
<p><b>Multinomial:</b> the same idea with three or more terms in the bracket.</p>
{eq('"Coefficient of " a^{p} b^{q} c^{s} "  in  " (a + b + c)^{n} = {n!//p! q! s!} "   where  " p + q + s = n')}
<p><b>Example:</b> the coefficient of xyz² in (x + y + z)⁴ is 4!/(1! 1! 2!) = <b>12</b>.</p>
<ul><li><b>The number and sign in front get the power too</b>, because you pick the whole term (−3y), not only y.</li>
<li><b>Powers do not add up to n?</b> The rest come from the constant term.</li></ul>

<h3>2. Principle of inclusion and exclusion</h3>
<div class="pics" style="align-items:center">{venn(("A","B","C"),(1,1,1,2,2,2,3),"How often each part gets counted")}
<div style="flex:1.5"><p>Adding the sets counts the overlaps <b>more than once</b>. So subtract the pairs. But then the middle part has been added 3 times and subtracted 3 times, so it is <b>missing</b>. Add it back once.</p><p><b>Add singles, subtract pairs, add triples, and so on.</b></p></div></div>
<p>Let N be the total. S₁ = sum of all single counts, S₂ = sum of all pairs, S₃ = sum of all triples.</p>
{eq('"None of them" = N - S_{1} + S_{2} - S_{3} + …')}{eq('"At least one" = S_{1} - S_{2} + S_{3} - …')}
<p><b>Example:</b> numbers from 1 to 30 divisible by 2, 3 or 5. S₁ = 15 + 10 + 6 = 31, S₂ = 5 + 3 + 2 = 10, S₃ = 1. None: 30 − 31 + 10 − 1 = <b>8</b>.</p>
<p><b>Generalization:</b> when the question says “exactly m” or “at least m” conditions hold.</p>
{eq('"Exactly " m: "  " E_{m} = S_{m} - C(m+1,1) S_{m+1} + C(m+2,2) S_{m+2} - …')}{eq('"At least " m: "  " L_{m} = S_{m} - C(m,m-1) S_{m+1} + C(m+1,m-1) S_{m+2} - …')}
<p><b>Same example:</b> divisible by exactly two of them: E₂ = 10 − 3(1) = <b>7</b>. By at least two: L₂ = 10 − 2(1) = <b>8</b>.</p>
<ul><li><b>Divisible by both a and b:</b> divide by their <b>LCM</b>, not their product. Drop the decimals.</li>
<li><b>Letters that stay together:</b> glue them into one block, then count arrangements with the block as one item.</li></ul>

<h3>3. Catalan numbers</h3>
{eq('C_{n} = {1//n+1} C(2n,n) "    for  " n ≥ 0')}
<table class="d">{row("n",range(9))}{row("C<sub>n</sub>",[catalan(k) for k in range(9)])}</table>
<p>They count paths made of moves R (one right) and U (one up) that start and end on a line and <b>never rise above it</b>.</p>
<div class="pics">{lattice(3,"RRURUU","start","end","Allowed: never above the line")}{lattice(3,"RUURRU","start","end","Not allowed: rises above the line")}</div>
<p><b>Why this formula:</b> there are C(2n, n) paths in all, and C(2n, n − 1) of them rise above the line. Subtracting gives C<sub>n</sub>.</p>
<p><b>Method:</b> (1) check that the start is on the line, (2) check that the end is on the line, (3) n = steps right = steps up. The answer is C<sub>n</sub>.</p>

<h3>4. Derangements: nothing is in its right place</h3>
<p>A derangement is an arrangement in which <b>no item is in its own place</b>. d<sub>n</sub> is the number of derangements of n items. The formula is inclusion and exclusion with “item i is in its own place” as the conditions.</p>
{eq('d_{n} = n! (1 - {1//1!} + {1//2!} - {1//3!} + … + (-1)^{n}{1//n!})')}
<p><b>Faster by hand:</b> {m("d_{n} = n × d_{n-1} + (-1)^{n}")}, starting from d₁ = 0.</p>
<table class="d">{row("n",range(1,11))}{row("d<sub>n</sub>",[d(k) for k in range(1,11)])}</table>
<table class="w"><tr><th style="width:44%">The question says</th><th>Number of ways</th></tr>
<tr><td>No one gets their own</td><td>d<sub>n</sub></td></tr><tr><td>Everyone gets their own</td><td>1</td></tr>
<tr><td>Exactly k get their own</td><td>C(n, k) × d<sub>n−k</sub> &nbsp;(choose the k, derange the rest)</td></tr>
<tr><td>At least one gets their own</td><td>n! − d<sub>n</sub></td></tr><tr><td>At least two get their own</td><td>n! − d<sub>n</sub> − n d<sub>n−1</sub></td></tr></table>
<p><b>For probability,</b> divide by n!. For large n, d<sub>n</sub>/n! ≈ e<sup>−1</sup> ≈ 0.368.</p>

<h3>5. Rook polynomials</h3>
<p>A rook attacks along its <b>row and column</b>. r<sub>k</sub> is the number of ways to place k rooks on the unshaded squares of board C so that no two share a row or a column.</p>
{eq('r(C,x) = 1 + r_{1}x + r_{2}x^{2} + r_{3}x^{3} + …')}
<p>r₁ is always the number of unshaded squares. There are three ways to find the rest.</p>
<p><b>(a) Count directly.</b> For r₂, take each pair of rows: (squares in one row) × (squares in the other) − (columns they share). Add the results.</p>
<p><b>(b) Expansion formula.</b> Choose one square. Either you use it or you don't.</p>
{eq('r(C,x) = x · r(C_{s},x) + r(C_{e},x)')}
<ul><li><b>C<sub>s</sub>:</b> you use the square, so delete its whole <b>row and column</b>. The x stands for that rook.</li><li><b>C<sub>e</sub>:</b> you don't use it, so delete <b>only that square</b>.</li></ul>
<p><b>(c) Disjoint boards.</b> If two parts share no row and no column, multiply: {m("r(C,x) = r(C_{1},x) × r(C_{2},x)")}</p>
<p><b>Tip:</b> choose the square that joins two parts. Once it is deleted, the board splits and you can multiply.</p>
<p><b>Four small boards to remember.</b> Most rook questions reduce to these:</p>
<div class="pics">{board(["1"],P(ONE))}{board(["12"],P(TWO))}{board(["12","3."],P(L3))}{board(["12","34"],P(SQ))}</div>'''

formulas=f'''<h2 class="new">Formula list</h2>
<table class="w"><tr><th style="width:47%">Formula</th><th style="width:25%">Symbols</th><th>Use when</th></tr>
{fl(m("C(n,r) a^{n-r} b^{r}"),"r = power of the second term","Two terms in the bracket")}
{fl(m("{n!//p! q! s!}")+" × (each number)<sup>its power</sup>","p + q + s = n","Three or more terms")}
{fl(m("N - S_{1} + S_{2} - S_{3} + …"),"S<sub>k</sub> = sum over all groups of k conditions","“None”, “not”, “neither”")}
{fl(m("S_{1} - S_{2} + S_{3} - …"),"same","“At least one”")}
{fl(m("E_{m} = S_{m} - C(m+1,1) S_{m+1} + …"),"m = how many hold","“Exactly m”")}
{fl(m("L_{m} = S_{m} - C(m,m-1) S_{m+1} + …"),"same","“At least m”")}
{fl(m("C_{n} = {1//n+1} C(2n,n)"),"n = steps right = steps up","Paths that never rise above a line")}
{fl(m("d_{n} = n! (1 - {1//1!} + {1//2!} - …)"),"n = number of items","Nothing in its own place")}
{fl(m("d_{n} = n × d_{n-1} + (-1)^{n}"),"d₁ = 0","Quick table of d values")}
{fl(m("C(n,k) d_{n-k}"),"k = number in the right place","Exactly k in the right place")}
{fl(m("r(C,x) = x · r(C_{s},x) + r(C_{e},x)"),"C<sub>s</sub>: row and column deleted<br>C<sub>e</sub>: square deleted","“Using the expansion formula”")}
{fl(m("r(C,x) = r(C_{1},x) r(C_{2},x)"),"C₁, C₂ share no row or column","The board splits into parts")}
</table>
<div class="box"><b>Points to remember</b><ul>
<li>Raise the sign too. An odd power of a minus stays minus.</li>
<li>For “divisible by 6 and 8”, use LCM 24, not 48.</li>
<li>Before using C<sub>n</sub>, show in your answer that both points lie on the line.</li>
<li>Use d<sub>n</sub> only when <b>every</b> item is restricted. If only some are (like “no even integer”), use inclusion and exclusion.</li>
<li>C<sub>s</sub> loses a row and a column. C<sub>e</sub> loses one square.</li>
<li>Check a rook polynomial: it starts with 1, and the x coefficient equals the number of unshaded squares.</li></ul></div>'''

# ---------- Part 2 ----------
sec=lambda t:f'<h3>{t}</h3>'
long=lambda s:s.replace('class="q"','class="q sol"')
sol='<h2 class="new">Part 2. Question bank, solved</h2><p>Question numbers match your sheet. The wording is shortened.</p>'

sol+=sec('Section I. Binomial and multinomial theorem')
sol+=item('I.1','Coefficient of x¹²y¹³ in (2x − 3y)²⁵.',eq('"General term" = C(25,r) (2x)^{25-r} (-3y)^{r}')+p('For y¹³, r = 13. Then the power of x is 25 − 13 = 12, as needed.')+eq('"Coefficient" = C(25,13) × 2^{12} × (-3)^{13} = -C(25,13) × 2^{12} × 3^{13}'),'−C(25, 13) × 2¹² × 3¹³ ≈ −3.396 × 10¹⁶')
assert f"{Q['I1']:.3e}"=='-3.396e+16' and C(12,3)==220 and C(15,10)==3003 and C(10,9)==10
sol+=item('I.2','Find the coefficient of (i) x⁹y³ in (2x − 3y)¹² &nbsp; (ii) x⁰ in (3x² − 2/x)¹⁵ &nbsp; (iii) x¹² in x³(1 − 2x)¹⁰.',
 p('<b>(i)</b> Here r = 3.')+eq('C(12,3) × 2^{9} × (-3)^{3} = 220 × 512 × (-27) = %s'%Q['I2i'])
 +p('<b>(ii)</b> Write the general term and collect the powers of x.')+eq('C(15,r) (3x^{2})^{15-r} (-{2//x})^{r} = C(15,r) 3^{15-r} (-2)^{r} x^{30-3r}')
 +p('For x⁰, 30 − 3r = 0, so r = 10.')+eq('C(15,10) × 3^{5} × (-2)^{10} = 3003 × 243 × 1024 = %s'%Q['I2ii'])
 +p('<b>(iii)</b> x³ is already outside, so find x⁹ in (1 − 2x)¹⁰. Here r = 9.')+eq('C(10,9) × (-2)^{9} = 10 × (-512) = %s'%Q['I2iii']),
 f"(i) {num(Q['I2i'])} &nbsp; (ii) {Q['I2ii']} &nbsp; (iii) {num(Q['I2iii'])}",1)
assert multinom(1,1,2)==12 and multinom(2,2,3)==210 and multinom(2,3,2,5,4)==302702400 and 2+3+2+5+4==16 and f"{Q['I3iii']:.3e}"=='4.359e+14'
sol+=item('I.3','Find the coefficient of (i) xyz² in (2x − y − z)⁴ &nbsp; (ii) x²y²z³ in (3x − 2y − 4z)⁷ &nbsp; (iii) a²b³c²d⁵ in (a + 2b − 3c + 2d + 5)¹⁶.',
 eq('"(i)   " {4!//1! 1! 2!} (2)^{1} (-1)^{1} (-1)^{2} = 12 × 2 × (-1) × 1 = %s'%Q['I3i'])
 +eq('"(ii)   " {7!//2! 2! 3!} (3)^{2} (-2)^{2} (-4)^{3} = 210 × 9 × 4 × (-64) = %s'%Q['I3ii'])
 +p('<b>(iii)</b> The powers add up to 2 + 3 + 2 + 5 = 12. The other 16 − 12 = <b>4 come from the constant 5</b>.')
 +eq('{16!//2! 3! 2! 5! 4!} (1)^{2} (2)^{3} (-3)^{2} (2)^{5} (5)^{4} = 302702400 × 8 × 9 × 32 × 625 ≈ 4.359 × 10^{14}'),
 f"(i) {num(Q['I3i'])} &nbsp; (ii) {num(Q['I3ii'])} &nbsp; (iii) {Q['I3iii']} ≈ 4.359 × 10¹⁴",1)

sol+=sec('Section II. Inclusion and exclusion')
assert 582+627+543==1752 and 217+307+250==774
sol+=item('II.1','Of 1200 students, 582 took economics, 627 English and 543 mathematics. 217 took economics and English, 307 economics and mathematics, 250 mathematics and English. 212 took all three. How many took none?',
 f'<div class="pics" style="align-items:center"><div style="flex:1.5">'+p('S₁ = 582 + 627 + 543 = 1752','S₂ = 217 + 307 + 250 = 774','S₃ = 212')+eq('"None" = N - S_{1} + S_{2} - S_{3}')+eq('= 1200 - 1752 + 774 - 212 = %d'%Q['II1'])+f'</div>{venn(("Economics","English","Maths"),(270,372,198,5,95,38,212),"The parts add up to 1190",out="none: 10")}</div>','10 students took none of the three.')
assert 270+372+198+5+95+38+212==1190 and 15+8+6==29
sol+=item('II.2','Of 30 students, 15 study History, 8 Economics and 6 Geography. 3 study all three. Show that 7 or more study none of them.',
 p('S₁ = 15 + 8 + 6 = 29 and S₃ = 3. S₂ is not given.')+eq('"None" = 30 - 29 + S_{2} - 3 = S_{2} - 2')
 +p('The 3 students who study all the subjects are inside <b>every</b> pair. So each of the three pairs has at least 3 students.')+eq('S_{2} ≥ 3 + 3 + 3 = 9 "   so   " "None" ≥ 9 - 2 = 7'),'7 or more students study none of the subjects. Hence shown.',1)
assert (500//2,500//3,500//5,500//6,500//10,500//15,500//30)==(250,166,100,83,50,33,16)
sol+=item('II.3','Among the first 500 positive integers, how many are not divisible by 2, 3 or 5?',
 p('S₁: 500/2 = 250, &nbsp;500/3 → 166, &nbsp;500/5 = 100. &nbsp;Sum = 516','S₂: 500/6 → 83, &nbsp;500/10 = 50, &nbsp;500/15 → 33. &nbsp;Sum = 166','S₃: 500/30 → 16')+eq('"None" = 500 - 516 + 166 - 16 = %d'%Q['II3']),f"{Q['II3']} integers.")
sol+=item('II.4','Of 100 students, 32 study mathematics, 20 physics, 45 biology, 15 mathematics and biology, 7 mathematics and physics, 10 biology and physics. 30 study none. How many study all three?',
 p('S₁ = 32 + 20 + 45 = 97, &nbsp;S₂ = 15 + 7 + 10 = 32. Let S₃ = x.')+eq('30 = 100 - 97 + 32 - x "   so   " x = 35 - 30 = %d'%Q['II4']),f"{Q['II4']} students study all three subjects.")
assert (300//5,300//6,300//8,300//30,300//40,300//24,300//120)==(60,50,37,10,7,12,2)
sol+=item('II.5','How many integers from 1 to 300 are divisible by (a) at least one of 5, 6, 8 &nbsp; (b) none of 5, 6, 8?',
 p('S₁: 300/5 = 60, &nbsp;300/6 = 50, &nbsp;300/8 → 37. &nbsp;Sum = 147','S₂, using LCMs: (5, 6) → 30 gives 10, &nbsp;(5, 8) → 40 gives 7, &nbsp;<b>(6, 8) → 24</b> gives 12. &nbsp;Sum = 29','S₃: LCM of 5, 6, 8 is 120, which gives 2')
 +eq('"(a)  " S_{1} - S_{2} + S_{3} = 147 - 29 + 2 = %d "     (b)  " 300 - 120 = %d'%(Q['II5a'],Q['II5b'])),f"(a) {Q['II5a']} &nbsp; (b) {Q['II5b']}",1)
assert (multinom(5,4,3),multinom(1,4,3),multinom(5,1,3),multinom(5,4,1),multinom(1,1,3),multinom(1,4,1),multinom(5,1,1))==(27720,280,504,1260,20,30,42)
sol+=item('II.6','In how many ways can 5 a’s, 4 b’s and 3 c’s be arranged so that all the identical letters are not in a single block?',
 p('Total arrangements of 12 letters:')+eq('N = {12!//5! 4! 3!} = 27720')
 +p('Let c₁: all the a’s form one block, c₂: all the b’s, c₃: all the c’s. <b>A block counts as one item.</b>')
 +'<table class="w"><tr><th style="width:30%">In a block</th><th>Items left to arrange</th><th>Ways</th></tr><tr><td>a’s</td><td>1 block, 4 b, 3 c (8 items)</td><td>8!/(4! 3!) = 280</td></tr><tr><td>b’s</td><td>1 block, 5 a, 3 c (9 items)</td><td>9!/(5! 3!) = 504</td></tr><tr><td>c’s</td><td>1 block, 5 a, 4 b (10 items)</td><td>10!/(5! 4!) = 1260</td></tr><tr><td>a’s and b’s</td><td>2 blocks, 3 c</td><td>5!/3! = 20</td></tr><tr><td>a’s and c’s</td><td>2 blocks, 4 b</td><td>6!/4! = 30</td></tr><tr><td>b’s and c’s</td><td>2 blocks, 5 a</td><td>7!/5! = 42</td></tr><tr><td>all three</td><td>3 blocks</td><td>3! = 6</td></tr></table>'
 +eq('"None" = 27720 - (280 + 504 + 1260) + (20 + 30 + 42) - 6 = 27720 - 2044 + 92 - 6 = %d'%Q['II6']),f"{Q['II6']} ways.",1,'This reads the question as: no letter has all its copies together.')
assert Q['II7']==F(26)-(3*F(24)+F(23))+(3*F(22)+3*F(21))-(F(20)+3*F(19))+F(17) and f"{Q['II7']:.3e}"=='4.014e+26'
sol+=item('II.7','In how many ways can the 26 letters be permuted so that none of the patterns CAR, DOG, PUN or BYTE occurs?',
 p('The four patterns share no letters, so any of them can occur together. Glue each pattern into one block. A 3-letter block removes 2 items, and BYTE removes 3.')
 +'<table class="w"><tr><th style="width:42%">Patterns that occur</th><th>Items left</th><th>Total</th></tr><tr><td>One: CAR, DOG or PUN<br>One: BYTE</td><td>24<br>23</td><td>S₁ = 3(24!) + 23!</td></tr><tr><td>Two 3-letter patterns (3 pairs)<br>One 3-letter and BYTE (3 pairs)</td><td>22<br>21</td><td>S₂ = 3(22!) + 3(21!)</td></tr><tr><td>CAR, DOG and PUN<br>Two 3-letter and BYTE (3 ways)</td><td>20<br>19</td><td>S₃ = 20! + 3(19!)</td></tr><tr><td>All four</td><td>17</td><td>S₄ = 17!</td></tr></table>',
 '26! − [3(24!) + 23!] + [3(22!) + 3(21!)] − [20! + 3(19!)] + 17! ≈ 4.014 × 10²⁶')

sol+=sec('Section III. Catalan numbers')
assert [C(2*n,n) for n in (5,4,3,8)]==[252,70,20,12870]
sol+=item('III.1','Define Catalan number. Find the number of paths from (2, 1) to (7, 6) that do not rise above y = x − 1, using moves R and U.',
 '<div class="pics" style="align-items:center"><div style="flex:1.7">'+p('<b>Definition:</b> the Catalan numbers are')+eq('C_{n} = {1//n+1} C(2n,n), "  " n ≥ 0')+p('The first few are 1, 1, 2, 5, 14, 42.','<b>Start on the line?</b> 2 − 1 = 1. Yes.','<b>End on the line?</b> 7 − 1 = 6. Yes.','<b>n</b> = 7 − 2 = 5 steps right, and 6 − 1 = 5 steps up.')+eq('C_{5} = {1//6} C(10,5) = {252//6} = %d'%Q['III1'])+'</div>'+lattice(5,'RRURUURRUU','(2, 1)','(7, 6)','One of the 42 paths')+'</div>',f"{Q['III1']} paths.",1)
def cat(no,a,b,line,n,chk):
    assert Q[no.replace('.','')]==catalan(n)
    return item(no,f'Paths from {a} to {b} that do not rise above {line}, using moves R and U.',p(chk)+eq('C_{%d} = {1//%d} C(%d,%d) = {%d//%d} = %d'%(n,n+1,2*n,n,C(2*n,n),n+1,catalan(n))),f'{catalan(n)} ways.')
sol+=cat('III.2','(2, 6)','(6, 10)','y = x + 4',4,'Start: 2 + 4 = 6. End: 6 + 4 = 10. Both are on the line. n = 6 − 2 = 4 = 10 − 6.')
sol+=cat('III.3','(7, 3)','(10, 6)','y = x − 4',3,'Start: 7 − 4 = 3. End: 10 − 4 = 6. Both are on the line. n = 10 − 7 = 3 = 6 − 3.')
sol+=cat('III.4','(3, 8)','(11, 16)','y = x + 5',8,'Start: 3 + 5 = 8. End: 11 + 5 = 16. Both are on the line. n = 11 − 3 = 8 = 16 − 8.')

sol+=sec('Section IV. Derangements')
nine=[''.join(s) for s in permutations('1234') if all(s[i]!=str(i+1) for i in range(4))]; assert len(nine)==9==d(4)
sol+=item('IV.1','Find the number of derangements of 1, 2, 3, 4.',eq('d_{4} = 4! (1 - {1//1!} + {1//2!} - {1//3!} + {1//4!}) = 24 - 24 + 12 - 4 + 1 = 9')+p('They are '+', '.join(nine)+'.'),'9 derangements.')
sol+=item('IV.2','Evaluate d₅, d₆, d₇, d₈.',p('Use '+m('d_{n} = n × d_{n-1} + (-1)^{n}')+' with d₄ = 9. Add 1 when n is even, subtract 1 when n is odd.')
 +''.join(eq('d_{%d} = %d × %d %s 1 = %d'%(n,n,d(n-1),'+' if n%2==0 else '-',d(n))) for n in (5,6,7,8)),'d₅ = 44, &nbsp;d₆ = 265, &nbsp;d₇ = 1854, &nbsp;d₈ = 14833',1,'If the formula is asked for, write d₅ = 5!(1 − 1/1! + 1/2! − 1/3! + 1/4! − 1/5!) and so on. The values are the same.')
sol+=item('IV.3','A person bets on the finishing position of each of ten horses. In how many ways can the race end so that all the bets are lost?',p('All bets are lost when <b>no horse finishes in its predicted place</b>. That is a derangement of 10.')+eq('d_{9} = 9 × 14833 - 1 = %d "      " d_{10} = 10 × %d + 1 = %d'%(d(9),d(9),d(10))),f'{d(10)} ways.')
sol+=item('IV.4','There are 11660 derangements of 1, 2, …, n in which 1, 2, 3, 4, 5 appear in the first five positions. Find n.',
 p('The numbers 1 to 5 fill the first five positions among themselves, so they form a derangement of 5: d₅ = 44 ways.','The other n − 5 numbers fill the rest, also with none in its own place: d<sub>n−5</sub> ways.')+eq('d_{5} × d_{n-5} = 11660 "   so   " d_{n-5} = {11660//44} = 265 = d_{6}')+p('So n − 5 = 6.'),'n = 11',1)
ev=[(C(5,k),F(10-k)) for k in range(6)]; assert [a*b for a,b in ev]==[3628800,1814400,403200,50400,3600,120]
sol+=item('IV.5','In how many ways can 1, 2, …, 10 be arranged in a line so that no even integer is in its natural place?',
 p('Only the <b>five even numbers</b> are restricted, so this is not d₁₀. Let c₁ to c₅ be “2, 4, 6, 8, 10 is in its own place”. If k of them are fixed, the other 10 − k numbers can go anywhere.')
 +eq('10! - C(5,1) 9! + C(5,2) 8! - C(5,3) 7! + C(5,4) 6! - C(5,5) 5!')+eq('= 3628800 - 1814400 + 403200 - 50400 + 3600 - 120 = %d'%Q['IV5']),f"{Q['IV5']} ways.",1)
sol+=item('IV.6','n pairs of gloves, each of a different colour. The right gloves are given at random to n children, then the left gloves. Find the probability that (i) no child gets a matching pair, (ii) every child does, (iii) exactly one does, (iv) at least 2 do.',
 p('Fix the right gloves as they were given. The left gloves can then be given in <b>n!</b> ways. A matching pair means a left glove is in its “own place”.')
 +eq('"(i)  " {d_{n}//n!} "       (ii)  " {1//n!} "       (iii)  " {C(n,1) d_{n-1}//n!} = {n d_{n-1}//n!} = {d_{n-1}//(n-1)!}')
 +p('(iv) At least 2 means everything except “none” and “exactly one”.')+eq('1 - {d_{n}//n!} - {d_{n-1}//(n-1)!}'),'(i) d<sub>n</sub>/n! &nbsp; (ii) 1/n! &nbsp; (iii) d<sub>n−1</sub>/(n−1)! &nbsp; (iv) 1 − d<sub>n</sub>/n! − d<sub>n−1</sub>/(n−1)!')
assert round(d(30)/F(30),4)==round(d(29)/F(29),4)==.3679 and f'{1/F(30):.2e}'=='3.77e-33'
sol+=item('IV.7','Thirty students exchange quiz papers for grading. Find the probability that (i) no one grades his own paper, (ii) every student gets his own, (iii) exactly one gets his own.',
 p('The papers can be given out in 30! ways.')+eq('"(i)  " {d_{30}//30!} ≈ e^{-1} ≈ 0.3679 "       (ii)  " {1//30!} ≈ 3.77 × 10^{-33}')+eq('"(iii)  " {30 × d_{29}//30!} = {d_{29}//29!} ≈ e^{-1} ≈ 0.3679'),'(i) d₃₀/30! ≈ 0.3679 &nbsp; (ii) 1/30! &nbsp; (iii) d₂₉/29! ≈ 0.3679')
sol+=item('IV.8','10 men hand over their umbrellas. In how many ways can they be returned so that (i) no man, (ii) at least one man, (iii) at least two men receive their own umbrella?',
 p('Total ways: 10! = 3628800.')+eq('"(i)  " d_{10} = %d'%d(10))+eq('"(ii)  " 10! - d_{10} = 3628800 - %d = %d'%(d(10),Q['IV8ii']))
 +p('(iii) Also remove the cases where exactly one man gets his own: C(10, 1) × d₉ = 10 × 133496 = 1334960.')+eq('%d - 1334960 = %d'%(Q['IV8ii'],Q['IV8iii'])),f"(i) {d(10)} &nbsp; (ii) {Q['IV8ii']} &nbsp; (iii) {Q['IV8iii']}",1)

sol+=sec('Section V. Rook polynomials')
R3=dict(d='Row 2 must use column 3, so rows 1 and 3 share columns 1 and 2: <b>2 ways</b>',e='Rows 1 and 2 take columns 2 and 3 in 2 ways, and row 3 takes column 1: <b>2 ways</b>',f='Row 2 has 2 choices, and the other two rows fill the other two columns in 2 ways: <b>4 ways</b>')
def v1(k):
    rows=B[k]; r=POLY[k]; pr=r2_rows(rows); assert r[1]==len(squares(rows)) and sum(a*b-s for *_,a,b,s in pr)==(r[2] if len(r)>2 else 0)
    w=f'r₁ = {r[1]}'
    if pr: w+='<br>r₂: '+', &nbsp;'.join((f'rows {i}, {j}: ' if len(pr)>1 else '')+f'{a}×{b} − {s} = {a*b-s}' for i,j,a,b,s in pr)+(f'. Sum = <b>{r[2]}</b>' if len(pr)>1 else '')
    if k in R3: assert str(r[3]) in R3[k].split('<b>')[-1]; w+='<br>r₃: '+R3[k]
    return f'<tr><td><b>{k}.</b></td><td>{board(rows)}</td><td>{w}</td><td>{P(r)}</td></tr>'
sol+=long(item('V.1','Find the rook polynomial of each board, for the non-shaded squares.',p('For r₂, take each pair of rows: (squares) × (squares) − (columns they share).')+'<table class="w"><tr><th></th><th>Board</th><th>Working</th><th style="width:29%">r(C, x)</th></tr>'+''.join(map(v1,'abcdef'))+'</table>','the last column of the table.',1))

s,e_,pic=expand('C',B['b'],'1'); assert (s,set(e_))==('4',set('234')) and add([0]+ONE,L3)==SQ
sol+=item('V.2','Find the rook polynomial of the 2 × 2 board by the expansion formula.',pic+p(f'C<sub>s</sub> is one square: {P(ONE)}. &nbsp; C<sub>e</sub> is an L of three squares: {P(L3)}.')+eq(f'r(C,x) = x({poly(ONE)}) + ({poly(L3)}) = {poly(SQ)}'),P(SQ))

V=B['V3']; s1,e1,pic1=expand('C',V,'5'); s2,e2,_=expand('',keep(V,e1),'6'); s3,e3,_=expand('',keep(V,e2),'2')
assert (set(s1),set(s2),set(s3),set(e3))==(set('137'),set('278'),set('147'),set('13478'))
a1=mul(TWO,ONE); a3=mul(TWO,L3); t3=add([0]+a1,a3); t2=add([0]+L3,t3); t1=add([0]+a1,t2)
assert a1==r_of(V,s1)==r_of(V,s3) and L3==r_of(V,s2) and a3==r_of(V,e3) and t3==r_of(V,e2) and t2==r_of(V,e1) and t1==POLY['V3']
sol+=long(item('V.3','By the expansion formula, find the rook polynomial of the board C.',pic1
 +p('<b>Step 1. Choose square 5.</b>',f'C<sub>s</sub> = {{1, 3, 7}}. 1 and 3 are in one column, and 7 is apart: {m(f"({poly(TWO)})({poly(ONE)}) = {poly(a1)}")}',f'C<sub>e</sub> = {{1, 2, 3, 4, 6, 7, 8}} is still joined, so expand it again.')
 +p('<b>Step 2. In that board, choose square 6.</b>',f'C<sub>s</sub> = {{2, 7, 8}} is an L: {P(L3)}. &nbsp; C<sub>e</sub> = {{1, 2, 3, 4, 7, 8}} is still joined.')
 +p('<b>Step 3. In that board, choose square 2.</b>',f'C<sub>s</sub> = {{1, 4, 7}}. 4 and 7 are in one column, and 1 is apart: {P(a1)}',f'C<sub>e</sub> splits into {{1, 3}} and the L {{4, 7, 8}}: {m(f"({poly(TWO)})({poly(L3)}) = {poly(a3)}")}')
 +p('<b>Put it back together, last step first:</b>')+eq(f'"Step 3:  " x({poly(a1)}) + ({poly(a3)}) = {poly(t3)}')+eq(f'"Step 2:  " x({poly(L3)}) + ({poly(t3)}) = {poly(t2)}')+eq(f'"Step 1:  " x({poly(a1)}) + ({poly(t2)}) = {poly(t1)}'),P(t1)))

s,e_,pic=expand('C',B['V4'],'4'); assert (set(s),set(e_))==(set('12'),set('12356')) and add([0]+TWO,mul(SQ,ONE))==POLY['V4']
sol+=item('V.4','By the expansion formula, find the rook polynomial of the board C.',pic
 +p(f'<b>Choose square 4</b>, because it joins 6 to the rest.',f'C<sub>s</sub> = {{1, 2}}, two squares in one row: {P(TWO)}',f'C<sub>e</sub> splits into {{1, 2, 3, 5}}, which acts as a 2 × 2 board, and {{6}}: {m(f"({poly(SQ)})({poly(ONE)}) = {poly(mul(SQ,ONE))}")}')
 +eq(f'r(C,x) = x({poly(TWO)}) + ({poly(mul(SQ,ONE))}) = {poly(POLY["V4"])}'),P(POLY['V4']),1)
assert mul(SQ,POLY['e'])==POLY['V5'] and r_of(B['V5'],'56789XE')==POLY['e']
sol+=item('V.5','Find the rook polynomial of the board C.',f'<div class="pics" style="align-items:center">{board(B["V5"],"C")}<div style="flex:1.8">'
 +p('Squares 1 to 4 use rows 1, 2 and columns 1, 2. Squares 5 to 11 use rows 3, 4, 5 and columns 3, 4, 5. <b>They share no row or column, so multiply.</b>',f'C₁ is a 2 × 2 board: {P(SQ)}',f'C₂ has the same shape as V.1(e): {P(POLY["e"])}')+'</div></div>'
 +eq(f'r(C,x) = ({poly(SQ)})({poly(POLY["e"])})')+eq(f'= {poly(POLY["V5"])}'),P(POLY['V5']),1)
s,e_,pic=expand('C',B['V6'],'5'); A4=[1,4,3]; assert (set(s),set(e_))==(set('2348'),set('1234678')) and r_of(B['V6'],'1234')==A4 and r_of(B['V6'],'678')==L3==r_of(B['V6'],'234')
u1=mul(L3,ONE); u2=mul(A4,L3); assert add([0]+u1,u2)==POLY['V6']
sol+=item('V.6','Find the rook polynomial of the board C.',pic
 +p('<b>Choose square 5</b>, because it is the only link between {1, 2, 3, 4} and {6, 7, 8}.',f'C<sub>s</sub> splits into the L {{2, 3, 4}} and {{8}}: {m(f"({poly(L3)})({poly(ONE)}) = {poly(u1)}")}',f'C<sub>e</sub> splits into {{1, 2, 3, 4}} and the L {{6, 7, 8}}. For the first, r₂ = 2×2 − 1 = 3, so it is {P(A4)}.')
 +eq(f'({poly(A4)})({poly(L3)}) = {poly(u2)}')+eq(f'r(C,x) = x({poly(u1)}) + ({poly(u2)}) = {poly(POLY["V6"])}'),P(POLY['V6']))

# ---------- Exam practice ----------
assert multinom(2,3,2,2)==7560 and (1000//4,1000//6,1000//9,1000//12,1000//36,1000//18)==(250,166,111,83,27,55) and 250+166+111==527 and 83+27+55+0==165
Y=B['X5']; s,e_,pic=expand('C',Y,'5'); assert (set(s),set(e_))==(set('1389'),set('12346789')) and r_of(Y,s)==mul(TWO,TWO) and r_of(Y,e_)==mul(SQ,SQ) and add([0]+mul(TWO,TWO),mul(SQ,SQ))==POLY['X5']
assert X['x4']==(14833,7420,10655) and 8*d(7)==14832 and round(14833/40320,4)==.3679
practice=exam([('5 marks each',[
('1',5,'Find the coefficient of x²y³z² in the expansion of (x − 2y + 3z + 1)⁹.',
 f'<p>{mk(1)}The powers add up to 2 + 3 + 2 = 7, so the other 9 − 7 = 2 come from the constant 1.</p><p>{mk(2)}By the multinomial theorem:</p>'+eq('{9!//2! 3! 2! 2!} (1)^{2} (-2)^{3} (3)^{2} (1)^{2}')+f'<p>{mk(2)}</p>'+eq('= 7560 × (-8) × 9 = %d'%X['x1']),
 'the 2! for the constant term is left out, or the minus sign is not cubed.'),
('2',5,'A server gives users ID numbers from 1 to 1000. An ID gets a security check if it is divisible by 4, 6 or 9. How many IDs get no check?',
 f'<p>{mk(1)}S₁: 1000/4 = 250, &nbsp;1000/6 → 166, &nbsp;1000/9 → 111. Sum = 527</p><p>{mk(2)}S₂, using LCMs: (4, 6) → 12 gives 83, &nbsp;(4, 9) → 36 gives 27, &nbsp;(6, 9) → 18 gives 55. Sum = 165</p><p>{mk(1)}S₃: the LCM of 4, 6, 9 is 36, which gives 27</p><p>{mk(1)}<b>No check</b> = 1000 − 527 + 165 − 27 = <b>{X["x2"]}</b></p>',
 'you use products such as 4 × 6 = 24 instead of the LCM 12.'),
('3',5,'An empty stack receives 6 push and 6 pop operations. In how many orders can they be done so that a pop is never tried on an empty stack?',
 f'<p>{mk(2)}<b>Turn it into paths:</b> let push be a move R and pop be a move U. After x pushes and y pops, we are at the point (x, y). We start at (0, 0) and end at (6, 6).</p><p>{mk(1)}A pop never happens on an empty stack, so y ≤ x at every step. The path never rises above the line y = x.</p><p>{mk(2)}Both points are on the line and n = 6, so the number of orders is</p>'+eq('C_{6} = {1//7} C(12,6) = {924//7} = %d'%X['x3']),
 'you write C(12, 6) = 924. That also counts orders that pop an empty stack.')]),
('10 marks each',[
('4',10,'Eight programmers each submit one module. The modules are then given back at random, one to each programmer, for review. In how many ways can this be done so that (a) nobody reviews their own module (3), (b) exactly two review their own (3), (c) at least two review their own (3)? (d) Find the probability of (a). (1)',
 f'<p>{mk(3)}<b>(a)</b> This is a derangement of 8. From d₆ = 265: &nbsp;d₇ = 7 × 265 − 1 = 1854 and d₈ = 8 × 1854 + 1 = <b>14833</b>.</p><p>{mk(3)}<b>(b)</b> Choose the two in C(8, 2) = 28 ways, and derange the other six: 28 × 265 = <b>7420</b>.</p><p>{mk(3)}<b>(c)</b> Remove “none” and “exactly one” from the total. Exactly one: 8 × d₇ = 14832.</p>'+eq("8! - d_{8} - 8 d_{7} = 40320 - 14833 - 14832 = %d"%X['x4'][2])+f'<p>{mk(1)}<b>(d)</b> 14833/40320 ≈ <b>0.3679</b></p>',
 'in (b) you write only C(8, 2) and forget that the other six must all be deranged.'),
('5',10,'Four students A, B, C, D choose projects P1 to P4. The unshaded squares show the projects each student can do.'+f'<div style="width:36mm">{board(Y,rh="ABCD",ch=("P1","P2","P3","P4"))}</div>'+'(a) Find the rook polynomial of the board, using the expansion formula. (7)<br>(b) In how many ways can all four students get different projects? (3)',
 pic+f'<p>{mk(2)}<b>(a)</b> Choose square 5, because it is the only link between {{1, 2, 3, 4}} and {{6, 7, 8, 9}}.</p><p>{mk(2)}C<sub>s</sub> splits into {{1, 3}} and {{8, 9}}: {m(f"({poly(TWO)})({poly(TWO)}) = {poly(mul(TWO,TWO))}")}</p><p>{mk(2)}C<sub>e</sub> splits into two 2 × 2 boards: {m(f"({poly(SQ)})^{{2}} = {poly(mul(SQ,SQ))}")}</p><p>{mk(1)}</p>'
 +eq(f'r(C,x) = x({poly(mul(TWO,TWO))}) + ({poly(mul(SQ,SQ))})')+eq(f'= {poly(POLY["X5"])}')
 +f'<p>{mk(3)}<b>(b)</b> Giving four students four different projects is the same as placing 4 rooks with no two in one row or column. That is the coefficient of x⁴, so there are <b>{POLY["X5"][4]} ways</b>.</p>',
 'C<sub>s</sub> keeps squares from the chosen row or column.')])])

ids=[f'{s}.{i}' for s,k in dict(I=3,II=7,III=4,IV=8,V=6).items() for i in range(1,k+1)]; assert len(ids)==28
build(Path(__file__).with_name('Unit-5-Notes'),'Unit 5 Combinatorics','Maths Unit 5 · Combinatorics',theory+formulas+sol+practice,ids+list('12345'),{
 'sheet I':['binomial','multinomial'],'sheet II':['inclusion and exclusion','generalization'],'sheet III':['catalan'],'sheet IV':['derangement','right place'],'sheet V':['rook polynomial','expansion formula']})
