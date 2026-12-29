"""Recalculates what a built unit prints: every chain a = b = c in the maths and in the sentences, every comparison a < b, every "inside" or "outside".
Parts with letters or a sum sign are skipped, so this finds wrong arithmetic, not a wrong method. equations(html text) gives (how many were checked, list of problems)."""
import html,re
from math import exp,sqrt
import xml.etree.ElementTree as E

def expr(e):
    """MathML as something Python can calculate. ? stands for what it cannot, ; separates."""
    k=e.tag; c=[expr(x) for x in e]
    if k=='mfrac': return f'(({c[0]})/({c[1]}))'
    if k=='msqrt': return f'sqrt({"".join(c)})'
    if k=='msup': return f'exp({c[1]})' if c[0]=='e' else f'({c[0]}**({c[1]}))'
    if k in('msub','msubsup','mover'): return '?'
    if k=='mn':
        v=(e.text or '').replace(',',''); return f'({v[:-1]}/100)' if v.endswith('%') else v
    if k=='mi': return 'e' if e.text=='e' else '?'
    if k=='mspace': return ';'
    if k=='mtext': return '?' if (e.text or '').strip('\xa0 ') else ';'
    if k=='mo': return {'−':'-','×':'*'}.get(e.text,e.text)
    return ''.join(c)
def val(s):
    if re.search('[?Σ…]',s) or not re.search(r'\d',s): return None
    s=re.sub(r'(\)|\d)(sqrt)',r'\1*\2',re.sub(r'(\d)\s*(sqrt|\()',r'\1*\2',s))
    try: return eval(s,{'__builtins__':{},'sqrt':sqrt,'exp':exp})
    except Exception: return None
def chain(s):
    """Neighbours in a = b = c must agree within the rounding of the printed digits."""
    n=0; bad=[]
    for part in re.split(r'[;,](?!\d)',s):
        seg=[(x,val(x)) for x in part.split('=')]
        for (a,va),(b,vb) in zip(seg,seg[1:]):
            if va is None or vb is None: continue
            d=re.fullmatch(r'\(?-?\d+(?:\.(\d+))?\)?',b.strip()); n+=1
            tol=max(.51*10**-len(d[1] or '') if d else 0,abs(vb)*2.5e-3 if not d or '.' in a else 1e-9)
            if abs(va-vb)>tol: bad.append(f'{a.strip()} = {b.strip()}, but it is {va:.6g}')
    return n,bad
def equations(t):
    n=0; bad=[]; mathml=lambda x:expr(E.fromstring(x.replace('&nbsp;','\xa0')))
    def add(s):
        nonlocal n; k,b=chain(s); n+=k; bad.extend(b)
    for x in re.findall(r'<math.*?</math>',t,re.S): add(mathml(x))
    # a long sum is printed as one piece of maths per term
    for x in re.findall(r'(?:<math>(?:(?!</math>).)*</math> ){4,}<math>(?:(?!</math>).)*</math>',t,re.S): add(''.join(map(mathml,re.findall(r'<math>.*?</math>',x,re.S))).split('…')[-1].lstrip('='))
    t=re.sub(r'<svg.*?</svg>|<style>.*?</style>',' ',t,flags=re.S); t=re.sub(r'<math.*?</math>',' ¤ ',t,flags=re.S)
    t=re.sub(r'<(?:br|/p|/td|/li|/th|/h\d|/div)[^>]*>',' | ',t); t=re.sub(r'<sup>(\d)</sup>',r'^\1',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t)).replace('−','-').replace('×','*').replace('\xa0',' ')
    num=r'-?\d+(?:\.\d+)?'
    # not the tail of something longer: "n - 1 = 3", "e(x)-1 = 2", "30% of 300 = 90"
    for a,b in re.findall(rf'(?<![\w.²₀-₉)^/-])(?<![-+*/÷¤] )(?<!of )({num}(?: ?[-+*] ?{num})*) = ({num})(?![\d.]*%)',t): add(a+'='+b)
    for a,o,b in re.findall(rf'(?<![\w.])({num}) ?([<>]) ?({num})',t):
        n+=1
        if not (float(a)<float(b) if o=='<' else float(a)>float(b)): bad.append(f'{a} {o} {b} is false')
    for a,w,l,h in re.findall(rf'so ({num}) is (inside|outside) ({num}) to ({num})',t):
        n+=1
        if (float(l)<float(a)<float(h))!=(w=='inside'): bad.append(f'{a} is not {w} {l} to {h}')
    return n,bad

if __name__=='__main__':
    from notes import m
    for good in (m('{6 / 4} = 1.5'),m('√{3^{2} + 4^{2}} = 5'),'<p>d.o.f. = 4 classes − 1 = 3, 30% of 300 = 90</p>','<p>12 × 3 = 36, 1.06 &lt; 2.365, so −1.06 is inside −2.365 to 2.365</p>'): assert not equations(good)[1],(good,equations(good))
    for wrong in (m('{6 / 4} = 1.6'),m('√{3^{2} + 4^{2}} = 6'),'<p>12 × 3 = 35</p>','<p>2.5 &lt; 1.96</p>','<p>so 3.1 is inside −2.5 to 2.5</p>'): assert len(equations(wrong)[1])==1,(wrong,equations(wrong))
    print('equations.py: all checks passed')
