"""Shared parts of the Notes Engine: page design, maths writing, question boxes, diagrams, checks and PDF.
A unit's build.py imports this, writes its content and calls build()."""
import html, re, subprocess, tempfile
from math import hypot
from pathlib import Path

CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# ---------- maths ----------
def m(s):
    """Tiny maths markup -> MathML. {a//b} fraction, always stacked (CONVENTIONS 21), also inside another: {a//{b//c}}, √{..} root, x_{..} sub, x^{..} sup, x̄ as xb."""
    s=s.replace('-','−'); pos=0
    def group():
        nonlocal pos
        assert s[pos]=='{',(s,pos); pos+=1; out=seq('}'); pos+=1; return out
    def atom():
        nonlocal pos
        c=s[pos]
        if c=='{':
            pos+=1; a=seq('/}')
            if s[pos]=='/': pos+=2; b=seq('}'); pos+=1; return f'<mfrac><mrow>{a}</mrow><mrow>{b}</mrow></mfrac>'
            pos+=1; return f'<mrow>{a}</mrow>'
        if c=='√': pos+=1; return f'<msqrt>{group()}</msqrt>'
        n=re.match(r'\d[\d,]*(\.\d+)?%?',s[pos:])
        if n: pos+=n.end(); return f'<mn>{n[0]}</mn>'
        if s.startswith(('xb','db'),pos): pos+=2; return f'<mover><mi>{c}</mi><mo stretchy="false">¯</mo></mover>'
        if c==' ': pos+=1; return ''
        w=re.match(r'"([^"]*)"',s[pos:])
        if w: pos+=w.end(); return '<mspace width="2em"></mspace>' if not w[1].strip() else f'<mtext>{w[1].replace(" ","&nbsp;")}</mtext>'
        pos+=1
        if c=='−' and (pos==1 or s[:pos-1].rstrip()[-1:] in '=({/'): return '<mo form="prefix" lspace="0" rspace="0">−</mo>'
        return f'<mi>{c}</mi>' if c.isalpha() else f'<mo{" stretchy=\"false\"" if c in "()|" else ""}>{c.replace("<","&lt;").replace(">","&gt;")}</mo>'
    def seq(end):
        nonlocal pos
        out=''
        while pos<len(s) and s[pos] not in end:
            a=atom()
            sb=sp=None
            while pos<len(s) and s[pos] in '_^':
                k=s[pos]; pos+=1; g=f'<mrow>{group()}</mrow>'
                if k=='_': sb=g
                else: sp=g
            if sb and sp: a=f'<msubsup>{a}{sb}{sp}</msubsup>'
            elif sb: a=f'<msub>{a}{sb}</msub>'
            elif sp: a=f'<msup>{a}{sp}</msup>'
            out+=a
        return out
    return f'<math>{seq("")}</math>'
def eq(s): return f'<div class="eq">{m(s).replace("<math>","<math displaystyle=\'true\'>").replace("<mfrac>","<mstyle displaystyle=\'true\' scriptlevel=\'0\'><mfrac>").replace("</mfrac>","</mfrac></mstyle>")}</div>'

fr=lambda a,b:m(f'{{{a}//{b}}}')   # a stacked fraction inside a sentence

# ---------- blocks ----------
def run(no,body,title=''):
    """A question that may continue on the next page. Its number (and title) is a table header, so the browser repeats it at the top of the next page."""
    return f'<table class="run"><thead><tr><td><span class="no">{no}</span>{f" <b>{title}</b>" if title else ""}</td></tr></thead><tbody><tr><td>{body}</td></tr></tbody></table>'
def item(no,q,sol,ans,star=False,note='',split=False,title=''):
    """split: the solution may continue on the next page, with its number and title repeated there."""
    if split:
        k=sol.index('</div>')+6 if sol.startswith('<div class="think">') else 0
        return f'<section class="q sol">{run(("★ " if star else "")+no,f"<div class=top><p class=ask>{q}</p>{sol[:k]}</div>{sol[k:]}<p class=ans><b>Answer:</b> {ans}</p>"+(f"<div class=note>{note}</div>" if note else ""),title)}</section>'
    top=f'<p class="ask"><span class="no">{"★ " if star else ""}{no}</span> {q}</p>'
    if sol.startswith('<div class="think">'): k=sol.index('</div>')+6; top=f'<div class="top">{top}{sol[:k]}</div>'; sol=sol[k:]   # a question never sits on another page than its think box
    return f'<section class="q">{top}{sol}<p class="ans"><b>Answer:</b> {ans}</p>{f"<div class=note>{note}</div>" if note else ""}</section>'
def think(tests,how):
    """Grey box before a solution: what the question tests and how to see the method. Not part of the exam answer."""
    return f'<div class="think"><p><b>What it tests:</b> {tests}</p><p><b>How to think:</b> {how}</p></div>'
mk=lambda k:f'<span class="mk">{k}M</span>'   # marks for one step
fl=lambda *r:'<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>'   # one row of the formula list
def data(*rows): return '<table class="d">'+''.join('<tr><th>'+r[0]+'</th>'+''.join(f'<td>{v}</td>' for v in r[1].split())+'</tr>' for r in rows)+'</table>'

def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
ul=lambda *t:'<ul>'+''.join(f'<li>{x}</li>' for x in t)+'</ul>'
ol=lambda *t:ul(*t).replace('ul>','ol>')
nb=lambda s:s.replace(' ','&nbsp;')   # keep a short expression on one line
box=lambda *t:'<div class="box">'+''.join(t)+'</div>'
def tab(head,*rows,w=()):
    """Full-width table. w: column widths in %."""
    th=''.join(f'<th{f" style=\"width:{w[i]}%\"" if i<len(w) else ""}>{h}</th>' for i,h in enumerate(head))
    return f'<table class="w"><tr>{th}</tr>'+''.join(fl(*r) for r in rows)+'</table>'
def look(corner,cols,rows,row,col):
    """Part of a printed table with one lookup marked. rows: [(heading, [cells])]; row, col: which cell is read (from 0)."""
    h=lambda t,on:f'<th{" class=hit" if on else ""}>{t}</th>'
    return '<table class="g"><tr>'+h(corner,0)+''.join(h(c,j==col) for j,c in enumerate(cols))+'</tr>'+''.join('<tr>'+h(a,i==row)+''.join(f'<td{" class=hit" if (i,j)==(row,col) else ""}>{v}</td>' for j,v in enumerate(b))+'</tr>' for i,(a,b) in enumerate(rows))+'</table>'
def side(text,pic,k=1.6): return f'<div class="pics" style="align-items:center"><div style="flex:{k}">{text}</div>{pic}</div>'

def exam(parts):
    """Exam practice: all questions first, then solutions from the next page, each with its question repeated. parts: [(heading, [(no, marks, question, solution, how marks are lost)])]"""
    ask=''.join(f'<h3 class="part">{h}</h3><ul class="exam">'+''.join(f'<li><span class="mk">{k} marks</span><b>{no}.</b> {q}</li>' for no,k,q,_,_ in qs)+'</ul>' for h,qs in parts)
    sol=''.join(f'<section class="q sol">{run(no,f'<div class="ask">{q}</div>{a}<p class="lost"><b>Marks are lost if</b> {lost}</p>',f'{k} marks')}</section>' for _,qs in parts for no,k,q,a,lost in qs)
    return f'<div style="break-inside:avoid"><h2 style="margin-top:8mm">Exam practice</h2><p>Set by the engine, not from a college paper. The marks are suggestions. Solutions follow.</p>{ask}</div><h2 class="new">Practice solutions</h2>{sol}'

def graph(pos, edges, title, boxes=(), w=200, h=100):
    """Labelled arrows between circles (or boxes). edges: (from, to, label, dashed). Labels sit on the arrows."""
    def rim(a,dx,dy):
        k=min(30/abs(dx) if dx else 99,11/abs(dy) if dy else 99) if a in boxes else 14
        return pos[a][0]+dx*k, pos[a][1]+dy*k
    s=f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
    for a,b,label,dash in edges:
        (x1,y1),(x2,y2)=pos[a],pos[b]; d=hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d
        bend=22 if any(e[:2]==(b,a) for e in edges) else 0
        cx,cy=(x1+x2)/2+uy*bend,(y1+y2)/2-ux*bend
        def unit(x,y): k=hypot(cx-x,cy-y); return (cx-x)/k,(cy-y)/k
        sx,sy=rim(a,*unit(x1,y1)); vx,vy=unit(x2,y2); ex,ey=rim(b,vx,vy)
        s+=f'<path d="M{sx:.1f},{sy:.1f}Q{cx:.1f},{cy:.1f} {ex+vx*5:.1f},{ey+vy*5:.1f}" fill="none" stroke="#000" stroke-width="1.3"{" stroke-dasharray=\"4 3\"" if dash else ""}/>'
        s+=f'<polygon points="{ex:.1f},{ey:.1f} {ex+vx*7-vy*3.2:.1f},{ey+vy*7+vx*3.2:.1f} {ex+vx*7+vy*3.2:.1f},{ey+vy*7-vx*3.2:.1f}"/>'
        if label: s+=f'<text x="{(x1+x2)/2+uy*(bend/2+10):.1f}" y="{(y1+y2)/2-ux*(bend/2+10):.1f}" text-anchor="middle" dominant-baseline="central">{label}</text>'
    for k,(x,y) in pos.items():
        s+=(f'<rect x="{x-30}" y="{y-11}" width="60" height="22"' if k in boxes else f'<circle cx="{x}" cy="{y}" r="14"')+f' fill="#fff" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+4}" text-anchor="middle" font-weight="700">{k}</text>'
    return f'<figure>{s}</svg><figcaption>{title}</figcaption></figure>'

# ---------- page design ----------
CSS='''@page:right{margin-left:20mm;margin-right:12mm}@page:left{margin-left:12mm;margin-right:20mm}
@page{size:A4;margin:15mm 16mm 16mm;@bottom-right{content:counter(page);font:10pt "Helvetica Neue",Arial}@bottom-left{content:"FOOTER";font:9pt "Helvetica Neue",Arial;color:#555}}
*{box-sizing:border-box}body{font:12pt/1.35 "Helvetica Neue",Arial,sans-serif;color:#000;margin:0}
h1{font-size:25pt;line-height:1.1;margin:0 0 2mm}h2{font-size:18pt;margin:0 0 3mm;border-bottom:2.5pt solid #000;padding-bottom:1.5mm;break-after:avoid}h2.new{break-before:page}
h3{font-size:13.5pt;margin:6mm 0 1.5mm;break-after:avoid}p{margin:1.1mm 0}ul,ol{margin:1.5mm 0;padding-left:6mm}li{margin:.8mm 0}
math{font-size:1.06em;font-family:"STIX Two Math","STIXGeneral",math}.eq{margin:1.4mm 0 1.4mm 5mm}.eq math{font-size:1em}mfrac>*{font-size:.9em}.eq mfrac>*{font-size:1em}mfrac mfrac>*,.eq mfrac mfrac>*{font-size:.9em}mfrac mfrac{padding:.12em .35em}sub mfrac>*,msub mfrac>*{font-size:.8em}td .eq{margin:.4mm 0}
table{border-collapse:collapse;margin:2mm 0;break-inside:avoid}th,td{border:.7pt solid #000;padding:1mm 2.4mm;text-align:left;vertical-align:top}table.w{width:100%}table.w th{background:#e9e9e9}
table.d{font-size:10.5pt}table.d td{text-align:center;padding:.7mm 1.7mm}table.c{margin:1.2mm 0 1.2mm 5mm;font-size:11pt;line-height:1.25}table.c td,table.c th{padding:.45mm 2.4mm}table.c td,table.c th{white-space:nowrap}table.c td:not(:first-child),table.c th:not(:first-child){text-align:right}.tot td{font-weight:700}
.q{break-inside:avoid;padding:2.2mm 0 2.4mm;border-bottom:.6pt solid #999}.ask{margin-top:0}.no{font-weight:700;border:1.2pt solid #000;padding:0 1.6mm;margin-right:1mm}.t{color:#444}.ans{border-left:3pt solid #000;padding-left:3mm;margin-top:2mm}.note{font-size:10.5pt;color:#333;margin-top:1.1mm}
sub,sup{line-height:0}.keep,.sol .think,.top{break-after:avoid}.top{break-inside:avoid}.eq,.ans{break-before:avoid}.think{background:#efefef;padding:1.6mm 3.5mm;margin:1.5mm 0 2.5mm;font-size:11.3pt;break-inside:avoid}nav{break-after:page}nav a{color:inherit;text-decoration:none}.idx td,.idx th{padding:.3mm 2.4mm}.idx th:first-child{width:22mm}.idx td:last-child,.idx th:last-child{width:24mm;text-align:right}.box{border:1.4pt solid #000;padding:2.5mm 4mm;margin:3mm 0;break-inside:avoid}.test{break-inside:avoid;border:.8pt solid #000;padding:2mm 4mm 2.5mm;margin:3mm 0}.test h3{margin-top:0}
.pics{display:flex;gap:3mm;margin:3mm 0;break-inside:avoid}figure{margin:0;flex:1;text-align:center}figcaption{font-size:10.5pt;font-weight:700}svg text{font:11px "Helvetica Neue",Arial}svg.big text{font-size:13px}.chk{border-left:1.2pt solid #000;padding:.6mm 0 .6mm 3mm;margin:2.5mm 0;break-inside:avoid}table.tall{break-inside:auto}table.tall tr{break-inside:avoid}table.gf{margin:1.5mm 0}table.gf td,table.gf th,table.rev td{padding:.7mm 2mm}table.rev .eq{margin:0}table.mix td{height:17mm}table.g{margin:1.5mm 0;font-size:11pt}table.g td,table.g th{padding:.5mm 2.2mm;text-align:center}
.src{font-size:10pt;font-weight:400;color:#444}.mk{float:right;font-weight:700;font-size:10.5pt;margin-left:3mm}.fin{border:1.2pt solid #000;padding:0 1.8mm;font-weight:700;white-space:nowrap}.lost{font-size:11pt;border:.7pt dashed #000;padding:1mm 3mm;margin-top:2mm}.sol{break-inside:auto}.sol .ask{break-after:avoid}.sol p,.sol figure,.sol li,.lost{break-inside:avoid}.lost{break-before:avoid}.pics>div{flex:1}.sol .pics{align-items:center;margin:1.5mm 0}.run{width:100%;table-layout:fixed;margin:0;break-inside:auto}.run>*>tr>td{border:0;padding:0}.run>thead td{padding-bottom:1mm}.step{break-inside:avoid}table.c :is(td,th):has(mfrac){padding-top:1.1mm;padding-bottom:1.5mm}.run .eq{margin:1.4mm 0 2.2mm 5mm}.hit{background:#d4d4d4;font-weight:700}.part{margin:3mm 0 0}.exam{margin:0}.exam li{margin:1.5mm 0;break-inside:avoid}.exam{padding-left:0;list-style:none}'''

# ---------- checks and PDF ----------
def slashes(page):
    """Fractions written with a slash, which CONVENTIONS 21 forbids. A slash between words (hours/year) is not a fraction."""
    t=re.sub(r'\s+|\d{1,2}/\d{1,2}/\d{4}',' ',html.unescape(re.sub(r'<style>.*?</style>|<[^>]+>','',page,flags=re.S))).replace('\u2212','-')
    return [t[max(0,x.start()-15):x.end()+12] for x in re.finditer(r'(?:[\d)²³%₀-₉]|(?<![A-Za-z])[A-Za-zα-ωΑ-Ω])\s*/\s*(?:[-\d(√]|[A-Za-zα-ωΑ-Ω](?![A-Za-z]))',t) if x[0] not in('m/s','N/A')]
def too_wide(page):
    """Texts that reach past the right margin. Chrome then shrinks the WHOLE document to make them fit, so 12 pt text is no longer 12 pt."""
    js="""<style>body{width:178mm!important}</style><script>addEventListener('load',()=>{const W=document.body.getBoundingClientRect().right+2,o=[],out=e=>{const r=e.getBoundingClientRect();return Math.max(r.right,e instanceof HTMLElement?r.left+e.scrollWidth:0)>W};document.querySelectorAll('body *').forEach(e=>{if(out(e)&&![...e.children].some(out)){const b=e.closest('p,.eq,table,figure')||e;o.push(b.textContent.trim().slice(0,90))}});document.body.innerHTML='<pre></pre>';document.querySelector('pre').textContent=[...new Set(o)].join('\\n')})</script>"""
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'w.html'; f.write_text(Path(page).read_text()+js)
        dom=subprocess.run([CHROME,'--headless=new','--disable-gpu','--virtual-time-budget=4000','--dump-dom',f.as_uri()],check=True,capture_output=True,text=True,timeout=90).stdout
    return [x for x in html.unescape(re.search(r'<pre>(.*?)</pre>',dom,re.S)[1]).split('\n') if x]
def check(body, questions, covers):
    """Coverage gate. questions: ids that must each have one box. covers: {source place: words that must appear}."""
    boxes=re.findall(r'class="no">(?:★ )?([^<]+)<',body)
    assert sorted(boxes)==sorted(questions), f'question boxes differ: missing {set(questions)-set(boxes)}, extra {set(boxes)-set(questions)}, repeated {[b for b in set(boxes) if boxes.count(b)>1]}'
    text=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',body))).lower()
    gone=[f'{place}: {w}' for place,words in covers.items() for w in words if w.lower() not in text]
    assert not gone, f'not covered: {gone}'
    assert not re.search(r'\b(TODO|TBD|XXX)\b',body), 'unfinished text left in'
    return [re.search(r'class="no">(?:★ )?([^<]+)<',s)[1] for s in re.findall(r'<section class="q.*?</section>',body,re.S) if 'class="think"' not in s]

def index(body):
    """Give every heading an id and list them. Returns the body and [(id, serial number, heading)]."""
    rows=[]; a=b=0
    def tag(h):
        nonlocal a,b
        if 'class="part"' in h[2]: return h[0]
        if h[1]=='h2': a+=1; b=0
        else: b+=1
        text=re.sub(r'<[^>]+>','',re.sub(r'<span class="src">.*?</span>','',h[3])).strip()
        rows.append((f'h{len(rows)}',f'{a}.{b}' if b else str(a),text)); return f'<{h[1]} id="{rows[-1][0]}"{h[2]}>{h[3]}</{h[1]}>'
    return re.sub(r'<(h[23])\b([^>]*)>(.*?)</\1>',tag,body,flags=re.S),rows

def build(out, title, footer, body, questions, covers={}, front=''):
    """front: what stands below the index, such as the short route. Check, print once to learn the page of each heading, print again with the index filled in, then report nearly empty pages."""
    bare=check(body,questions,covers)
    out=Path(out).resolve(); page=out.with_suffix('.html'); pdf=out.with_suffix('.pdf')
    body,rows=index(body)
    def render(at):
        toc=''.join(f'<tr{"" if "." in no else " class=tot"}><td>{no}</td><td><a href="#{i}">{t}</a></td><td>{at.get(i,"")}</td></tr>' for i,no,t in rows)
        page.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{CSS.replace("FOOTER",footer)}</style><body><nav><h2>Index</h2><table class="w idx"><tr><th>Sl. No.</th><th>Contents</th><th>Page No.</th></tr>{toc}</table>{front}</nav>{body}</body></html>')
        pdf.unlink(missing_ok=True)
        subprocess.run([CHROME,'--headless=new','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',page.as_uri()],check=True,capture_output=True,timeout=90)
        return {i:int(n) for n,i in re.findall(r'^\s*(\d+) \[.*\] "(h\d+)"',subprocess.run(['pdfinfo','-dests',str(pdf)],check=True,capture_output=True,text=True).stdout,re.M)}
    at=render({}); wide=too_wide(page); assert not wide,f'wider than the page, so the whole PDF would print smaller: {wide}'
    assert set(at)=={i for i,*_ in rows},'a heading has no page number'
    assert render(at)==at,'page numbers moved after the index was filled in'
    pages=subprocess.run(['pdftotext','-layout',str(pdf),'-'],check=True,capture_output=True,text=True).stdout.split('\f')[:-1]
    thin=[i+1 for i,p in enumerate(pages) if i and len(p.split())<60]
    sl=slashes(body)
    print(f'{pdf.name}: {len(pages)} pages, {len(questions)} questions, {sum(map(len,covers.values()))} source points covered', f'| nearly empty pages: {thin}' if thin else '', f'| {len(bare)} solutions without a think box: {", ".join(bare)}' if bare else '', f'| {len(sl)} fractions with a slash: {sl[:8]}' if sl else '')
