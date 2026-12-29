"""Slide inventory: one row per slide, with the place in the notes that uses it.
Usage: python3 inventory.py <unit folder> <deck.pptx>   writes <unit folder>/slides.md
slide_notes.py in the unit folder names the slides without teaching content (NONE = {slide: reason}) and the repeats (REPEAT). Any other slide the PDF never cites stops the run."""
import importlib.util,re,subprocess,sys
from pathlib import Path
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as T

def nums(s):
    out=set()
    for a,b in re.findall(r'(\d+)(?:\s*(?:–|to)\s*(\d+))?',s): out|=set(range(int(a),int(b or a)+1))
    return out
def walk(shapes):
    for s in shapes:
        if s.shape_type==T.GROUP: yield from walk(s.shapes)
        else: yield s
def deck(path):
    rows=[]
    for i,s in enumerate(Presentation(path).slides,1):
        sh=list(walk(s.shapes)); text=[x.text_frame.text.strip() for x in sh if x.has_text_frame and x.text_frame.text.strip() and not re.search(r'CSE, BMSCE|^\s*\d+ \w+ 20\d\d\s*$',x.text_frame.text)]
        title=s.shapes.title.text_frame.text if s.shapes.title is not None and s.shapes.title.has_text_frame and s.shapes.title.text_frame.text.strip() else (text[0] if text else '')
        rows.append(dict(n=i,title=re.sub(r'\s+',' ',title)[:70],pics=sum(x.shape_type==T.PICTURE for x in sh),tables=sum(getattr(x,'has_table',False) and x.has_table for x in sh),lines=sum('Connector' in type(x).__name__ for x in sh),
            notes=bool(s.has_notes_slide and s.notes_slide.notes_text_frame and s.notes_slide.notes_text_frame.text.strip()),hidden=s._element.get('show')=='0'))
    return rows
def cited(pdf):
    """slide -> [(kind, name, page)] from the built HTML. The page comes from the PDF text."""
    t=pdf.with_suffix('.html').read_text(); norm=lambda s:re.sub(r'\W+','',s)
    pages=[norm(x) for x in subprocess.run(['pdftotext','-layout',str(pdf),'-'],capture_output=True,text=True).stdout.split('\f')[:-1]]
    plain=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).replace('&lt;','<').replace('&gt;','>')
    where=lambda s,start=2:next((i+1 for i,x in enumerate(pages) if i>=start and norm(s) in x),None)
    use={}
    def add(sl,kind,name,page):
        for n in sl: use.setdefault(n,[]).append((kind,name,page))
    for h,src in re.findall(r'<h3[^>]*>(.*?)<span class="src">\(slides? ([^)]*)\)</span></h3>',t): add(nums(src),'theory',plain(h).strip(),where(plain(h)+'slide'))
    for no,src in re.findall(r'<span class="no">(?:★ )?(U\d-S[^<]+)</span>\s*<span class="src">\(slides? ([^)]*)\)',t): add(nums(src),'question',no,where(no+'slide'))
    body=plain(t.replace('</td>',' | '))
    for m in re.finditer(r'[Ss]lides? (\d+(?:(?:–| to |, | and )\d+)*)',body): add(nums(m[1]),'text',m[0],where(m[0]))
    for row in re.findall(r'<tr><td>([\d, –]+)</td><td>.*?</td><td>.*?</td></tr>',t[t.find('Small slips on the slides</h3>'):].split('</table>')[0]): add(nums(row),'slip','listed in Small slips on the slides',where('Small slips on the slides'))
    return use
if __name__=='__main__':
    d=Path(sys.argv[1]); rows=deck(sys.argv[2]); pdf=next(d.glob('*.pdf')); use=cited(pdf)
    sp=importlib.util.spec_from_file_location('sn',d/'slide_notes.py'); sn=importlib.util.module_from_spec(sp); sp.loader.exec_module(sn)
    missing=[r['n'] for r in rows if r['n'] not in use and r['n'] not in sn.NONE]; assert not missing,f'slides never cited and not explained: {missing}'
    assert not [n for n in use if n>len(rows)],'the notes cite a slide that does not exist'
    out=[f'# Slide inventory: {Path(sys.argv[2]).name}','',f'{len(rows)} slides, {len(rows)} rows. Made by `inventory.py` from the deck and the built PDF `{pdf.name}`. pic / tab / line = pictures, tables and connectors on the slide. Pictures include logos.','','| Slide | Topic on the slide | pic | tab | line | Theory section (PDF page) | Question (PDF page) | Remark |','|---:|---|---:|---:|---:|---|---|---|']
    f=lambda u,k:'; '.join(dict.fromkeys(f'{n} (p. {p})' if p else n for kk,n,p in u if kk==k))
    for r in rows:
        u=use.get(r['n'],[]); rem=[sn.NONE.get(r['n'],''),sn.REPEAT.get(r['n'],'')]+(['has speaker notes'] if r['notes'] else [])+(['hidden slide'] if r['hidden'] else [])+([f(u,'text') or f(u,'slip')] if not any(k in('theory','question') for k,_,_ in u) else [])
        out.append(f"| {r['n']} | {r['title'].replace('|','/') or '(no text)'} | {r['pics'] or ''} | {r['tables'] or ''} | {r['lines'] or ''} | {f(u,'theory')} | {f(u,'question')} | {'; '.join(x for x in rem if x)} |")
    (d/'slides.md').write_text('\n'.join(out)+'\n')
    th=sum(any(k=='theory' for k,_,_ in use.get(r['n'],[])) for r in rows); q=sum(any(k=='question' for k,_,_ in use.get(r['n'],[])) for r in rows)
    print(f"{d.name}: {len(rows)} slides | in a theory section {th} | in a question {q} | no teaching content {len(sn.NONE)} | repeats {len(sn.REPEAT)} | hidden {sum(r['hidden'] for r in rows)} | with speaker notes {sum(r['notes'] for r in rows)}")
