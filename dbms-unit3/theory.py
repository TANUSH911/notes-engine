"""Unit 3, theory, points to remember and reference sheet. Imported by build.py. Every table, closure and normal form is computed in solve.py or here."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import p, ul, ol, box, tab, think, mk, build
from dbms import *
from solve import *
L=lambda t:f'<p class="keep"><b>{t}</b></p>'
why=lambda t:f'<p class="keep"><b>The problem it solves.</b> {t}</p>'
defn=lambda t:box(f'<b>Definition.</b> {t}')
near=lambda t:f'<p><b>Near miss.</b> {t}</p>'
B=rel
ORD=list(dict.fromkeys([*ENR.head,'tutor','hobby','grade',*'ABCDEFGHIJKLMNOPQRSTUVWXYZ',*SD.head,'E-ID','E-NAME','E-CITY','E-STATE',*A123,*'Ssn Ename Bdate Address Dnumber Dname Dmgr_ssn'.split(),*AL,*A153,'StudNo','Major','Advisor',*A3,*A4]))
def N(x):
    x=sorted(x,key=lambda a:ORD.index(a) if a in ORD else 999); return ''.join(x) if all(len(a)==1 for a in x) else ', '.join(x)
side_=lambda x:N(x) if len(x)==1 or all(len(a)==1 for a in x) else '{'+N(x)+'}'
fdw=lambda f:f'{side_(f[0])} → {N(f[1])}'
fds=lambda F:'; '.join(fdw(f) for f in F)
def trace(x,F,cap=None):
    """Closure of x, one FD at a time"""
    c,steps=closure(x,F,True); have=set(x); rows=[('start',f'{N(x)} determines itself','{'+N(x)+'}')]
    for l,r,new in steps: have|=set(new); rows.append((fdw((l,r)),f'{N(l)} is inside, so add {N(new)}','{'+N(have)+'}'))
    return rel(cap or f'{side_(x)}⁺, one FD at a time',Rel(('FD used','Why it may be used','Closure so far'),rows))
cl=lambda x,F:f'{side_(frozenset(x))}⁺ = {{{N(closure(x,F))}}}'
def schema(name,q,k): return f'{name}('+', '.join(f'<u>{a}</u>' if a in k else a for a in sorted(q,key=lambda a:(a not in k,ORD.index(a))))+')'
def design(named,F):
    """Resulting relations: schema with the key underlined, FDs inside, computed highest normal form"""
    rows=[]
    for name,q in named:
        q=frozenset(q); P=project(q,F); ks=keys(q,P); own=[(l,(r&q)-l) for l,r in F if l<=q and (r&q)-l]
        assert all(y<=closure(x,own) for x,y in P),(name,own)
        rows.append((schema(name,q,ks[0])+(''.join(f'<br>also a key: {{{N(k)}}}' for k in ks[1:])),fds(own) or 'none, the whole relation is the key',highest(q,P)[0]))
    return tab(('Relation (key underlined)','FDs inside it','Highest NF'),*rows,w=(42,39,19))
def fdgrid(R,cap):
    """Every single column against every other one"""
    g=lambda x,y:'·' if x==y else (lambda b:'may hold' if b is None else f'no: {b[0]}, {b[1]}')(breaks(R,[x],[y]))
    return rel(cap,Rel(('left \\ right',)+R.head,[(x+' →',)+tuple(g(x,y) for y in R.head) for x in R.head]))
pt=lambda name,R,a,key='',**k:rel(name,R.proj(a),key,**k)

# ================= pictures =================
concept=flow({'q':(283,14,300,'One fact stored in many rows','end'),'an':(283,58,300,'Insertion, deletion and modification anomalies',''),
 'fd':(150,108,240,'FUNCTIONAL DEPENDENCY X → Y|same X, then same Y',''),'cl':(150,162,240,'CLOSURE X⁺|everything X determines',''),'key':(150,216,240,'CANDIDATE KEYS|reach all, then remove one',''),'pr':(150,270,240,'Prime and non-prime attributes',''),
 'nf':(424,108,270,'WHICH ARROW IS BAD?',''),'n2':(424,152,270,'part of a key → non-prime: fails 2NF',''),'n3':(424,190,270,'non-superkey → non-prime: fails 3NF',''),'n4':(424,228,270,'non-superkey → anything: fails BCNF',''),'n5':(424,270,270,'independent lists: fails 4NF|join rule not from keys: fails 5NF',''),
 'd':(283,326,380,'DECOMPOSE on the bad arrow. Test: lossless? dependencies kept?','end')},
 [('q','an',''),('an','fd',''),('fd','cl',''),('cl','key',''),('key','pr',''),('pr','nf','',[(280,270),(280,108)]),('nf','n2',''),('n2','n3',''),('n3','n4',''),('n4','n5',''),('n5','d','')],566,342,'Concept map. Left: find the keys from the arrows. Right: compare each arrow with the keys. The first bad arrow tells you where to split.')
ovals='<figure class="f"><svg viewBox="0 0 470 170" style="width:140mm" role="img" aria-label="Superkeys, candidate keys, primary key"><g fill="none" stroke="#000" stroke-width="1.2"><ellipse cx="150" cy="85" rx="146" ry="80"/><ellipse cx="150" cy="98" rx="98" ry="50"/></g><ellipse cx="112" cy="104" rx="44" ry="16" fill="#e4e4e4" stroke="#000"/><text x="150" y="24" text-anchor="middle">{BookID, Name}</text><text x="150" y="38" text-anchor="middle">{BookID, Author}, {all three}</text><text x="112" y="108" text-anchor="middle" font-weight="700">{BookID}</text><text x="162" y="80" text-anchor="middle">{Name, Author}</text><path d="M296,85H312M244,70L312,50M148,112L312,134" stroke="#000" fill="none"/><text x="316" y="89">SUPERKEYS: identify a row</text><text x="316" y="50">CANDIDATE KEYS: minimal</text><text x="316" y="138">PRIMARY KEY: the chosen one</text></svg><figcaption>Three nested groups (slides 62 and 68, redrawn). Every primary key is a candidate key, and every candidate key is a superkey. The reverse is not true.</figcaption></figure>'
loop=flow({'a':(110,18,200,'1. S = X. X is inside itself.',''),'b':(110,74,200,'2. Look at every FD left → right.|Is the whole left side inside S,|and something on the right missing?','q'),'c':(388,74,190,'3. Add the right side to S.|Write down the FD you used.',''),'d':(110,140,200,'4. No FD adds anything: X⁺ = S','end')},[('a','b',''),('b','c','Yes'),('c','b','',[(388,40),(180,40)]),('b','d','No')],490,156,'Closure is a loop (added). After each addition go back to box 2, because the new attribute may open an FD that was closed before.')
mapfd=rels(match(Rel('A',[('a1',),('a2',),('a3',)]),Rel('B',[('b3',),('b4',)]),[(1,1),(2,1),(3,2)],'FD: each A value has one arrow.',('',''),46),match(Rel('A',[('a1',)]),Rel('B',[('b3',),('b2',)]),[(1,1),(1,2)],'Not an FD: a1 has two arrows.',('',''),46))
keyflow=flow({'1':(178,16,330,'1. E = attributes on no right side (essential)',''),'2':(178,64,200,'2. Is E⁺ = all of R?','q'),'2y':(450,64,200,'E is the ONLY candidate key. Stop.','end'),
 '3':(178,116,316,'3. Try E + one more attribute, then E + two, and so on.|Skip a set that already contains a found key.',''),'4':(178,172,200,'4. Does its closure reach R?','q'),'4y':(450,172,200,'Candidate key.|Write it on the list.',''),
 '5':(178,224,200,'5. Any set left to try?','q'),'5n':(450,224,200,'The list is complete.','end'),'6':(178,278,330,'Self-check: in each key, replace an attribute by the left side|of an FD that gives it. The new set must contain a listed key.','')},
 [('1','2',''),('2','2y','Yes'),('2','3','No'),('3','4',''),('4','4y','Yes'),('4','5','No'),('4y','5','',[(450,198),(230,198)]),('5','3','Yes',[(8,224),(8,116)]),('5','5n','No'),('5n','6','',[(450,278)])],566,296,'Decision diagram 1: find ALL candidate keys (added).')
nfflow=flow({'0':(150,18,240,'0. Is every value atomic?','q'),'0n':(440,18,240,'Not in 1NF. Witness: the cell.','end'),'k':(150,64,240,'Find all candidate keys and primes.',''),
 '1':(150,112,240,'1. Does a proper part of a key|determine a non-prime attribute?','q'),'1y':(440,112,240,'1NF. Witness: part → non-prime','end'),'2':(150,168,240,'2. Does a non-superkey determine|a non-prime attribute?','q'),'2y':(440,168,240,'2NF. Witness: X → non-prime','end'),
 '3':(150,224,240,'3. Does a non-superkey determine|a prime attribute (non-trivially)?','q'),'3y':(440,224,240,'3NF. Witness: X → prime','end'),'4':(150,280,240,'4. Are the MVDs known?','q'),'4n':(440,280,240,'“At least BCNF”. Ask for the MVDs.',''),
 '5':(150,334,240,'5. Non-trivial MVD X ↠ Y|with X not a superkey?','q'),'5y':(440,334,240,'BCNF. Witness: X ↠ Y','end'),'6':(150,388,240,'6. Are the join dependencies known?','q'),'6n':(440,388,240,'“At least 4NF”. Ask for the JDs.',''),
 '7':(150,442,240,'7. Non-trivial JD that the|candidate keys do not imply?','q'),'7y':(440,442,240,'4NF. Witness: the JD','end'),'8':(150,492,240,'5NF','end')},
 [('0','0n','No'),('0','k','Yes'),('k','1',''),('1','1y','Yes'),('1','2','No'),('2','2y','Yes'),('2','3','No'),('3','3y','Yes'),('3','4','No'),('4','4n','No'),('4','5','Yes'),('5','5y','Yes'),('5','6','No'),('6','6n','No'),('6','7','Yes'),('7','7y','Yes'),('7','8','No')],566,508,'Decision diagram 2: the highest normal form you can justify (added). Stop at the first box on the right. Its witness is your reason in the exam.')
splitflow=flow({'1':(150,18,270,'1. Pick a violating FD X → A.',''),'2':(150,68,270,'2. New relation R1 = X with everything|that X determines and that breaks the rule.',''),'3':(150,122,270,'3. The rest R2 = R without those attributes.|X stays in R2 as the link.',''),'4':(150,176,270,'4. Lossless? The common attributes X|must determine all of R1 or all of R2.','q'),'4n':(450,176,200,'Wrong split. Go back to 1.',''),
 '5':(150,232,270,'5. Does R1 or R2 still break the rule?','q'),'5y':(450,232,200,'Split that relation again.',''),'6':(150,288,270,'6. Does every given FD follow from|the FDs inside the new relations?','q'),'6n':(450,288,200,'Lossless, but an FD is lost.|Name it. Compare with 3NF.','end'),'7':(150,342,270,'Lossless and dependency preserving','end')},
 [('1','2',''),('2','3',''),('3','4',''),('4','4n','No'),('4n','1','',[(450,18)]),('4','5','Yes'),('5','5y','Yes'),('5y','1','',[(560,232),(560,8),(290,8)]),('5','6','No'),('6','6n','No'),('6','7','Yes')],566,358,'Decision diagram 3: decompose, then test the result (added). Box 4 and box 6 are two different tests.')
rings='<figure class="f"><svg viewBox="0 0 470 206" style="width:140mm" role="img" aria-label="Nested normal forms">'+''.join(f'<rect x="{4+16*i}" y="{4+16*i}" width="{270-32*i}" height="{198-32*i+(0 if i<5 else 0)}" rx="12" fill="{"#fff" if i%2==0 else "#eee"}" stroke="#000"/><text x="{16+16*i}" y="{17+16*i}" font-weight="700">{n}</text>' for i,n in enumerate(('1NF','2NF','3NF','BCNF','4NF','5NF')))+''.join(f'<text x="290" y="{y}">{t}</text>' for y,t in ((30,'1NF: atomic values'),(62,'2NF, 3NF, BCNF:'),(78,'functional dependencies'),(110,'4NF: multivalued dependencies'),(142,'5NF: join dependencies')))+'</svg><figcaption>Every 5NF relation is also in 4NF, every 4NF relation is also in BCNF, and so on (slides 209 and 211, redrawn as sets of relations).</figcaption></figure>'
enrdep=dep('sid course name teacher room','sid course',MF,'The arrows of the mini college. name hangs on sid alone, teacher on course alone, and room on teacher.',mm=120,name='ENROL')

# ================= theory =================
theory='<h1>Unit 3: Normal Forms</h1>'+tab(('','About these notes'),
 ('<b>Subject and unit</b>','Database Management Systems, Unit 3, Database Design Theory and Normalization'),
 ('<b>Covered</b>','design guidelines, functional dependencies, closure and keys, 1NF, 2NF and 3NF (primary key and general), BCNF, multivalued dependencies and 4NF, join dependencies and 5NF, and every question in the deck'),
 ('<b>Not covered</b>','minimal cover and the 3NF synthesis algorithm. The deck does not teach them. Ask if your exam needs them'),
 ('<b>Source</b>','Unit3-NormalForms.pptx, 216 slides. Marks are not given on the slides'),
 ('<b>Question numbers</b>','U3-S147 means Unit 3, slide 147. The slides have no numbers of their own'),
 ('<b>Labels</b>','“Added” is mine, not the teacher’s. A dashed box corrects a slide. ★ marks ten questions, one for each skill of the unit'),w=(21,79))
theory+=box('<b>First time with this topic?</b> Read the theory in order. One small table about a college is used from the first page to 3NF. <b>Short on time?</b> Read Points to remember, the Reference sheet and the three decision diagrams, then solve the ★ questions.')
theory+=concept

theory+='<h2 class="new">Theory and concepts</h2>'
theory+=f'<h3>Why we normalize: one fact, one place{src("1–6, 58, 95, 97")}</h3>'+why('If the same fact is written in many rows, one forgotten copy makes the database disagree with itself.')
theory+=L('The mini college: ENROL '+added)+rels(B('ENROL',ENR,'sid course',hi=(1,3,4)),say('One row says: this student takes this course, with this teacher, who sits in this room.','“Rao sits in R1” is written <b>three times</b>. It is one fact.','Underlined columns form the key: no two rows agree on both.'))
theory+=p('<b>Words.</b> A <b>relation</b> is a table, an <b>attribute</b> is a column, a <b>tuple</b> is a row. The <b>schema</b> is the table’s name with its columns. The <b>instance</b> (or state) is the set of rows stored right now. <b>NULL</b> means no value. A <b>foreign key</b> is a column that points to the key of another table. The <b>natural join ⋈</b> puts two rows side by side when their common columns are equal.')
theory+=defn('<b>Normalization</b> is the step-by-step process of organizing data to minimize <b>data redundancy</b> (duplication), which ensures <b>data consistency</b>. It decomposes a relation into smaller relations, using functional dependencies and keys.')
theory+=p('<b>Problems of redundancy:</b> 1. disk space is wasted. 2. Data can become inconsistent. 3. DML queries (INSERT, UPDATE, DELETE) can become slow.')
theory+=fix('slide 5','“There are five normal forms, 1NF through 5NF.”','slide 58 lists six names: 1NF, 2NF, 3NF, BCNF, 4NF, 5NF.','five are numbered, and BCNF stands between 3NF and 4NF. Most practical databases stop at 3NF.')

theory+=f'<h3>The three update anomalies{src("7–18")}</h3>'+why('Redundancy is not only wasteful. It makes three ordinary actions go wrong.')
theory+=L('Same case, ENROL '+added)+tab(('Action','What goes wrong'),('<b>Insert</b> the course AI, taught by Iyer in R3. No student yet','sid is part of the key, so it cannot be NULL. The course cannot be stored'),('<b>Delete</b> the only OS enrolment (Asha, OS)','You also lose that Sen teaches OS and sits in R2'),('<b>Change</b> Rao’s room to R5','Three rows must change. Miss one, and Rao sits in two rooms'),w=(42,58))
theory+=defn('An <b>insertion anomaly</b> means that some data cannot be inserted without other data. A <b>deletion anomaly</b> means that deleting some data loses other information. A <b>modification anomaly</b> means that one change must be repeated in all redundant copies, or the data becomes incorrect.')
SDX=Rel(SD.head,SD.rows+[('1BM14AS001','Abhijit',30,*D[30])])
theory+=L('Teacher’s example: the Student-Department table')+rels(B('Student-Department',SDX,'usn',hi=(1,2,3),out=(6,)))+L('The same data after the split')+rels(pt('Student',SDX,'usn name dep_num','usn'),pt('Department',SDX,'dep_num Dep_name HOD','dep_num'))+rels(say('<b>Insertion:</b> (NULL, NULL, 30, Aerospace, Dr. Satish Jain) violates the primary key usn. After the split it is one row of Department.','<b>Deletion:</b> removing Abhijit (struck out) removes the Aerospace department too. After the split, Department keeps it.','<b>Modification:</b> a new HOD for CSE means three changes (grey rows). After the split, one: “Dr.Guruprasad H S”.','<b>Lossless:</b> joining the two on dep_num gives back every row.'))
assert rejoin(SDX,'usn name dep_num','dep_num Dep_name HOD').same(SDX)
theory+=trick('“<b>I</b> can’t add, <b>D</b>elete too much, <b>M</b>odify many.”','each phrase is the anomaly in plain words, in the order I, D, M.','it names the symptom. The cause is always the same: two kinds of facts in one table.')

theory+=f'<h3>Four informal design guidelines{src("19–28")}</h3>'+why('Before any theory, four simple checks catch most bad designs.')
theory+=tab(('Guideline','Check','Bad','Better'),
 ('<b>1. Clear meaning</b> (semantics)','One tuple = one entity or one relationship. Refer to other entities only by foreign keys','EMP(FNAME, LNAME, SSN, PNO, PLOC) mixes employee and project','EMP(FNAME, LNAME, SSN), WORKS_ON(SSN, PNO), PROJECT_LOC(PNO, PLOC)'),
 ('<b>2. Less redundancy</b>','No insertion, deletion or update anomaly. If one stays, note it for the programs','HOD repeated for every student','a separate Department table'),
 ('<b>3. Few NULLs</b>','NULLs waste space and disturb COUNT and SUM','a column that is empty for most rows','a separate table for that fact'),
 ('<b>4. No spurious tuples</b>','Joining the pieces must give back exactly the original','a split on a column that is no key','a <b>lossless join</b>'),w=(19,29,26,26))
theory+=p('<b>A NULL can mean three things:</b> the attribute does not apply (spouse name of a single person), the value is unknown and will stay unknown, or the value is unknown at present. The program cannot see which one. '+'<span class="src">(the example in brackets is added)</span>')
theory+=L('What a spurious tuple is '+added)+rels(B('RESULT',RES),op('→'),pt('R1',RES,'name course'),pt('R2',RES,'course grade'),op('⋈ →'),B('R1 ⋈ R2',Rel(RESJ.head,sorted(RESJ.rows)),out=(2,3)))
theory+=p('Asha–B and Ravi–A were never true. DB does not say <b>which</b> grade, so the join pairs everything. We have <b>more rows but less information</b>.')
theory+=defn('A <b>spurious tuple</b> is a tuple that a natural join creates but that was not in the original relation. It appears when tables are joined on attributes that are neither a primary key nor a foreign key.')

theory+=f'<h3>Functional dependency X → Y{src("29–44, 57")}</h3>'+why('“What is the grade of Avinash?” Two students are called Avinash, so there is no answer. “What is the grade of USN 1BM14CS001?” has exactly one. We need a way to write “this value fixes that value”.')
theory+=L('Tiny case '+added)+p('In ENROL, rows 1, 3 and 4 have the <b>same</b> course DB. Look at the teacher: Rao, Rao, Rao, also the same. So course → teacher.','Rows 1 and 3 have the same course but <b>different</b> sid (1 and 2). So course → sid does not hold.')
theory+=defn('A <b>functional dependency</b> (FD) X → Y holds in R if any two tuples that have the same values for X must also have the same values for Y. X is the <b>determinant</b>, Y is the <b>dependent</b>. Read it as “X functionally determines Y”. X and Y may be sets of attributes.')
theory+=mapfd+p('Two A values may share one B value (a1 and a2 both go to b3). One A value may not have two B values.')
theory+=box('<b>Prove or disprove? The rule for every “which FD holds” question.</b><br><b>One pair of rows disproves</b> an FD: same left side, different right side. Name the two rows.<br><b>No such pair proves nothing.</b> Write “may hold in this state”. An FD is a rule about all legal data, so it comes from the meaning, not from a few rows.')
theory+=near('name → sid. In ENROL no two students share a name, so no row disproves it. But a second Asha may join tomorrow. It is not a rule of the college.')
theory+=p('<b>From the slides.</b> USN → Name, Mobile. &nbsp; {USN, Course-ID} → Grade. &nbsp; Course-ID → Course-Name, Credits. &nbsp; Book(acc_no, yr_pub, title): acc_no → yr_pub and acc_no → title.','An FD <b>generalizes the concept of a key</b>: a key is a left side that determines <b>every</b> attribute.')
theory+=trick('“Same left, same right.”','it is the definition in four words. Cover the table except X and Y, find equal X values, compare Y.','“different left” tells you nothing. Two courses may well have the same teacher.')

theory+=f'<h3>Types of functional dependency{src("45–53, 92–94, 155, 168, 171–174")}</h3>'+why('Some FDs are always true and useless, and some are the reason for a split. You must tell them apart.')
theory+=tab(('Type of X → Y','Test','Mini college','Teacher’s example'),
 ('<b>Trivial</b>','Y is a subset of X. True in every relation','{sid, name} → name','{roll_no, name} → name, roll_no → roll_no'),
 ('<b>Non-trivial</b>','Y is not a subset of X','{sid, course} → {course, teacher}','{roll_no, name} → age'),
 ('<b>Completely non-trivial</b>','X and Y share nothing: X ∩ Y = ∅','sid → name','emp_id → emp_name'),
 ('<b>Transitive</b>','X → Y and Y → Z give X → Z, and Y does not determine X back','course → teacher → room','ID → dept → building_no'),w=(20,31,24,25))
theory+=fix('slides 50 and 51','roll_no → {name, age} is a “multivalued functional dependency”, because name and age do not determine each other.','each roll_no has exactly <b>one</b> name and one age.','this is an ordinary FD with two dependents. Use the slide’s words if you are asked for the four types. The <b>multivalued dependency</b> X ↠ Y of 4NF is different: there one X has a <b>set</b> of Y values.')

theory+=f'<h3>Armstrong’s axioms: new FDs from old ones{src("56")}</h3>'+why('The question gives a few FDs. Many more follow from them. These rules say which steps are allowed.')
theory+=tab(('Rule','If','then','Mini college'),
 ('<b>R</b>eflexivity (subset)','Y ⊆ X','X → Y','{sid, name} → name'),('<b>A</b>ugmentation','X → Y','XZ → YZ','sid → name, so {sid, course} → {name, course}'),('<b>T</b>ransitivity','X → Y and Y → Z','X → Z','course → teacher, teacher → room, so course → room'),
 ('<b>D</b>ecomposition','X → YZ','X → Y and X → Z','course → {teacher, room} splits into two'),('<b>U</b>nion','X → Y and X → Z','X → YZ','the same two joined again'),('<b>P</b>seudotransitivity','X → Y and YZ → W','XZ → W','course → teacher, {teacher, day} → slot, so {course, day} → slot'),w=(24,22,20,34))
theory+=p('The first three (reflexivity, augmentation, transitivity) are the <b>axioms</b>. The other three (decomposition, union, pseudotransitivity) follow from them '+plus+':')+ul('<b>Union.</b> X → Y gives X → XY (add X on both sides). X → Z gives XY → YZ (add Y). By transitivity X → YZ.','<b>Decomposition.</b> YZ → Y by reflexivity. With X → YZ, transitivity gives X → Y. In the same way X → Z.','<b>Pseudotransitivity.</b> X → Y gives XZ → YZ (add Z). With YZ → W, transitivity gives XZ → W.')
theory+=trick('“<b>RAT</b>, then <b>DUP</b>.”','R, A, T are the three axioms and D, U, P the three derived rules.','it gives the names only. Practise the three proofs above once each.')
theory+=near('Splitting is allowed on the <b>right</b> only. From {USN, Course-ID} → Grade you may <b>not</b> write USN → Grade. One student has many grades.')

theory+=f'<h3>Superkey, candidate key, primary key{src("59–69, 96, 168–170")}</h3>'+why('To point at one row, we need columns that never repeat together, and no column more than necessary.')
theory+=rels(B('Book',BOOK),say('<b>BookID</b> never repeats, so it identifies a row.','<b>{Name, Author}</b> never repeats together. Name alone repeats (XYZ, ABC), and Author alone repeats (A1, A3).','<b>{BookID, Name}</b> also works, but Name is not needed.'))
theory+=tab(('Key','Rule','In Book'),('<b>Superkey</b>','identifies a tuple uniquely. May contain redundant attributes','{BookID}, {BookID, Name}, {BookID, Author}, {Name, Author}, {BookID, Name, Author}'),('<b>Candidate key</b>','a <b>minimal</b> superkey: remove any one attribute and it is no longer a superkey. There may be several','{BookID}, {Name, Author}'),('<b>Primary key</b>','the one candidate key the designer chooses. No NULL, no duplicates','{BookID}'),w=(18,46,36))+ovals
theory+=trick('“<b>Reach all, then remove one.</b>”','“reach all” tests that the set is a superkey. “Remove one” tests that it is minimal. Both tests together are the definition of a candidate key.','minimal does not mean short. {Name, Author} has two attributes and is as good a candidate key as {BookID}.')
theory+=fix('slides 61 and 69','a superkey is “a set of one or more than one <b>keys</b>”, and candidate keys are “<b>individual columns</b>”.','{Name, Author} on slide 66 is a candidate key with two columns, and neither column is a key.','a superkey is a set of <b>attributes</b>, and a candidate key may have several. In a real library two books can share a name and an author, so {Name, Author} is a key only if the library guarantees it.')

theory+=f'<h3>Closure X⁺: everything X determines{src("70–77")}</h3>'+why('To test “is this a key?” you must know everything it determines, also through chains of FDs.')
theory+=defn('The <b>closure</b> X⁺ is the set of all attributes that are functionally determined by X, using the given FDs.')+loop
theory+=rels(trace({'sid','course'},MF,'Mini college: {sid, course}⁺ '+added))
theory+=p('All five attributes are reached, so {sid, course} is a <b>superkey</b>. sid⁺ = {sid, name} and course⁺ = {course, teacher, room} do not reach all. So neither part can be left out, and {sid, course} is a <b>candidate key</b>.')
assert closure({'sid'},MF)=={'sid','name'} and closure({'course'},MF)=={'course','teacher','room'}
theory+=box('<b>Three uses of X⁺.</b> 1. Key test: X⁺ = R means that X is a superkey. 2. FD test: X → Y follows from the given FDs exactly when Y ⊆ X⁺. 3. All FDs: compute the closure of every subset.')
theory+=miss('Using an FD when only a part of its left side is inside. <b>Repair:</b> for AB → C you need A <b>and</b> B.','Reading the FDs once and stopping. <b>Repair:</b> after every addition start again at the first FD.','Forgetting X itself. <b>Repair:</b> the first line is always “X”.')

theory+=f'<h3>Finding all candidate keys{src("78–91")}</h3>'+why('Normal forms are defined with <b>all</b> candidate keys. One missing key can change the answer.')
theory+=defn('An <b>essential attribute</b> is on no right side. Nothing determines it, so it belongs to <b>every</b> candidate key.')+keyflow
theory+=p('<b>Tiny case</b> '+added+'. In ENROL the right sides are name, teacher and room. So sid and course are essential. {sid, course}⁺ = R, so it is the only key and we stop at box 2.','<b>With several keys.</b> R(A, B, C, D) with AB → C, C → D, D → A. Only B is essential, and B⁺ = {B}. Adding one attribute: AB, BC and BD all reach R. <b>Self-check:</b> in AB replace A by D (D → A): BD. In BD replace D by C: BC. In BC replace C by AB (AB → C): {A, B, B} is just AB again. All three are already on the list, so there are exactly three keys.')
theory+=fix('slide 78','the remaining attributes “can be determined by using essential attributes”.','in the case above B is the only essential attribute, and B⁺ = {B}.','this is true only in Case 1. In Case 2 (slide 79) you must add other attributes, and there may be several keys.')
theory+=trick('“Never on the right, always in the key.”','if no FD gives you an attribute, you must bring it yourself.','an attribute that <b>is</b> on a right side can still be in a key, such as A in AB above.')

theory+=f'<h3>First normal form (1NF): one value per cell{src("99–110, 119–121, 212")}</h3>'+why('If one cell holds “DB, OS”, you cannot search, count or join on a course.')
theory+=rels(B('Not in 1NF',Rel('sid name courses',[(1,'Asha','DB, OS'),(2,'Ravi','DB'),(3,'Meena','DB')]),'sid'),op('one row per value →'),B('In 1NF',ENR.proj('sid name course'),'sid course',hi=(1,2)),say('Notice the key. Asha’s sid 1 is now in two rows, so sid alone is no longer a key. The new key is {sid, course}. '+added))
theory+=defn('A relation is in <b>1NF</b> if every attribute value is <b>atomic</b> (a single value that cannot be divided). 1NF disallows <b>multivalued</b> attributes, <b>composite</b> attributes and <b>nested relations</b>. Also: all entries in a column are of the same kind, each column has a unique name, and no two rows are identical.')
theory+=tab(('Way to reach 1NF','Good','Bad'),('<b>1.</b> One row for each value (flatten)','always possible','repeats the other columns'),('<b>2.</b> Separate table: primary key + the value (propagate the key)','<b>no redundancy. Usually the best</b>','one more table'),('<b>3.</b> One column for each value, if a maximum number is known','no extra rows','NULLs in most rows'),w=(50,25,25))
theory+=p('1NF does not depend on FDs or on the key. It looks only at the cells.')

theory+=f'<h3>Four words for 2NF and 3NF{src("111–118")}</h3>'+why('2NF and 3NF ask two questions about an arrow: what is on its left side, and what is on its right side? These words answer them.')
theory+=enrdep+tab(('Word','Meaning','Mini college'),
 ('<b>Prime</b> attribute','is in at least one candidate key','sid, course'),('<b>Non-prime</b> attribute','is in no candidate key','name, teacher, room'),
 ('<b>Full</b> dependency X → Y','Y depends on all of X. Remove any attribute of X and the FD fails','TOOK(sid, course, grade): {sid, course} → grade'),
 ('<b>Partial</b> dependency X → Y','some attribute of X can be removed and the FD still holds','{sid, course} → name, because sid → name'),
 ('<b>Transitive</b> dependency X → Z','X → Y → Z through a middle Y that is not a key','course → teacher → room'),w=(25,40,35))
theory+=p('<b>From the slides.</b> D is fully dependent on ABC only if none of A → D, B → D, C → D, AB → D, BC → D, AC → D holds. P is partially dependent on AC if A → P or C → P holds.')

theory+=f'<h3>Splitting safely: two separate tests{src("23, 191–198")}</h3>'+why('Each normal form is reached by cutting a table. A careless cut destroys information, as RESULT showed.')
theory+=defn('A <b>decomposition</b> replaces R by projections R1, …, Rn that together contain all attributes. It is <b>lossless</b> (non-additive) if the natural join of the projections gives exactly R for <b>every</b> legal instance. It is <b>lossy</b> if the join can create spurious tuples. It is <b>dependency preserving</b> if every given FD follows from the FDs inside the new relations.')
theory+=tab(('Test','How','Why it matters'),('<b>Lossless</b> (two tables)','The common attributes must be a superkey of R1 or of R2','otherwise the data is wrong. <b>Never give this up</b>'),('<b>Dependency preserving</b>','For each given FD: are both sides together in one new relation, or does it follow from FDs that are?','otherwise the rule must be checked with a join. Sometimes accepted for BCNF'),w=(24,42,34))
theory+=box('<b>The safe cut.</b> If X → Y breaks a rule, cut R into <b>(X with Y)</b> and <b>(R without Y)</b>. X is common, and X is the key of the first table. So this cut is always lossless.<br>Slide 192 writes the same in general: R1(A, B) and R2(A, C) share the attributes A.')
theory+=p('<b>Same case.</b> RESULT was cut on course. course is a key of neither (name, course) nor (course, grade), so spurious tuples appeared. The key is {name, course}, and the table needed no cut at all.')
theory+=near('A sample join that gives back the original does <b>not</b> prove losslessness. It shows it for those rows only. The key test proves it for all rows. A sample join that fails does prove the cut is lossy.')

theory+=f'<h3>Second normal form (2NF): the whole key{src("119, 122–131, 138–140, 160–163, 213")}</h3>'+why('name depends on sid only. But ENROL has one row for every <b>course</b>, so Asha’s name is written once per course.')
theory+=defn('R is in <b>2NF</b> if it is in 1NF and every <b>non-prime</b> attribute is <b>fully</b> functionally dependent on the primary key. <b>General definition:</b> on <b>every candidate key</b> of R. 2NF removes <b>partial dependencies</b>.')
theory+=L('Same case: cut each partial dependency out')+rels(pt('TAKES',ENR,'sid course','sid course'),pt('STUDENT',ENR,'sid name','sid'),pt('COURSE',ENR,'course teacher room','course'),say('sid → name went to STUDENT.','course → teacher (and with it room) went to COURSE.','The old key stays as TAKES. Without it, nobody knows who takes what.'))
theory+=L('Teacher’s example: why a partial dependency is bad'+src('160–163'))+rels(B('Student',S161,'USN Subject',hi=(1,2)),op('→'),pt('Student_2',S161,'USN Subject Grade','USN Subject'))+rels(pt('Student_1',S161,'USN Name DOB','USN'),say('{USN, Subject} → Grade is full. USN → Name, DOB is partial.','Avinash’s name and date of birth are stored once per subject. After the cut, once.'))
theory+=p('<b>Shortcut.</b> If every candidate key is a single attribute, no part of a key exists. A 1NF relation is then in 2NF at once.')
theory+=near('A partial dependency of a <b>prime</b> attribute does not break 2NF. 2NF speaks only about non-prime attributes.')

theory+=f'<h3>Third normal form (3NF): nothing but the key{src("132–137, 141–146, 164–167, 214")}</h3>'+why('COURSE is in 2NF, but room depends on the teacher. If Rao teaches ten courses, that room is stored ten times.')
theory+=defn('R is in <b>3NF</b> if it is in 2NF and no <b>non-prime</b> attribute is <b>transitively</b> dependent on the primary key (general: on any candidate key). <b>Formal test, used for every question:</b> for every non-trivial FD X → A in R, <b>X is a superkey, or A is a prime attribute</b>. 3NF removes <b>transitive dependencies</b>.')
theory+=L('Same case: cut teacher → room out')+rels(pt('TAKES',ENR,'sid course','sid course'),pt('STUDENT',ENR,'sid name','sid'),pt('COURSE',ENR,'course teacher','course'),pt('TEACHER',ENR,'teacher room','teacher'),say('“Rao sits in R1” is now stored once.','AI with Iyer in R3 can be stored without a student. All three anomalies are gone.'))
theory+=L('Teacher’s example: why a transitive dependency is bad'+src('164–167'))+rels(B('Project',S165,'Project-Num',hi=(1,2)),op('→'),pt('Project-Manager',S165,'Project-Num Manager','Project-Num'),pt('Manager-City',S165,'Manager Mgr_City','Manager'))+p('Project-Num → Manager → Mgr_City. The city of a manager is repeated for every project.')
theory+=tab(('','Definition with the primary key','General definition'),('<b>2NF</b>','no non-prime attribute depends on a part of the <b>primary key</b>','… on a part of <b>any candidate key</b>'),('<b>3NF</b>','no non-prime attribute depends transitively on the <b>primary key</b>','for every non-trivial X → A: X superkey <b>or</b> A prime'),w=(10,45,45))
theory+=p('With one candidate key both give the same answer. With several keys use the general one. LOTS (U3-S139) shows the difference.')
theory+=fix('slides 141 (notes), 146 and 214','no non-prime attribute may be determined “by another non-prime attribute”. The notes of slide 141 also print “2NF” in one sentence that defines 3NF.','R(M, N, O, P) with MN → O and NO → P (slide 129). N is prime and O is not, so the left side NO is mixed. The shortcut does not catch it, but P is still transitively dependent on the key MN.','use the formal test. NO is not a superkey and P is not prime, so R is not in 3NF.')
theory+=trick('“The key, the whole key, and nothing but the key.”','1NF gives you a key, 2NF asks for the whole key, 3NF for nothing but the key. It is a well-known saying about non-prime attributes.','it says nothing about prime attributes. For them you need the next section.')

theory+=f'<h3>Boyce-Codd normal form (BCNF){src("175–184, 215")}</h3>'+why('3NF forgives an arrow into a <b>prime</b> attribute. Even such an arrow stores a fact many times.')
theory+=L('Tiny case '+added)+rels(B('TUTOR',TUT,'sid course',hi=(1,3)),op('BCNF →'),pt('T1',TUT,'sid tutor','sid tutor'),pt('T2',TUT,'tutor course','tutor'),say('A student has one tutor per course: {sid, course} → tutor.','A tutor helps in one course: tutor → course.','“Nila helps in DB” is stored twice (grey).'))
theory+=defn('R is in <b>BCNF</b> if for every non-trivial FD X → A in R, <b>X is a superkey</b> of R. In short: every determinant is a superkey.')
theory+=L('3NF and BCNF on the same relation, TUTOR')+tab(('FD','Left side a superkey?','Right side prime?','3NF: superkey OR prime','BCNF: superkey'),('{sid, course} → tutor','yes','yes','passes','passes'),('tutor → course','<b>no</b>, tutor⁺ = {course, tutor}','yes, course is in the key {sid, course}','<b>passes</b> (exception)','<b>fails</b>'),w=(20,22,22,18,18))
theory+=p('So TUTOR is in 3NF but not in BCNF. The keys are {sid, course} and {sid, tutor}. The slide’s small pattern is the same: R(A, B, C) with AB → C and C → B.')
theory+=box('<b>The price of BCNF.</b> The cut into T1 and T2 is lossless (tutor is the key of T2). But {sid, course} → tutor is now in no table. T1 would accept (1, Priya), and Asha would have two DB tutors. BCNF removed the redundancy and <b>lost a dependency</b>. A lossless and dependency-preserving 3NF design always exists. For BCNF only the lossless part is guaranteed.')
theory+=trick('“<b>3NF gives a prime attribute an exception. BCNF does not.</b>”','it is exactly the difference between the two formal tests. 3NF: X superkey <b>or</b> A prime. BCNF: X superkey.','the exception is about the <b>right</b> side being prime. A prime attribute on the left does not help.')
theory+=fix('slides 181 and 210','“every determinant is a candidate key”.','in STUDENT(sid, name), {sid, name} → name is trivial, and in a table with key A, the FD AB → C has the superkey AB on the left. Both are allowed.','every determinant of a non-trivial FD is a <b>superkey</b>. Slide 175 (superkey) is the one to write.')
theory+=p('<b>When can 3NF and BCNF differ?</b> Only if there are two or more candidate keys that overlap. With one candidate key, or with only single-attribute keys, a 3NF relation is also in BCNF.')

theory+=f'<h3>Multivalued dependency and fourth normal form (4NF){src("185–189")}</h3>'+why('A student takes several courses and has several hobbies. The two lists have nothing to do with each other. In one table, every course must be written with every hobby.')
theory+=L('Tiny case '+added)+rels(B('INTEREST',HOB,'sid course hobby',hi=(4,)),op('4NF →'),pt('SC',HOB,'sid course','sid course'),pt('SH',HOB,'sid hobby','sid hobby'),say('Asha: courses {DB, OS}, hobbies {Chess, Music}: 2 × 2 = 4 rows.','No FD holds, so the key is all three columns and the table is in <b>BCNF</b>. The redundancy is still there.'))
theory+=defn('A <b>multivalued dependency</b> (MVD) X ↠ Y holds in R(X, Y, Z) if the set of Y values for an X value does not depend on Z. <b>Swap test:</b> if (x, y1, z1) and (x, y2, z2) are in R, then (x, y1, z2) and (x, y2, z1) must be in R too. If X ↠ Y holds, X ↠ Z holds as well.')
theory+=near('Delete the grey row (1, OS, Music). Now (1, DB, Music) and (1, OS, Chess) are there, but the swapped pair (1, OS, Music) is missing. sid ↠ course fails, and cutting the table would bring the deleted row back as a spurious tuple.')
theory+=defn('An MVD X ↠ Y is <b>trivial</b> if Y ⊆ X or if X and Y together are all of R. R is in <b>4NF</b> if for every <b>non-trivial</b> MVD X ↠ Y in R, X is a superkey of R. (Every FD is also an MVD, so 4NF includes BCNF.)')
theory+=fix('slides 186 and 210','4NF means “there should not be <b>any</b> multivalued dependency”, or “no more than two” in a table.','SC(sid, course) above has sid ↠ course, and it is the 4NF <b>result</b>. With two attributes this MVD is always there and trivial.','no <b>non-trivial MVD whose left side is not a superkey</b>.')
theory+=trick('“Independent lists, separate tables.”','an MVD pair is two lists that only share the owner. Two tables store m + n rows, one table m × n.','if the lists are <b>related</b> (which course is taken for which hobby), the triple is one fact. Do not cut it.')

theory+=f'<h3>Join dependency and fifth normal form (5NF){src("190–192, 199–208")}</h3>'+why('Some tables cannot be cut into two without damage, but can be cut into three.')
j=ACP4J
theory+=L('Tiny case with the names of slide 200, one row fewer '+added)+rels(B('ACP',ACP4),pt('R1',ACP4,'Agent Company'),pt('R2',ACP4,'Agent Product'),pt('R3',ACP4,'Company Product'),say('Join any <b>two</b> and one wrong row appears:',f'R1 ⋈ R2: ({", ".join(j[("Agent Company","Agent Product")][0])})',f'R1 ⋈ R3: ({", ".join(j[("Agent Company","Company Product")][0])})',f'R2 ⋈ R3: ({", ".join(j[("Agent Product","Company Product")][0])})','Join all <b>three</b>, and exactly ACP comes back.'))
theory+=defn('A <b>join dependency</b> JD(R1, R2, …, Rn), also written ⋈{R1, …, Rn}, holds in R if every legal state of R is equal to the join of its projections on R1, …, Rn. It is <b>trivial</b> if one Ri is R itself. An MVD is a JD with two parts.')
theory+=defn('R is in <b>5NF</b> (<b>Project-Join Normal Form</b>, PJNF) if every non-trivial join dependency in R is <b>implied by the candidate keys</b> of R.')
theory+=p('<b>“Implied by the keys”</b> means that the parts can be joined back one after another, each time on attributes that contain a candidate key of R. STUDENT(<u>sid</u>, name, phone) cut into (sid, name) and (sid, phone) joins back on the key sid. That JD is harmless, and STUDENT is in 5NF.')
theory+=fix('slide 199','5NF is “Projected Normal Form”.','the name comes from the two operations project and join.','<b>Project-Join</b> Normal Form.')
theory+=near('One table that joins back correctly today proves nothing. A JD is a rule for all legal states. To claim it, you need the business rule. For ACP: “if an agent works for a company, the company makes a product, and the agent sells that product, then the agent sells that product for that company”.')
theory+=trick('“Three facts in a triangle.”','the JD needs all three sides: agent–company, company–product, agent–product. Any two sides guess the third and may guess wrongly.','the triangle must be a <b>rule</b>. In the supply table of U3-S206 the three sides exist and the triple is still false.')

theory+=f'<h3>The whole ladder{src("98, 145–146, 158–159, 209–216")}</h3>'+rings
theory+=tab(('NF','Condition','Removes','How to repair'),
 ('<b>1NF</b>','every value is atomic','repeating groups','one row per value, or a table with the key and the value'),
 ('<b>2NF</b>','no non-prime attribute depends on a part of a candidate key','partial dependencies','cut out the part with what it determines'),
 ('<b>3NF</b>','non-trivial X → A: X superkey or A prime','transitive dependencies','cut out the middle attribute with what it determines'),
 ('<b>BCNF</b>','non-trivial X → A: X superkey','the remaining bad FDs','cut on X → A. Check which FD is lost'),
 ('<b>4NF</b>','non-trivial X ↠ Y: X superkey','independent lists','one table for each list'),
 ('<b>5NF</b>','every non-trivial JD follows from the candidate keys','other join dependencies','cut into the parts of the JD'),w=(9,38,21,32))
theory+=trick('“<b>A P</b>erson <b>T</b>ook <b>B</b>oth <b>M</b>y <b>J</b>ackets.”','Atomic, Partial, Transitive, Boyce-Codd, Multivalued, Join: what 1NF, 2NF, 3NF, BCNF, 4NF and 5NF are about, in order.','it gives the order. The conditions are in the table above.')
theory+=p('<b>Order:</b> 5NF ⇒ 4NF ⇒ BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF. 1NF allows the most redundancy and 5NF the least. Slide 209 draws the rings the other way round, with 1NF in the middle and new rules added outside. As <b>sets of relations</b>, 1NF is the largest and 5NF the smallest.','<b>History:</b> 1NF, 2NF, 3NF by Codd (1972). BCNF (1974). 4NF by Zaniolo (1976) and Fagin (1977). 5NF by Fagin (1979).','<b>In practice</b> designers usually stop at 3NF, BCNF or 4NF. The higher forms are of little use if the constraints behind them are hard to understand or to detect. <b>Denormalization</b> stores the join of higher normal form relations as a base relation, which is then in a lower normal form. It saves joins and brings redundancy back.')
theory+=nfflow+splitflow

points='<h2 style="margin-top:8mm">Points to remember</h2>'+ul(
 '<b>One fact, one place.</b> Insertion, deletion and modification anomalies come from repeated facts.',
 '<b>Same left, same right.</b> One pair of rows disproves an FD. Rows never prove one.',
 '<b>Closure is a loop.</b> After every addition go back to the first FD.',
 '<b>Reach all, then remove one.</b> X⁺ = R makes a superkey. Minimal makes a candidate key.',
 '<b>Never on the right, always in the key.</b> Find <b>all</b> candidate keys before you talk about normal forms.',
 '<b>1NF looks at cells</b>, not at FDs.',
 '<b>2NF:</b> part of a key → non-prime is forbidden. Single-attribute keys pass at once.',
 '<b>3NF:</b> X superkey <b>or</b> A prime. <b>BCNF:</b> X superkey. 3NF gives a prime attribute an exception, BCNF does not.',
 '<b>Cut on the bad arrow:</b> (X with Y) and (R without Y). Keep X in both.',
 '<b>Two tests after each cut.</b> Lossless is a must. Dependency preservation can fail in BCNF.',
 '<b>Keep a table with the original key.</b> Without it the pieces cannot be joined correctly.',
 '<b>MVD:</b> two independent lists for one owner. <b>JD:</b> the table equals the join of its parts, always.',
 '<b>Unknown is unknown.</b> If a question gives only FDs, you can prove at most BCNF.')
points+=f'<h3>Redraw these from memory {plus}</h3>'+tab(('Picture','Start with','Then'),
 ('Nested keys','a big oval “superkeys”','inside it “candidate keys”, inside that one shaded oval “primary key”'),
 ('Dependency diagram','the attributes in a row of boxes, key underlined','one line under the boxes for each FD: a dot below each left attribute, an arrow up to each right attribute'),
 ('Closure loop','S = X','diamond “whole left side inside S?”, Yes: add the right side and go back, No: stop'),
 ('Normal form ladder','the letters A, P, T, B, M, J','beside each letter the forbidden arrow'),
 ('BCNF pattern','R(A, B, C) with AB → C','an arrow back from C to B. That arrow breaks BCNF but not 3NF'),
 ('4NF pattern','one owner with two lists','cross every item of list 1 with every item of list 2, then cut into two tables'),w=(20,32,48))
points+=f'<h3>Wrong result? Find the step {plus}</h3>'+tab(('Wrong result','Step that caused it','Correction'),
 ('A closure is too small','you read the FDs once','go round again until nothing is added'),
 ('Only one key found','you stopped at the first key','box 5 of diagram 1: try all sets, then the self-check'),
 ('“BCNF fails, so 3NF fails”','you skipped the prime exception','look at the right side. If it is prime, 3NF passes'),
 ('Joining gives extra rows','the common column is not a key of a part','cut on the left side of an FD'),
 ('A 3NF design without the key','every FD got a table, the key got none','add a relation with a candidate key (U3-S152)'),
 ('“4NF” from FDs alone','MVDs were not given','write “at least BCNF” and say what is missing'),w=(28,34,38))

ref='<h2 class="new">Reference sheet</h2>'+tab(('Symbol','Read it as','Meaning'),
 ('X → Y','X determines Y','same X values force the same Y values'),('X ↛ Y','X does not determine Y','two rows with the same X and different Y exist'),('X⁺','closure of X','all attributes that X determines'),
 ('X ↠ Y','X multidetermines Y','each X has its own set of Y values, independent of the other attributes'),('⋈{R1, …, Rn}, JD(R1, …, Rn)','join dependency','R is always the join of these projections'),('Y ⊆ X','Y is a subset of X','every attribute of Y is in X'),('X ∩ Y = ∅','X and Y are disjoint','they share no attribute'),('AB, XY','A and B together','a set of attributes, not a product'),w=(26,24,50))
ref+=L('Steps')+tab(('Task','Do this'),
 ('<b>Closure X⁺</b>','S = X. While some FD has its whole left side in S and adds something: add its right side'),
 ('<b>Superkey?</b>','X⁺ = R'),('<b>Candidate key?</b>','X⁺ = R, and for each A in X: (X − A)⁺ ≠ R'),
 ('<b>Does X → Y follow?</b>','Y ⊆ X⁺'),
 ('<b>Lossless cut into R1, R2?</b>','(R1 ∩ R2)⁺ contains all of R1 or all of R2'),
 ('<b>FD preserved?</b>','both sides inside one new relation, or it follows from FDs that are'),w=(30,70))
ref+=L('Normal form tests. For every non-trivial dependency')+tab(('NF','Allowed only if','First thing to write in the exam'),
 ('<b>1NF</b>','all values atomic','“Cell … holds more than one value”'),('<b>2NF</b>','no proper part of a candidate key → non-prime','“Key …, non-prime …, partial dependency …”'),('<b>3NF</b>','X → A: X superkey or A prime','“… is not a superkey and … is not prime”'),('<b>BCNF</b>','X → A: X superkey','“…⁺ = …, so … is not a superkey”'),('<b>4NF</b>','X ↠ Y: X superkey','“… and … are independent lists for …”'),('<b>5NF</b>','every JD implied by the candidate keys','“JD(…) holds and does not follow from the key”'),w=(10,42,48))
ref+='<h3>Small slips on the slides</h3>'+p('Mistakes that change an answer have their own dashed boxes, in the theory or in the question.')+tab(('Slide','Printed','Read it as'),
 ('30–34','“the Grade of Avinash” with two people','see U3-S030'),('38','second small table is headed “USN Mobile”','“USN Name”: it lists names'),('91','R{F, O, R, UM}','R{F, O, R, U, M}'),('106','attribute list without DMGRSSN','the FD and the table contain it'),('109','“Stanford”','“Stafford”, as on slides 107 and 110'),('120','“Ssn in primary key”','“Ssn is primary key”'),('124','“primary key (Ssn, Ename)” in one line','{Ssn, Pnumber}, as given above it'),('135','“table EMP_PROJ”','EMP_DEPT, the table shown'),('187','“Laguage”','“Language”'),('184','only StudNo is underlined in the left table','the key is {StudNo, Advisor}'),w=(12,46,42))
