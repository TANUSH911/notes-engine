"""Shared by the DBMS units: a small relational-algebra and functional-dependency engine, so every printed table,
closure and key is computed, plus the drawings (relations, dependency arrows, flowcharts, row matching).
Self-check: python3 dbms.py"""
import re, sqlite3
from collections import Counter
from itertools import combinations
import notes
from notes import item, think, p

notes.CSS='@font-face{font-family:Ops;src:local("STIX Two Math"),local("STIXTwoMath-Regular"),local("STIXGeneral");unicode-range:U+2229,U+222A,U+22C8,U+27D5-27D7,U+2131,U+2286,U+2288;size-adjust:112%}'+notes.CSS.replace('"Helvetica Neue",Arial','Ops,"Helvetica Neue",Arial')+'''
body{padding-right:.5mm}.step{flex-wrap:nowrap;margin:.6mm 0}.step .exp{margin-top:.4mm}.step p{margin:.6mm 0}.idx td,.idx th{padding:.35mm 2.4mm}.ask{break-inside:avoid}.think{display:flow-root}.side{float:right;margin:.5mm 0 1.5mm 4mm;break-inside:avoid}.side+*{margin-top:0}.rels figure.f{margin:0;width:min-content}
table.r{font-size:10.5pt;line-height:1.25;margin:0;width:auto}table.r td,table.r th{padding:.42mm 1.6mm}table.r th{background:#e9e9e9}table.r caption{font-weight:700;text-align:left;padding-bottom:.6mm;white-space:nowrap}table.r u{text-underline-offset:2px}
tr.hi td{background:#dcdcdc;font-weight:700}tr.out td{text-decoration:line-through;color:#555}.rels{display:flex;flex-wrap:wrap;gap:2.5mm 3.4mm;align-items:flex-start;margin:2mm 0 2.5mm;break-inside:avoid}.rels .op{align-self:center;font-weight:700;font-size:11.5pt}.rels .say{flex:1;min-width:52mm}.rels .say p:first-child{margin-top:0}
.ra{font-size:12pt}.ra sub{font-size:9.6pt}.exp{margin:1.5mm 0 1.5mm 5mm;break-inside:avoid}.exp div{margin:.9mm 0;padding-left:6mm;text-indent:-6mm}pre{font:10.6pt/1.35 Menlo,monospace;margin:1.5mm 0 1.5mm 5mm;break-inside:avoid;white-space:pre-wrap}
.fix{border:1.2pt dashed #000;padding:1.6mm 3.5mm;margin:2.5mm 0;break-inside:avoid;font-size:11.3pt}.trick{border-left:4pt double #000;padding:.5mm 0 .5mm 3.5mm;margin:2.5mm 0;break-inside:avoid}.miss{border:.7pt solid #000;padding:1.4mm 3.5mm;margin:2.5mm 0;break-inside:avoid;font-size:11.3pt}.miss ul{margin:.6mm 0}figure.f{flex:none;margin:2mm auto;break-inside:avoid}.q .lost{break-before:avoid}.st{margin:2mm 0 .5mm;break-after:avoid;clear:both}.ans{break-inside:avoid}.sol li{break-inside:avoid}'''

# ---------- relational algebra on sets ----------
class Rel:
    def __init__(s,head,rows):
        s.head=tuple(head.split() if isinstance(head,str) else head); s.rows=list(dict.fromkeys(tuple(r) for r in rows))   # a relation is a set: duplicates vanish
        assert all(len(r)==len(s.head) for r in s.rows),(s.head,s.rows)
    def __eq__(s,o): return s.head==o.head and set(s.rows)==set(o.rows)
    def same(s,o): return set(s.rows)==set(o.rows)
    def at(s,a): return [s.head.index(x) for x in a.split()]
    def sel(s,f): return Rel(s.head,[r for r in s.rows if f(dict(zip(s.head,r)))])
    def proj(s,a): ix=s.at(a); return Rel(a,[tuple(r[i] for i in ix) for r in s.rows])
    def ren(s,h): return Rel(h,s.rows)
    def x(s,o,f=lambda a,b:True): return Rel(s.head+o.head,[a+b for a in s.rows for b in o.rows if f(a,b)])
    def eq(s,o,a,b): i,j=s.at(a),o.at(b); return s.x(o,lambda r,t:[r[k] for k in i]==[t[k] for k in j])
    def nat(s,o):
        c=[a for a in s.head if a in o.head]; j=o.at(' '.join(c)); keep=[k for k in range(len(o.head)) if k not in j]
        return Rel(s.head+tuple(o.head[k] for k in keep),[a+tuple(b[k] for k in keep) for a in s.rows for b in o.rows if all(a[s.head.index(h)]==b[o.head.index(h)] for h in c)])
    def union(s,o): return Rel(s.head,s.rows+o.rows)
    def inter(s,o): return Rel(s.head,[r for r in s.rows if r in o.rows])
    def diff(s,o): return Rel(s.head,[r for r in s.rows if r not in o.rows])
    def left(s,o,a,b): i,j=s.at(a),o.at(b); m=s.eq(o,a,b); return Rel(m.head,m.rows+[r+(None,)*len(o.head) for r in s.rows if not any([r[k] for k in i]==[t[k] for k in j] for t in o.rows)])
    def right(s,o,a,b): i,j=s.at(a),o.at(b); m=s.eq(o,a,b); return Rel(m.head,m.rows+[(None,)*len(s.head)+t for t in o.rows if not any([r[k] for k in i]==[t[k] for k in j] for r in s.rows)])
    def full(s,o,a,b): return Rel(s.head+o.head,s.left(o,a,b).rows+s.right(o,a,b).rows)
    def div(s,o):
        """R(Z) ÷ S(Y): the X-values paired with every row of S. Written straight from the definition."""
        assert o.rows and set(o.head)<set(s.head); x=' '.join(h for h in s.head if h not in o.head); full=s.proj(x+' '+' '.join(o.head))
        return Rel(x,[c for c in s.proj(x).rows if all(c+b in full.rows for b in o.rows)])
    def group(s,by,out,*aggs):
        """aggs: functions of the list of row dictionaries in a group"""
        i=s.at(by); g={}
        for r in s.rows: g.setdefault(tuple(r[k] for k in i),[]).append(dict(zip(s.head,r)))
        return Rel(out,[k+tuple(f(v) for f in aggs) for k,v in g.items()])

def sql(q,**t):
    """Run SQL on relations given by name. Returns a Rel with the rows exactly as SQL returned them, duplicates kept in .raw"""
    c=sqlite3.connect(':memory:')
    for n,r in t.items():
        c.execute(f'create table {n}({",".join(chr(34)+h+chr(34) for h in r.head)})'); c.executemany(f'insert into {n} values({",".join("?"*len(r.head))})',r.rows)
    cur=c.execute(re.sub(r'<[^>]+>','',q).replace('&lt;','<').replace('&gt;','>')); rows=cur.fetchall(); out=Rel([d[0] for d in cur.description],rows); out.raw=rows; return out

# ---------- functional dependencies ----------
def FD(s,names=False):
    """'AB>C, C>D' or, with names, 'Ssn Pnumber>Hours, Ssn>Ename'"""
    side=(lambda t:frozenset(t.split())) if names else (lambda t:frozenset(t.strip()))
    return [tuple(side(x) for x in f.split('>')) for f in s.split(',')]
def closure(x,F,trace=False):
    have=set(x); steps=[]; more=True
    while more:
        more=False
        for l,r in F:
            if l<=have and not r<=have: steps.append((l,r,sorted(r-have))); have|=r; more=True
    return (frozenset(have),steps) if trace else frozenset(have)
def subsets(a): a=sorted(a); return [frozenset(c) for k in range(1,len(a)+1) for c in combinations(a,k)]
def superkeys(a,F): return [x for x in subsets(a) if closure(x,F)>=set(a)]
def keys(a,F): sk=superkeys(a,F); return [k for k in sk if not any(o<k for o in sk)]
def highest(a,F):
    """Highest normal form up to BCNF that the FDs allow, with every violation (X, A) found over all subsets, not only the given FDs."""
    K=keys(a,F); prime=frozenset().union(*K); two=[];three=[];bc=[]
    for x in subsets(a):
        c=closure(x,F)
        if c>=set(a): continue
        for y in c-x:
            bc.append((x,y))
            if y not in prime:
                three.append((x,y))
                if any(x<k for k in K): two.append((x,y))
    return ('1NF' if two else '2NF' if three else '3NF' if bc else 'BCNF'),dict(two=two,three=three,bc=bc)
def project(part,F): return [(x,frozenset({y})) for x in subsets(part) for y in (closure(x,F)&set(part))-x]
def lossless(a,parts,F):
    """Chase: one row per part, a plain letter where the part has the attribute."""
    a=sorted(a); t=[{c:(c if c in q else f'{c}{i}') for c in a} for i,q in enumerate(parts)]; more=True
    while more:
        more=False
        for l,r in F:
            for u,v in combinations(t,2):
                if all(u[c]==v[c] for c in l):
                    for c in r:
                        if u[c]!=v[c]:
                            keep,drop=(u[c],v[c]) if u[c]==c or v[c]!=c else (v[c],u[c]); more=True
                            for w in t:
                                if w[c]==drop: w[c]=keep
    return any(all(w[c]==c for c in a) for w in t)
def lost_fds(F,parts):
    out=[]
    for l,r in F:
        z=set(l); old=None
        while z!=old:
            old=set(z)
            for q in parts: z|=closure(z&set(q),F)&set(q)
        if not r<=z: out.append((l,r))
    return out
def breaks(R,x,y):
    """First pair of rows (1-based) that agree on x and differ on y, or None if x → y holds in this instance."""
    i,j=R.at(' '.join(x)),R.at(' '.join(y))
    for (m,u),(n,v) in combinations(list(enumerate(R.rows,1)),2):
        if [u[k] for k in i]==[v[k] for k in i] and [u[k] for k in j]!=[v[k] for k in j]: return m,n
def instance_fds(R):
    """Every minimal non-trivial X → A that holds in this instance."""
    out=[]
    for a in R.head:
        good=[]
        for x in sorted(subsets(set(R.head)-{a}),key=len):
            if not any(g<=x for g in good) and breaks(R,x,[a]) is None: good.append(x)
        out+=[(g,a) for g in good]
    return out
def rejoin(R,*parts):
    t=R.proj(parts[0])
    for q in parts[1:]: t=t.nat(R.proj(q))
    return t.proj(' '.join(R.head))

# ---------- writing ----------
def ra(s): return '<span class="ra">'+re.sub(r'_\{([^}]*)\}',r'<sub>\1</sub>',re.sub(r'(?<=\w)-(?=\w)','\u2060-\u2060',s).replace('<','&lt;').replace('>','&gt;'))+'</span>'   # word joiners: names such as Trip-ID stay on one line
def exp(*lines): return '<div class="exp">'+''.join(f'<div{" style=\"margin-left:7mm\"" if l[0]==" " else ""}>{ra(l.strip())}</div>' for l in lines)+'</div>'
def code(s,want=None,**t):
    """SQL block. With tables given it is run first, and the result must equal want."""
    if t: r=sql(s,**t); assert want is None or set(r.rows)==set(want.rows),(s,r.rows)
    return '<pre>'+s.strip('\n').replace('<','&lt;').replace('>','&gt;')+'</pre>'
def rel(name,R,key='',hi=(),out=(),head=None):
    """A relation as a table. key: underlined attributes. hi / out: 1-based rows to stress or strike."""
    k=key.split(); show=lambda v:'<i>NULL</i>' if v is None else f'{v:g}' if isinstance(v,float) else str(v).replace('-','−') if isinstance(v,int) else str(v)
    return f'<table class="r"><caption>{name}</caption><tr>'+''.join(f'<th>{f"<u>{h}</u>" if h in k else h}</th>' for h in (head or R.head))+'</tr>'+''.join(f'<tr{" class=hi" if i in hi else " class=out" if i in out else ""}>'+''.join(f'<td>{show(v)}</td>' for v in r)+'</tr>' for i,r in enumerate(R.rows,1))+'</table>'
rels=lambda *t:'<div class="rels">'+''.join(t)+'</div>'
aside=lambda *t:'<div class="side">'+''.join(t)+'</div>'   # a small table to the right of the question text and the think box
op=lambda s:f'<span class="op">{s}</span>'
say=lambda *t:'<div class="say">'+p(*t)+'</div>'
fix=lambda where,claim,test,right:f'<div class="fix"><b>Correction, {where}.</b> <b>Slide says:</b> {claim} <b>Check:</b> {test} <b>Correct:</b> {right}</div>'
trick=lambda t,why,stop:f'<div class="trick"><b>Memory trick (added):</b> {t}<br><b>Why it works:</b> {why} <b>Where it stops:</b> {stop}</div>'
miss=lambda *t:'<div class="miss"><b>Common mistakes</b><ul>'+''.join(f'<li>{x}</li>' for x in t)+'</ul></div>'
src=lambda s:f' <span class="src">(slide{"s" if re.search("[–,]| and ",s) else ""} {s})</span>'
added='<span class="src">(added example)</span>'; plus='<span class="src">(added)</span>'
def ask(no,slides,q,tests,how,steps,ans,mistake,star=0):
    s=item(no,src(slides)[1:]+' '+q,think(tests,how)+'<p class="st"><b>Exam answer</b></p>'+steps,ans,star).replace('<section class="q">','<section class="q sol">',1)
    return s[:-len('</section>')]+f'<p class="lost"><b>Common mistake:</b> {mistake}</p></section>'
st=lambda t:f'<p class="st"><b>{t}</b></p>'
fin=lambda s:f'<span class="fin" style="white-space:normal">{s}</span>'
def names(x,sep=''): return sep.join(sorted(x))
def practice(parts):
    """exam() with the marks labelled as suggested. parts: (no, marks, question, solution, how marks are lost)"""
    return re.sub(r'(\d+) marks</span>',r'\1 marks (suggested)</span>',notes.exam(parts)).replace('Set by the engine, not from a college paper. Solutions follow.','Original questions set by the engine, not from a college paper or the slides. The marks are suggested. Try them with the notes closed. Solutions start on a fresh page.')

# ---------- drawings ----------
def fig(s,w,h,cap,mm=None,extra=''): return f'<figure class="f"{extra}><svg viewBox="0 0 {w:.0f} {h:.0f}" style="width:{mm or min(176,w*.311):.0f}mm" role="img" aria-label="{re.sub("<[^>]+>","",cap)}">{s}</svg><figcaption>{cap}</figcaption></figure>'
def head(x,y,ux,uy): return f'<polygon points="{x:.1f},{y:.1f} {x-ux*7-uy*3.2:.1f},{y-uy*7+ux*3.2:.1f} {x-ux*7+uy*3.2:.1f},{y-uy*7-ux*3.2:.1f}"/>'
def flow(nodes,edges,w,h,cap,mm=None,arrows=True):
    """nodes: {id:(x,y,width,text with | for a new line,kind)}; kind '' action, 'q' decision (rounded), 'end' result (grey), 't' text only.
    edges: (from,to,label,[points on the way]). Lines run from edge to edge of the boxes."""
    size={k:(n[2],13*(n[3].count('|')+1)+9) for k,n in nodes.items()}; s=''
    def rim(k,tx,ty,turn=False):
        x,y=nodes[k][:2]; bw,bh=size[k]; dx,dy=tx-x,ty-y
        if turn and abs(dx)<bw/2 and abs(dy)>bh/2: return tx,y+(bh/2 if dy>0 else -bh/2)   # a line with corners meets the box at a right angle
        if turn and abs(dy)<bh/2 and abs(dx)>bw/2: return x+(bw/2 if dx>0 else -bw/2),ty
        t=min(bw/2/abs(dx) if dx else 9e9,bh/2/abs(dy) if dy else 9e9); return x+dx*t,y+dy*t
    for a,b,lab,*via in edges:
        mid=via[0] if via else []; q=[rim(a,*(mid[0] if mid else nodes[b][:2]),bool(mid))]+mid+[rim(b,*(mid[-1] if mid else nodes[a][:2]),bool(mid))]
        s+=f'<path d="M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in q)+'" fill="none" stroke="#000" stroke-width="1.1"/>'
        (x1,y1),(x2,y2)=q[-2:]; d=((x2-x1)**2+(y2-y1)**2)**.5
        if arrows: s+=head(x2,y2,(x2-x1)/d,(y2-y1)/d)
        if lab: (x1,y1),(x2,y2)=q[:2]; f=.5 if len(q)==2 else .4; s+=f'<text x="{x1+(x2-x1)*f:.1f}" y="{y1+(y2-y1)*f+4:.1f}" text-anchor="middle" font-weight="700" style="paint-order:stroke" stroke="#fff" stroke-width="5">{lab}</text>'
    for k,(x,y,bw,t,kind) in nodes.items():
        L=t.split('|'); bh=size[k][1]
        if kind!='t': s+=f'<rect x="{x-bw/2}" y="{y-bh/2}" width="{bw}" height="{bh}" rx="{10 if kind=="q" else 0}" fill="{"#e4e4e4" if kind=="end" else "#fff"}" stroke="#000" stroke-width="{1.6 if kind=="end" else 1}"/>'
        s+=''.join(f'<text x="{x}" y="{y+4+13*(i-(len(L)-1)/2):.1f}" text-anchor="middle"{" font-weight=\"700\"" if kind=="end" and i==0 else ""}>{l}</text>' for i,l in enumerate(L))
    return fig(s,w,h,cap,mm)
def dep(attrs,key,F,cap,labels=None,mm=None,name=''):
    """Dependency diagram as drawn on the slides: attribute boxes, keys underlined, one bracket per FD with arrows up to the determined attributes."""
    A=attrs.split(); k=key.split(); wd=[max(26,len(a)*6.6+14) for a in A]; X0=30; xs={}; x=X0; s=''
    top=16 if name else 2
    if name: s+=f'<text x="{X0}" y="11" font-weight="700">{name}</text>'
    for a,w in zip(A,wd):
        s+=f'<rect x="{x}" y="{top}" width="{w}" height="22" fill="#f1f1f1" stroke="#000"/><text x="{x+w/2}" y="{top+15}" text-anchor="middle"{" text-decoration=\"underline\" font-weight=\"700\"" if a in k else ""}>{a}</text>'; xs[a]=x+w/2; x+=w
    use=Counter(); tot=Counter(a for l,r in F for a in l|r); base=top+22
    for i,(l,r) in enumerate(F):
        y=base+20+17*i; at={}
        for a in sorted(l|r,key=A.index): at[a]=xs[a]+(use[a]-(tot[a]-1)/2)*7; use[a]+=1
        s+=f'<path d="M{min(at.values()):.1f},{y}H{max(at.values()):.1f}" stroke="#000" stroke-width="1.1"/><text x="0" y="{y+4}">{(labels or [f"FD{j+1}" for j in range(len(F))])[i]}</text>'
        for a,z in at.items(): s+=f'<path d="M{z:.1f},{y}V{base+(6 if a in r else 0)}" stroke="#000" stroke-width="1.1"/>'+(head(z,base+.5,0,-1) if a in r else f'<circle cx="{z:.1f}" cy="{y}" r="2.2"/>')
    return fig(s,x+4,base+20+17*len(F)-6,cap,mm)
def match(L,Rr,pairs,cap,names=('table1','table2'),mm=None,gap=70):
    """Two relations side by side with a line for every pair of rows that is joined."""
    s=''; cw=lambda R:[max(24,max(len(str(v)) for v in [h]+[r[i] for r in R.rows])*7+10) for i,h in enumerate(R.head)]
    def draw(R,x0,name):
        nonlocal s
        w=cw(R); s+=f'<text x="{x0}" y="11" font-weight="700">{name}</text>'
        for n,r in enumerate([R.head]+R.rows):
            x=x0
            for v,c in zip(r,w): s+=f'<rect x="{x}" y="{16+18*n}" width="{c}" height="18" fill="{"#e9e9e9" if n==0 else "#fff"}" stroke="#000"/><text x="{x+c/2}" y="{29+18*n}" text-anchor="middle"{" font-weight=\"700\"" if n==0 else ""}>{v}</text>'; x+=c
        return x
    e=draw(L,2,names[0]); f=draw(Rr,e+gap,names[1])
    for a,b in pairs: s+=f'<path d="M{e},{25+18*a}L{e+gap},{25+18*b}" stroke="#000" stroke-width="1.3"/>'
    return fig(s,f+2,20+18*(1+max(len(L.rows),len(Rr.rows))),cap,mm)

if __name__=='__main__':
    t1=Rel('ID M',[(1,'a'),(2,'b'),(4,'c')]); t2=Rel('ID N',[(2,'p'),(3,'q'),(5,'r')])
    assert len(t1.x(t2).rows)==9 and t1.nat(t2).rows==[(2,'b','p')] and t1.eq(t2,'ID','ID').rows==[(2,'b',2,'p')]
    for f,j in ((t1.left,'left'),(t1.right,'right'),(t1.full,'full')): assert f(t2,'ID','ID').same(sql(f'select * from a {j} join b on a.ID=b.ID',a=t1,b=t2)),j
    F=FD('AB>C, C>D, D>A'); assert {names(k) for k in keys('ABCD',F)}=={'AB','BC','BD'} and highest('ABCD',F)[0]=='3NF'
    assert lossless('ABC',['AB','BC'],FD('B>C')) and not lossless('ABC',['AB','BC'],FD('A>B')) and lost_fds(FD('AB>C, C>B'),['AC','CB'])==FD('AB>C')
    assert breaks(Rel('A B',[(1,1),(1,2)]),'A','B')==(1,2) and Rel('s p',[(1,1),(1,2),(2,1)]).div(Rel('p',[(1,),(2,)])).rows==[(1,)]
    print('dbms.py: all checks passed, SQLite',sqlite3.sqlite_version)
