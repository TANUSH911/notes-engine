"""DBMS Unit 2, relational algebra (Unit2-Relational-Algebra.pptx, 109 slides).
Every printed relation comes from solve.py. Run: python3 build.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from notes import p, ul, ol, box, tab, think, mk, build
from dbms import *
from solve import *
beside=lambda *e,t:'<div class="rels" style="flex-wrap:nowrap"><div class="say">'+exp(*e)+'</div>'+''.join(t)+'</div>'   # expressions left, tables right
L=lambda t:f'<p class="keep"><b>{t}</b></p>'
why=lambda t:f'<p class="keep"><b>The problem it solves.</b> {t}</p>'
defn=lambda t:box(f'<b>Definition.</b> {t}')
near=lambda t:f'<p><b>Near miss.</b> {t}</p>'
S1=rel('STUDENT',STU,'sid'); K1=rel('TOOK',TOOK,'sid course')
B=lambda n,R,**k:rel(n,R,**k)

# ================= pictures =================
concept=flow({'q':(283,16,250,'A question about the data','end'),
 'one':(92,82,168,'ONE TABLE|σ rows &nbsp; π columns|ρ names &nbsp; ℱ summaries',''),'two':(283,82,176,'TWO TABLES, SIDE BY SIDE|× every pair, then|joins keep the matching pairs',''),'set':(474,82,168,'TWO TABLES, SAME COLUMNS|∪ in either &nbsp; ∩ in both|− in the first only',''),
 'out':(188,158,150,'OUTER JOINS|also keep unmatched rows',''),'div':(378,158,150,'DIVISION ÷|“every”, built from|π, × and −',''),
 'tree':(283,226,300,'QUERY TREE: the same steps drawn as a picture',''),'r':(283,268,250,'One result, which is again a table','end')},
 [('q','one',''),('q','two',''),('q','set',''),('two','out',''),('two','div',''),('set','div',''),('one','tree','',[(92,226)]),('out','tree',''),('div','tree',''),('set','tree','',[(474,226)]),('tree','r','')],566,284,'Concept map. Start with the question, choose a box by how many tables it needs, and end with one new table.')
arch=flow({'a':(66,30,120,'1. SQL query|says WHAT is wanted',''),'b':(212,30,124,'2. RA plan|says the STEPS',''),'c':(360,30,124,'3. Optimized RA plan|same result, less work',''),'d':(504,30,112,'4. Execution|run each operator',''),
 'a1':(66,76,120,'declarative query|from the user','t'),'b1':(212,76,124,'translated into|relational algebra','t'),'c1':(360,76,130,'logically equivalent,|more efficient','t'),'d1':(504,76,112,'result table','t')},
 [('a','b',''),('b','c',''),('c','d','')],566,96,'How an RDBMS (relational database management system) answers a query. Read left to right. Relational algebra (RA) is the language of steps 2 and 3.')
optree=flow({'r':(283,16,210,'Relational algebra operations','end'),'a':(95,70,150,'Set operations',''),'b':(283,70,170,'Relational operations',''),'c':(471,70,150,'Set functions',''),
 'a1':(95,116,176,'union ∪ &nbsp; intersection ∩|difference − &nbsp; product ×','t'),'b1':(283,116,180,'selection σ &nbsp; projection π|join ⋈ &nbsp; division ÷','t'),'c1':(471,116,170,'sum, avg, count,|any, max, min','t')},
 [('r','a',''),('r','b',''),('r','c','')],566,136,'The operations of this unit in three groups. Notice that only the middle group was invented for tables.',arrows=False)
family=flow({'r':(283,14,90,'Join','end'),'i':(150,64,110,'Inner join',''),'o':(424,64,110,'Outer join',''),'t':(50,122,92,'Theta join|any comparison',''),'e':(150,122,92,'Equijoin|only =',''),'n':(252,122,96,'Natural join ⋈|same names',''),'l':(354,122,88,'Left ⟕|keeps left rows',''),'g':(452,122,92,'Right ⟖|keeps right rows',''),'f':(536,122,60,'Full ⟗|keeps both','')},
 [('r','i',''),('r','o',''),('i','t',''),('i','e',''),('i','n',''),('o','l',''),('o','g',''),('o','f','')],568,142,'The join family. Inner joins drop unmatched rows. Outer joins keep them and fill the gaps with NULL.',arrows=False)
minitree=flow({'p':(150,14,110,'π name','end'),'j':(150,62,110,'⋈ sid',''),'s':(66,114,100,'STUDENT','q'),'c':(232,114,130,'σ course = ‘OS’',''),'t':(232,162,100,'TOOK','q')},[('s','j',''),('t','c',''),('c','j',''),('j','p','')],300,178,'Query tree (added example). Leaves are base tables, work flows upwards, the answer leaves at the top.',mm=92)
borgfig=flow({'b':(283,20,110,'Borg|888665555','end'),'w':(150,74,110,'333445555',''),'x':(430,74,110,'987654321',''),'a':(50,134,84,'123456789',''),'c':(150,134,84,'666884444',''),'d':(250,134,84,'453453453',''),'e':(380,134,84,'999887777',''),'f':(474,134,84,'987987987',''),'l1':(526,74,60,'Level 1','t'),'l2':(545,134,40,'Level 2','t')},
 [('b','w',''),('b','x',''),('w','a',''),('w','c',''),('w','d',''),('x','e',''),('x','f','')],568,152,'Who reports to whom (slides 105 and 106, redrawn). An arrow goes from a supervisor to each person directly below.')
writer=flow({'1':(150,18,250,'1. Which columns must be printed?|Underline them in the question.',''),'2':(150,70,250,'2. Which tables hold those columns|and the columns in the conditions?',''),'3':(150,122,190,'3. Does one row alone|decide the condition?','q'),'3y':(420,122,240,'Selection σ on that table.|Join the tables if there are several.','end'),
 '4':(150,180,190,'4. Must ONE person match|TWO different rows? (“both”)','q'),'4y':(420,180,240,'Find each set of IDs, then ∩.','end'),'5':(150,238,190,'5. “not”, “never”, “none”,|“other than”?','q'),'5y':(420,238,240,'All IDs − the unwanted IDs.|If a pair is unwanted, subtract pairs.','end'),
 '6':(150,296,190,'6. “every”, “all of the”?','q'),'6y':(420,296,240,'Division ÷ (person, item) by (item).','end'),'7':(150,350,190,'7. “total”, “average”,|“how many”, “for each”?','q'),'7y':(420,350,240,'ℱ, with the “for each” column|on its left.','end'),'8':(150,410,270,'8. Join the IDs back to get the names. Does every|attribute you still need survive each π? Then π last.','')},
 [('1','2',''),('2','3',''),('3','3y','Yes'),('3','4','No'),('4','4y','Yes'),('4','5','No'),('5','5y','Yes'),('5','6','No'),('6','6y','Yes'),('6','7','No'),('7','7y','Yes'),('7','8','No'),*[(f'{k}y','8','',[(556,y),(556,410)]) for k,y in ((3,122),(4,180),(5,238),(6,296),(7,350))]],566,430,'How to write any query (added). Start at box 1. After a grey box, follow the line on the right to box 8.',arrows=True)
lab='<figure class="f"><svg viewBox="0 0 440 128" style="width:140mm" role="img" aria-label="Parts of a relation"><text x="150" y="14" font-weight="700">student_info</text>'+''.join(f'<rect x="{150+110*c}" y="{22+22*r}" width="110" height="22" fill="{"#e9e9e9" if r==0 else "#fff"}" stroke="#000"/><text x="{205+110*c}" y="{37+22*r}" text-anchor="middle"{" font-weight=\"700\"" if r==0 else ""}>{t}</text>' for r,row in enumerate([('USN','Name'),('1BM14CS001','Arjun'),('1BM14CS002','Balaji')]) for c,t in enumerate(row))+'<text x="4" y="14">Relation (table) name →</text><text x="4" y="37">Attributes (columns) →</text><text x="4" y="59">Tuple (row, record) →</text><text x="4" y="81">Another tuple →</text><text x="4" y="112">Schema: student_info(USN, Name). It is the name of the table with its list of columns.</text></svg><figcaption>The five words used in every definition (slides 4 and 5, redrawn).</figcaption></figure>'

# ================= theory =================
theory='<h1>Unit 2: Relational Algebra</h1>'+tab(('','About these notes'),
 ('<b>Subject and unit</b>','Database Management Systems, Unit 2, the Relational Algebra part'),
 ('<b>Covered</b>','relational model and algebra, σ, π, ρ, ×, all joins, ∪ ∩ −, division, query trees, generalized projection, aggregates and grouping, recursive closure, and every question and homework in the deck'),
 ('<b>Not covered</b>','ER modelling and ER-to-relational mapping. Your syllabus puts them in Unit 2 too, but this deck does not teach them'),
 ('<b>Source</b>','Unit2-Relational-Algebra.pptx, 109 slides. No question bank or marking scheme for this unit was given, so nothing here is called “important for the exam”'),
 ('<b>Question numbers</b>','U2-S045(i) means Unit 2, slide 45, part (i). The slides have no numbers of their own'),
 ('<b>Labels</b>','“Added example” is mine, not the teacher’s. A dashed box corrects something on a slide. ★ marks nine questions that each need a different method'),w=(21,79))
theory+=box('<b>First time with this topic?</b> Read the theory in order. Every idea starts with three tiny tables about a college, so you can check each result by eye. The teacher’s own tables come right after. <b>Short on time?</b> Read Points to remember and the Reference sheet, then solve the ★ questions.')
theory+=concept

theory+='<h2 class="new">Theory and concepts</h2>'
theory+=f'<h3>Relational model: the words you need{src("1–5")}</h3>'+why('A database stores its data in tables. SQL (Structured Query Language) is the language we use to ask it questions. A question such as “which students took DB?” needs exact steps: choose some rows, choose some columns, connect two tables. Relational algebra gives each step a symbol, so the steps can be written, checked and improved.')
theory+=lab+p('The relational model was proposed in 1970 by Edgar F. “Ted” Codd, a mathematician at IBM. The Turing Award followed in 1981.','<b>Why learn it?</b> It is the core of query languages such as SQL. It gives a framework for implementing and optimizing queries. It is a mathematical language for working with relations.')
theory+=L('The mini college '+added)+rels(S1,K1,B('CORE',CORE,key='course'),say('Asha took DB and OS. Ravi took DB. Meena took nothing yet.','CORE lists the courses that everyone must take.','Underlined columns form the key, so no two rows agree on all of them.'))
theory+=f'<h3>From a query to its result{src("6–7")}</h3>'+why('SQL only says what you want. The system still needs steps to run, and some orders of steps are faster than others.')+arch
theory+=p('<b>Same case, two plans '+added+'.</b> “Names of students who took OS.” Plan A joins STUDENT with TOOK first (3 rows) and then keeps the OS row. Plan B keeps the OS row first (1 row) and then joins. Both give Asha. They are <b>logically equivalent</b>, but plan B carries fewer rows. Finding such plans is step 3.')
assert len(STU.nat(TOOK).rows)==3 and STU.nat(TOOK).sel(lambda r:r['course']=='OS').proj('name')==STU.nat(TOOK.sel(lambda r:r['course']=='OS')).proj('name')
theory+=f'<h3>What an algebra is, and why tables are sets{src("8–11")}</h3>'+p('In 2 + 3 = 5, the numbers are <b>operands</b> and + is an <b>operator</b>. The result is again a number, so you can go on: (2 + 3) × 4.')
theory+=defn('<b>Relational algebra</b> is an algebra whose operands are relations and whose operators build new relations from them. Because every result is again a relation, one operation can work on the result of another. This is called the <b>closure property</b>.')
theory+=p('<b>Two rules that come with it:</b>')+ul('<b>Relations are sets.</b> A set has no duplicate rows and no row order. Real systems (SQL) use multisets, which may keep duplicates. That is why the SQL in these notes says DISTINCT.','<b>Columns are known by name.</b> Every attribute in a relation has its own name, and the order of the columns does not matter.')+optree

theory+=f'<h3>Selection σ (sigma): choose rows{src("11–15")}</h3>'+why('You want some of the rows, complete.')
theory+=rels(B('TOOK',TOOK,hi=(1,3),out=(2,)),op(ra('σ_{course=‘DB’}')+' →'),B('Result',TOOK.sel(lambda r:r['course']=='DB')),say('Each row is tested <b>alone</b>. Rows 1 and 3 pass, row 2 fails.',added))
theory+=defn('σ<sub>condition</sub>(R) returns all tuples of R that satisfy the condition. The condition compares attributes using =, ≠, &lt;, ≤, &gt;, ≥ and may use AND, OR, NOT.')
theory+=p('<b>Input:</b> one relation. <b>Output:</b> the same columns, the same number of rows or fewer.')
theory+=L('Teacher’s example: σ<sub>marks&gt;60</sub>(Student)'+src('13–14'))+rels(B('Student',STUDENT,key='usn',hi=(1,2,5),out=(3,4)),op('→'),B('Result',A['S13']))
theory+=rels(code('SELECT *\nFROM Student\nWHERE marks > 60;',A['S13'],Student=STUDENT),say('In the same way, '+ra('σ_{name=‘Avinash’}(Student)')+src('15')+' keeps two rows: 1BM14CS001 (10, 100) and 1BM14IS001 (20, 90). Two students share the name.'))
theory+=near('Who took DB <b>and</b> OS? '+ra('σ_{course=‘DB’ AND course=‘OS’}(TOOK)')+' returns nothing, because no single row holds two courses. Asha has two different rows. The section on set operations solves this.')
assert not TOOK.sel(lambda r:r['course']=='DB' and r['course']=='OS').rows
theory+=fix('slide 12','“σ stands for selection predicate”.','in σ<sub>marks&gt;60</sub>(Student) the predicate is marks &gt; 60, written below the line.','σ is the <b>operator</b>. The subscript is the predicate, a <b>propositional</b> logic formula (the slide prints “prepositional”).')

theory+=f'<h3>Projection π (pi): choose columns{src("16–18")}</h3>'+why('You want only some of the columns.')
theory+=rels(B('TOOK',TOOK),op('take course →'),B('Column only',Rel('row course',[(1,'DB'),(2,'OS'),(3,'DB')]),out=(3,)),op('remove duplicates →'),B(ra('π_{course}(TOOK)'),TOOK.proj('course')))
theory+=p('DB appeared twice. A relation is a set, so one copy stays. '+added)
theory+=defn('π<sub>A1, …, An</sub>(R) keeps only the listed attributes of R and then eliminates duplicate rows.')
theory+=p('<b>Input:</b> one relation and a list of its attributes. <b>Output:</b> only those columns, the same number of rows or fewer. The slides also draw π as ∏.')
theory+=L('Teacher’s examples'+src('17–18'))+rels(B('Student',STUDENT,key='usn'),B(ra('π_{dep_num}(Student)'),A['S17']),B(ra('π_{name, dep_num}(Student)'),A['S18']))+rels(code('SELECT DISTINCT dep_num\nFROM Student;',A['S17'],Student=STUDENT),code('SELECT DISTINCT name, dep_num\nFROM Student;',A['S18'],Student=STUDENT))
theory+=p('Five students, but only two departments, so the first result has 2 rows. In the second result Avinash appears twice because (Avinash, 10) and (Avinash, 20) are different rows.')
theory+=fix('slides 11 and 16 to 18','“∏ phi”, and projection takes “column(s) that satisfy a given predicate”.','the letter π is pi. π<sub>dep_num</sub> contains no condition to test.','the operator is <b>pi</b>. It takes a <b>list of attributes</b>. Only σ takes a predicate.')
theory+=trick('“<b>S</b>elect row<b>s</b>, <b>p</b>roject columns.”','σ cuts the table across, π cuts it down.','in SQL. The word SELECT there lists columns, so it does the work of π. The σ part is WHERE.')

theory+=f'<h3>Joining steps together (composition){src("19–26")}</h3>'+why('Most questions need both: some rows <i>and</i> some columns.')
theory+=p('Because of the closure property, put one operation inside the other and read from the <b>inside out</b>.')+exp('π_{sid}(σ_{course=‘DB’}(TOOK))')
theory+=rels(B('Step 1: σ',TOOK.sel(lambda r:r['course']=='DB')),op('π sid →'),B('Step 2: π',TOOK.sel(lambda r:r['course']=='DB').proj('sid')),say('“IDs of students who took DB”: 1 and 2. '+added))
theory+=near('Swap the two steps: '+ra('σ_{course=‘DB’}(π_{sid}(TOOK))')+'. After π<sub>sid</sub> the table has only the column sid. The attribute course is gone, so σ has nothing to test and the expression is <b>invalid</b>.')
theory+=box('<b>Rule.</b> σ and π may be swapped only when π keeps every attribute that the condition uses. Safe habit: select first, project last.')

theory+=f'<h3>Rename ρ (rho) and assignment ←{src("30–31, 40")}</h3>'+why('Two tables may both have a column called ID, or a computed column may have no good name.')
theory+=defn('ρ gives new names to a relation, to its attributes, or to both. The data does not change.')
theory+=tab(('Form','What is renamed'),(ra('ρ_{S(B1, …, Bn)}(R)'),'the relation becomes S, and its attributes become B1 … Bn in order'),(ra('ρ_{S}(R)'),'only the relation'),(ra('ρ_{(B1, …, Bn)}(R)'),'only the attributes'),w=(34,66))
R31=STUDENT.proj('usn name dep_num')
theory+=L('Teacher’s example, corrected'+src('31'))+exp('ρ_{(Student_USN, Student_Name, Department_Number)}(π_{usn, name, dep_num}(Student))')+rels(B('Before',Rel(R31.head,R31.rows[:2])),op('ρ →'),B('After',Rel('Student_USN Student_Name Department_Number',R31.rows[:2])))+p('Only the headings change. The first two of the five rows are shown.')
theory+=code('SELECT DISTINCT usn AS Student_USN, name AS Student_Name,\n       dep_num AS Department_Number\nFROM Student;',R31,Student=STUDENT)
theory+=fix('slide 31','ρ<sub>Student_USN, Student_Name, Department_Number</sub>(Student), with SQL that has no commas between the columns.','Student has 4 attributes (usn, name, dep_num, marks), but the list gives 3 names. Which column loses its name?','project the three columns first, then rename them, as above. In SQL, separate the columns with commas.')
theory+=p('<b>Assignment.</b> <b>temp ← expression</b> stores a result under a name, so that a long query can be written in short lines. It adds no new power, only readability.')

theory+=f'<h3>Cartesian product ×: every pair{src("32–33")}</h3>'+why('To compare rows of two tables, you first need them side by side.')
theory+=defn('R × S (also called cross join) pairs <b>every</b> tuple of R with <b>every</b> tuple of S. If R has m rows and S has n rows, R × S has m × n rows and all the columns of both.')
theory+=rels(B('table1',T1),op('×'),B('table2',T2),op('='),rel('table1 × table2',A['X'],hi=(4,),head=('table1.ID','M','table2.ID','N')),say('3 × 3 = 9 rows and 2 + 2 = 4 columns.','Only the grey row has the same ID on both sides. The other eight pairs have nothing to do with each other.','Both tables have a column ID, so write the table name in front.'))

theory+=f'<h3>Joins: keep only the pairs that belong together{src("34–44")}</h3>'+why('The product is mostly useless pairs. A join keeps only the pairs that meet a condition.')
theory+=rels(match(STU,TOOK,[(1,1),(1,2),(2,3)],'Lines join equal sid values. Meena has no line.',names=('STUDENT','TOOK'),mm=74),B('STUDENT ⋈ TOOK',STU.nat(TOOK)),say(added,'Asha has two lines, so she appears in two rows.','Meena has none, so an ordinary join drops her.'))
theory+=defn('R ⋈<sub>condition</sub> S = σ<sub>condition</sub>(R × S). It combines related tuples of two relations into single tuples. The condition has the form A<sub>i</sub> θ B<sub>j</sub>, where θ is one of =, ≠, &lt;, ≤, &gt;, ≥. Several conditions are connected by AND.')
theory+=family
theory+=L('The three inner joins on the teacher’s pair of tables')+tab(('Join','Rule','Result on table1(ID, M) and table2(ID, N)'),
 ('<b>Theta join</b><br>'+added,'any comparison, here table1.ID &lt; table2.ID. The first ID is table1.ID, the second is table2.ID',rel('6 rows',A['theta'],head=('ID','M','ID','N'))),
 ('<b>Equijoin</b>','only =, here table1.ID = table2.ID. <b>Both</b> ID columns stay',rel('1 row, 4 columns',A['S43t'],head=('ID','M','ID','N'))),
 ('<b>Natural join</b><br>⋈ or *','no condition is written. Columns with the <b>same name</b> and domain (allowed values) must be equal. <b>One</b> copy stays',rel('1 row, 3 columns',A['S43'])),w=(18,44,38))
theory+=L('Teacher’s equijoin'+src('35–36')+'. The columns that must match have different names, so you must write the condition.')+rels(match(EMPD,DEPT,[(1,2),(2,3)],'D_ID = D_num',names=('Emp_Dept','Dept'),mm=88,gap=60),B(ra('Emp_Dept ⋈_{D_ID=D_num} Dept'),A['S36']),say('Department 1 (Sale) has no employee here, so it is dropped.'))
theory+=trick('“θ = any sign, equi = the equal sign, natural = no sign.”','it lists the joins from the most to the least writing.','a natural join when two tables share a column name by accident. If both have a column called Name, it also compares the names. Then write the condition yourself.')
theory+=miss('Leaving out the condition on columns with different names. D_ID and D_num do not join naturally. <b>Repair:</b> write ⋈<sub>D_ID=D_num</sub>.','Printing ID twice after a natural join. <b>Repair:</b> count the columns: 2 + 2 − 1 shared = 3.')

theory+=f'<h3>Outer joins: do not lose the unmatched rows{src("55–58")}</h3>'+why('“List <b>all</b> students with their courses.” The natural join lost Meena. An outer join keeps her and writes NULL for the missing course.')
theory+=rels(rel('STUDENT ⟕ TOOK',Rel('sid name course',[(1,'Asha','DB'),(1,'Asha','OS'),(2,'Ravi','DB'),(3,'Meena',None)]),hi=(4,)),say(added,'Same rows as the join, plus Meena. NULL means “no value here”.'))
assert len(STU.left(TOOK,'sid','sid').rows)==4
theory+=defn('An <b>outer join</b> returns the matching pairs and also the unmatched rows of the left table (⟕), the right table (⟖) or both (⟗). Missing values are filled with NULL.')
h4=('ID','M','ID','N')
theory+=L('Teacher’s tables: table1 = (1, a), (2, b), (4, c) and table2 = (2, p), (3, q), (5, r)')+rels(rel('table1 ⟕ table2',A['left'],hi=(2,3),head=h4),rel('table1 ⟖ table2',A['right'],hi=(2,3),head=h4),rel('table1 ⟗ table2',A['full'],hi=(2,3,4,5),head=h4))
theory+=p('The grey rows are the unmatched ones. Only (2, b) and (2, p) match. Left: 1 match + 2 left rows = 3. Right: 1 + 2 = 3. Full: 1 + 2 + 2 = 5.')+code('SELECT * FROM table1 LEFT OUTER JOIN table2 ON table1.ID = table2.ID;\n-- use RIGHT OUTER JOIN or FULL OUTER JOIN for the other two',A['left'],table1=T1,table2=T2)
theory+=trick('the side of the symbol with the <b>extra strokes</b> keeps all its rows. ⟕ has them on the left.','the symbol is drawn as a join that sticks out on one side.','when you swap the tables. R ⟕ S keeps R, but S ⟕ R keeps S.')
theory+=miss('Treating NULL as 0 or as an empty text. <b>Repair:</b> write NULL. It means that there is no value.','Forgetting the matched rows. <b>Repair:</b> do the inner join first, then add the unmatched rows below it.')

theory+=f'<h3>Set operations: union, intersection, difference{src("59–62")}</h3>'+why('Some questions compare two <b>lists of the same kind</b>: in either, in both, in one but not in the other.')
da,oa=Rel('sid',[(1,),(2,)]),Rel('sid',[(1,)]); assert da==TOOK.sel(lambda r:r['course']=='DB').proj('sid') and oa==TOOK.sel(lambda r:r['course']=='OS').proj('sid')
theory+=rels(B('D: took DB',da),B('O: took OS',oa),B('D ∪ O',da.union(oa)),B('D ∩ O',da.inter(oa)),B('D − O',da.diff(oa)),B('O − D',oa.diff(da)),say(added,'∩ answers “took DB and OS”: only Asha (1).','− answers “DB but not OS”: only Ravi (2).'))
theory+=defn('R and S must be <b>union compatible</b>: the same number of attributes, and matching domains column by column.<br><b>R ∪ S</b>: tuples in R, in S or in both, duplicates removed. <b>R ∩ S</b>: tuples in both. <b>R − S</b>: tuples in R but not in S.')
theory+=L('Teacher’s relations')+rels(B('R',RR),B('S',SS),B('R ∪ S',A['un']),B('R ∩ S',A['in']),B('R − S',A['r-s']),B('S − R',A['s-r']))
theory+=near('(E, 5) is in R and (E, 4) is in S. They share E, but the <b>whole tuple</b> is compared, so they are different. That is why R ∩ S does not contain E, and both rows are in R ∪ S. Check: 5 + 4 − 2 common = 7 rows.')
theory+=miss('Writing R − S = S − R. <b>Repair:</b> say it in words: “in the first, not in the second”.','Subtracting tables with different columns, such as STUDENT − TOOK. <b>Repair:</b> project the same column on both sides first: '+ra('π_{sid}(STUDENT) − π_{sid}(TOOK)')+' gives 3, Meena.')
assert STU.proj('sid').diff(TOOK.proj('sid')).rows==[(3,)]

def grid(R,req,cands,head='Candidate'):
    return '<table class="r"><tr><th>'+head+'</th>'+''.join(f'<th>{q}?</th>' for q in req)+'<th>Every one?</th></tr>'+''.join(f'<tr{" class=hi" if all((c,q) in R for q in req) else ""}><td>{c}</td>'+''.join(f'<td>{"✓" if (c,q) in R else "✗"}</td>' for q in req)+f'<td>{"Yes, keep" if all((c,q) in R for q in req) else "No, "+", ".join(str(q) for q in req if (c,q) not in R)+" is missing"}</td></tr>' for c in cands)+'</table>'
theory+=f'<h3>Division ÷: “every”{src("70–76")}</h3>'+why('“Which students took <b>every</b> core course?” A join only tells you who took <b>some</b> core course.')
theory+=rels(B('TOOK',TOOK),op('÷'),B('CORE',CORE),grid(TOOK.rows,['DB','OS'],[1,2],'sid'),say(added,'Make a grid: one row per candidate, one column per requirement.','Ravi (2) fails by exactly one pair, (2, OS).'))
theory+=defn('Let R have the attributes X ∪ Y and let S have the attributes Y, with S not empty. <b>R ÷ S</b> is a relation on X. It contains the tuple x if and only if (x, y) is in R for <b>every</b> y in S.')
theory+=p('<b>Input:</b> a dividend with pairs (who, what) and a divisor with only (what). <b>Output:</b> only (who). Extra pairs do no harm.')
theory+=fix('slides 71 and 72 (also the notes of 74 to 76)','the output has “all the attributes common with B”.','the example divides A(sno, pno) by B(pno). The common attribute is pno, but the result printed on the slide is s1, s4, which is sno.','the output keeps the attributes of A that are <b>not</b> in B. The word “removed” is missing.')
theory+=L('Teacher’s example'+src('71–73'))+rels(B('A',DA),B('B<sub>1</sub>',DB1),grid(DA.rows,['p2','p4'],['s1','s2','s3','s4'],'sno'),B('A ÷ B<sub>1</sub>',A['d1']))+p('With B<sub>2</sub> = {p1, p2, p4}, supplier s4 also fails, because (s4, p1) is missing. So A ÷ B<sub>2</sub> = {s1}. <b>More requirements, fewer survivors.</b>')
m5=five(TOOK,CORE,'sid'); assert m5[2].rows==[(2,'OS')] and m5[4].rows==[(1,)]
theory+=L('Division built from π, × and −'+src('76')+'. The idea: find who misses something, then remove them.')+tab(('Step','Meaning','For TOOK ÷ CORE'),
 (ra('T1 ← π_{sid}(TOOK)'),'all candidates','{1, 2}'),(ra('T2 ← T1 × CORE'),'all pairs that <b>should</b> exist','(1, DB), (1, OS), (2, DB), (2, OS)'),(ra('T3 ← T2 − TOOK'),'pairs that are <b>missing</b>','(2, OS)'),(ra('T4 ← π_{sid}(T3)'),'candidates who miss something','{2}'),(ra('T ← T1 − T4'),'candidates who miss nothing','{1}, Asha'),w=(28,38,34))
theory+=trick('“<b>Every</b> means no requirement is missing.”','T3 is the list of missing pairs. If a person has no pair in T3, the person has everything.','people who have no pair at all. Meena is not in TOOK, so she is never a candidate.')
theory+=miss('Leaving an extra column in the dividend. (cid, branch_id, acct_no) ÷ (branch_id) asks for one account number that covers every branch. <b>Repair:</b> project (who, what) before you divide.','Using a join for “every”. <b>Repair:</b> build the grid and look for a ✗.')

theory+=f'<h3>Query trees{src("82")}</h3>'+why('A long expression is hard to read, and the system must estimate the work of each step.')+rels(minitree,say('A <b>query tree</b> is an internal data structure that represents a query.','<b>Leaf nodes</b> are base relations. <b>Inner nodes</b> are operations such as σ, π and ⋈.','It shows the intermediate results and is used to estimate and optimize the work. <b>Algebraic query optimization</b> rewrites it into an equivalent tree.','<b>To draw one:</b> put the tables at the bottom, the σ of each table just above it, then the joins, and the final π at the top.'))
theory+=p('The Surat tree from the slides is solved step by step in U2-S083.')

theory+=f'<h3>Generalized projection{src("86–89")}</h3>'+why('Ordinary π can only copy columns. Reports need calculated columns.')
theory+=defn('π<sub>F1, F2, …, Fn</sub>(E), where E is any relational algebra expression and each F is an arithmetic expression made of constants and attributes of E.')
theory+=p('<b>Tiny case.</b> Avinash has a limit of 2000 and has used 500. That leaves 2000 − 500 = 1500 to spend. Written for all customers: '+ra('π_{CustomerName, Limit − CreditBalance}(credit-info)')+'. Combine it with ρ to name the new column.')

theory+=f'<h3>Aggregate functions and grouping ℱ{src("90–92")}</h3>'+why('“How many courses has each student taken?” needs one number from many rows.')
theory+=rels(B('TOOK',TOOK),op(ra('_{sid}ℱ_{COUNT course}')+' →'),B('Result',A['mini']),say(added,'<b>Step 1:</b> put rows with the same sid together: {DB, OS} for 1, {DB} for 2.','<b>Step 2:</b> count inside each group.'))
theory+=defn('<sub>grouping attributes</sub> ℱ <sub>function list</sub>(R) divides the tuples of R into groups with equal grouping attributes and applies each function to every group. Without grouping attributes, the whole relation is one group. Functions: SUM, AVERAGE (AVG), COUNT, MAX, MIN.')
theory+=L('Teacher’s Student table (slides 90 to 92 write “arvind” in the last row)')+rels(B('Student',STUDENT3,key='usn'),B(ra('ℱ_{MAX marks}(Student)'),Rel('MAX_marks',[(100,)])),B(ra('ℱ_{COUNT usn, AVERAGE marks}(Student)'),A['agg']),B(ra('_{dep_num}ℱ_{COUNT usn, AVERAGE marks}(Student)'),A['grp']))
theory+=p('Whole table: (100 + 80 + 45 + 60 + 90) / 5 = 375 / 5 = 75. Department 10: (100 + 80 + 45 + 60) / 4 = 285 / 4 = 71.25. Department 20: 90 / 1 = 90.')+code('SELECT dep_num, COUNT(usn), AVG(marks)\nFROM Student\nGROUP BY dep_num;',A['grp'],Student=STUDENT3)
assert sum(r[3] for r in STUDENT2.rows)/5==77 and sum(r[0] for r in STUDENT2.proj('marks').rows)/4==71.25
theory+=miss('Projecting the marks before averaging. If two students both have 100, π<sub>marks</sub> keeps one 100 and the average is wrong. With marks 100, 80, 45, 60, 100 the average is 77, but after π<sub>marks</sub> it becomes 71.25. <b>Repair:</b> apply ℱ directly to the table.','Printing usn beside a department total. <b>Repair:</b> the result has only the grouping columns and the computed columns.')

theory+=f'<h3>Recursive closure{src("104–106")}</h3>'+why('“Find everyone who works under Borg, at <b>any</b> level.” Each join goes down only one level, and you do not know how many levels there are.')+borgfig
theory+=p('Level 1 needs one join. Level 2 needs another join on the result of level 1. Their union gives levels 1 and 2. For <b>all</b> levels you would have to repeat the join until no new person appears.')
theory+=defn('<b>Recursive closure</b> applies an operation again and again to a relationship between tuples of the same type, such as employee and supervisor. The basic relational algebra cannot express it for an unknown number of levels, because it has no loop.')
theory+=p('The full trace is question U2-S106. <b>Do not confuse</b> it with the closure property, which only says that every result is again a relation.')

theory+=f'<h3>How to write any query <span class="src">(added)</span></h3>'+why('You know the operators, but where do you start? Follow the chart.')+writer
theory+=tab(('Words in the question','What they mean','Tool'),
 ('“in dept 10 <b>and</b> marks above 60”','one row is tested twice','σ with AND'),('“works on 75 <b>and</b> 81”','two rows of one person','∩ of two ID lists'),('“red <b>or</b> blue”','either is enough','σ with OR, or ∪'),('“does <b>not</b> work on 68”','everybody, minus some','−'),('“<b>all</b>”, “<b>every</b>”','nothing may be missing','÷'),('“<b>at least one</b>”','a matching row exists','join, then π'),('“<b>each</b>”, “total”, “average”','one number per group','ℱ'),('“list all, <b>even if</b> …”','keep unmatched rows','outer join'),w=(40,36,24))
theory+=box('<b>Which attributes must survive?</b> Before every π, look at the steps still to come. Keep the columns that a later σ, join or − will use. A join column that is projected away too early is the most common reason for an invalid answer.')

# ================= points and reference =================
points='<h2 style="margin-top:7mm">Points to remember</h2>'+ul(
 '<b>σ rows, π columns, ρ names.</b> None of them changes the original table.',
 '<b>Every result is a relation.</b> So operations can be put inside each other, read from the inside out.',
 '<b>A relation is a set.</b> π removes duplicates. In SQL you must write DISTINCT.',
 '<b>σ tests one row at a time.</b> “Works on 75 and 81” needs two rows, so use ∩.',
 '<b>A join is × followed by σ.</b> Equijoin keeps both columns, natural join keeps one.',
 '<b>Outer join = inner join + unmatched rows with NULL.</b> The extra strokes show the side that is kept.',
 '<b>∪, ∩ and − need union compatible tables</b> and compare whole tuples. R − S and S − R differ.',
 '<b>“Not” starts from everybody.</b> All − unwanted. A σ with ≠ is wrong: one other row would keep the person.',
 '<b>“Every” is ÷.</b> Dividend (who, what), divisor (what), result (who).',
 '<b>“After 3 pm” is &gt;.</b> “From 3 pm” is ≥. Test the exact boundary value.',
 '<b>Aggregate before you remove duplicates.</b> ℱ prints only grouping columns and computed columns.',
 '<b>π last.</b> Before each π, check which columns later steps still need.')
points+='<h3>Redraw these from memory <span class="src">(added)</span></h3>'+tab(('Picture','Start with','Then'),
 ('RDBMS architecture','SQL query on the left','three arrows right: RA plan, optimized RA plan, execution'),
 ('Join family','the word Join at the top','two branches. Inner: theta, equi, natural. Outer: left, right, full'),
 ('Division grid','candidates down, requirements across','tick each pair that exists. Any ✗ removes the row'),
 ('Query tree','base tables at the bottom','σ above its table, then the joins, then π at the top. Lines go upwards'),
 ('Borg hierarchy','Borg at the top','two managers below Borg (level 1), then 3 and 2 people below them (level 2)'),w=(24,32,44))
ref='<h2 class="new">Reference sheet</h2>'+p('R and S are relations. θ is one of =, ≠, &lt;, ≤, &gt;, ≥. Slide 81 shows the textbook’s table of operations. Slide 107 groups them into <b>unary</b> (one input: σ, π, ρ) and <b>binary</b> (two inputs, such as × and ∪).')+tab(('Operation','Input it needs','Output','SQL'),
 ('<b>Selection</b> '+ra('σ_{cond}(R)'),'one relation, a condition','rows that pass, all columns','WHERE'),
 ('<b>Projection</b> '+ra('π_{list}(R)'),'one relation, a list of its attributes','those columns, duplicates removed','SELECT DISTINCT list'),
 ('<b>Rename</b> '+ra('ρ_{S(B1,…,Bn)}(R)'),'one new name for each attribute','same rows, new names','AS'),
 ('<b>Product</b> R × S','any two relations','m × n rows, all columns','FROM R, S or CROSS JOIN'),
 ('<b>Theta join</b> '+ra('R ⋈_{A θ B} S'),'attributes with the same domain','pairs that meet the condition','JOIN … ON'),
 ('<b>Equijoin</b> '+ra('R ⋈_{A = B} S'),'θ is only =','matching pairs, both columns stay','JOIN … ON A = B'),
 ('<b>Natural join</b> R ⋈ S or R * S','at least one attribute with the same name and domain','matching pairs, common column once','NATURAL JOIN'),
 ('<b>Outer joins</b> ⟕ ⟖ ⟗','as for a join','matches + unmatched rows of the left, right or both, with NULL','LEFT / RIGHT / FULL OUTER JOIN'),
 ('<b>Union</b> R ∪ S','union compatible','in R, in S or in both','UNION'),
 ('<b>Intersection</b> R ∩ S','union compatible','in both','INTERSECT'),
 ('<b>Difference</b> R − S','union compatible','in R, not in S','EXCEPT'),
 ('<b>Division</b> R(X, Y) ÷ S(Y)','every attribute of S is in R, S not empty','X values paired with every row of S','two nested NOT EXISTS'),
 ('<b>Generalized projection</b> '+ra('π_{F1,…,Fn}(E)'),'arithmetic on attributes and constants','calculated columns','SELECT A − B'),
 ('<b>Aggregate</b> '+ra('_{G}ℱ_{f A}(R)'),'grouping list G (may be empty), functions','one row per group','GROUP BY'),
 ('<b>Assignment</b> T ← expression','any expression','a named result','(none needed)'),w=(28,26,27,19))
ref+=box('<b>Useful equalities.</b><br>'+ra('R ⋈_{c} S = σ_{c}(R × S)')+'<br>'+ra('σ_{c1 AND c2}(R) = σ_{c1}(σ_{c2}(R)) = σ_{c1}(R) ∩ σ_{c2}(R)')+'<br>'+ra('R ÷ S = π_{X}(R) − π_{X}((π_{X}(R) × S) − R)')+', with the columns in the same order')
g1,g2=STUDENT.sel(lambda r:r['marks']>60),STUDENT.sel(lambda r:r['dep_num']==10); assert STUDENT.sel(lambda r:r['marks']>60 and r['dep_num']==10)==g1.sel(lambda r:r['dep_num']==10)==g1.inter(g2)
slips=tab(('Slide','Printed','Read it as'),
 ('4','Edgar Teds Codd','Edgar “Ted” Codd (slide 5 has it right)'),('11, 16–18','∏ phi','pi'),('13, 23','the last student has marks 90, then 100','two versions of the table. Each question here uses the values printed with it'),('49, 48–52','SAIL_ID, SAL_Name','Sal_ID, SalName, as in the table'),('54','ii. colours of the boat …','part iii of slide 45'),('56–57','P in the result','p, as in table2'),('63–66','ASSIGED_TO','ASSIGNED_TO'),('68','i. … do not work on 68','part ii of slide 63'),('88','the π sign is missing in the expression','π before the attribute list'),('106','SNN1, SNN2, NSS','SSN1, SSN2, SSN'),w=(14,42,44))
ref+='<h3>Small slips on the slides</h3>'+p('Only spelling and labels. Mistakes that change an answer have their own dashed boxes in the text: slides 11, 12, 16 to 18, 28, 31, 66 to 68, 71, 72, 79, 80, 89, 97, 98 and 103.')+slips+p('<b>Further reading</b> (slide 108): Elmasri and Navathe, chapter 6, section 6.5, example queries in relational algebra. The teacher recommends it. It is not a source of these notes.')

# ================= solved questions =================
def stp(e,reason,*t): return '<div class="rels step"><div class="say">'+exp(e)+p(reason)+'</div>'+''.join(t)+'</div>'
out=lambda R,n='Result':rel(n,R)
bank='<h2 class="new">Solved slide questions and homework</h2>'+p('Every question of the deck is here, in slide order, with its full data. The slides give no marks. The grey box is for understanding. The part under “Exam answer” is what you write.','<b>★</b> marks nine questions for fast revision. Each one needs a different method: duplicates, boundary values, natural join, a chain of three tables, “both”, “not”, “every”, a query tree, and subtracting pairs.')
Dst=rels(rel('Student',STUDENT,key='usn'))
bank+='<h3>Selection and projection (U2-S019 to U2-S027)</h3>'
bank+=ask('U2-S019','19–20','Student is given. Represent this query in relational algebra: SELECT DISTINCT name, marks FROM Student WHERE marks &gt; 60;'+Dst,
 'translating SQL into σ and π in the right order.','WHERE chooses rows, so it becomes σ. The list after SELECT chooses columns, so it becomes π. Rows first, columns last.',
 stp('temp ← σ_{marks>60}(Student)','WHERE marks &gt; 60. Kept: 100, 80 and 90. Rejected: Chandan (45) and Dinesh (60). 60 is not more than 60.',rel('temp',A['S13']))+stp('result ← π_{name, marks}(temp)','SELECT DISTINCT name, marks.',out(A['S19']))+p('In one expression:')+exp('π_{name, marks}(σ_{marks>60}(Student))'),
 '3 rows: (Avinash, 100), (Balaji, 80), (Avinash, 90).','writing σ for the word SELECT. In SQL, WHERE is the selection.')
bank+=ask('U2-S021','21–22','For the query SELECT DISTINCT name, marks FROM Student WHERE marks &gt; 60, are these two expressions logically equivalent?'+beside('(1) π_{name, marks}(σ_{marks>60}(Student))','(2) σ_{marks>60}(π_{name, marks}(Student))',t=[rel('Student',STUDENT,key='usn')]),
 'when σ and π may change places.','Look at the inner step of (2). Does it keep the attribute that the outer condition needs? The condition uses marks, and π keeps marks.',
 rels(rel('(1) after σ',A['S13']),op('π →'),rel('(1) result',A['S19']))+rels(rel('(2) after π',STUDENT.proj('name marks'),out=(3,4)),op('σ →'),rel('(2) result',A['S21']))+p('Both give the same three rows. This holds for any data, because marks is still available in (2) and each row is tested with the same value.'),
 fin('Yes, they are equivalent')+' because the projection keeps marks.','saying “the order never matters”. With '+ra('σ_{marks>60}(π_{name}(Student))')+' the attribute marks is gone and the expression is invalid.')
bank+=ask('U2-S023','23–24','What is the output of the relational algebra query for SELECT DISTINCT name, marks FROM Student WHERE marks &gt; 60?'+beside('π_{name, marks}(σ_{marks>60}(Student))',t=[rel('Student (as printed on this slide)',STUDENT2,key='usn')]),
 'duplicate removal after projection.','Two students are called Avinash, and here both have 100. After usn is dropped, nothing separates them.',
 stp('σ_{marks>60}(Student)','Three rows pass: 100, 80 and 100.',rel('after σ',STUDENT2.sel(lambda r:r['marks']>60)))+rels(rel('name and marks only',Rel('row name marks',[(1,'Avinash',100),(2,'Balaji',80),(3,'Avinash',100)]),out=(3,)),op('remove duplicate →'),out(A['S23'])),
 '2 rows: (Avinash, 100) and (Balaji, 80).','printing three rows. A relation is a set, so (Avinash, 100) appears once. In SQL without DISTINCT you would get three.',star=1)
bank+=ask('U2-S025','25–26','What is the output of the query for SELECT DISTINCT usn, name, marks FROM Student WHERE marks &gt; 60?'+beside('π_{usn, name, marks}(σ_{marks>60}(Student))',t=[rel('Student (as printed on this slide)',STUDENT2,key='usn')]),
 'what changes when a key is among the projected columns.','usn is the key, so no two rows agree on it. Rows that contain the key can never be duplicates.',
 stp('π_{usn, name, marks}(σ_{marks>60}(Student))','The same three rows pass σ. They differ in usn, so all three stay.',out(A['S25'])),
 '3 rows: CS001 Avinash 100, CS002 Balaji 80, IS001 Avinash 100.','removing the second Avinash as in U2-S023. Compare whole rows, not names.')
bank+=ask('U2-S027','27–28','Schedule(Theater, MovieTitle, Time). Time is stored in 24-hour format, for example 6:00 pm as 18:00. Write in relational algebra and in SQL: list the theater name and time where we can watch the movie “FindingNemo” after 3 pm.'+rels(rel('Schedule, added tuples (the slide gives only the schema)',SCHED)),
 'turning words into an exact comparison.','Two conditions on one row, so one σ with AND. 3 pm is 15:00. “After” does not include 15:00 itself, so use &gt;.',
 stp('σ_{MovieTitle=‘FindingNemo’ AND Time>‘15:00’}(Schedule)','Kept: PVR 18:00. Rejected: PVR 15:00 (not after 3 pm), Inox 12:00 (too early), Inox 18:00 (another movie).',rel('after σ',SCHED.sel(lambda r:r['MovieTitle']=='FindingNemo' and r['Time']>'15:00')))+stp('π_{Theater, Time}(σ_{MovieTitle=‘FindingNemo’ AND Time>‘15:00’}(Schedule))','Keep only what is asked for.',out(A['S27']))+code("SELECT DISTINCT Theater, Time\nFROM Schedule\nWHERE MovieTitle = 'FindingNemo' AND Time > '15:00';",A['S27'],Schedule=SCHED)
 +fix('slide 28','Time ≥ 15 in both answers.','a show at exactly 15:00 passes ≥ 15:00 (2 rows here) but is not <i>after</i> 3 pm.','use &gt;. If the question said “from 3 pm” or “3 pm or later”, ≥ would be right. Slide 27 also says the time is stored as 18 and slide 28 says 18:00. With plain numbers, write Time &gt; 15.'),
 'Theater and Time of FindingNemo shows with Time &gt; 15:00. With the added tuples: (PVR, 18:00).','using ≥ for “after”. Test the boundary value 15:00 in your head.',star=1)
bank+='<h3>Joins (U2-S039 to U2-S045)</h3>'
pairs9='<table class="r"><caption>temp: all 9 pairs (num with ID)</caption><tr><th></th>'+''.join(f'<th>({i}, {n})</th>' for i,n in T2.rows)+'</tr>'+''.join(f'<tr><th>({a}, {m})</th>'+''.join(f'<td>{"<b>" if a==i else ""}{a} {"=" if a==i else "≠"} {i}{", keep</b>" if a==i else ""}</td>' for i,n in T2.rows)+'</tr>' for a,m in T1.rows)+'</table>'
bank+=ask('U2-S039','39–40','What is the equivalent relational algebra expression for this SQL query?'+rels('<div class="say">'+code('SELECT * FROM table1, table2\nWHERE num = id;',A['S39'],table1=T1n,table2=T2)+'</div>',rel('table1',T1n),rel('table2',T2)),
 'recognising a join written with a comma and WHERE.','Two tables after FROM mean a product. The WHERE compares a column of one table with a column of the other using =. Together that is an equijoin.',
 stp('result ← table1 ⋈_{num=ID} table2','Only (2, b) and (2, p) have equal values. The names num and ID differ, so both columns stay.',out(A['S39'])),
 ra('table1 ⋈_{num=ID} table2')+', result (2, b, 2, p).','writing a natural join. num and ID are different names, so ⋈ without a condition has nothing to match.')
bank+=ask('U2-S041','41','Are these logically equivalent?'+beside('(1) result ← table1 ⋈_{num=ID} table2','(2) temp ← table1 × table2','     result ← σ_{num=ID}(temp)',t=[rel('table1',T1n),rel('table2',T2)]),
 'the definition of a join.','Remember that a join is a product followed by a selection with the same condition.',
 rels(pairs9,op('σ num=ID →'),out(A['S41']))+p('(1) keeps the pairs with num = ID. (2) builds all 9 pairs and then keeps the pairs with num = ID. That is the definition of the join, so they agree for all data.'),
 fin('Yes, they are equivalent')+' Both give (2, b, 2, p).','judging only by the number of steps. Equivalent means the same result for every possible data.')
bank+=ask('U2-S043','42–44','table1(ID, M) and table2(ID, N) are given. Are these logically equivalent?'+beside('(1) result ← table1 ⋈ table2 (also written table1 * table2)','(2) temp1 ← table1 × table2','     temp2 ← σ_{table1.ID=table2.ID}(temp1)','     result ← π_{table1.ID, M, N}(temp2)',t=[rel('table1',T1),rel('table2',T2)]),
 'the three steps hidden in a natural join.','A natural join does three things: pair the rows, keep pairs with equal common columns, and drop the second copy of the common column.',
 rels(rel('temp1',A['X'],hi=(4,),head=('ID','M','ID','N')),op('σ →'),rel('temp2',A['S43t'],head=('ID','M','ID','N')),op('π →'),out(A['S43']),say('(1) does the same three things in one symbol. Because the steps are the same, the results agree for all data.')),
 fin('Yes, they are equivalent')+' Both give (2, b, p), with ID once.','stopping after σ. Then ID appears twice, which is an equijoin.',star=1)
D45='SAILORS(Sal_ID, SalName, Rating, Age), RESERVES(Sal_ID, Boat_ID, Rdate) and BOATS(Boat_ID, BoatName, Color) are given. Write a relational algebra expression for: '
T45=rels(rel('SAILORS',SAIL,key='Sal_ID'),rel('RESERVES',RES),rel('BOATS',BOATS,key='Boat_ID'))
bank+=ask('U2-S045(i)','45–52',D45+'<b>find the names of all sailors who have reserved the boat with ID 2.</b>'+T45,
 'following a chain of tables from the condition to the answer.','The condition (boat 2) is in RESERVES. The answer (SalName) is in SAILORS. They share Sal_ID, so carry Sal_ID across.',
 stp('temp1 ← σ_{Boat_ID=2}(RESERVES)','Kept: sailors 102 and 103. Rejected: 101, who reserved boat 1.',rel('temp1',A['i1']))+stp('temp2 ← π_{Sal_ID}(temp1)','Only the ID is needed for the join.',rel('temp2',A['i2']))+stp('temp3 ← SAILORS ⋈_{SAILORS.Sal_ID=temp2.Sal_ID} temp2','Look up the two IDs in SAILORS (an equijoin holds Sal_ID twice, it is printed once here).',rel('temp3',A['i3']))+stp('result ← π_{SalName}(temp3)','The question asks for names only.',out(A['i']))+code('SELECT DISTINCT SalName\nFROM SAILORS NATURAL JOIN\n     (SELECT Sal_ID FROM RESERVES WHERE Boat_ID = 2) AS T;',A['i'],SAILORS=SAIL,RESERVES=RES),
 'Balaji and Dinesh.','projecting SalName before the join. RESERVES has no names, so you need Sal_ID to reach them.')
bank+=ask('U2-S045(ii)','45, 46, 53',D45+'<b>find the names of sailors who have reserved a RED boat.</b>'+T45,
 'a chain through all three tables.','“Red” is only in BOATS and the name only in SAILORS. RESERVES is the bridge: Color → Boat_ID → Sal_ID → SalName.',
 stp('temp1 ← π_{Boat_ID}(σ_{Color=‘Red’}(BOATS))','Kept: Ganga, boat 2. Rejected: Kaveri, which is Blue.',rel('temp1',A['ii1']))+stp('temp2 ← π_{Sal_ID}(RESERVES ⋈ temp1)','Who reserved boat 2? Sailor 101 reserved boat 1, so no match.',rel('temp2',A['ii2']))+stp('result ← π_{SalName}(SAILORS ⋈ temp2)','Look up the names.',out(A['ii']))+code("SELECT DISTINCT SalName\nFROM SAILORS NATURAL JOIN RESERVES NATURAL JOIN BOATS\nWHERE Color = 'Red';",A['ii'],SAILORS=SAIL,RESERVES=RES,BOATS=BOATS),
 'Balaji and Dinesh.','joining SAILORS directly with BOATS. They have no common column. RESERVES must stand between them.',star=1)
bank+=ask('U2-S045(iii)','45, 46, 54',D45+'<b>find the colors of the boats reserved by Avinash.</b>'+T45,
 'the same chain in the other direction.','Now the condition is in SAILORS and the answer in BOATS: SalName → Sal_ID → Boat_ID → Color.',
 stp('temp1 ← π_{Sal_ID}(σ_{SalName=‘Avinash’}(SAILORS))','Kept: 101. Rejected: Balaji and Dinesh.',rel('temp1',A['iii1']))+stp('temp2 ← π_{Boat_ID}(RESERVES ⋈ temp1)','101 reserved boat 1.',rel('temp2',A['iii2']))+stp('result ← π_{Color}(BOATS ⋈ temp2)','Boat 1 is Blue.',out(A['iii'])),
 'Blue.','writing σ<sub>Color</sub>. The color is what you print, so it belongs in π.')
bank+='<h3>Set operations (U2-S063 and the homework U2-S109)</h3>'
D63='STUDENT(StudNum, StudName), PROJECT(ProjNum, ProjArea) and ASSIGNED_TO(StudNum, ProjNum) are given. '
T63=rels(rel('STUDENT',STD,key='StudNum'),rel('PROJECT',PROJ,key='ProjNum'),rel('ASSIGNED_TO',ASG,key='StudNum ProjNum'))
fx=lambda t:'The final π is added here. '+t
bank+=ask('U2-S063(i)','63–66',D63+'<b>Obtain the student number and name of all students who work on both projects 75 and 81.</b>'+T63,
 '“both”, which means two different rows of one student.','No single row can have ProjNum 75 and 81 together. Find the 75 people, find the 81 people, and take the people in both lists.',
 stp('temp1 ← σ_{ProjNum=75}(ASSIGNED_TO)','Rows (556, 75) and (557, 75).')+stp('temp2 ← π_{StudNum}(temp1)','People on 75.',rel('temp2',A['p75']))+stp('temp3 ← σ_{ProjNum=81}(ASSIGNED_TO)','Row (556, 81).')+stp('temp4 ← π_{StudNum}(temp3)','People on 81.',rel('temp4',A['p81']))+stp('temp5 ← temp2 ∩ temp4','556 is in both. 557 is rejected: the pair (557, 81) is missing.',rel('temp5',A['both']))+stp('result ← π_{StudNum, StudName}(STUDENT ⋈ temp5)','Look up the name.',out(A['S63i'])),
 '556, Chandan.','writing σ<sub>ProjNum=75 AND ProjNum=81</sub>. It returns nothing. Also project StudNum <b>before</b> ∩. If ProjNum is still there, (556, 75) and (556, 81) are different tuples and ∩ is empty.',star=1)
assert not ASG.sel(lambda r:r['ProjNum']==75).inter(ASG.sel(lambda r:r['ProjNum']==81)).rows
bank+=ask('U2-S063(ii)','63, 64, 67, 68',D63+'<b>Obtain the student number and name of all students who do not work on project 68.</b>'+T63,
 '“not”, including people who have no row at all.','You cannot select an absence. Start with all students and remove the ones who do work on 68.',
 stp('temp1 ← σ_{ProjNum=68}(ASSIGNED_TO)','Row (555, 68).')+stp('temp2 ← π_{StudNum}(temp1)','The people to remove.',rel('temp2',A['p68']))+stp('temp3 ← π_{StudNum}(STUDENT)','Everybody: 554, 555, 556, 557, 558.')+stp('temp4 ← temp3 − temp2','555 is rejected. 558 is kept although 558 has no project.',rel('temp4',A['not68']))+stp('result ← π_{StudNum, StudName}(STUDENT ⋈ temp4)','Look up the names.',out(A['S63ii']))
 +near(ra('π_{StudNum}(σ_{ProjNum≠68}(ASSIGNED_TO))')+' gives only 554, 556 and 557. Harish (558) is lost because 558 has no row in ASSIGNED_TO.')
 +fix('slides 66 to 68','result ← STUDENT ⋈<sub>STUDENT.StudNum=temp.StudNum</sub> (temp), and the printed result shows Avinash without a number.','a join with a written condition keeps StudNum twice, but the question asks for number and name.','add π<sub>StudNum, StudName</sub> at the end. The first result row is <b>554</b> Avinash.'),
 '554 Avinash, 556 Chandan, 557 Dinesh, 558 Harish.','using σ<sub>≠</sub>. A student with projects 68 <i>and</i> 75 would pass through the row with 75 and be listed wrongly.',star=1)
bank+=ask('U2-S063(iii)','63, 64, 69, homework',D63+'<b>Obtain the student number and name of all students who work on a project with the area “Database”.</b>'+T63,
 'a chain of three tables, like the red boat question.','The area is in PROJECT, the name in STUDENT, and ASSIGNED_TO is the bridge.',
 stp('temp1 ← π_{ProjNum}(σ_{ProjArea=‘Database’}(PROJECT))','Kept: 68, 75, 81. Rejected: 56 (Java).',rel('temp1',A['dbp']))+stp('temp2 ← π_{StudNum}(ASSIGNED_TO ⋈ temp1)','556 has two Database projects but appears once. 554 is rejected: only project 56.',rel('temp2',A['dbs']))+stp('result ← π_{StudNum, StudName}(STUDENT ⋈ temp2)','Look up the names.',out(A['S63iii'])),
 '555 Balaji, 556 Chandan, 557 Dinesh.','using ÷. The question says “a project” with this area, so one is enough. ÷ would ask for <b>every</b> Database project.')
bank+=ask('U2-S109(iv)','109, after the closing slide',D63+'<b>Obtain the student number and name of all students, other than the student with number 554, who work on at least one project.</b>'+T63,
 '“at least one” and “other than” in one question.','A student works on at least one project if the number appears in ASSIGNED_TO. Then exclude 554 with a condition.',
 stp('temp1 ← π_{StudNum}(ASSIGNED_TO)','Everyone with a project: 554, 555, 556, 557. Harish (558) has none.',rel('temp1',A['atleast']))+stp('temp2 ← σ_{StudNum≠554}(temp1)','554 is rejected.',rel('temp2',A['but554']))+stp('result ← π_{StudNum, StudName}(STUDENT ⋈ temp2)','Look up the names.',out(A['S109'])),
 '555 Balaji, 556 Chandan, 557 Dinesh.','thinking that ≠ is always wrong after U2-S063(ii). Here it tests the student’s <b>own number</b>, which is in the same row, so σ is correct.')
bank+='<h3>Division (U2-S070 to U2-S077)</h3>'
RP=RES.proj('Sal_ID Boat_ID'); RP2=Rel(RP.head,RP.rows+[(101,2)]); assert RP2.div(BOATS.proj('Boat_ID')).rows==[(101,)]
bank+=ask('U2-S070','70','Find the sailors who have reserved ALL boats. (The slide gives this as a phrase. The tables are those of slide 46.)'+T45,
 'recognising ÷ from the word ALL.','Who? Sal_ID. What must be complete? The list of all Boat_ID values. Dividend (who, what), divisor (what).',
 stp('pairs ← π_{Sal_ID, Boat_ID}(RESERVES)','Drop Rdate first, or the division would ask for one date that covers every boat.',rel('pairs',RP))+stp('all ← π_{Boat_ID}(BOATS)','The requirements: boats 1 and 2.',rel('all',BOATS.proj('Boat_ID')))+rels(grid(RP.rows,[1,2],[101,102,103],'Sal_ID'))+exp('result ← π_{SalName}(SAILORS ⋈ (pairs ÷ all))'),
 'No sailor. On the slide’s data the result is an empty relation.','thinking an empty result is a mistake. If 101 also reserved boat 2 (added check), the result would be Avinash.')
T74=rels(rel('Completed',COMP),rel('DBProject',DBP))
bank+=ask('U2-S074','74–75','What is the output of Completed ÷ DBProject?'+T74,
 'tracing a division by hand.','Take each student in turn and ask: is there a row with Database1 <b>and</b> a row with Database2? Compiler1 is not in the divisor, so ignore it.',
 rels(grid(COMP.rows,['Database1','Database2'],['Feroz','Eshwar','Sara'],'Student'),out(A['S74']))+p('Feroz is kept: both tasks are there, and Compiler1 does no harm. Eshwar is rejected because (Eshwar, Database2) is missing.'),
 'Feroz and Sara. They completed every task in DBProject.','rejecting Feroz for having an extra task. Extra pairs do not matter, only missing pairs do.')
a,b,c_,d,e=A['S76']
bank+=ask('U2-S076','76','Are the following two relational algebra expressions logically equivalent?'+beside('(1) T ← Completed ÷ DBProject','(2) T1 ← π_{Student}(Completed)','     T2 ← T1 × DBProject','     T3 ← T2 − Completed','     T4 ← π_{Student}(T3)','     T ← T1 − T4',t=[rel('Completed',COMP2),rel('DBProject',DBP2)]),
 'the construction of ÷ from π, × and −.','Read each line in words: all students, all pairs that should exist, the missing pairs, the students who miss something, the students who miss nothing.',
 rels(rel('T1',a),rel('T2',b),rel('T3',c_),rel('T4',d),rel('T',e))+p('T2 − Completed leaves (E, D2), the one pair that should exist but does not. So E is removed.','<b>Why it holds for all data:</b> a student is in T4 exactly when at least one required pair is missing. So T1 − T4 contains exactly the students with no missing pair, which is the definition of ÷.'),
 fin('Yes, they are equivalent')+' Both give F.','subtracting T4 from T3 or from Completed. The last step starts again from T1, the list of all students.')
T77=rels(rel('Account',ACC),rel('Branch',BR,key='branch_id'),rel('Customer',CUST,key='cid'))
bank+=ask('U2-S077','77–80','Write a relational algebra expression: find all bank customers who have an account in all branches of Bommasandra.'+T77,
 'building the dividend and the divisor of a division yourself.','“All branches of Bommasandra” is the requirement list, so it is the divisor. The dividend must be pairs (customer, branch).',
 stp('BommB ← π_{branch_id}(σ_{branch_city=‘Bommasandra’}(Branch))','The required branches: 53 and 59.',rel('BommB',A['BommB']))+stp('CB ← π_{c_name, branch_id}(Customer * Account)','Every customer with every branch where that customer has an account. * is the natural join on cid.',rel('CB',A['CB']))+stp('RESULT ← CB ÷ BommB','Keep the customers who are paired with 53 and 59.',out(A['S77'],'RESULT'))+rels(grid(A['CB'].rows,[53,59],['Harish','Triveni','Eshwar'],'c_name'))+p('Harish also has an account in branch 52. It is not required, so it does not matter.')
 +fix('slides 79 and 80','CB is built with c_name, so the division works on names.','suppose a second customer is also called Triveni and has an account in branch 53 only. By name, “Triveni” now has 53 and 59 and is listed, although neither person has both.','divide on the key and look up the name last: '+ra('π_{c_name}(Customer * (π_{cid, branch_id}(Account) ÷ BommB))')+'. On the slide’s data both ways give Harish.'),
 'Harish. Triveni lacks branch 53. Eshwar lacks branch 59.','leaving acct_no or balance in the dividend. Then nobody qualifies, because each account belongs to one branch.',star=1)
assert not ACC.proj('cid acct_no branch_id').div(A['BommB']).rows
bank+='<h3>Query tree (U2-S083)</h3>'
surat=flow({'p':(176,16,268,'π Pnumber, Dnum, Lname, Address, Bdate','end'),'j2':(176,86,170,'(3) ⋈ Mgr_ssn = Ssn',''),'j1':(104,156,170,'(2) ⋈ Dnum = Dnumber',''),'s':(58,226,112,'(1) σ Plocation = ‘Surat’'.replace('σ ','σ|').replace('‘Surat’','‘Surat’'),''),'P':(58,290,90,'PROJECT','q'),'D':(196,226,100,'DEPARTMENT','q'),'E':(268,156,90,'EMPLOYEE','q'),
 'xp':(466,16,196,'5 columns:|Pnumber, Dnum, Lname, Address, Bdate','t'),'x2':(466,86,196,'after (3): the columns below +|all columns of EMPLOYEE','t'),'x1':(466,156,196,'after (2): Pname, Pnumber, Plocation, Dnum,|Dname, Dnumber, Mgr_ssn, Mgr_start_date','t'),'xs':(466,226,196,'after (1): Pname, Pnumber,|Plocation, Dnum','t')},
 [('P','s',''),('s','j1',''),('D','j1',''),('j1','j2',''),('E','j2',''),('j2','p','')],584,306,'The Surat query tree (slides 84 and 85, redrawn). The schema on the right shows which columns exist after each step.')
bank+=ask('U2-S083','83–85','For every project located in ‘Surat’, list the project number, the controlling department number, and the department manager’s last name, address and birth date. Write the expression and draw the query tree.<br>PROJECT(Pname, Pnumber, Plocation, Dnum), DEPARTMENT(Dname, Dnumber, Mgr_ssn, Mgr_start_date), EMPLOYEE(Fname, Minit, Lname, Ssn, Bdate, Address, Salary, Super_ssn, Dno)',
 'two joins whose columns have different names, and drawing them as a tree.','Follow the links: a project has Dnum, which is a department’s Dnumber. A department has Mgr_ssn, which is an employee’s Ssn. Select Surat first, so that few rows travel upwards.',
 exp('π_{Pnumber, Dnum, Lname, Address, Bdate}((σ_{Plocation=‘Surat’}(PROJECT) ⋈_{Dnum=Dnumber} DEPARTMENT) ⋈_{Mgr_ssn=Ssn} EMPLOYEE)')+surat+p('<b>How it runs:</b> (1) must finish before (2) can use its result, and (2) before (3). That is why the tree is read from the leaves to the root.')
 +L('Check with added tuples (the slide gives only the schema, and only the needed columns are shown)')+rels(rel('PROJECT',PROJECT,out=(3,)),rel('DEPARTMENT',DEPARTMENT),rel('EMPLOYEE',EMPLOYEE,out=(3,)),out(A['t4']))+p('Port is rejected: it is in Pune. Smith is rejected: 123 manages no department.'),
 'Output schema: (Pnumber, Dnum, Lname, Address, Bdate), one row for each project in Surat.','joining EMPLOYEE on Dno = Dnumber. That gives all employees of the department, not its manager.',star=1)
bank+='<h3>Calculated columns, totals and trips (U2-S087 to U2-S093)</h3>'
bank+=ask('U2-S087','87–88','credit-info(CustomerName, Limit, CreditBalance) is given. Find how much money each person can spend.'+rels(rel('credit-info',CRED)),
 'generalized projection.','No column holds the answer, but it can be calculated from two columns of the <b>same row</b>: what is allowed minus what is used.',
 stp('result ← π_{CustomerName, Limit − CreditBalance}(credit-info)','Avinash: 2000 − 500 = 1500. Balaji: 700 − 100 = 600. Chandan: 1500 − 1000 = 500.',out(A['S87'])),
 'Avinash 1500, Balaji 600, Chandan 500.','using ℱ<sub>SUM</sub>. Aggregates work down a column. This works across one row.')
bank+=ask('U2-S089','89','EMPLOYEE(EMP-ID, Salary, Deduction, Years-of-Service) is given. A report must show Net_salary = Salary − Deduction, Bonus = 2000 × Years-of-Service and Tax = 25% of Salary. Write the generalized projection combined with renaming.'+rels(rel('EMPLOYEE, added tuples (the slide gives only the schema)',EMPR)),
 'calculated columns together with ρ.','π calculates and ρ names. ρ needs one name for <b>every</b> column that π produces, so count them: four.',
 exp('report ← ρ_{(EMP-ID, Net_salary, Bonus, Tax)}(π_{EMP-ID, Salary − Deduction, 2000 * Years-of-Service, Salary * 0.25}(EMPLOYEE))')+rels(rel('report',A['S89']),say('E1: 40000 − 3000 = 37000, 2000 × 4 = 8000, 0.25 × 40000 = 10000.','E2: 60000 − 5000 = 55000, 2000 × 10 = 20000, 0.25 × 60000 = 15000.'))
 +fix('slide 89','ρ<sub>(Net_salary, Bonus, Tax)</sub>.','π produces 4 columns, but the list has 3 names.','add EMP-ID to the list, as above.'),
 'Output schema: report(EMP-ID, Net_salary, Bonus, Tax).','treating Tax as a new table column. Nothing is stored. The values are calculated for the result only.')
D93='SALESPERSON(SalesPersonID, Name), TRIP(SalesPersonID, From, To, Trip-ID) and EXPENSE(Trip-ID, Amount) are given. '
T93=rels(rel('SALESPERSON',SP,key='SalesPersonID'),rel('TRIP',TRIP,key='Trip-ID'),rel('EXPENSE',EXP,key='Trip-ID'))
bank+=ask('U2-S093(i)','93–96',D93+'<b>Print the total trip expenses of the salesperson with ID 504.</b>'+T93,
 'a selection, a join and a total in one query.','“Total” means SUM. The person is in TRIP and the money is in EXPENSE. Trip-ID connects them.',
 stp('temp1 ← σ_{SalesPersonID=504}(TRIP)','Trips 10 and 11. Trip 12 belongs to 505.')+stp('temp2 ← π_{Trip-ID}(temp1)','The IDs for the join.',rel('temp2',A['e2']))+stp('temp3 ← EXPENSE ⋈_{EXPENSE.Trip-ID=temp2.Trip-ID} temp2','Their amounts.',rel('temp3',A['e3']))+stp('result ← ℱ_{SUM Amount}(temp3)','10000 + 8000 = 18000.',out(A['e'])),
 '18000 rupees.','projecting Amount before the sum. If both trips had cost 8000, π<sub>Amount</sub> would keep one 8000 and the total would be wrong.')
bank+=ask('U2-S093(ii)','93, 94, 97, 98',D93+'<b>Give the trip details of the trips that exceeded Rs. 10,000.</b>'+T93,
 'a strict boundary and choosing the columns of the result.','“Exceeded” means more than, so &gt;. The amount is in EXPENSE and the trip details are in TRIP.',
 stp('temp1 ← σ_{Amount>10000}(EXPENSE)','Kept: 15000. Rejected: 8000, and also 10000, because 10000 is not more than 10000.',rel('temp1',A['g1']))+exp('result ← π_{TRIP.SalesPersonID, TRIP.From, TRIP.To, TRIP.Trip-ID, temp1.Amount}(TRIP ⋈_{TRIP.Trip-ID=temp1.Trip-ID} temp1)')+rels(out(A['g']))
 +fix('slides 97 and 98','the result shows trips 10 and 12, and the projection uses temp2.Amount.','trip 10 cost exactly 10000. The slide’s own condition Amount &gt; 10000 rejects it. temp2 is never defined.','only trip 12 exceeded 10000. With Amount ≥ 10000 (“at least”), trips 10 and 12 would both appear. The amount comes from temp1.'),
 '505, Bangalore, Srinagar, trip 12, 15000.','copying the printed answer without testing it. Put 10000 into the condition yourself.')
bank+=ask('U2-S093(iii)','93, 94, 99, 100',D93+'<b>Print the salesperson ID and name of the people who took trips to Delhi.</b>'+T93,
 'choosing between two similar columns.','“To Delhi” is the attribute To, not From. The name is in SALESPERSON, linked by SalesPersonID.',
 stp('temp1 ← σ_{To=‘Delhi’}(TRIP)','Kept: trip 10. Rejected: trips to Bombay and Srinagar.',rel('temp1',A['h1']))+stp('temp2 ← π_{SalesPersonID}(temp1)','The person: 504.')+stp('result ← π_{SalesPersonID, Name}(SALESPERSON ⋈ temp2)','Look up the name.',out(A['h'])),
 '504, Avinash.','joining EXPENSE as well. The question does not ask about money, so that table is not needed.')
bank+='<h3>The movie database (U2-S101)</h3>'
D101='Schedule(Theater, Title, Time), Movies(Title, Director, Actor), Produced(Producer, Title), See(Spectator, Title), Liked(Spectator, Title). A movie has only one director but may have several producers. A spectator may like a movie without having seen it. Write the query in relational algebra and in SQL. <b>Restrictions:</b> use one relational algebra expression, not a sequence of steps and not a tree. Renaming relations is not allowed. Renaming attributes is allowed. '
bank+=ask('U2-S101(a)','101–102',D101+'<b>List the people who liked movies that they have not seen.</b>'+rels(rel('Liked, added tuples',LIKED),rel('See, added tuples',SEE)),
 'deciding what to subtract: names or (name, title) pairs.','“They have not seen” is about one person <b>and</b> one movie. So compare pairs. Anu has seen one liked movie and missed another. Anu must be in the answer.',
 exp('π_{Spectator}(Liked − See)')+rels(rel('Liked − See',A['likes']),op('π →'),out(A['S101a']),say('(Anu, Lagaan) is liked but not seen, so it stays. (Anu, Dangal) and (Bala, Cars) are seen, so they go. Both tables have the columns (Spectator, Title), so − is allowed.'))+code('SELECT DISTINCT Spectator\nFROM (SELECT Spectator, Title FROM Liked\n      EXCEPT\n      SELECT Spectator, Title FROM See) AS T;',A['S101a'],Liked=LIKED,See=SEE)
 +near(ra('π_{Spectator}(Liked) − π_{Spectator}(See)')+' subtracts names. Anu has seen <i>something</i>, so Anu is removed and the result is empty. It answers another question: who liked a movie but has never seen any movie?'),
 ra('π_{Spectator}(Liked − See)')+'. With the added tuples: Anu.','projecting too early. Subtract the pairs first, then keep the name.',star=1)
bank+=ask('U2-S101(b)','101, 103',D101+'<b>List the producers who produced a movie that does not appear in a theater.</b>'+rels(rel('Movies, added tuples',MOV),rel('Produced, added tuples',PRODUCED),rel('Schedule, added tuples',SCHED2)),
 '“not” on titles, followed by a join.','Which titles are not in Schedule? Subtract titles from titles. Then find who produced them.',
 exp('π_{Producer}(Produced ⋈ (π_{Title}(Movies) − π_{Title}(Schedule)))')+rels(rel('Titles not in a theater',A['nott']),op('⋈ Produced, π →'),out(A['S101b']),say('Lagaan is in no theater. Kiran produced it. Latha is rejected: Cars is shown at Inox.'))+code('SELECT DISTINCT Producer\nFROM Produced\nWHERE Title IN (SELECT Title FROM Movies\n                EXCEPT\n                SELECT Title FROM Schedule);',A['S101b'],Produced=PRODUCED,Movies=MOV,Schedule=SCHED2)
 +fix('slide 103','the answer starts from the titles in Movies.','a title that is in Produced but was never entered in Movies would be missed.','correct if every title is listed in Movies. Without that assumption use '+ra('π_{Producer}(Produced ⋈ (π_{Title}(Produced) − π_{Title}(Schedule)))')+'.'),
 'With the added tuples: Kiran. Kiran is listed even though the other movie, Dangal, is running.','subtracting producers. Kiran has one movie in a theater, so '+ra('π_{Producer}(Produced) − …')+' would remove Kiran wrongly.')
bank+='<h3>Supervision levels (U2-S106)</h3>'
emp=Rel('SSN Super_ssn',SUP.rows+[('888665555',None)])
bank+=ask('U2-S106','104–106','EMPLOYEE has the attributes SSN, Fname, Lname and Super_ssn. Retrieve (a) all employees directly supervised by ‘James Borg’ (level 1), (b) all employees supervised at level 2, and (c) all employees supervised at levels 1 and 2.'+rels(rel('Needed columns of EMPLOYEE (from the picture on slide 105)',emp,key='SSN'),say('James Borg has SSN 888665555 and no supervisor.')),
 'joining a table with a result made from the same table.','A supervisor is also an employee. Make pairs (employee, supervisor) with two different column names. Then match the supervisor column with Borg.',
 stp('BORG_SSN ← π_{SSN}(σ_{Fname=‘James’ AND Lname=‘Borg’}(EMPLOYEE))','Borg’s number: 888665555.')+stp('SUPERVISION(SSN1, SSN2) ← π_{SSN, Super_ssn}(EMPLOYEE)','SSN1 is the employee, SSN2 the supervisor. Borg’s own row (SSN2 is NULL) is not shown because it matches nothing.',rel('SUPERVISION',SUP))+stp('RESULT1(SSN) ← π_{SSN1}(SUPERVISION ⋈_{SSN2=SSN} BORG_SSN)','(a) Whose supervisor is Borg?',rel('RESULT1',A['R1'].ren('SSN')))+stp('RESULT2(SSN) ← π_{SSN1}(SUPERVISION ⋈_{SSN2=SSN} RESULT1)','(b) Whose supervisor is one of those two?',rel('RESULT2',A['R2'].ren('SSN')))+stp('RESULT ← RESULT2 ∪ RESULT1','(c) 2 + 5 = 7 different people. Borg is not on the list.')+borgfig,
 '(a) 2 employees: 333445555, 987654321. (b) 5 employees: 123456789, 666884444, 453453453, 999887777, 987987987. (c) all 7 of them.','joining on SSN1. That finds the supervisors <i>of</i> Borg, which is upwards. For a company with an unknown number of levels, two joins are not enough and recursive closure is needed.')

# ================= practice =================
Q=lambda t,*r:t+rels(*r)
m_=lambda k,t:p(mk(k)+t)
W5=P['CERT'].nat(P['5n']).proj('Eid'); assert len(W5.rows)==3
prac=practice([('Short questions, 5 marks each',[
 ('P1',5,Q('A warden wants a list of <b>every</b> hostel room with the students in it, including empty rooms. A classmate writes ROOM ⋈ OCCUPANT. (a) What does this print? (b) Which room is missing, and why? (c) Write the correct expression and its result. (d) Write an expression that prints only the numbers of the empty rooms.',rel('ROOM',P['H'],key='RoomNo'),rel('OCCUPANT',P['O'])),
  think('the choice between an inner join and an outer join.','“Every room, including empty rooms” says that unmatched rows must stay.')+m_(1,'<b>(a)</b> The natural join on RoomNo prints three rows.')+rels(rel('ROOM ⋈ OCCUPANT',P['1n']))+m_(1,'<b>(b)</b> Room 102 is missing. It has no row in OCCUPANT, and an inner join drops unmatched rows.')+m_(2,'<b>(c)</b> ROOM ⟕ OCCUPANT keeps every row of the left table and writes NULL for the missing name.')+rels(rel('ROOM ⟕ OCCUPANT (RoomNo shown once)',Rel('RoomNo Block StudentName',[(r[0],r[1],r[3]) for r in P['1l'].rows]),hi=(4,)))+m_(1,'<b>(d)</b> '+ra('π_{RoomNo}(ROOM) − π_{RoomNo}(OCCUPANT)')+' = <span class="fin">{102}</span>'),
  'you write OCCUPANT ⟕ ROOM. That keeps every occupant, and the empty room is lost again.'),
 ('P2',5,Q('T1(P, Q) and T2(P, Q) have compatible domains. Write the result of each expression.'+exp('(a) T1 − T2','(b) π_{P}(T1 − T2)','(c) π_{P}(T1) − π_{P}(T2)','(d) T1 ⋈ T2','(e) T1 ⋈_{T1.Q=T2.Q AND T1.P<T2.P} T2'),rel('T1',P['T1']),rel('T2',P['T2'])),
  think('order of operations, whole-tuple comparison and the two kinds of join.','work inside out, and after each step write down which columns you have.')+m_(1,'<b>(a)</b> Whole tuples are compared. (10, a) and (30, c) are also in T2, so they go.')+m_(1,'<b>(b)</b> Keep column P of (a): 10 and 20.')+m_(1,'<b>(c)</b> {10, 20, 30} − {10, 20, 30} is empty. Compare with (b): projecting first gives another answer.')+m_(1,'<b>(d)</b> Both columns are common, so both must be equal. Here ⋈ gives the same rows as ∩.')+m_(1,'<b>(e)</b> Same Q and a smaller P on the left: only (10, b) with (20, b).')+p('<b>Final results</b>')+rels(rel('(a)',P['2a']),rel('(b)',P['2b']),rel('(c) empty',P['2c']),rel('(d)',P['2d']),rel('(e)',P['2e'],head=('P','Q','P','Q'))),
  'you answer (b) and (c) alike, or print only one pair of columns in (e). A join with a written condition keeps all four columns.'),
 ('P3',5,Q('Print the names of members who have borrowed an AI book <b>and</b> a Maths book. Then explain why one selection with the condition Subject = ‘AI’ AND Subject = ‘Maths’ does not work.',rel('MEMBER',P['MEM'],key='Mid'),rel('BOOK',P['BOOK'],key='Bid'),rel('BORROWED',P['BOR'])),
  think('“and” that needs two different rows.','make two lists of member IDs, one for each subject, and take ∩.')+m_(1,ra('X ← π_{Mid}(BORROWED ⋈ σ_{Subject=‘AI’}(BOOK))')+' = {M1, M2}')+m_(1,ra('Y ← π_{Mid}(BORROWED ⋈ σ_{Subject=‘Maths’}(BOOK))')+' = {M1, M3}')+m_(1,ra('Z ← X ∩ Y')+' = {M1}. M2 has no Maths book and M3 has no AI book.')+m_(1,ra('result ← π_{Mname}(MEMBER ⋈ Z)')+' = <span class="fin">Isha</span>')+m_(1,'σ tests one row at a time. Each book has one Subject value, and it cannot be AI and Maths together. That selection is always empty.'),
  'you use ∪. That prints members with either subject.'),
 ('P4',5,Q('(a) For each doctor who had visits, print the doctor’s ID, the number of visits and the total fee. (b) Print the names of doctors who had no visits.',rel('DOCTOR',P['DOC'],key='Did'),rel('VISIT',P['VIS'],key='Vid')),
  think('grouping, and an absence.','“For each” points to ℱ with a grouping attribute. “No visits” points to −, because an absent row cannot be selected.')+m_(3,'<b>(a)</b> '+ra('_{Did}ℱ_{COUNT Vid, SUM Fee}(VISIT)')+'. Group D1 has the fees 500 and 700, group D2 has 400.')+rels(rel('Result of (a)',P['4a']))+m_(1,'<b>(b)</b> '+ra('T ← π_{Did}(DOCTOR) − π_{Did}(VISIT)')+' = {D3}')+m_(1,ra('π_{Dname}(DOCTOR ⋈ T)')+' = <span class="fin">Iyer</span>'),
  'you expect D3 with a count of 0 in (a). A doctor without rows in VISIT forms no group.')]),
 ('Long questions, 10 marks each',[
 ('P5',10,Q('A role needs <b>every</b> skill listed for it in NEED. (a) Write a relational algebra expression for the names of employees who qualify as Analyst, and show each intermediate relation (4). (b) Prove the result with a grid of candidates and requirements (2). (c) Solve it again without ÷, showing the pairs that are missing (3). (d) A classmate uses CERTIFIED ⋈ NEED. Who is listed wrongly, and why? (1)',rel('EMPLOYEE',P['EMP'],key='Eid'),rel('CERTIFIED',P['CERT']),rel('NEED',P['NEED'])),
  think('the choice between a join (“some”) and a division (“every”).','the divisor must contain only the Analyst skills and only the column Skill.')+m_(1,'<b>(a)</b> '+ra('N ← π_{Skill}(σ_{Role=‘Analyst’}(NEED))')+' = {Python, SQL}')+m_(2,ra('Q ← CERTIFIED ÷ N')+' = {E1, E3}. CERTIFIED already has the two columns (Eid, Skill).')+m_(1,ra('result ← π_{Ename}(EMPLOYEE ⋈ Q)')+' = <span class="fin">Tara, Vani</span>')+m_(2,'<b>(b)</b> Git is not required, so it is not a column of the grid.')+rels(grid(P['CERT'].rows,['Python','SQL'],['E1','E2','E3'],'Eid'))+m_(1,'<b>(c)</b> '+ra('T1 ← π_{Eid}(CERTIFIED)')+' = {E1, E2, E3} and '+ra('T2 ← T1 × N')+' has 3 × 2 = 6 pairs.')+m_(1,ra('T3 ← T2 − CERTIFIED')+' = {(E2, Python)}, the only missing pair.')+m_(1,ra('T4 ← π_{Eid}(T3)')+' = {E2} and '+ra('Q ← T1 − T4')+' = {E1, E3}, the same as in (a).')+m_(1,'<b>(d)</b> Umar (E2). A join lists a person who has <b>at least one</b> Analyst skill. Umar has SQL but not Python.'),
  'you divide by NEED itself. Its column Role is not in CERTIFIED, so the division is not defined.'),
 ('P6',10,Q('Write a relational algebra expression and give the result for each. (i) Order ID and customer of orders above 300 rupees. (ii) Customers who ordered from at least one restaurant in Jayanagar. (iii) The total amount spent by each customer. (iv) Customers who ordered from every restaurant in Jayanagar. (v) Customers in ORDERS who never ordered from a restaurant in Koramangala. (5 × 2)',rel('RESTAURANT',P['REST'],key='Rid'),rel('ORDERS',P['ORD'],key='Oid')),
  think('choosing the tool from the words: above, at least one, each, every, never.','underline the clue word in each part first: σ, ⋈, ℱ, ÷ and −.')+m_(2,'<b>(i)</b> '+ra('π_{Oid, Cust}(σ_{Amount>300}(ORDERS))')+' = <span class="fin">(O2, Karan), (O3, Isha)</span>. O1 is exactly 300, so it is rejected.')+m_(2,'<b>(ii)</b> '+ra('π_{Cust}(ORDERS ⋈ σ_{Area=‘Jayanagar’}(RESTAURANT))')+' = <span class="fin">Isha, Karan</span>')+m_(2,'<b>(iii)</b> '+ra('_{Cust}ℱ_{SUM Amount}(ORDERS)')+' = <span class="fin">(Isha, 900), (Karan, 1100)</span>')+m_(2,'<b>(iv)</b> '+ra('π_{Cust, Rid}(ORDERS) ÷ π_{Rid}(σ_{Area=‘Jayanagar’}(RESTAURANT))')+' = <span class="fin">Isha</span>. The requirement is {R1, R3}. Karan is rejected: (Karan, R3) is missing.')+m_(2,'<b>(v)</b> '+ra('π_{Cust}(ORDERS) − π_{Cust}(ORDERS ⋈ σ_{Area=‘Koramangala’}(RESTAURANT))')+' = {Isha, Karan} − {Karan} = <span class="fin">Isha</span>'),
  'you use '+ra('σ_{Area≠‘Koramangala’}')+' in (v). Karan also ordered in Jayanagar, so Karan would be listed wrongly.')])])
recall='<h2 style="margin-top:9mm">Recall plan</h2>'+p('Close the notes. Write the answer on paper, then compare. If a step is wrong, read only that section again.')+tab(('When','Do this from memory','My estimate'),
 ('<b>Tomorrow</b>','Redraw the concept map and the query-writing flowchart. Then solve U2-S023, U2-S043, U2-S063(i) and U2-S063(ii).','30 min'),
 ('<b>Day 3</b>','Write the reference sheet with input and output for each symbol. Then solve U2-S045(ii), U2-S077, U2-S083 and U2-S101(a).','40 min'),
 ('<b>Day 7</b>','Solve P1, P3, P5 and P6 with a timer. Then explain to a friend why division is “no missing pair”.','50 min'),w=(16,68,16))
ids='U2-S019 U2-S021 U2-S023 U2-S025 U2-S027 U2-S039 U2-S041 U2-S043 U2-S045(i) U2-S045(ii) U2-S045(iii) U2-S063(i) U2-S063(ii) U2-S063(iii) U2-S109(iv) U2-S070 U2-S074 U2-S076 U2-S077 U2-S083 U2-S087 U2-S089 U2-S093(i) U2-S093(ii) U2-S093(iii) U2-S101(a) U2-S101(b) U2-S106'.split()
if __name__=='__main__':
    build(Path(__file__).with_name('DBMS-Unit-2-Relational-Algebra'),'DBMS Unit 2 Relational Algebra','DBMS Unit 2 · Relational Algebra',theory+points+ref+bank+prac+recall,ids+['P1','P2','P3','P4','P5','P6'],{
     '1-11':['turing award','declarative','optimized ra plan','closure property','multisets'],'12-32':['predicate','remove duplicates','student_usn','schedule'],'33-58':['cartesian product','theta join','equijoin','natural join','full outer join'],
     '59-81':['union compatible','intersection','dividend','divisor'],'82-103':['leaf nodes','generalized projection','grouping','credit-info'],'104-109':['recursive closure','888665555','elmasri']})
