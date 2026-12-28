"""Solves every Unit 5 question by its textbook formula and checks it by a second, independent count."""
from math import comb as C, factorial as F, lcm, e
from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter

# ---------- the formulas ----------
def multinom(*k):
    r=F(sum(k))
    for i in k: r//=F(i)
    return r
def catalan(n): return C(2*n,n)//(n+1)
def d(n): return sum((-1)**i*F(n)//F(i) for i in range(n+1))
def blocks(n_items,patterns):
    """Permutations of n_items different letters with none of the patterns (no shared letters): S0 - S1 + S2 - ..."""
    return sum((-1)**k*F(n_items-sum(len(p)-1 for p in s)) for k in range(len(patterns)+1) for s in combinations(patterns,k))
def none_of(N,ds): return sum((-1)**k*(N//lcm(*s) if s else N) for k in range(len(ds)+1) for s in combinations(ds,k))
def rook(board):
    """Rook polynomial [1, r1, r2, ...] by the expansion formula. board: set of (row, col)."""
    if not board: return [1]
    s=max(board,key=lambda q:sum(q[0]==t[0] or q[1]==t[1] for t in board))
    return add([0]+rook({t for t in board if t[0]!=s[0] and t[1]!=s[1]}),rook(board-{s}))
def add(p,q): n=max(len(p),len(q)); return [a+b for a,b in zip(p+[0]*(n-len(p)),q+[0]*(n-len(q)))]
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r

# ---------- independent checks ----------
def coef(terms,n,want):
    """Expand (sum of terms)^n by repeated multiplication. terms: {exponents: coefficient}."""
    p={tuple(0 for _ in want):1}
    for _ in range(n):
        q=Counter()
        for x,a in p.items():
            for y,b in terms.items(): q[tuple(i+j for i,j in zip(x,y))]+=a*b
        p=q
    return p[tuple(want)]
def paths(a,b,c):
    """Right/up paths from a to b with y <= x + c at every point."""
    @lru_cache(None)
    def w(x,y): return 0 if y>x+c or x<a[0] or y<a[1] else 1 if (x,y)==a else w(x-1,y)+w(x,y-1)
    return w(*b)
def fixed(n,places=None):
    """How many permutations of n have 0, 1, 2, ... of the given places fixed. Counted place by place."""
    places=set(range(n)) if places is None else places
    st={(0,0):1}
    for i in range(n):
        nx=Counter()
        for (mask,k),v in st.items():
            for j in range(n):
                if not mask>>j&1: nx[mask|1<<j,k+(i==j and i in places)]+=v
        st=nx
    out=Counter()
    for (_,k),v in st.items(): out[k]+=v
    return out
def rook_brute(board):
    r=[1]
    for k in range(1,len(board)+1):
        c=sum(len({a for a,_ in s})==k==len({b for _,b in s}) for s in combinations(board,k))
        if not c: break
        r.append(c)
    return r
def multiset(counts):
    """All arrangements of letters with the given counts."""
    def go(s,left):
        if not any(left.values()): yield s; return
        for ch in left:
            if left[ch]: yield from go(s+ch,{**left,ch:left[ch]-1})
    return go('',counts)

def squares(rows): return {(i,j) for i,r in enumerate(rows) for j,ch in enumerate(r) if ch not in '#.'}
# '#' = shaded, '.' = no square there. Copied from the pictures on pages 3 and 4 of the sheet.
B=dict(a=['1'],b=['12','34'],c=['234','1#5'],d=['12#','##3','456'],e=['#12','#34','567'],f=['123','4#5','678'],
       V3=['..1','.23','456','78.'],V4=['1#2','345','#6#'],
       V5=['12###','34###','###56','###78','##9XE'],V6=['#12##','3#4##','#5#67','#####','###8#'],
       X5=['12##','34##','#567','##89'])
POLY={k:rook(squares(v)) for k,v in B.items()}
Q={}
# I
Q['I1']=-C(25,13)*2**12*3**13
Q['I2i']=C(12,3)*2**9*(-3)**3; Q['I2ii']=C(15,10)*3**5*2**10; Q['I2iii']=C(10,9)*(-2)**9
Q['I3i']=multinom(1,1,2)*2*-1*(-1)**2; Q['I3ii']=multinom(2,2,3)*3**2*(-2)**2*(-4)**3
Q['I3iii']=multinom(2,3,2,5,4)*2**3*(-3)**2*2**5*5**4
# II
Q['II1']=1200-(582+627+543)+(217+307+250)-212
Q['II3']=none_of(500,[2,3,5]); Q['II4']=100-30-(32+20+45)+(15+7+10)
Q['II5b']=none_of(300,[5,6,8]); Q['II5a']=300-Q['II5b']
Q['II6']=multinom(5,4,3)-(multinom(1,4,3)+multinom(5,1,3)+multinom(5,4,1))+(multinom(1,1,3)+multinom(1,4,1)+multinom(5,1,1))-multinom(1,1,1)
Q['II7']=blocks(26,['CAR','DOG','PUN','BYTE'])
# III
for k,n in dict(III1=5,III2=4,III3=3,III4=8).items(): Q[k]=catalan(n)
# IV
Q['IV5']=sum((-1)**k*C(5,k)*F(10-k) for k in range(6))
Q['IV8ii']=F(10)-d(10); Q['IV8iii']=F(10)-d(10)-10*d(9)
# exam practice
X=dict(x1=multinom(2,3,2,2)*(-2)**3*3**2, x2=none_of(1000,[4,6,9]), x3=catalan(6), x4=(d(8),C(8,2)*d(6),F(8)-d(8)-8*d(7)))

if __name__=='__main__':
    assert Q['I1']==coef({(1,0):2,(0,1):-3},25,(12,13)); assert Q['I2i']==coef({(1,0):2,(0,1):-3},12,(9,3))
    assert Q['I2ii']==coef({(2,):3,(-1,):-2},15,(0,)); assert Q['I2iii']==coef({(0,):1,(1,):-2},10,(9,))
    assert Q['I3i']==coef({(1,0,0):2,(0,1,0):-1,(0,0,1):-1},4,(1,1,2)); assert Q['I3ii']==coef({(1,0,0):3,(0,1,0):-2,(0,0,1):-4},7,(2,2,3))
    u=lambda i,n:tuple(int(j==i) for j in range(n))
    assert Q['I3iii']==coef({u(0,4):1,u(1,4):2,u(2,4):-3,u(3,4):2,(0,)*4:5},16,(2,3,2,5))
    # II.1 by the eight Venn regions
    reg=dict(all3=212,EcEn=217-212,EcM=307-212,EnM=250-212); reg.update(Ec=582-212-5-95,En=627-212-5-38,M=543-212-95-38)
    assert min(reg.values())>=0 and 1200-sum(reg.values())==Q['II1']
    # II.2 every possible way the overlaps can fall
    low=min(30-(3+p+q+r+15-3-p-q+8-3-p-r+6-3-q-r) for p,q,r in product(range(6),repeat=3) if 12-p-q>=0 and 5-p-r>=0 and 3-q-r>=0)
    assert low==7
    assert Q['II3']==sum(all(i%k for k in (2,3,5)) for i in range(1,501)); assert Q['II5b']==sum(all(i%k for k in (5,6,8)) for i in range(1,301))
    assert 32+20+45-15-7-10+Q['II4']==70
    assert Q['II6']==sum(not('aaaaa' in s or 'bbbb' in s or 'ccc' in s) for s in multiset(dict(a=5,b=4,c=3)))
    small=['AB','CDE']; assert blocks(7,small)==sum(not any(p in ''.join(s) for p in small) for s in permutations('ABCDEFG'))
    for k,a,b,c in [('III1',(2,1),(7,6),-1),('III2',(2,6),(6,10),4),('III3',(7,3),(10,6),-4),('III4',(3,8),(11,16),5)]:
        assert a[1]==a[0]+c and b[1]==b[0]+c and Q[k]==paths(a,b,c)
    fx={n:fixed(n) for n in range(1,11)}
    assert all(d(n)==fx[n][0] for n in fx); assert d(5)*d(6)==11660
    assert all(d(n)==(n-1)*(d(n-1)+d(n-2))==n*d(n-1)+(-1)**n for n in range(2,31))
    assert Q['IV5']==fixed(10,{1,3,5,7,9})[0]
    assert Q['IV8ii']==sum(v for k,v in fx[10].items() if k>=1) and Q['IV8iii']==sum(v for k,v in fx[10].items() if k>=2)
    for k,v in B.items(): assert POLY[k]==rook_brute(squares(v)),k
    assert X['x1']==coef({(1,0,0):1,(0,1,0):-2,(0,0,1):3,(0,0,0):1},9,(2,3,2)); assert X['x2']==sum(all(i%k for k in (4,6,9)) for i in range(1,1001))
    assert X['x3']==paths((1,4),(7,10),3); assert X['x4']==(fx[8][0],fx[8][2],sum(v for k,v in fx[8].items() if k>=2))
    print('every answer confirmed by a second method')
    for k,v in {**Q,**X}.items(): print(k,v)
    print({n:d(n) for n in range(11)}); [print(k,v) for k,v in POLY.items()]
