"""Maths Unit 5, Combinatorics (26MA3BSDMS sheet, 28 questions). Answers come from solve.py. Run: python3 build.py"""
import sys
from math import comb as C, factorial as F
from itertools import combinations, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import m, eq, item, exam, build, mk, fl, think
from solve import Q, X, B, POLY, d, catalan, multinom, rook, mul, add, squares, coef, multiset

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
ul=lambda *t:'<ul>'+''.join(f'<li>{x}</li>' for x in t)+'</ul>'
ol=lambda *t:ul(*t).replace('ul>','ol>')
nb=lambda s:s.replace(' ','&nbsp;')   # keep a short expression on one line
box=lambda *t:'<div class="box">'+''.join(t)+'</div>'
def tab(head,*rows,w=()):
    """Full-width table. w: column widths in %."""
    th=''.join(f'<th{f" style=\"width:{w[i]}%\"" if i<len(w) else ""}>{h}</th>' for i,h in enumerate(head))
    return f'<table class="w"><tr>{th}</tr>'+''.join(fl(*r) for r in rows)+'</table>'
def side(text,pic,k=1.6): return f'<div class="pics" style="align-items:center"><div style="flex:{k}">{text}</div>{pic}</div>'
def times(a,b):
    """Multiply two polynomials on paper: one row for each term of a."""
    n=len(a)+len(b)-1; t=mul(a,b); assert len(t)==n
    name=lambda i,v:str(v) if i==0 else ('' if v==1 else str(v))+('x' if i==1 else f'x<sup>{i}</sup>')
    rows=''.join(f'<tr><td>{name(i,v)} × second bracket</td>'+''.join(f'<td>{v*b[j-i] if 0<=j-i<len(b) else ""}</td>' for j in range(n))+'</tr>' for i,v in enumerate(a))
    return '<table class="c"><tr><th></th>'+''.join(f'<th>{["number","x"][j] if j<2 else f"x<sup>{j}</sup>"}</th>' for j in range(n))+f'</tr>{rows}<tr class="tot"><td>Add each column</td>'+''.join(f'<td>{v}</td>' for v in t)+'</tr></table>'
row=lambda t,vals:f'<tr><th>{t}</th>'+''.join(f'<td>{v}</td>' for v in vals)+'</tr>'

# every small example in the theory is counted here, not recalled
div=lambda i:sum(i%k==0 for k in (2,3,5)); upto=range(1,31)
assert coef({(1,0):2,(0,1):-3},3,(1,2))==54 and coef({(2,):1,(-1,):1},3,(0,))==3 and coef({(1,0,0):1,(0,1,0):1,(0,0,1):1},4,(1,1,2))==12 and coef({(1,0):1,(0,1):1,(0,0):5},3,(1,1))==30
assert [i for i in upto if div(i)==0]==[1,7,11,13,17,19,23,29] and [i for i in upto if div(i)==2]==[6,10,12,15,18,20,24] and [i for i in upto if div(i)==3]==[30]
walks=[''.join(s) for s in multiset(dict(R=2,U=2))]; good=[w for w in walks if all(w[:i].count('U')<=w[:i].count('R') for i in range(5))]
assert len(walks)==6 and sorted(good)==['RRUU','RURU']
own=[(''.join(s),[str(i+1) for i in range(3) if s[i]==str(i+1)]) for s in permutations('123')]
assert [sum(len(f)==k for _,f in own) for k in range(4)]==[2,3,0,1]
assert sum('AB' in ''.join(s) for s in permutations('ABCD'))==6 and C(4,2)//3==2

theory='''<h1>Unit 5: Combinatorics</h1>
<p>Theory first, then all 28 question bank questions solved, then exam practice.</p>
<div class="box"><b>Short on time?</b> Read Part 1, then only the questions marked ★. The others use the same methods with new numbers.</div>
<h2>Part 1. Theory</h2>
<p class="t">Your question bank has no theory. This part is standard textbook theory added by the engine, limited to what the 28 questions need.</p>
<p><b>One symbol used everywhere:</b> C(n, r), also written <sup>n</sup>C<sub>r</sub>, is the number of ways to choose r things out of n. For example C(3, 2) = 3, because from A, B, C you can choose AB, AC or BC.</p>'''

theory+='<h3>1. Binomial and multinomial theorem</h3>'+p(
 '<b>The question it answers:</b> if you multiply out (a + b)³, what number stands in front of ab²? That number is called the <b>coefficient</b> of ab². The theorem finds it without multiplying everything out.',
 '<b>The idea.</b> (a + b)³ means (a + b)(a + b)(a + b). From each bracket you pick one term, a or b, and multiply your three picks. To get ab², you must pick b from two brackets and a from one. The orders are abb, bab and bba, so there are <b>3 ways</b>, and the coefficient is 3.',
 'That is C(3, 2): choose which 2 of the 3 brackets give b. With n brackets, and b picked r times:')
theory+=eq('"General term" = C(n,r) a^{n-r} b^{r}')
theory+=p('“General term” means any one term of the full answer. You choose r to get the term you want. For ab² in (a + b)³, n = 3 and r = 2, which gives C(3, 2) × a × b² = 3ab², the same as above.')
theory+=p('<b>Now put numbers inside the bracket.</b> Find the coefficient of xy² in (2x − 3y)³.')+ol(
 'Match it with (a + b)<sup>n</sup>: here <b>a = 2x</b>, <b>b = −3y</b> and n = 3. The minus sign belongs to b.',
 'We want y², so b is picked twice: r = 2. Then a is picked 3 − 2 = 1 time.',
 'Put these in the general term:'+eq('C(3,2) (2x)^{1} (-3y)^{2} = 3 × 2x × 9y^{2} = 54xy^{2}'))+p('The coefficient is <b>54</b>.')
theory+=box('<b>The number and its sign get the power too.</b> In this example you picked the whole term −3y twice, so (−3y)² = (−3)² × y² = 9y². It is not −3y². An even power removes the minus sign. An odd power keeps it: (−3)³ = −27.')
theory+=p('<b>When x is in both terms,</b> you cannot see r straight away. Collect the powers of x first. Example: find the term with no x in (x² + 1/x)³. “No x” is also written x⁰.')
theory+=eq('C(3,r) (x^{2})^{3-r} ({1//x})^{r} = C(3,r) x^{6-2r} x^{-r} = C(3,r) x^{6-3r}')+p('No x means 6 − 3r = 0, so r = 2, and the answer is C(3, 2) = <b>3</b>.')
theory+=p('<b>Three or more terms: the multinomial theorem.</b> It is the same picking idea. To get xyz² from (x + y + z)⁴, the four brackets must give x, y, z, z in some order. Four picks can be ordered in 4! = 24 ways, but swapping the two z’s changes nothing, so divide by 2!. The coefficient is 24/2 = <b>12</b>. In general:')
theory+=eq('"Coefficient of " a^{p} b^{q} c^{s} "  in  " (a + b + c)^{n} = {n!//p! q! s!}')
theory+=p('Here p, q and s say how many times each term is picked. There are n brackets, so <b>'+nb('p + q + s = n')+'</b>. Numbers and signs in front get their powers here too.',
 '<b>If the powers do not add up to n,</b> the missing picks came from the plain number in the bracket. Example: the coefficient of xy in (x + y + 5)³. One bracket gives x and one gives y, so the third bracket must give 5:')+eq('{3!//1! 1! 1!} × 5 = 6 × 5 = 30')

theory+='<h3>2. Principle of inclusion and exclusion</h3>'+p(
 '<b>The question it answers:</b> how many things have <b>none</b> of some properties? Example: how many numbers from 1 to 30 are not divisible by 2, 3 or 5?',
 '<b>Why simple subtraction fails.</b> From 1 to 30, 15 numbers are divisible by 2, 10 by 3 and 6 by 5. But 30 − 15 − 10 − 6 = −1, which is impossible. Some numbers were subtracted more than once: 6 is in the “by 2” list and in the “by 3” list, and 30 is in all three.',
 '<b>The repair:</b> add the single lists, subtract the pairs, add the triple. Follow how often one number is counted:')
theory+=side(tab(('A number that is in','Add singles','Subtract pairs','Add triple'),('one list, like 4','1','1','<b>1</b>'),('two lists, like 6','2','2 − 1 = 1','<b>1</b>'),('all three, like 30','3','3 − 3 = 0','0 + 1 = <b>1</b>')),venn(('by 2','by 3','by 5'),(1,1,1,2,2,2,3),'How many lists each part is in'),1.7)
theory+=p('At the end every number is counted exactly once. These are the names used in every question:')
theory+=tab(('Name','What it means','In this example'),('N','everything','30'),('S₁','all the single counts added','15 + 10 + 6 = 31'),('S₂','all the pair counts added','by 2 and 3: 5, &nbsp;by 2 and 5: 3, &nbsp;by 3 and 5: 2. &nbsp;Total 10'),('S₃','all the triple counts added','by 2, 3 and 5: only 30. &nbsp;Total 1'),w=(9,33))
theory+=eq('"At least one" = S_{1} - S_{2} + S_{3} = 31 - 10 + 1 = 22')+eq('"None" = N - S_{1} + S_{2} - S_{3} = 30 - 31 + 10 - 1 = 8')
theory+=p('<b>Check by listing:</b> 1, 7, 11, 13, 17, 19, 23, 29. There are 8. With four properties the signs just continue: + S₄.')
theory+=box('<b>Steps for every question of this type</b>',ol('Write N, the total.','Write the conditions you want to <b>avoid</b>.','Count S₁ (one at a time), S₂ (two together), S₃ (three together).','Put them in the formula. The signs go −, +, −, +.'))
theory+=p('<b>Two counting tools you will need</b>')+ul(
 '<b>Divisible by both 6 and 8</b> means divisible by their <b>LCM 24</b>, not by 6 × 8 = 48. The number 24 shows why: 6 and 8 both divide it. To count such numbers up to 300, do 300/24 = 12.5 and drop the decimals: 12.',
 '<b>Letters that must stay together</b> are glued into one block. Example: how many arrangements of A, B, C, D contain AB? The items are now [AB], C and D. That is 3 items, so 3! = 6 ways. A block of 2 letters turned 4 items into 3.')
theory+=p('<b>“Exactly m” and “at least m” (the generalization).</b> Use the same example with m = 2. '+nb('S₂ = 10')+' counts the numbers in two lists. But 30 is in all three lists, so it was counted once in <b>each of the 3 pairs</b>.')+ul(
 '<b>Exactly two lists:</b> 30 should not be counted at all, so remove it 3 times: 10 − 3 × 1 = <b>7</b>. They are 6, 10, 12, 15, 18, 20, 24.',
 '<b>At least two lists:</b> 30 should be counted once, so remove it 2 times: 10 − 2 × 1 = <b>8</b>.')
theory+=p('The general formulas do the same. Each C(…) is the number of extra times such an item was counted.')
theory+=eq('"Exactly " m: "  " E_{m} = S_{m} - C(m+1,1) S_{m+1} + C(m+2,2) S_{m+2} - …')+eq('"At least " m: "  " L_{m} = S_{m} - C(m,m-1) S_{m+1} + C(m+1,m-1) S_{m+2} - …')

theory+='<h3>3. Catalan numbers</h3>'+p('<b>The question it answers:</b> you walk on a grid using two moves, <b>R</b> (one step right) and <b>U</b> (one step up). You start on a slanted line and finish on it. How many walks <b>never go above the line</b>?')
theory+=f'<div class="pics">{lattice(3,"RRURUU","start","end","Allowed: never above the line")}{lattice(3,"RUURRU","start","end","Not allowed: goes above the line")}</div>'
theory+=p('<b>Small case:</b> 2 steps right and 2 steps up. There are 6 orders: RRUU, RURU, RUUR, URRU, URUR, UURR. Only <b>RRUU and RURU</b> never go above the line, so the count is 2. These counts are the Catalan numbers:')
theory+=eq('C_{n} = {1//n+1} C(2n,n) "    where n = steps right = steps up"')
theory+=p('For n = 2 this gives (1/3) × C(4, 2) = 6/3 = <b>2</b>, the same as the list. Do not mix up C<sub>n</sub>, one Catalan number, with C(n, r), the choosing symbol.',
 '<b>Reading the formula:</b> a walk has 2n moves. C(2n, n) counts all walks, because you choose which n of the 2n moves are R. Out of every n + 1 walks, 1 never goes above the line. The proof is not needed for your question bank.')
theory+=f'<table class="d">{row("n",range(9))}{row("C<sub>n</sub>",[catalan(k) for k in range(9)])}</table>'
theory+=p('<b>The line can be moved.</b> y = x − 1 is the line y = x slid down by 1, and y = x + 4 is slid up by 4. Sliding the whole picture does not change the number of walks. <b>Only n matters.</b>')
theory+=box('<b>Steps</b>',ol('Show that the start is on the line. Put its x into the equation and see if you get its y.','Do the same for the end.','Find n = steps right = steps up, and work out C<sub>n</sub>.'))

theory+='<h3>4. Derangements: nothing is in its right place</h3>'+p('<b>The question it answers:</b> 3 letters go into 3 addressed envelopes. In how many ways can <b>every</b> letter go into a wrong one?','<b>Small case:</b> list all 3! = 6 arrangements of 1, 2, 3, and note which numbers are in their own place.')
theory+=f'<table class="d">{row("Arrangement",[s for s,_ in own])}{row("In its own place",[", ".join(f) or "<b>none</b>" for _,f in own])}</table>'
theory+=p('Two of them, 231 and 312, have nothing in its own place. Such an arrangement is called a <b>derangement</b>. The number of derangements of n items is written d<sub>n</sub>, so d₃ = 2.',
 '<b>Where the formula comes from.</b> It is inclusion and exclusion. The conditions to avoid are “1 is in its own place”, “2 is in its own place”, and so on. For 3 items: fix one item (3 choices) and the other two can go in 2! ways. Fix two (3 choices) and the last goes in 1! way. Fix all three: 1 way.')
theory+=eq('d_{3} = 3! - 3 × 2! + 3 × 1! - 1 = 6 - 6 + 3 - 1 = 2')+p('The same steps for n items give:')+eq('d_{n} = n! (1 - {1//1!} + {1//2!} - {1//3!} + … + (-1)^{n}{1//n!})')
theory+=p('<b>Faster by hand:</b> build each value from the one before it.')+eq('d_{n} = n × d_{n-1} + (-1)^{n} "    starting from  " d_{1} = 0')
theory+=p('The last part means: <b>add 1 if n is even, subtract 1 if n is odd</b>. So d₂ = 2 × 0 + 1 = 1, '+nb('d₃ = 3 × 1 − 1 = 2')+', &nbsp;'+nb('d₄ = 4 × 2 + 1 = 9')+'.')
theory+=f'<table class="d">{row("n",range(1,11))}{row("d<sub>n</sub>",[d(k) for k in range(1,11)])}</table>'
theory+=tab(('The question says','Number of ways','Why','For 3 items'),
 ('No one gets their own','d<sub>n</sub>','derangement','2'),('Everyone gets their own','1','only one arrangement does this','1'),
 ('Exactly k get their own','C(n, k) × d<sub>n−k</sub>','choose the k who are right, derange the rest','k = 1: &nbsp;3 × d₂ = 3'),
 ('At least one gets their own','n! − d<sub>n</sub>','everything except “none”','6 − 2 = 4'),
 ('At least two get their own','n! − d<sub>n</sub> − n × d<sub>n−1</sub>','everything except “none” and “exactly one”','6 − 2 − 3 = 1'),w=(26,26,30))
theory+=p('<b>For probability,</b> divide by the total n!. For 3 items, the probability that nothing is in its own place is 2/6. When n is large, d<sub>n</sub>/n! is very close to e<sup>−1</sup> ≈ 0.368, so you never have to work out something like d₃₀ by hand.')

Lb=['12','3#']; sL,eL,picL=expand('Board',Lb,'1'); assert sL=='' and set(eL)==set('23') and mul(ONE,ONE)==[1,2,1] and add([0,1],[1,2,1])==L3
theory+='<h3>5. Rook polynomials</h3>'+p('<b>The question it answers:</b> a rook is a chess piece that attacks everything in its <b>row and column</b>. In how many ways can you place rooks on a board so that <b>no two attack each other</b>? Shaded squares cannot be used.',
 '<b>What it is good for:</b> let the rows be people and the columns be jobs, and leave unshaded the jobs each person can do. A rook means “this person gets this job”. No two rooks in one row or column means nobody gets two jobs and no job is given twice.')
theory+=side(p('<b>Small case:</b> the 2 × 2 board.')+ul('0 rooks: <b>1</b> way (leave the board empty)','1 rook: <b>4</b> ways, one for each square','2 rooks: <b>2</b> ways, on {1, 4} or on {2, 3}')+p(f'Written as a polynomial: {P(SQ)}'),board(['12','34'],'The 2 × 2 board'),2.4)
theory+=p('You never solve for x here. It is only a label: <b>the number in front of x² is the number of ways to place 2 rooks.</b> In general r<sub>k</sub> is the number of ways to place k rooks:')+eq('r(C,x) = 1 + r_{1}x + r_{2}x^{2} + r_{3}x^{3} + … "    for a board C"')
theory+=p('There are three ways to find these numbers. All three are shown on the same small board, an L of three squares: 1 and 2 in the top row, 3 below 1.')
theory+=side(p('<b>(a) Count directly.</b> r₁ is the number of unshaded squares: 3. For r₂, take two rows. Row 1 has 2 squares and row 2 has 1, so there are '+nb('2 × 1 = 2')+' pairs. But 1 and 3 are in the same column, so they attack each other. Remove that pair: r₂ = 2 − 1 = 1.',f'So the polynomial is {P(L3)}. With more rows, do this for every pair of rows and add.'),board(Lb,'The L board'),3)
theory+=p('<b>(b) Split the board.</b> If two parts share no row and no column, a rook in one part can never attack a rook in the other. So <b>multiply</b> their polynomials. Example: squares 2 and 3 above share no row and no column. One square alone gives 1 + x, so together they give (1 + x)(1 + x) = 1 + 2x + x².',
 '<b>(c) Expansion formula.</b> Choose one square. Every placement either <b>has a rook on it or does not</b>. Work out both cases and add.')
theory+=eq('r(C,x) = x · r(C_{s},x) + r(C_{e},x)')+ul('<b>C<sub>s</sub>, rook on the square:</b> nothing else can be in its row or column, so delete the whole <b>row and column</b>. The x in front counts this rook.','<b>C<sub>e</sub>, no rook on it:</b> delete <b>only that square</b>.')
theory+=picL+p('For the L board with square 1 chosen: C<sub>s</sub> has no squares left, so its polynomial is 1. C<sub>e</sub> is squares 2 and 3, which gave 1 + 2x + x² in (b). Put them together: '+nb('x(1) + (1 + 2x + x²) = 1 + 3x + x²')+'. It matches (a).',
 '<b>Which square should you choose?</b> The one that joins two parts of the board. Once it is deleted, the board splits, and you can multiply.','<b>Four small boards to remember.</b> Most rook questions reduce to these:')
theory+=f'<div class="pics">{board(["1"],P(ONE))}{board(["12"],P(TWO))}{board(["12","3."],P(L3))}{board(["12","34"],P(SQ))}</div>'

formulas=f'''<h2 class="new">Formula list</h2>
<table class="w"><tr><th style="width:37%">Formula</th><th style="width:34%">Symbols</th><th>Use when</th></tr>
{fl(m("C(n,r) a^{n-r} b^{r}"),"r = power of the second term","Two terms in the bracket")}
{fl(m("{n!//p! q! s!}")+" × (each number)<sup>its power</sup>","p + q + s = n","Three or more terms")}
{fl(m("N - S_{1} + S_{2} - S_{3} + …"),"N = total, S₁ = singles, S₂ = pairs, S₃ = triples","“None”, “not”, “neither”")}
{fl(m("S_{1} - S_{2} + S_{3} - …"),"same","“At least one”")}
{fl(m("E_{m} = S_{m} - C(m+1,1) S_{m+1} + …"),"m = how many conditions are true","“Exactly m”")}
{fl(m("L_{m} = S_{m} - C(m,m-1) S_{m+1} + …"),"same","“At least m”")}
{fl(m("C_{n} = {1//n+1} C(2n,n)"),"n = steps right = steps up","Paths that never rise above a line")}
{fl(m("d_{n} = n! (1 - {1//1!} + {1//2!} - …)"),"n = number of items","Nothing in its own place")}
{fl(m("d_{n} = n × d_{n-1} + (-1)^{n}"),"d₁ = 0","Quick table of d values")}
{fl(m("C(n,k) d_{n-k}"),"k = number in the right place","Exactly k in the right place")}
{fl(m("r(C,x) = x · r(C_{s},x) + r(C_{e},x)"),"C<sub>s</sub>: row and column deleted<br>C<sub>e</sub>: square deleted","“Using the expansion formula”")}
{fl(m("r(C,x) = r(C_{1},x) r(C_{2},x)"),"C₁, C₂ share no row or column","The board splits into parts")}
</table>
<div class="box"><b>Points to remember</b><ul>
<li>(−3y)² = 9y², but (−3y)³ = −27y³. The number and its sign get the power too.</li>
<li>Powers do not add up to n? The missing picks came from the plain number.</li>
<li>“Divisible by 6 and 8” uses the LCM 24, not 48.</li>
<li>“Show that 7 or more” asks for the smallest possible value (II.2).</li>
<li>Gluing k letters into one block removes k − 1 items (II.7).</li>
<li>Before using C<sub>n</sub>, show that both points lie on the line.</li>
<li>Use d<sub>n</sub> only when <b>every</b> item is restricted. If only some are (IV.5), use inclusion and exclusion.</li>
<li>A rook polynomial starts with 1. The number in front of x is the number of unshaded squares.</li></ul></div>'''

# ---------- Part 2 ----------
sec=lambda t,clue:f'<h3>{t}</h3><p class="keep"><b>How to recognise it:</b> {clue}</p>'
long=lambda s:s.replace('class="q"','class="q sol"')
sol='<h2 class="new">Part 2. Question bank, solved</h2><p>Question numbers match your sheet. The wording is shortened.</p><p>Each solution has two parts. The <b>grey box</b> is how to think about the question, and is not for your answer sheet. <b>Below it</b> is what to write in the exam. “What it tests” is the engine’s reading of the question, not your teacher’s.</p>'

sol+=sec('Section I. Binomial and multinomial theorem','“find the coefficient of …” and a bracket with a power.')
sol+=long(item('I.1','Coefficient of x¹²y¹³ in (2x − 3y)²⁵.',
 think('whether you carry the 2 and the −3 along with their powers.','25 brackets are multiplied. To get x¹²y¹³, pick 2x from 12 of them and −3y from the other 13. That uses all 25 brackets, so this term does exist.')
 +p('Compare with (a + b)<sup>n</sup>: a = 2x, b = −3y, n = 25.')+eq('"General term" = C(25,r) (2x)^{25-r} (-3y)^{r}')+p('For y¹³, r = 13. Then the power of x is 25 − 13 = 12, as needed.')+eq('C(25,13) (2x)^{12} (-3y)^{13} = C(25,13) × 2^{12} × (-3)^{13} × x^{12} y^{13}')+p('13 is odd, so (−3)¹³ = −3¹³ and the answer is negative.'),
 '−C(25, 13) × 2¹² × 3¹³ ≈ −3.396 × 10¹⁶'))
assert f"{Q['I1']:.3e}"=='-3.396e+16' and C(12,3)==220 and C(15,10)==3003 and C(10,9)==10 and 2*(15-10)==10
sol+=long(item('I.2','Find the coefficient of (i) x⁹y³ in (2x − 3y)¹² &nbsp; (ii) x⁰ in (3x² − 2/x)¹⁵ &nbsp; (iii) x¹² in x³(1 − 2x)¹⁰.',
 think('three versions of the same idea, each with a new twist.','(i) is like I.1. In (ii), x is in both terms: x² raises the power and 1/x lowers it, so you must first find which r makes them cancel. In (iii), the x³ outside already gives 3 of the 12 powers, so the bracket only has to give x⁹.')
 +p('<b>(i)</b> a = 2x, b = −3y, n = 12. For y³, r = 3, and x gets 12 − 3 = 9.')+eq('C(12,3) × 2^{9} × (-3)^{3} = 220 × 512 × (-27) = %s'%Q['I2i'])
 +p('<b>(ii)</b> a = 3x², b = −2/x, n = 15. In the general term, a<sup>15−r</sup> gives x<sup>2(15−r)</sup> = x<sup>30−2r</sup>, and b<sup>r</sup> gives x<sup>−r</sup>.')+eq('C(15,r) (3x^{2})^{15-r} (-{2//x})^{r} = C(15,r) 3^{15-r} (-2)^{r} x^{30-3r}')
 +p('For x⁰, 30 − 3r = 0, so r = 10. Then the power of 3 is 15 − 10 = 5.')+eq('C(15,10) × 3^{5} × (-2)^{10} = 3003 × 243 × 1024 = %s'%Q['I2ii'])
 +p('<b>(iii)</b> We need x⁹ from (1 − 2x)¹⁰. Here a = 1, b = −2x, n = 10, so r = 9.')+eq('C(10,9) × 1^{1} × (-2)^{9} = 10 × (-512) = %s'%Q['I2iii']),
 f"(i) {num(Q['I2i'])} &nbsp; (ii) {Q['I2ii']} &nbsp; (iii) {num(Q['I2iii'])}",1))
assert multinom(1,1,2)==12 and multinom(2,2,3)==210 and multinom(2,3,2,5,4)==302702400 and 2+3+2+5+4==16 and f"{Q['I3iii']:.3e}"=='4.359e+14'
sol+=long(item('I.3','Find the coefficient of (i) xyz² in (2x − y − z)⁴ &nbsp; (ii) x²y²z³ in (3x − 2y − 4z)⁷ &nbsp; (iii) a²b³c²d⁵ in (a + 2b − 3c + 2d + 5)¹⁶.',
 think('the multinomial theorem, and in (iii) whether you notice the plain number 5.','there are three or more terms, so use n!/(p! q! s!) and then each number raised to its power. First check that the powers add up to n. If they do not, the missing picks came from the plain number.')
 +p('<b>(i)</b> The terms are 2x, −y, −z. The numbers in front are 2, −1, −1. Powers: 1 + 1 + 2 = 4 = n.')+eq('{4!//1! 1! 2!} (2)^{1} (-1)^{1} (-1)^{2} = 12 × 2 × (-1) × 1 = %s'%Q['I3i'])
 +p('<b>(ii)</b> The numbers are 3, −2, −4. Powers: 2 + 2 + 3 = 7 = n.')+eq('{7!//2! 2! 3!} (3)^{2} (-2)^{2} (-4)^{3} = 210 × 9 × 4 × (-64) = %s'%Q['I3ii'])
 +p('<b>(iii)</b> The powers add up to 2 + 3 + 2 + 5 = 12, but there are 16 brackets. The other 16 − 12 = <b>4 brackets give the constant 5</b>. So 5 gets the power 4, and 4! goes in the denominator.')
 +eq('{16!//2! 3! 2! 5! 4!} (1)^{2} (2)^{3} (-3)^{2} (2)^{5} (5)^{4}')+eq('= 302702400 × 8 × 9 × 32 × 625 ≈ 4.359 × 10^{14}'),
 f"(i) {num(Q['I3i'])} &nbsp; (ii) {num(Q['I3ii'])} &nbsp; (iii) {Q['I3iii']} ≈ 4.359 × 10¹⁴",1))

sol+=sec('Section II. Inclusion and exclusion','“none”, “not”, “neither” or “at least one”, with groups that overlap.')
assert 582+627+543==1752 and 217+307+250==774 and (217-212,307-212,250-212)==(5,95,38) and (582-212-5-95,627-212-5-38,543-212-95-38)==(270,372,198)
sol+=item('II.1','Of 1200 students, 582 took economics, 627 English and 543 mathematics. 217 took economics and English, 307 economics and mathematics, 250 mathematics and English. 212 took all three. How many took none?',
 think('the basic formula, with every number given.','582 + 627 + 543 is already more than 1200. That is the sign that students are counted more than once, so use inclusion and exclusion.')
 +f'<div class="pics" style="align-items:center"><div style="flex:1.5">'+p('N = 1200','S₁ = 582 + 627 + 543 = 1752 &nbsp;(one subject at a time)','S₂ = 217 + 307 + 250 = 774 &nbsp;(two at a time)','S₃ = 212 &nbsp;(all three)')+eq('"None" = N - S_{1} + S_{2} - S_{3}')+eq('= 1200 - 1752 + 774 - 212 = %d'%Q['II1'])+f'</div>{venn(("Economics","English","Maths"),(270,372,198,5,95,38,212),"The parts add up to 1190",out="none: 10")}</div>',
 '10 students took none of the three.',note='<b>Check with the picture.</b> Fill it from the middle outwards. All three: 212. Economics and English only: 217 − 212 = 5. Economics only: 582 − 212 − 5 − 95 = 270. Find the others the same way.')
assert 270+372+198+5+95+38+212==1190 and 15+8+6==29 and 12+5+3+3==23 and 11+4+3+1+3==22
sol+=long(item('II.2','Of 30 students, 15 study History, 8 Economics and 6 Geography. 3 study all three. Show that 7 or more study none of them.',
 think('what to do when a number you need is <b>missing</b>.','the question never says how many study two subjects, so S₂ is unknown and “none” cannot be one fixed number. That is why it says “7 <b>or more</b>”. So find the <b>smallest</b> value S₂ can have. That gives the smallest value of “none”.')
 +p('<b>Step 1. Write what is given.</b> N = 30, &nbsp;S₁ = 15 + 8 + 6 = 29, &nbsp;S₃ = 3. S₂ is not given.')+eq('"None" = N - S_{1} + S_{2} - S_{3} = 30 - 29 + S_{2} - 3 = S_{2} - 2')
 +p('<b>Step 2. Find the smallest S₂.</b> S₂ adds three pair counts: History and Economics, Economics and Geography, History and Geography. The 3 students who study all three subjects are in <b>each</b> of these pairs. So each pair count is at least 3.')+eq('S_{2} ≥ 3 + 3 + 3 = 9')
 +p('<b>Step 3. Put it back.</b>')+eq('"None" = S_{2} - 2 ≥ 9 - 2 = 7'),
 '7 or more students study none of the subjects. Hence shown.',1,note=side(p('<b>See it happen.</b> The picture shows the smallest case: nobody studies exactly two subjects. Then 12 + 5 + 3 + 3 = 23 students study something, and 30 − 23 = <b>7</b> study nothing.','Now let one more student take both History and Economics. History only becomes 11, Economics only becomes 4, and 22 students study something. So 8 study nothing. <b>More overlap means more students left with none.</b>'),venn(('History','Econ.','Geography'),(12,5,3,0,0,0,3),'The smallest case',out='none: 7'),1.7)))
assert (500//2,500//3,500//5,500//6,500//10,500//15,500//30)==(250,166,100,83,50,33,16)
sol+=item('II.3','Among the first 500 positive integers, how many are not divisible by 2, 3 or 5?',
 think('turning “not divisible by” into “none”.','the conditions to avoid are “divisible by 2”, “by 3” and “by 5”. Every third number is divisible by 3, so there are 500/3 = 166.67, which means 166 of them. Drop the decimals, because the 167th one would be 501.')
 +p('N = 500')+tab(('','Divisible by','How many','Sum'),('S₁','2 &nbsp;|&nbsp; 3 &nbsp;|&nbsp; 5','250 &nbsp;|&nbsp; 166 &nbsp;|&nbsp; 100','516'),('S₂','2 and 3 → 6 &nbsp;|&nbsp; 2 and 5 → 10 &nbsp;|&nbsp; 3 and 5 → 15','83 &nbsp;|&nbsp; 50 &nbsp;|&nbsp; 33','166'),('S₃','2, 3 and 5 → 30','16','16'))
 +eq('"None" = N - S_{1} + S_{2} - S_{3} = 500 - 516 + 166 - 16 = %d'%Q['II3']),f"{Q['II3']} integers.")
sol+=item('II.4','Of 100 students, 32 study mathematics, 20 physics, 45 biology, 15 mathematics and biology, 7 mathematics and physics, 10 biology and physics. 30 study none. How many study all three?',
 think('using the same formula <b>backwards</b>.','usually you are given “all three” and asked for “none”. Here “none” = 30 is given and “all three” is missing. Call it x, write the same formula, and solve for x.')
 +p('N = 100, &nbsp;S₁ = 32 + 20 + 45 = 97, &nbsp;S₂ = 15 + 7 + 10 = 32. Let S₃ = x.')+eq('"None" = N - S_{1} + S_{2} - S_{3}')+eq('30 = 100 - 97 + 32 - x = 35 - x')+eq('x = 35 - 30 = %d'%Q['II4']),f"{Q['II4']} students study all three subjects.",note='<b>Check:</b> it cannot be more than the smallest pair count, which is 7. 5 is fine.')
assert (300//5,300//6,300//8,300//30,300//40,300//24,300//120)==(60,50,37,10,7,12,2)
sol+=item('II.5','How many integers from 1 to 300 are divisible by (a) at least one of 5, 6, 8 &nbsp; (b) none of 5, 6, 8?',
 think('the LCM trap.','6 and 8 share the factor 2. A number divisible by both does not have to be divisible by 48: 24 is divisible by both. So use the LCM each time. Also, (b) is simply everything that is not in (a).')
 +p('N = 300')+tab(('','Divisible by','How many','Sum'),('S₁','5 &nbsp;|&nbsp; 6 &nbsp;|&nbsp; 8','60 &nbsp;|&nbsp; 50 &nbsp;|&nbsp; 37','147'),('S₂','5 and 6 → 30 &nbsp;|&nbsp; 5 and 8 → 40 &nbsp;|&nbsp; <b>6 and 8 → 24</b>','10 &nbsp;|&nbsp; 7 &nbsp;|&nbsp; <b>12</b>','29'),('S₃','5, 6 and 8 → LCM 120','2','2'))
 +eq('"(a)  At least one" = S_{1} - S_{2} + S_{3} = 147 - 29 + 2 = %d'%Q['II5a'])+eq('"(b)  None" = N - 120 = 300 - 120 = %d'%Q['II5b']),f"(a) {Q['II5a']} &nbsp; (b) {Q['II5b']}",1)
assert (multinom(5,4,3),multinom(1,4,3),multinom(5,1,3),multinom(5,4,1),multinom(1,1,3),multinom(1,4,1),multinom(5,1,1))==(27720,280,504,1260,20,30,42) and 280+504+1260==2044 and 20+30+42==92
sol+=long(item('II.6','In how many ways can 5 a’s, 4 b’s and 3 c’s be arranged so that all the identical letters are not in a single block?',
 think('inclusion and exclusion together with the glue method.','what is not allowed is aaaaa side by side, or bbbb side by side, or ccc side by side. That gives three conditions to avoid. To count arrangements with aaaaa together, glue the five a’s into <b>one item</b>. Then 12 letters become 1 + 4 + 3 = 8 items.')
 +p('Total arrangements of the 12 letters. Divide by 5!, 4! and 3! because the same letters can be swapped without any change:')+eq('N = {12!//5! 4! 3!} = 27720')
 +p('Let c₁: all the a’s are in one block, c₂: all the b’s, c₃: all the c’s.')
 +tab(('Glued','Items to arrange','Ways'),('a’s','[aaaaa] + 4 b + 3 c = 8 items','8!/(4! 3!) = 280'),('b’s','[bbbb] + 5 a + 3 c = 9 items','9!/(5! 3!) = 504'),('c’s','[ccc] + 5 a + 4 b = 10 items','10!/(5! 4!) = 1260'),
  ('a’s and b’s','2 blocks + 3 c = 5 items','5!/3! = 20'),('a’s and c’s','2 blocks + 4 b = 6 items','6!/4! = 30'),('b’s and c’s','2 blocks + 5 a = 7 items','7!/5! = 42'),('all three','3 blocks = 3 items','3! = 6'),w=(22,44))
 +p('S₁ = 280 + 504 + 1260 = 2044, &nbsp;&nbsp;S₂ = 20 + 30 + 42 = 92, &nbsp;&nbsp;S₃ = 6')
 +eq('"None" = N - S_{1} + S_{2} - S_{3} = 27720 - 2044 + 92 - 6 = %d'%Q['II6']),f"{Q['II6']} ways.",1,'This reads the question as: no letter has all its copies together.'))
assert Q['II7']==F(26)-(3*F(24)+F(23))+(3*F(22)+3*F(21))-(F(20)+3*F(19))+F(17) and f"{Q['II7']:.3e}"=='4.014e+26' and f'{F(26):.3e}'=='4.033e+26'
W=['CAR','DOG','PUN','BYTE']; assert len(set(''.join(W)))==13
for k,want in {1:{24:3,23:1},2:{22:3,21:3},3:{20:1,19:3},4:{17:1}}.items():
    got={}
    for s in combinations(W,k): n=k+26-len(''.join(s)); got[n]=got.get(n,0)+1
    assert got==want
sol+=item('II.7','In how many ways can the 26 letters be permuted so that none of the patterns CAR, DOG, PUN or BYTE occurs?',
 think('the glue method with <b>four</b> conditions, where one pattern has a different length.','“permuted” just means arranged in a row. “CAR occurs” means C, A, R stand next to each other in this order, like the CAR in QM<b>CAR</b>X. To count the arrangements that contain CAR, glue it into one tile [CAR]. Now you arrange that tile and the other 23 letters: 1 + 23 = 24 items, so 24! ways. BYTE uses up 4 letters, so it leaves only 22: 1 + 22 = 23 items, 23! ways.')
 +p('Total: N = 26!. &nbsp;Let c₁: CAR occurs, c₂: DOG, c₃: PUN, c₄: BYTE. We want none of them.','The four patterns have no letter in common, so any of them can occur together. Glue each one that occurs into a tile.')
 +tab(('Patterns that occur','Tiles + letters = items','Ways','How many choices'),
  ('CAR, or DOG, or PUN','1 + 23 = 24','24!','3'),('BYTE','1 + 22 = 23','23!','1'),
  ('Two 3-letter, like CAR and DOG','2 + 20 = 22','22!','3 (any two of the three)'),('One 3-letter and BYTE','2 + 19 = 21','21!','3 (BYTE with any one)'),
  ('CAR, DOG and PUN','3 + 17 = 20','20!','1'),('Two 3-letter and BYTE','3 + 16 = 19','19!','3 (BYTE with any two)'),
  ('All four','4 + 13 = 17','17!','1'),w=(36,24,9))
 +p('Multiply “ways” by “how many choices”, and add the rows that have the same number of patterns:')
 +eq('S_{1} = 3(24!) + 23! "        " S_{2} = 3(22!) + 3(21!)')+eq('S_{3} = 20! + 3(19!) "        " S_{4} = 17!')
 +p('With four conditions the formula has one more term, + S₄:')+eq('"None" = N - S_{1} + S_{2} - S_{3} + S_{4}'),
 '26! − [3(24!) + 23!] + [3(22!) + 3(21!)] − [20! + 3(19!)] + 17! ≈ 4.014 × 10²⁶',note='<b>Check the size:</b> 26! ≈ 4.033 × 10²⁶. The answer is only slightly smaller, which makes sense, because a random arrangement rarely contains a given word.')

sol+=sec('Section III. Catalan numbers','moves R and U, and paths that “do not rise above” a line.')
assert [C(2*n,n) for n in (5,4,3,8)]==[252,70,20,12870]
sol+=item('III.1','Define Catalan number. Find the number of paths from (2, 1) to (7, 6) that do not rise above y = x − 1, using moves R and U.',
 think('whether you see that this is the standard walk, only moved.','the line y = x − 1 is y = x slid down by 1. If the start and the end are both on it, the answer is a Catalan number, and the only thing left to find is n.')
 +'<div class="pics" style="align-items:center"><div style="flex:1.7">'+p('<b>Definition:</b> the Catalan numbers are')+eq('C_{n} = {1//n+1} C(2n,n), "  " n ≥ 0')+p('The first few are 1, 1, 2, 5, 14, 42.','<b>Is the start (2, 1) on the line?</b> x − 1 = 2 − 1 = 1 = y. Yes.','<b>Is the end (7, 6) on the line?</b> 7 − 1 = 6 = y. Yes.','<b>Find n:</b> steps right = 7 − 2 = 5, and steps up = 6 − 1 = 5. So n = 5.')+eq('C_{5} = {1//6} C(10,5) = {252//6} = %d'%Q['III1'])+'</div>'+lattice(5,'RRURUURRUU','(2, 1)','(7, 6)','One of the 42 paths')+'</div>',f"{Q['III1']} paths.",1)
def cat(no,a,b,line,n,how,chk):
    assert Q[no.replace('.','')]==catalan(n)
    return item(no,f'Paths from {a} to {b} that do not rise above {line}, using moves R and U.',think('the same as III.1, with new numbers.',how)+p(*chk)+eq('C_{%d} = {1//%d} C(%d,%d) = {%d//%d} = %d'%(n,n+1,2*n,n,C(2*n,n),n+1,catalan(n))),f'{catalan(n)} paths.')
sol+=cat('III.2','(2, 6)','(6, 10)','y = x + 4',4,'the line is y = x slid <b>up</b> by 4. That does not change the count, so check both points and find n.',('Start: 2 + 4 = 6 = y. End: 6 + 4 = 10 = y. Both points are on the line.','n = 6 − 2 = 4 steps right = 10 − 6 = 4 steps up.'))
sol+=cat('III.3','(7, 3)','(10, 6)','y = x − 4',3,'do not be misled by large coordinates such as (10, 6). Only the <b>difference</b> between the two points matters.',('Start: 7 − 4 = 3 = y. End: 10 − 4 = 6 = y. Both points are on the line.','n = 10 − 7 = 3 steps right = 6 − 3 = 3 steps up.'))
sol+=cat('III.4','(3, 8)','(11, 16)','y = x + 5',8,'n = 8 is too large to draw or list, so here you must rely on the formula. Of all '+nb('C(16, 8) = 12870')+' walks, 1 in n + 1, which is 1 in 9, is allowed.',('Start: 3 + 5 = 8 = y. End: 11 + 5 = 16 = y. Both points are on the line.','n = 11 − 3 = 8 steps right = 16 − 8 = 8 steps up.'))

sol+=sec('Section IV. Derangements','“own”, “natural place”, “correct one”, or things given back at random.')
nine=[''.join(s) for s in permutations('1234') if all(s[i]!=str(i+1) for i in range(4))]; assert len(nine)==9==d(4) and [sum(s[0]==c for s in nine) for c in '234']==[3,3,3]
sol+=item('IV.1','Find the number of derangements of 1, 2, 3, 4.',
 think('the definition and the formula.','1 cannot be first, 2 cannot be second, 3 cannot be third and 4 cannot be fourth. The number is small enough to list, so you can check the formula yourself.')
 +eq('d_{4} = 4! (1 - {1//1!} + {1//2!} - {1//3!} + {1//4!})')+eq('= 24 - 24 + 12 - 4 + 1 = 9')
 +p(*[f'Starting with {c}: '+', '.join(s for s in nine if s[0]==c) for c in '234']),'9 derangements.')
sol+=long(item('IV.2','Evaluate d₅, d₆, d₇, d₈.',
 think('whether you can get the values quickly.','the long formula works, but it is slow for four values. Build each one from the one before. Learn this method, because IV.3 to IV.8 use these values.')
 +p('Use '+m('d_{n} = n × d_{n-1} + (-1)^{n}')+' with d₄ = 9. Add 1 when n is even, subtract 1 when n is odd.')
 +''.join(eq('d_{%d} = %d × %d %s 1 = %d'%(n,n,d(n-1),'+' if n%2==0 else '-',d(n))) for n in (5,6,7,8)),'d₅ = 44, &nbsp;d₆ = 265, &nbsp;d₇ = 1854, &nbsp;d₈ = 14833',1,'If the formula is asked for, write d₅ = 5!(1 − 1/1! + 1/2! − 1/3! + 1/4! − 1/5!) and so on. The values are the same.'))
sol+=item('IV.3','A person bets on the finishing position of each of ten horses. In how many ways can the race end so that all the bets are lost?',
 think('seeing a derangement when the question never uses the word.','each horse has one predicted place. Call that its “own place”. A bet is lost when the horse finishes anywhere else. All bets lost means <b>no horse is in its own place</b>.')
 +p('So we need the derangements of 10 items. Continue from d₈ = 14833:')+eq('d_{9} = 9 × 14833 - 1 = %d'%d(9))+eq('d_{10} = 10 × %d + 1 = %d'%(d(9),d(10))),f'{d(10)} ways.')
sol+=item('IV.4','There are 11660 derangements of 1, 2, …, n in which 1, 2, 3, 4, 5 appear in the first five positions. Find n.',
 think('splitting one problem into <b>two separate</b> derangements.','if 1 to 5 stay inside the first five positions, then the other numbers must stay inside the other positions. The two groups never mix. Every arrangement of the first group can go with every arrangement of the second, so multiply.')
 +p('<b>First group:</b> the numbers 1 to 5 fill positions 1 to 5 with none in its own place: d₅ = 44 ways.','<b>Second group:</b> the other n − 5 numbers fill the other n − 5 positions, also with none in its own place: d<sub>n−5</sub> ways.')
 +eq('d_{5} × d_{n-5} = 11660 "   so   " d_{n-5} = {11660//44} = 265')+p('From IV.2, 265 = d₆. So n − 5 = 6.'),'n = 11',1)
ev=[(C(5,k),F(10-k)) for k in range(6)]; assert [a*b for a,b in ev]==[3628800,1814400,403200,50400,3600,120]
sol+=long(item('IV.5','In how many ways can 1, 2, …, 10 be arranged in a line so that no even integer is in its natural place?',
 think('whether you notice that this is <b>not</b> d₁₀.','d₁₀ is for “no number at all is in its place”. Here 1, 3, 5, 7, 9 are free to be in their places. Only 2, 4, 6, 8, 10 are restricted. So go back to inclusion and exclusion, with just five conditions.')
 +p('N = 10!. &nbsp;Let c₁ to c₅ be: 2, 4, 6, 8, 10 is in its own place. We want none of them.','<b>Counting one term:</b> if 2 is fixed in its place, the other 9 numbers can go anywhere, in 9! ways. There are C(5, 1) = 5 choices for the fixed number, so S₁ = 5 × 9!. If two are fixed, 8 numbers are left: S₂ = C(5, 2) × 8!. Continue in the same way.')
 +eq('"None" = 10! - C(5,1) 9! + C(5,2) 8! - C(5,3) 7! + C(5,4) 6! - C(5,5) 5!')+eq('= 3628800 - 1814400 + 403200 - 50400 + 3600 - 120 = %d'%Q['IV5']),f"{Q['IV5']} ways.",1,f'<b>Check the size:</b> it must be more than d₁₀ = {d(10)}, because there are fewer restrictions. It is.'))
assert Q['IV5']>d(10)
sol+=long(item('IV.6','n pairs of gloves, each of a different colour. The right gloves are given at random to n children, then the left gloves. Find the probability that (i) no child gets a matching pair, (ii) every child does, (iii) exactly one does, (iv) at least 2 do.',
 think('finding what “own place” means when things are given out twice.','the right gloves only decide each child’s colour. If a child has the red right glove, then the red left glove is that child’s “own” glove. So only the <b>left</b> gloves matter, and this is a derangement question with n items.')
 +p('After the right gloves are given, the left gloves can be given in <b>n!</b> ways. Divide each count by n!.')
 +p('<b>(i)</b> No one gets their own left glove: d<sub>n</sub> ways.')+eq('P = {d_{n}//n!}')
 +p('<b>(ii)</b> Everyone gets their own: only 1 way.')+eq('P = {1//n!}')
 +p('<b>(iii)</b> Choose the one child who matches in n ways, and derange the other n − 1. Then cancel n, because n! = n × (n − 1)!.')+eq('P = {n × d_{n-1}//n!} = {d_{n-1}//(n-1)!}')
 +p('<b>(iv)</b> “At least 2” is everything except “none” and “exactly one”. So subtract (i) and (iii) from 1.')+eq('P = 1 - {d_{n}//n!} - {d_{n-1}//(n-1)!}'),'(i) d<sub>n</sub>/n! &nbsp; (ii) 1/n! &nbsp; (iii) d<sub>n−1</sub>/(n−1)! &nbsp; (iv) 1 − d<sub>n</sub>/n! − d<sub>n−1</sub>/(n−1)!'))
assert round(d(30)/F(30),4)==round(d(29)/F(29),4)==.3679 and f'{1/F(30):.2e}'=='3.77e-33'
sol+=item('IV.7','Thirty students exchange quiz papers for grading. Find the probability that (i) no one grades his own paper, (ii) every student gets his own, (iii) exactly one gets his own.',
 think('IV.6 with n = 30, and what to do when the numbers are too big.','you cannot work out d₃₀ by hand, and you do not need to. For large n, d<sub>n</sub>/n! ≈ e<sup>−1</sup> ≈ 0.3679.')
 +p('The papers can be given out in 30! ways.')+p('<b>(i)</b> No one gets his own: d₃₀ ways.')+eq('P = {d_{30}//30!} ≈ e^{-1} ≈ 0.3679')
 +p('<b>(ii)</b> Everyone gets his own: 1 way.')+eq('P = {1//30!} ≈ 3.77 × 10^{-33}')
 +p('<b>(iii)</b> Choose the one student in 30 ways, and derange the other 29.')+eq('P = {30 × d_{29}//30!} = {d_{29}//29!} ≈ e^{-1} ≈ 0.3679'),'(i) d₃₀/30! ≈ 0.3679 &nbsp; (ii) 1/30! &nbsp; (iii) d₂₉/29! ≈ 0.3679')
sol+=item('IV.8','10 men hand over their umbrellas. In how many ways can they be returned so that (i) no man, (ii) at least one man, (iii) at least two men receive their own umbrella?',
 think('“at least” questions.','do not add up “exactly 2”, “exactly 3” and so on. Start with everything and remove what you do <b>not</b> want.')
 +p('Total ways: 10! = 3628800.')+p('<b>(i)</b> No man gets his own: this is d₁₀, found in IV.3.')+eq('d_{10} = %d'%d(10))
 +p('<b>(ii)</b> Remove “none” from the total.')+eq('10! - d_{10} = 3628800 - %d = %d'%(d(10),Q['IV8ii']))
 +p('<b>(iii)</b> Also remove “exactly one”: choose that man in 10 ways, and derange the other 9. That is 10 × d₉ = 10 × 133496 = 1334960.')+eq('%d - 1334960 = %d'%(Q['IV8ii'],Q['IV8iii'])),f"(i) {d(10)} &nbsp; (ii) {Q['IV8ii']} &nbsp; (iii) {Q['IV8iii']}",1)
assert 10*d(9)==1334960

sol+=sec('Section V. Rook polynomials','a board with some squares shaded, and “rook polynomial” or “expansion formula”.')
def full(k):
    """Every way to place 3 rooks on a small board, as sets of square numbers."""
    at={(i,j):ch for i,r in enumerate(B[k]) for j,ch in enumerate(r) if ch not in '#.'}
    return [''.join(at[q] for q in s) for s in combinations(sorted(at),3) if len({i for i,_ in s})==3==len({j for _,j in s})]
sets=lambda k:', '.join('{'+', '.join(s)+'}' for s in full(k))
R3=dict(d='Row 2 has only square 3, so use it. Rows 1 and 3 then share columns 1 and 2',e='Column 1 has only square 5, so use it. Rows 1 and 2 then share columns 2 and 3',f='Row 2 uses 4 or 5. Rows 1 and 3 then fill the other two columns')
assert all(len(full(k))==POLY[k][3] for k in R3) and all('3' in s for s in full('d')) and all('5' in s for s in full('e'))
def v1(k):
    rows=B[k]; r=POLY[k]; pr=r2_rows(rows); assert r[1]==len(squares(rows)) and sum(a*b-s for *_,a,b,s in pr)==(r[2] if len(r)>2 else 0)
    w=f'r₁ = {r[1]}'
    if pr: w+='<br>r₂: '+', &nbsp;'.join((f'rows {i}, {j}: ' if len(pr)>1 else '')+f'{a}×{b} − {s} = {a*b-s}' for i,j,a,b,s in pr)+(f'. Sum = <b>{r[2]}</b>' if len(pr)>1 else '')
    if k in R3: w+=f'<br>r₃: {R3[k]}: {sets(k)}. That is <b>{r[3]} ways</b>'
    elif len(pr)==1: w+='<br>r₃ = 0, because there are only 2 rows'
    return f'<tr><td><b>{k}.</b></td><td>{board(rows)}</td><td>{w}</td><td>{P(r)}</td></tr>'
sol+=long(item('V.1','Find the rook polynomial of each board, for the non-shaded squares.',
 think('direct counting, without any formula.','the answer is 1 + r₁x + r₂x² + r₃x³. r₁ is the number of unshaded squares. r₂ is the number of pairs that do not attack each other. r₃ is the number of ways to place 3 rooks, one in each row, all in different columns.')
 +p('<b>How to get r₂, using board c.</b> Row 1 has 3 squares (2, 3, 4) and row 2 has 2 squares (1, 5). That makes 3 × 2 = 6 pairs. But 2 and 1 are in the same column, and so are 4 and 5. Those 2 pairs attack each other, so r₂ = 6 − 2 = 4. The table writes this as 3×2 − 2 = 4.')
 +'<table class="w"><tr><th></th><th>Board</th><th>Working</th><th style="width:27%">r(C, x)</th></tr>'+''.join(map(v1,'abcdef'))+'</table>','the last column of the table.',1))

s,e_,pic=expand('C',B['b'],'1'); assert (s,set(e_))==('4',set('234')) and add([0]+ONE,L3)==SQ
sol+=item('V.2','Find the rook polynomial of the 2 × 2 board by the expansion formula.',
 think('the expansion formula on the easiest board.','pick any square, say 1, and ask: is there a rook on it? If yes, its row and column are used up, and only square 4 is left. If no, only square 1 goes, and 2, 3, 4 are left. Every placement is one of these two cases, so add them.')
 +p('Choose square 1.')+pic+p(f'C<sub>s</sub> is one square, {{4}}: {P(ONE)}',f'C<sub>e</sub> is an L of three squares, {{2, 3, 4}}: {P(L3)}')+eq('r(C,x) = x · r(C_{s},x) + r(C_{e},x)')+eq(f'= x({poly(ONE)}) + ({poly(L3)}) = {poly(SQ)}'),P(SQ),note='This matches V.1(b), where the same board was counted directly.')

V=B['V3']; s1,e1,pic1=expand('Step 1',V,'5'); s2,e2,pic2=expand('Step 2',keep(V,e1),'6'); s3,e3,pic3=expand('Step 3',keep(V,e2),'2')
assert (set(s1),set(s2),set(s3),set(e3))==(set('137'),set('278'),set('147'),set('13478'))
a1=mul(TWO,ONE); a3=mul(TWO,L3); t3=add([0]+a1,a3); t2=add([0]+L3,t3); t1=add([0]+a1,t2)
assert a1==r_of(V,s1)==r_of(V,s3) and L3==r_of(V,s2) and a3==r_of(V,e3) and t3==r_of(V,e2) and t2==r_of(V,e1) and t1==POLY['V3']
sol+=long(item('V.3','By the expansion formula, find the rook polynomial of the board C.',
 think('using the expansion formula <b>again and again</b> without losing track.','one step is not enough here, because the board stays joined after the first square is deleted. So expand C<sub>e</sub> again, until it splits into small boards you know. Then put the pieces back, starting from the last step. Square 5 is a good start because it shares a row or column with four other squares (4, 6, 2, 8).')
 +'<p class="keep"><b>Step 1. Choose square 5.</b></p>'+pic1+p(f'C<sub>s</sub> = {{1, 3, 7}}. Squares 1 and 3 are in one column. Square 7 shares nothing with them, so multiply: {m(f"({poly(TWO)})({poly(ONE)}) = {poly(a1)}")}',f'C<sub>e</sub> = {{1, 2, 3, 4, 6, 7, 8}} is still joined, so expand it again.')
 +'<p class="keep"><b>Step 2. In that C<sub>e</sub>, choose square 6.</b></p>'+pic2+p(f'C<sub>s</sub> = {{2, 7, 8}} is an L: {P(L3)}',f'C<sub>e</sub> = {{1, 2, 3, 4, 7, 8}} is still joined, so expand once more.')
 +'<p class="keep"><b>Step 3. In that C<sub>e</sub>, choose square 2.</b></p>'+pic3+p(f'C<sub>s</sub> = {{1, 4, 7}}. Squares 4 and 7 are in one column, and 1 is apart: {P(a1)}',f'C<sub>e</sub> now splits. {{1, 3}} is one column, and {{4, 7, 8}} is an L: {m(f"({poly(TWO)})({poly(L3)}) = {poly(a3)}")}')
 +p('<b>Put it back together.</b> Each step is x(C<sub>s</sub>) + (C<sub>e</sub>). The result of step 3 is the C<sub>e</sub> of step 2, and the result of step 2 is the C<sub>e</sub> of step 1.')
 +eq(f'"Step 3:  " x({poly(a1)}) + ({poly(a3)}) = {poly(t3)}')+eq(f'"Step 2:  " x({poly(L3)}) + ({poly(t3)}) = {poly(t2)}')+eq(f'"Step 1:  " x({poly(a1)}) + ({poly(t2)}) = {poly(t1)}'),P(t1),note='<b>Check:</b> the number in front of x is 8, and the board has 8 unshaded squares.'))
assert t1[1]==len(squares(V))==8

s,e_,pic=expand('C',B['V4'],'4'); assert (set(s),set(e_))==(set('12'),set('12356')) and add([0]+TWO,mul(SQ,ONE))==POLY['V4'] and POLY['V4'][1]==6
sol+=long(item('V.4','By the expansion formula, find the rook polynomial of the board C.',
 think('choosing the <b>right</b> square.','look for the square that holds the board together. Square 6 meets the rest only through square 4, which is in the same column. Delete 4, and 6 stands alone. Then one step is enough.')
 +p('Choose square 4.')+pic
 +p(f'C<sub>s</sub> = {{1, 2}}, two squares in one row: {P(TWO)}',f'C<sub>e</sub> splits into two parts. {{1, 2, 3, 5}} uses rows 1, 2 and columns 1, 3, so it works as a 2 × 2 board. The gap between the columns does not matter. {{6}} is one square alone.')+eq(f'({poly(SQ)})({poly(ONE)}) = {poly(mul(SQ,ONE))}')
 +eq(f'r(C,x) = x({poly(TWO)}) + ({poly(mul(SQ,ONE))}) = {poly(POLY["V4"])}'),P(POLY['V4']),1,'<b>Check:</b> 6x, and the board has 6 unshaded squares.'))
assert mul(SQ,POLY['e'])==POLY['V5'] and r_of(B['V5'],'56789XE')==POLY['e'] and POLY['V5'][1]==11
sol+=long(item('V.5','Find the rook polynomial of the board C.',
 think('seeing that a big board is really two small ones.','the board looks hard, with 11 squares. But check which rows and columns each group uses. If two groups share none, you do not need the expansion formula at all. Just multiply.')
 +f'<div class="pics" style="align-items:center">{board(B["V5"],"C")}<div style="flex:1.8">'
 +p('Squares 1 to 4 use rows 1, 2 and columns 1, 2.','Squares 5 to 11 use rows 3, 4, 5 and columns 3, 4, 5.','<b>They share no row or column, so multiply.</b>',f'C₁ is a 2 × 2 board: {P(SQ)}',f'C₂ has the same shape as board e in V.1: {P(POLY["e"])}')+'</div></div>'
 +eq(f'r(C,x) = ({poly(SQ)})({poly(POLY["e"])})')+p('Multiply each term of the first bracket by the whole second bracket:')+times(SQ,POLY['e']),P(POLY['V5']),1,'<b>Check:</b> 11x, and the board has 11 unshaded squares.'))
s,e_,pic=expand('C',B['V6'],'5'); A4=[1,4,3]; assert (set(s),set(e_))==(set('2348'),set('1234678')) and r_of(B['V6'],'1234')==A4 and r_of(B['V6'],'678')==L3==r_of(B['V6'],'234') and POLY['V6'][1]==8
u1=mul(L3,ONE); u2=mul(A4,L3); assert add([0]+u1,u2)==POLY['V6']
sol+=long(item('V.6','Find the rook polynomial of the board C.',
 think('everything in this section together: choose, split, count and multiply.','no two groups are separate yet. But square 5 is the only link between {1, 2, 3, 4} and {6, 7, 8}. Choose it, and both C<sub>s</sub> and C<sub>e</sub> split.')
 +p('Choose square 5.')+pic
 +p(f'<b>C<sub>s</sub></b> splits into the L {{2, 3, 4}} and the single square {{8}}:')+eq(f'({poly(L3)})({poly(ONE)}) = {poly(u1)}')
 +p(f'<b>C<sub>e</sub></b> splits into {{1, 2, 3, 4}} and the L {{6, 7, 8}}. The first part is not one of the four small boards, so count it directly. It has 4 squares, so r₁ = 4. Its two rows have 2 squares each and share 1 column, so r₂ = 2 × 2 − 1 = 3. That gives {P(A4)}.')
 +eq(f'({poly(A4)})({poly(L3)}) = {poly(u2)}')+p('<b>Put them together:</b>')+eq(f'r(C,x) = x({poly(u1)}) + ({poly(u2)})')+eq(f'= {poly(POLY["V6"])}'),P(POLY['V6']),note='<b>Check:</b> 8x, and the board has 8 unshaded squares.'))

# ---------- Exam practice ----------
assert multinom(2,3,2,2)==7560 and (1000//4,1000//6,1000//9,1000//12,1000//36,1000//18)==(250,166,111,83,27,55) and 250+166+111==527 and 83+27+55+0==165
Y=B['X5']; s,e_,pic=expand('C',Y,'5'); assert (set(s),set(e_))==(set('1389'),set('12346789')) and r_of(Y,s)==mul(TWO,TWO) and r_of(Y,e_)==mul(SQ,SQ) and add([0]+mul(TWO,TWO),mul(SQ,SQ))==POLY['X5']
assert X['x4']==(14833,7420,10655) and 8*d(7)==14832 and round(14833/40320,4)==.3679
practice=exam([('5 marks each',[
('1',5,'Find the coefficient of x²y³z² in the expansion of (x − 2y + 3z + 1)⁹.',
 think('the multinomial theorem with a plain number in the bracket, like I.3 (iii).','add the powers you want: 2 + 3 + 2 = 7. There are 9 brackets, so two of them must give the 1.')
 +f'<p>{mk(1)}The powers add up to 2 + 3 + 2 = 7, so the other 9 − 7 = 2 come from the constant 1.</p><p>{mk(2)}The numbers in front are 1, −2, 3 and the constant 1. By the multinomial theorem:</p>'+eq('{9!//2! 3! 2! 2!} (1)^{2} (-2)^{3} (3)^{2} (1)^{2}')+f'<p>{mk(2)}</p>'+eq('= 7560 × (-8) × 9 = %d'%X['x1']),
 'the 2! for the constant term is left out, or the minus sign is not cubed.'),
('2',5,'A server gives users ID numbers from 1 to 1000. An ID gets a security check if it is divisible by 4, 6 or 9. How many IDs get no check?',
 think('inclusion and exclusion with the LCM trap, like II.5.','“no check” means divisible by none of 4, 6, 9. Use the LCM for every pair: 4 and 6 share a 2, and 6 and 9 share a 3, so their products would be wrong.')
 +f'<p>{mk(1)}S₁: 1000/4 = 250, &nbsp;1000/6 → 166, &nbsp;1000/9 → 111. Sum = 527</p><p>{mk(2)}S₂, using LCMs: (4, 6) → 12 gives 83, &nbsp;(4, 9) → 36 gives 27, &nbsp;(6, 9) → 18 gives 55. Sum = 165</p><p>{mk(1)}S₃: the LCM of 4, 6, 9 is 36, which gives 27</p><p>{mk(1)}<b>No check</b> = 1000 − 527 + 165 − 27 = <b>{X["x2"]}</b></p>',
 'you use products such as 4 × 6 = 24 instead of the LCM 12.'),
('3',5,'An empty stack receives 6 push and 6 pop operations. In how many orders can they be done so that a pop is never tried on an empty stack?',
 think('seeing a Catalan number in a question that has no paths.','a pop on an empty stack happens when the pops get ahead of the pushes. “Pops never more than pushes” is the same rule as “U never more than R”, which means never above the line.')
 +f'<p>{mk(2)}<b>Turn it into paths:</b> let push be a move R and pop be a move U. After x pushes and y pops, we are at the point (x, y). We start at (0, 0) and end at (6, 6).</p><p>{mk(1)}A pop never happens on an empty stack, so y ≤ x at every step. The path never rises above the line y = x.</p><p>{mk(2)}Both points are on the line and n = 6, so the number of orders is</p>'+eq('C_{6} = {1//7} C(12,6) = {924//7} = %d'%X['x3']),
 'you write C(12, 6) = 924. That also counts orders that pop an empty stack.')]),
('10 marks each',[
('4',10,'Eight programmers each submit one module. The modules are then given back at random, one to each programmer, for review. In how many ways can this be done so that (a) nobody reviews their own module (3), (b) exactly two review their own (3), (c) at least two review their own (3)? (d) Find the probability of (a). (1)',
 think('all the “own item” cases from the table in topic 4.','a programmer’s own module is their “own place”. (a) is “none”, (b) is “exactly 2”, and (c) is everything except “none” and “exactly one”.')
 +f'<p>{mk(3)}<b>(a)</b> This is a derangement of 8. From d₆ = 265: &nbsp;d₇ = 7 × 265 − 1 = 1854 and d₈ = 8 × 1854 + 1 = <b>14833</b>.</p><p>{mk(3)}<b>(b)</b> Choose the two in C(8, 2) = 28 ways, and derange the other six: 28 × 265 = <b>7420</b>.</p><p>{mk(3)}<b>(c)</b> Remove “none” and “exactly one” from the total. Exactly one: 8 × d₇ = 14832.</p>'+eq("8! - d_{8} - 8 d_{7} = 40320 - 14833 - 14832 = %d"%X['x4'][2])+f'<p>{mk(1)}<b>(d)</b> 14833/40320 ≈ <b>0.3679</b></p>',
 'in (b) you write only C(8, 2) and forget that the other six must all be deranged.'),
('5',10,'Four students A, B, C, D choose projects P1 to P4. The unshaded squares show the projects each student can do.'+f'<div style="width:36mm">{board(Y,rh="ABCD",ch=("P1","P2","P3","P4"))}</div>'+'(a) Find the rook polynomial of the board, using the expansion formula. (7)<br>(b) In how many ways can all four students get different projects? (3)',
 think('the expansion formula, and what the numbers in a rook polynomial mean.','giving a project to a student is placing a rook. For (a), look for the one square that joins two blocks. For (b), four students need four rooks, so look at the number in front of x⁴.')
 +pic+f'<p>{mk(2)}<b>(a)</b> Choose square 5, because it is the only link between {{1, 2, 3, 4}} and {{6, 7, 8, 9}}.</p><p>{mk(2)}C<sub>s</sub> splits into {{1, 3}}, one column, and {{8, 9}}, one row: {m(f"({poly(TWO)})({poly(TWO)}) = {poly(mul(TWO,TWO))}")}</p><p>{mk(2)}C<sub>e</sub> splits into two 2 × 2 boards: {m(f"({poly(SQ)})^{{2}} = {poly(mul(SQ,SQ))}")}</p><p>{mk(1)}</p>'
 +eq(f'r(C,x) = x({poly(mul(TWO,TWO))}) + ({poly(mul(SQ,SQ))})')+eq(f'= {poly(POLY["X5"])}')
 +f'<p>{mk(3)}<b>(b)</b> Giving four students four different projects is the same as placing 4 rooks with no two in one row or column. That is the coefficient of x⁴, so there are <b>{POLY["X5"][4]} ways</b>.</p>',
 'C<sub>s</sub> keeps squares from the chosen row or column.')])])

ids=[f'{s}.{i}' for s,k in dict(I=3,II=7,III=4,IV=8,V=6).items() for i in range(1,k+1)]; assert len(ids)==28
build(Path(__file__).with_name('Unit-5-Notes'),'Unit 5 Combinatorics','Maths Unit 5 · Combinatorics',theory+formulas+sol+practice,ids+list('12345'),{
 'sheet I':['binomial','multinomial'],'sheet II':['inclusion and exclusion','generalization'],'sheet III':['catalan'],'sheet IV':['derangement','right place'],'sheet V':['rook polynomial','expansion formula']})
