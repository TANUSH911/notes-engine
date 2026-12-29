"""One command that says whether the engine still works. Run it after every change, before a commit.
Usage: python3 check.py [unit folder ...]   (no folder: every unit)
It rebuilds the units in a temporary copy, so your PDFs are never touched, recomputes their answers and audits the new PDFs. It fails on every problem that is not in KNOWN.
It cannot see whether a page is clear, or whether a slide deck is fully covered (inventory.py needs the deck). Those still need eyes."""
import shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from audit import audit,run

HERE=Path(__file__).resolve().parent
# Accepted for now, because these units are older than the rule. Delete a line when it is fixed. Never add one to hide a new problem.
KNOWN={
 'maths-unit5':['25 fractions with a slash'],
 'dbms-unit2':['5 fractions with a slash'],
 'dbms-deadlocks':['4 solutions without a think box: 1, 2, 3, 4'],
}
def script(cwd,*a):
    """Problems of one script: none if it ran, else its last line."""
    r=subprocess.run([sys.executable,*a],cwd=cwd,capture_output=True,text=True)
    return ([f'{a[0]} stopped: {(r.stderr.strip() or "no message").splitlines()[-1][:300]}'] if r.returncode else []),r.stdout
def unit(tmp,u):
    bad=script(tmp,f'{u}/solve.py')[0] if (tmp/u/'solve.py').exists() else []
    stop,out=script(tmp,f'{u}/build.py'); bad+=stop
    if stop: return bad,''
    # build.py prints its warnings after a bar; the slash fractions come again, in full, from the audit
    bad+=[x for x in map(str.strip,out.strip().split('\n')[-1].split('|')[1:]) if 'with a slash' not in x]
    pages,_,more,note=audit(tmp/u); bad+=[x.split(', such as')[0] for x in more]
    text=lambda d:run('pdftotext','-layout',str(next(iter((d/u).glob('*.pdf')),'missing.pdf')),'-')
    if not list((HERE/u).glob('*.pdf')): bad.append('no PDF in the folder: run build.py')
    elif text(HERE)!=text(tmp): note+=f'. Your PDF is older than the code, which now gives {pages} pages'
    return bad,note
def main(names):
    every=sorted(x.parent.name for x in HERE.glob('*/build.py')); names=[x.strip('/') for x in names] or every
    if set(names)-set(every): sys.exit(f'no such unit: {", ".join(sorted(set(names)-set(every)))}. Units: {", ".join(every)}')
    failed=0
    with tempfile.TemporaryDirectory() as t:
        tmp=Path(t)/'engine'; shutil.copytree(HERE,tmp,ignore=shutil.ignore_patterns('.git','__pycache__','*.html'))
        with ThreadPoolExecutor(5) as pool:
            tools={x:pool.submit(script,tmp,x) for x in ('equations.py','dbms.py')}; units={u:pool.submit(unit,tmp,u) for u in names}
            for x,f in tools.items():
                bad=f.result()[0]; failed+=len(bad); print('FAIL' if bad else 'ok  ',x,*bad)
            for u,f in units.items():
                bad,note=f.result(); known=KNOWN.get(u,[]); new=[x for x in bad if x not in known]; failed+=len(new)
                print('FAIL' if new else 'ok  ',u+(f': {note}' if note else ''))
                for x in new: print('       NEW  ',x)
                for x in known if note else []: print('       known' if x in bad else '       gone, delete it from KNOWN:',x)   # no note: the build stopped, so nothing is known
    print(f'\n{failed} new problems. Do not commit.' if failed else '\nNothing new is broken.'); return failed>0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
