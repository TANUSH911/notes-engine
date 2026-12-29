"""The part of the final audit (CONVENTIONS 20) that a machine can do, on the built PDF.
Usage: python3 audit.py <unit folder> ...   Stops with an error if a check fails.
Checks: index page numbers and links, printed page numbers, a full question above every practice solution, A4, no colour. The other lines of the audit need eyes."""
import html,re,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageChops

run=lambda *a:subprocess.run(a,capture_output=True,text=True,check=True).stdout
norm=lambda s:re.sub(r'\W+','',s)
def audit(d):
    pdf=next(Path(d).glob('*.pdf')); t=pdf.with_suffix('.html').read_text(); bad=[]
    pages=run('pdftotext','-layout',str(pdf),'-').split('\f')[:-1]
    dest={m[2]:int(m[1]) for m in re.finditer(r'^\s*(\d+)\s+\[.*?\]\s+"?([^"\n]+)"?',run('pdfinfo','-dests',str(pdf)),re.M)}
    rows=re.findall(r'<a href="#(h\d+)">(.*?)</a></td><td>(\d+)</td>',t)
    if not rows: bad.append('no index')
    for h,name,p in rows:
        if norm(html.unescape(re.sub(r'<[^>]+>','',name))) not in norm(pages[int(p)-1]): bad.append(f'index: "{name}" is not on page {p}')
        if dest.get(h)!=int(p): bad.append(f'index link: "{name}" goes to page {dest.get(h)}, printed {p}')
    bad+=[f'page {i} does not print its number' for i,x in enumerate(pages,1) if not re.search(rf'\b{i}\s*$',x.rstrip())]
    asked=len(re.findall(r'<li><span class="mk">',t)); sol=re.findall(r'<section class="q sol"><div class="ask">(.*?)</div>',t,re.S)
    if asked!=len(sol): bad.append(f'{asked} practice questions but {len(sol)} solutions with their question')
    bad+=[f'practice solution {i} has no full question' for i,x in enumerate(sol,1) if len(re.sub(r'<[^>]+>','',x).split())<8]
    if '(A4)' not in run('pdfinfo',str(pdf)): bad.append('not A4')
    with tempfile.TemporaryDirectory() as tmp:
        run('pdftoppm','-r','40','-png',str(pdf),tmp+'/p')
        for i,x in enumerate(sorted(Path(tmp).glob('p*.png')),1):
            r,g,b=Image.open(x).convert('RGB').split()
            if max(ImageChops.difference(r,g).getextrema()[1],ImageChops.difference(g,b).getextrema()[1])>12: bad.append(f'colour on page {i}')
    return len(pages),len(rows),bad
if __name__=='__main__':
    failed=False
    for d in sys.argv[1:] or sys.exit(__doc__):
        n,r,bad=audit(d); failed|=bool(bad); print(f'{d}: {n} pages, {r} index rows,','OK' if not bad else 'PROBLEMS\n  '+'\n  '.join(bad))
    sys.exit(failed)
