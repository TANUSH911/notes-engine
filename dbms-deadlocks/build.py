"""DBMS Unit 4, deadlocks (slides 239-247 of Unit 4.pptx). Run: python3 build.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import data, exam, graph, build, mk

# ---------- the rules as code, so every traced answer is computed ----------
def decide(scheme,ts,asker,holder,waiting=()):
    older=ts[asker]<ts[holder]
    if scheme=='wait-die': return ('waits',asker) if older else ('aborted',asker)
    if scheme=='wound-wait': return ('aborted',holder) if older else ('waits',asker)
    if scheme=='no-waiting': return ('aborted',asker)
    if scheme=='cautious': return ('aborted',asker) if holder in waiting else ('waits',asker)
def trace(scheme,ts,steps):
    """Runs lock requests until the first abort. Returns [(asker, item, outcome)]."""
    held,waiting,out={},set(),[]
    for t,item in steps:
        if item not in held: held[item]=t; out.append((t,item,('locked',t))); continue
        r=decide(scheme,ts,t,held[item],waiting); out.append((t,item,r))
        if r[0]=='aborted': break
        waiting.add(t)
    return out
def cycle(waits):
    """waits: {t: the transaction it waits for}. Returns the transactions on a cycle."""
    on=set()
    for t in waits:
        seen=[]; x=t
        while x in waits and x not in seen: seen.append(x); x=waits[x]
        if x==t: on.add(t)
    return on

# Q2
TS=dict(T1=25,T2=10,T3=40); CASES=[('T1','T3'),('T1','T2'),('T3','T2')]
say=lambda r,asker:f'{r[1]} {"waits" if r[0]=="waits" else "is aborted"}'
q2=''.join(f'<tr><td>{a} asks, {h} holds</td><td>{"older" if TS[a]<TS[h] else "younger"}</td><td>{say(decide("wait-die",TS,a,h),a)}</td><td>{say(decide("wound-wait",TS,a,h),a)}</td></tr>' for a,h in CASES)
# only the younger of the two is ever aborted
for a,h in CASES:
    for sch in ('wait-die','wound-wait'):
        r=decide(sch,TS,a,h); assert r[0]=='waits' or r[1]==max(a,h,key=TS.get)
# Q3
W=dict(T3='T1',T1='T2',T2='T3',T4='T3'); assert cycle(W)=={'T1','T2','T3'}
assert not cycle({k:v for k,v in W.items() if 'T3' not in (k,v)}) and cycle({k:v for k,v in W.items() if k!='T4'})
# Q4
BANK=dict(T1=100,T2=105); STEPS=[('T1','P'),('T2','Q'),('T1','Q'),('T2','P')]
assert cycle(dict(T1='T2',T2='T1'))=={'T1','T2'}
assert [r for *_,r in trace('wait-die',BANK,STEPS)][2:]==[('waits','T1'),('aborted','T2')]
assert [r for *_,r in trace('wound-wait',BANK,STEPS)][2:]==[('aborted','T2')]
assert [r for *_,r in trace('no-waiting',BANK,STEPS)][2:]==[('aborted','T1')]
assert [r for *_,r in trace('cautious',BANK,STEPS)][2:]==[('waits','T1'),('aborted','T2')]

src=lambda s:f' <span class="src">(slide{"s" if "–" in s or "," in s else ""} {s})</span>'
added='<span class="src">(added, not on the slides)</span>'
SCHED='''<table style="flex:1.1"><tr><th>Transaction A</th><th>Transaction B</th></tr><tr><td>read_lock(orders)</td><td></td></tr><tr><td></td><td>read_lock(accounts)</td></tr><tr><td>write_lock(accounts)<br><b>waits for B</b></td><td></td></tr><tr><td></td><td>write_lock(orders)<br><b>waits for A</b></td></tr></table>'''
theory=f'''<h1>Deadlocks</h1>
<p>DBMS Unit 4. Theory first, then exam questions with solutions. Slide numbers show where each part comes from.</p>
<h2>Theory</h2>
<h3>What a deadlock is{src("239–240")}</h3>
<p>A deadlock occurs when <b>each transaction in a set of two or more transactions is waiting for an item that is locked by another transaction in the same set</b>. Nobody can move, so nobody ever releases a lock.</p>
<div class="pics" style="align-items:center">{graph({"A":(24,50),"B":(176,50),"orders":(100,18),"accounts":(100,82)},[("A","orders","",False),("B","accounts","",False),("A","accounts","",True),("B","orders","",True)],"Solid: holds the lock. Dashed: waiting for it.",boxes=("orders","accounts"))}
{SCHED}</div>
<h3>Three ways to deal with it{src("241")}</h3>
<table class="w"><tr><th style="width:22%">Approach</th><th style="width:36%">Idea</th><th>Methods</th></tr>
<tr><td><b>1. Prevention</b></td><td>Never let a deadlock form</td><td><b>With timestamps:</b> wait-die, wound-wait<br><b>Without timestamps:</b> no-waiting, cautious waiting</td></tr>
<tr><td><b>2. Detection</b></td><td>Let it happen, find it, break it</td><td>Wait-for graph</td></tr>
<tr><td><b>3. Timeouts</b></td><td>Waited too long? Assume a deadlock</td><td>System-defined timeout period</td></tr></table>
<h3>Prevention with timestamps: wait-die and wound-wait{src("242")}</h3>
<p>Every transaction gets a timestamp TS when it starts. <b>Smaller timestamp = older.</b> Suppose T<sub>i</sub> asks for an item that T<sub>j</sub> has locked.</p>
<table class="w"><tr><th style="width:18%"></th><th>T<sub>i</sub> is older: TS(T<sub>i</sub>) &lt; TS(T<sub>j</sub>)</th><th>T<sub>i</sub> is younger: TS(T<sub>i</sub>) &gt; TS(T<sub>j</sub>)</th></tr>
<tr><td><b>Wait-die</b></td><td>T<sub>i</sub> <b>waits</b></td><td>T<sub>i</sub> <b>dies</b>: abort and roll back T<sub>i</sub></td></tr>
<tr><td><b>Wound-wait</b></td><td>T<sub>i</sub> <b>wounds</b> T<sub>j</sub>: abort and roll back T<sub>j</sub></td><td>T<sub>i</sub> <b>waits</b></td></tr></table>
<div class="box"><b>Read each name for the one who is asking:</b> first word if it is older, second word if it is younger. {added}<br><b>In both schemes, only the younger one is ever aborted.</b> It restarts with the <b>same timestamp</b>.</div>
<p><b>Why no deadlock can form</b> {added}<b>:</b> in wait-die only older transactions wait for younger ones, and in wound-wait only younger ones wait for older ones. Waiting goes in one direction only, so it can never come back round in a circle.</p>
<h3>Prevention without timestamps{src("243")}</h3>
<table class="w"><tr><th style="width:24%">Method</th><th>If a transaction cannot get the lock</th></tr>
<tr><td><b>No-waiting</b></td><td>It assumes a deadlock. It aborts at once and restarts later, without checking anything.</td></tr>
<tr><td><b>Cautious waiting</b></td><td>It checks the lock holder. Holder is <b>already waiting</b>: abort and restart later. Holder is <b>active</b>: wait.</td></tr></table>
<h3>Timeouts{src("244")}</h3>
<p>If a transaction waits longer than the system-defined timeout period, the system assumes it is deadlocked and aborts it, <b>whether or not a deadlock actually exists</b>.</p>
<h3>Detection: the wait-for graph{src("245")}</h3>
<p>The scheduler builds this graph from the <b>lock table</b>. Each transaction is a node. Draw <b>T<sub>i</sub> → T<sub>j</sub> when T<sub>i</sub> is waiting for an item locked by T<sub>j</sub></b>. As soon as a transaction is blocked, it is added.</p>
<div class="pics">{graph({"D":(30,40),"E":(100,40),"F":(170,40)},[("D","E","",False),("E","F","",False)],"No cycle: no deadlock",h=80)}{graph({"G":(40,62),"H":(160,62),"I":(100,18)},[("G","H","",False),("H","I","",False),("I","G","",False)],"Cycle: deadlock",h=80)}</div>
<p><b>A cycle means a deadlock.</b> One transaction in the cycle is chosen as the <b>victim</b> and rolled back. Its locks are released, and the others continue.</p>
<h3>Starvation{src("246")}</h3>
<p>Starvation occurs when one transaction <b>keeps waiting or being restarted and never gets to finish</b>, while the others go on. It can happen when the same transaction is chosen as the victim again and again.</p>
<p><b>Fix:</b> give higher priority to transactions that have been aborted many times.</p>
<div class="box"><b>Ask your teacher about this one.</b> Slide 246 says that in wound-wait, a younger transaction may always be wounded by an older one and starve. But slide 242 restarts it with the same timestamp. So as older transactions finish, it becomes the oldest, and the oldest is never aborted.</div>
<div class="box"><b>Points to remember</b><ul><li>Deadlock: everyone in the set waits. Starvation: one transaction never gets its turn.</li><li>Smaller timestamp = older. Do not go by the transaction's number.</li><li>Wait-die aborts the one <b>asking</b>. Wound-wait aborts the one <b>holding</b>.</li><li>Arrow direction: from the one <b>waiting</b> to the one <b>holding</b>.</li><li>The victim must be <b>in the cycle</b>.</li></ul></div>'''

questions=exam([
('Part A',[('1',5,'Define deadlock and explain it with an example of two transactions. List the approaches for dealing with deadlocks.',
f'''<p>{mk(1)}<b>Definition:</b> a deadlock occurs when each transaction in a set of two or more transactions is waiting for an item that is locked by another transaction in the set.</p>
<div class="pics"><div><p>{mk(2)}<b>Example:</b> A holds a lock on <i>orders</i> and requests <i>accounts</i>. B holds a lock on <i>accounts</i> and requests <i>orders</i>. A waits for B and B waits for A, so neither can continue.</p></div>{SCHED}</div>
<p>{mk(2)}<b>Approaches:</b></p><ol><li>Prevention: wait-die and wound-wait (with timestamps), no-waiting and cautious waiting (without timestamps)</li><li>Detection: wait-for graph</li><li>Timeouts</li></ol>''',
'the example shows only one transaction waiting. Both must wait for each other.')]),
('Part B',[('2',5,'Transactions T1, T2 and T3 have timestamps 25, 10 and 40. Analyze what happens under wait-die and under wound-wait when:<br>(i) T1 requests an item held by T3 &nbsp; (ii) T1 requests an item held by T2 &nbsp; (iii) T3 requests an item held by T2',
f'''<p>{mk(1)}<b>Order by age:</b> a smaller timestamp is older, so T2 (10) is the oldest, then T1 (25), then T3 (40).</p>
<p>{mk(3)}<b>Outcomes:</b></p><table class="w"><tr><th>Request</th><th>The one asking is</th><th>Wait-die</th><th>Wound-wait</th></tr>{q2}</table>
<p>{mk(1)}Every aborted transaction is rolled back and restarted with its <b>same timestamp</b>.</p>''',
'you take T1 as the oldest because of its number. Compare timestamps, not names.'),
('3',5,'A lock table is given below. Draw the wait-for graph, decide whether there is a deadlock, and suggest how to resolve it.'+data(('Item','A B C'),('Locked by','T1 T2 T3'),('Waiting','T3 T1 T2,T4')),
f'''<p>{mk(2)}<b>Edges, from waiting to holding:</b> T3 → T1 (A), T1 → T2 (B), T2 → T3 (C), T4 → T3 (C).</p>
<div class="pics"><div>{graph({"T1":(30,22),"T2":(120,22),"T3":(75,84),"T4":(170,84)},[("T3","T1","A",False),("T1","T2","B",False),("T2","T3","C",False),("T4","T3","C",False)],"Wait-for graph",h=104)}</div><div><p>{mk(1)}<b>Deadlock:</b> yes. There is a cycle T1 → T2 → T3 → T1. T4 is waiting, but it is not in the cycle.</p>
<p>{mk(2)}<b>Resolve it:</b> choose a victim from the cycle, for example T3, and roll it back. It releases C, so T2 can get it and continue. T2 later releases B, and T1 can continue. Aborting T4 would not help, because the cycle would remain.</p></div></div>''',
'the arrows are reversed, or T4 is chosen as the victim.')]),
('Part C',[('4',10,'In a banking system, T1 (timestamp 100) transfers money from account P to Q, and T2 (timestamp 105) transfers money from Q to P. The lock requests arrive in this order:<br>1. T1: write_lock(P) &nbsp; 2. T2: write_lock(Q) &nbsp; 3. T1: write_lock(Q) &nbsp; 4. T2: write_lock(P)<br>(a) With no deadlock handling, show that a deadlock occurs, using a wait-for graph. (3)<br>(b) Trace the requests under wait-die and under wound-wait. (4)<br>(c) What happens under no-waiting and under cautious waiting? (2)<br>(d) Why is an aborted transaction restarted with the same timestamp? (1)',
f'''<div class="pics"><div><p>{mk(3)}<b>(a)</b> After steps 1 and 2, T1 holds P and T2 holds Q. In step 3, T1 waits for T2. In step 4, T2 waits for T1. The cycle T1 → T2 → T1 is a deadlock.</p></div><div>{graph({"T1":(40,32),"T2":(160,32)},[("T1","T2","Q",False),("T2","T1","P",False)],"Wait-for graph",h=64)}</div></div>
<p>{mk(4)}<b>(b)</b> T1 is older, because 100 &lt; 105. Steps 1 and 2 succeed in both schemes.</p>
<table class="w"><tr><th style="width:24%">Step</th><th>Wait-die</th><th>Wound-wait</th></tr>
<tr><td>3. T1 asks for Q, held by T2</td><td>T1 is older, so T1 <b>waits</b></td><td>T1 is older, so T2 is <b>wounded</b>: aborted and rolled back. T1 gets Q</td></tr>
<tr><td>4. T2 asks for P, held by T1</td><td>T2 is younger, so T2 <b>dies</b>: aborted and rolled back. Q is released and T1 gets it</td><td>Not reached, because T2 was already aborted in step 3</td></tr>
<tr><td>Result</td><td colspan="2">T1 completes. T2 restarts with timestamp 105</td></tr></table>
<p>{mk(1)}<b>(c) No-waiting:</b> in step 3, T1 cannot get Q, so T1 itself is aborted at once and restarts later. T2 can then get P.</p>
<p>{mk(1)}<b>Cautious waiting:</b> in step 3, T2 is active, so T1 waits. In step 4, T1 is already waiting, so T2 is aborted.</p>
<p>{mk(1)}<b>(d)</b> It keeps its age. As older transactions finish, it becomes the oldest and is no longer aborted, so it does not starve.</p>''',
'you continue to step 4 under wound-wait as if T2 were still running.')])])

build(Path(__file__).with_name('DBMS-Deadlocks'),'DBMS Deadlocks','DBMS Unit 4 · Deadlocks',theory+questions,['1','2','3','4'],{
 'slide 239':['two or more transactions','locked by another transaction'],
 'slide 240':['orders','accounts','read_lock','write_lock'],
 'slide 241':['prevention','detection','timeouts','without timestamps'],
 'slide 242':['wait-die','wound-wait','same timestamp','roll back','older','younger'],
 'slide 243':['no-waiting','cautious waiting','already waiting','active'],
 'slide 244':['system-defined timeout period','whether or not a deadlock actually exists'],
 'slide 245':['wait-for graph','lock table','cycle','victim'],
 'slide 246':['starvation','higher priority','wounded']})
