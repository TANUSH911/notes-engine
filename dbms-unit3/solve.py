"""Unit 3, every table and dependency set from the slides and every answer, computed. Keys by trying all subsets,
losslessness by the chase, dependency preservation by the closure test, joins on the real rows. Run: python3 solve.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from dbms import Rel, FD, closure, subsets, superkeys, keys, highest, project, lossless, lost_fds, breaks, instance_fds, rejoin, names

K=lambda a,F:{names(k) for k in keys(a,F)}
C=lambda x,F:names(closure(x,F))
prime=lambda a,F:names(frozenset().union(*keys(a,F)))
# ---------- the mini college (added), one wide table ----------
ENR=Rel('sid name course teacher room',[(1,'Asha','DB','Rao','R1'),(1,'Asha','OS','Sen','R2'),(2,'Ravi','DB','Rao','R1'),(3,'Meena','DB','Rao','R1')])
MF=FD('sid>name, course>teacher, teacher>room',names=True); MA=ENR.head
assert keys(MA,MF)==[frozenset({'sid','course'})] and highest(MA,MF)[0]=='1NF' and all(breaks(ENR,sorted(l),sorted(r)) is None for l,r in MF)
M2=[{'sid','course'},{'sid','name'},{'course','teacher','room'}]; M3=[{'sid','course'},{'sid','name'},{'course','teacher'},{'teacher','room'}]
assert lossless(MA,M2,MF) and lossless(MA,M3,MF) and not lost_fds(MF,M3) and rejoin(ENR,'sid course','sid name','course teacher','teacher room').same(ENR)
assert highest(M2[2],[f for f in MF if f[0]|f[1]<=M2[2]])[0]=='2NF' and not lossless(MA,[{'sid','name','room'},{'course','teacher','room'}],MF)
# ---------- 1-28 ----------
D={10:('CSE','Dr.Guruprasad'),20:('ISE','Dr.Gowrishankar'),30:('Aerospace','Dr. Satish Jain')}
SD=Rel('usn name dep_num Dep_name HOD',[(u,n,d,*D[d]) for u,n,d in [('1BM14CS001','Avinash',10),('1BM14CS002','Balaji',10),('1BM14CS003','Chandan',10),('1BM14IS001','Avinash',20),('1BM14IS002','Dinesh',20)]])
SDF=FD('usn>name dep_num, dep_num>Dep_name HOD',names=True); assert rejoin(SD,'usn name dep_num','dep_num Dep_name HOD').same(SD) and lossless(SD.head,[{'usn','name','dep_num'},{'dep_num','Dep_name','HOD'}],SDF)
CAR=Rel('ID Make Color',[(123,'Toyota','Blue'),(456,'Audi','Blue'),(789,'Toyota','Red')]); CARJ=rejoin(CAR,'ID Color','Color Make'); assert len(CARJ.rows)==5 and CARJ.diff(CAR).rows==[(123,'Audi','Blue'),(456,'Toyota','Blue')]
# ---------- 29-57 ----------
G=Rel('USN Name Grade',[('1BM14CS001','Avinash','S'),('1BM14CS002','Balaji','A'),('1BM14CS003','Chandan','B'),('1BM14IS001','Avinash','C'),('1BM14IS002','Balaji','A')]); assert breaks(G,['Name'],['Grade'])==(1,4) and breaks(G,['USN'],['Grade']) is None
SC=Rel('USN Name Mobile Course-ID Course-Name Credits Grade',[('1BM14CS001','Avinash','9449189795',10,'DBMS',6,'S'),('1BM14CS001','Avinash','9449189795',20,'Maths',4,'A'),('1BM14CS002','Avinash','8441609444',30,'DC',6,'A'),('1BM14CS003','Balaji','7958994491',10,'DBMS',6,'B'),('1BM14CS003','Balaji','7958994491',20,'Maths',4,'C')])
SCF=FD('USN>Name Mobile, USN Course-ID>Grade, Course-ID>Course-Name Credits',names=True); assert all(breaks(SC,sorted(l),sorted(r)) is None for l,r in SCF) and breaks(SC,['USN'],['Grade'])==(1,2) and breaks(SC,['Credits'],['Course-Name'])==(1,3) and breaks(SC,['Name'],['Mobile'])==(1,3)
S43=Rel('A B C',[(10,'b1','c1'),(10,'b2','c2'),(11,'b4','c1'),(12,'b3','c4'),(13,'b1','c1'),(14,'b3','c4')])
V43={f:breaks(S43,f[:-2],f[-1]) for f in ('A>B','A>C','B>C','C>B','B>A','C>A','AB>C','AC>B','BC>A')}
assert V43=={'A>B':(1,2),'A>C':(1,2),'B>C':None,'C>B':(1,3),'B>A':(1,5),'C>A':(1,3),'AB>C':None,'AC>B':None,'BC>A':(1,5)}
S54=Rel('A B C D',[('a1','b1','c1','d1'),('a1','b2','c1','d2'),('a2','b2','c2','d2'),('a2','b2','c2','d3'),('a3','b3','c2','d4')])
S55=Rel('A B C D E',[(1,2,4,3,6),(3,2,5,1,8),(1,4,4,5,7)]); S55raw=[(1,2,4,3,6),(3,2,5,1,8),(1,4,4,5,7),(1,2,4,3,6),(3,2,5,1,8)]
I54=sorted(names(x)+'>'+a for x,a in instance_fds(S54)); I55=sorted((names(x)+'>'+a for x,a in instance_fds(S55)),key=lambda s:(len(s),s))
T47=Rel('roll_no name age',[(42,'Ram',17),(43,'Raju',18),(44,'Ram',18)]); T51=Rel('roll_no name age',[(42,'Ram',17),(43,'Raju',18),(44,'Rohan',18),(45,'Ram',19)]); assert breaks(T51,['name'],['age'])==(1,4) and breaks(T51,['age'],['name'])==(2,3)
T53=Rel('ID name dept building_no',[(42,'Ram','CO',4),(43,'Raju','EC',2),(44,'Rohan','IT',1),(45,'Ram','EC',2)]); assert breaks(T53,['dept'],['building_no']) is None
def mvd(R,x,y):
    """x ->> y on this instance: R equals the join of its projections on xy and x(rest)"""
    z=[h for h in R.head if h not in x.split()+y.split()]; return rejoin(R,x+' '+y,x+' '+' '.join(z)).same(R)
assert mvd(T51,'roll_no','name')   # an ordinary FD, so the MVD is there but says nothing new
# ---------- 58-98 ----------
BOOK=Rel('BookID Name Author',[('B1','XYZ','A1'),('B2','ABC','A1'),('B3','XYZ','A2'),('B4','PQR','A3'),('B5','RSP','A1'),('B6','ABC','A3')])
BSK=[set(x) for x in subsets(BOOK.head) if len(BOOK.proj(' '.join(sorted(x))).rows)==6]; assert BSK==[{'BookID'},{'Author','BookID'},{'Author','Name'},{'BookID','Name'},{'Author','BookID','Name'}]
E73=FD('E-ID>E-NAME, E-ID>E-CITY, E-ID>E-STATE, E-CITY>E-STATE',names=True); assert len(closure({'E-ID'},E73))==4
F74=FD('AB>C, B>D, C>E, D>A'); assert C('B',F74)=='ABCDE' and C('CD',F74)=='ACDE' and C('BC',F74)=='ABCDE' and K('ABCDE',F74)=={'B'}
F76=FD('A>B, B>D, C>B'); assert [C(x,F76) for x in 'ABC']==['ABD','BD','BCD'] and K('ABCD',F76)=={'AC'}
F80=FD('C>F, E>A, EC>D, A>B'); assert K('ABCDEF',F80)=={'CE'} and [C(x,F80) for x in ('CD','EC','AE','AC')]==['CDF','ABCDEF','ABE','ABCF']
F82=FD('AB>C, C>D, B>E'); assert K('ABCDE',F82)=={'AB'}
F84=FD('EF>G, F>IJ, EH>KL, K>M, L>N'); assert K('EFGHIJKLMN',F84)=={'EFH'} and C('EF',F84)=='EFGIJ' and C('E',F84)=='E'
F86=FD('CH>G, A>BC, B>CFH, E>A, F>EG'); assert K('ABCDEFGH',F86)=={'AD','BD','DE','DF'} and C('D',F86)=='D' and [C(x,F86) for x in ('CD','DG','DH','CDGH')]==['CD','DG','DH','CDGH']
F88=FD('AB>C, CD>E, DE>B'); assert K('ABCDE',F88)=={'ABD','ACD','ADE'} and C('AB',F88)=='ABC'
F91=FD('AB>F, AD>E, F>G'); F912=FD('FO>U, ORU>M'); assert K('ABCDEFG',F91)=={'ABCD'} and K('FORUM',F912)=={'FOR'}
# ---------- 99-146 ----------
COURSES=[(101,'Asif','DBMS CN CD SE'),(102,'Amit','CO OS'),(103,'Arpit','CD DS CN DBMS')]; CRS=Rel('Roll Name Courses',[(r,n,c) for r,n,cs in COURSES for c in cs.split()]); assert len(CRS.rows)==10
PRODS=[(1,'red green','15.99'),(2,'yellow','23.99'),(3,'green','17.50'),(4,'yellow blue','9.99'),(5,'red','29.99')]; P1=Rel('ProductID Color Price',[(i,c,p) for i,cs,p in PRODS for c in cs.split()])
DEPS=[('Research',5,'333445555','Bellaire Sugarland Houston'),('Administration',4,'987654321','Stafford'),('Headquarters',1,'888665555','Houston')]; DL=Rel('DNAME DNUMBER DMGRSSN DLOCATION',[(a,b,c,l) for a,b,c,ls in DEPS for l in ls.split()]); assert rejoin(DL,'DNAME DNUMBER DMGRSSN','DNUMBER DLOCATION').same(DL)
NEST=[('123456789','Smith, John B.',[(1,'32.5'),(2,'7.5')]),('666884444','Narayan, Ramesh K.',[(3,'40.0')]),('453453453','English, Joyce A.',[(1,'20.0'),(2,'20.0')]),('333445555','Wong, Franklin T.',[(2,'10.0'),(3,'10.0'),(10,'10.0'),(20,'10.0')]),('999887777','Zelaya, Alicia J.',[(30,'30.0'),(10,'10.0')]),('987987987','Jabbar, Ahmad V.',[(10,'35.0'),(30,'5.0')]),('987654321','Wallace, Jennifer S.',[(30,'20.0'),(20,'15.0')]),('888665555','Borg, James E.',[(20,None)])]
F123=FD('Ssn Pnumber>Hours, Ssn>Ename, Pnumber>Pname Plocation',names=True); A123='Ssn Pnumber Hours Ename Pname Plocation'.split(); EP=[{'Ssn','Pnumber','Hours'},{'Ssn','Ename'},{'Pnumber','Pname','Plocation'}]
assert keys(A123,F123)==[{'Ssn','Pnumber'}] and highest(A123,F123)[0]=='1NF' and lossless(A123,EP,F123) and not lost_fds(F123,EP) and all(highest(p,project(p,F123))[0]=='BCNF' for p in EP)
F127=FD('VW>XY, Y>V, WX>YZ'); assert K('VWXYZ',F127)=={'VW','WX','WY'} and highest('VWXYZ',F127)[0]=='3NF' and [C(x,F127) for x in 'VWXY']==['V','W','X','VY']
F129=FD('MN>O, NO>P'); assert K('MNOP',F129)=={'MN'} and highest('MNOP',F129)[0]=='2NF' and [(names(x),y) for x,y in highest('MNOP',F129)[1]['three']]==[('NO','P')]
F131=FD('AB>C, B>C'); assert K('ABCD',F131)=={'ABD'} and K('ABCD',FD('AB>CD, B>C'))=={'AB'}
R133=Rel('A B C',[('a','1','x'),('b','1','x'),('c','1','x'),('d','2','y'),('e','2','y'),('f','3','z'),('g','3','z')]); F133=FD('A>B, B>C'); assert highest('ABC',F133)[0]=='2NF' and rejoin(R133,'A B','B C').same(R133)
A134='Ename Ssn Bdate Address Dnumber Dname Dmgr_ssn'.split(); F134=FD('Ssn>Ename Bdate Address Dnumber, Dnumber>Dname Dmgr_ssn',names=True); ED=[{'Ename','Ssn','Bdate','Address','Dnumber'},{'Dnumber','Dname','Dmgr_ssn'}]; assert highest(A134,F134)[0]=='2NF' and lossless(A134,ED,F134) and not lost_fds(F134,ED)
AL='Property_id# County_name Lot# Area Price Tax_rate'.split(); FL=FD('Property_id#>County_name Lot# Area Price Tax_rate, County_name Lot#>Property_id# Area Price Tax_rate, County_name>Tax_rate, Area>Price',names=True)
L1,L2,L1A,L1B={'Property_id#','County_name','Lot#','Area','Price'},{'County_name','Tax_rate'},{'Property_id#','County_name','Lot#','Area'},{'Area','Price'}
hp=lambda q,F:highest(q,project(q,F))[0]
assert [set(k) for k in keys(AL,FL)]==[{'Property_id#'},{'County_name','Lot#'}] and highest(AL,FL)[0]=='1NF' and hp(L1,FL)=='2NF' and hp(L2,FL)==hp(L1A,FL)==hp(L1B,FL)=='BCNF' and lossless(AL,[L1,L2],FL) and lossless(AL,[L1A,L1B,L2],FL) and not lost_fds(FL,[L1A,L1B,L2])
F142=FD('A>BCDE, BC>ADE, D>E'); assert K('ABCDE',F142)=={'A','BC'} and highest('ABCDE',F142)[0]=='2NF' and lossless('ABCDE',['ABCD','DE'],F142)
# ---------- 147-157 ----------
F147=FD('AB>C, A>DE, B>F, F>GH, D>IJ'); A147='ABCDEFGHIJ'; T2=['ADEIJ','BFGH','ABC']; T3=['ADE','DIJ','BF','FGH','ABC']
assert K(A147,F147)=={'AB'} and highest(A147,F147)[0]=='1NF' and [hp(t,F147) for t in T2]==['2NF','2NF','BCNF'] and all(hp(t,F147)=='BCNF' for t in T3) and lossless(A147,T2,F147) and lossless(A147,T3,F147) and not lost_fds(F147,T3)
F152=FD('AB>C, BD>EF, AD>GH, A>I, H>J'); U2=['ABD','ABC','AI','ADGHJ','BDEF']; U3=['ABD','ABC','AI','ADGH','BDEF','HJ']
assert K(A147,F152)=={'ABD'} and highest(A147,F152)[0]=='1NF' and hp('ADGHJ',F152)=='2NF' and all(hp(t,F152)=='BCNF' for t in U3) and lossless(A147,U3,F152) and not lost_fds(F152,U3) and lossless(A147,U2,F152) and not lossless(A147,U3[1:],F152)
A153='Proj_no Proj_name Emp_no Emp_name Job_class chg_hr hrs_billed'.split(); F153=FD('Proj_no>Proj_name, Emp_no>Emp_name Job_class chg_hr, Job_class>chg_hr, Proj_no Emp_no>hrs_billed',names=True)
W2=[{'Proj_no','Emp_no','hrs_billed'},{'Proj_no','Proj_name'},{'Emp_no','Emp_name','Job_class','chg_hr'}]; W3=W2[:2]+[{'Emp_no','Emp_name','Job_class'},{'Job_class','chg_hr'}]
assert [set(k) for k in keys(A153,F153)]==[{'Proj_no','Emp_no'}] and highest(A153,F153)[0]=='1NF' and hp(W2[2],F153)=='2NF' and all(hp(t,F153)=='BCNF' for t in W3) and lossless(A153,W3,F153) and not lost_fds(F153,W3)
F154=FD('AB>C, C>D, D>A'); assert K('ABCD',F154)=={'AB','BC','BD'} and highest('ABCD',F154)[0]=='3NF'
NT=[(names(x),a) for x in subsets('ABCD') for a in sorted(closure(x,F154)-x)]; assert len(NT)==14 and len([f for f in NT if f not in (('AB','C'),('C','D'),('D','A'))])==11
SK=[names(x) for x in superkeys('ABCD',F154) if names(x) not in ('AB','BC','BD')]; assert SK==['ABC','ABD','BCD','ABCD']
# ---------- 160-184 ----------
S161=Rel('USN Subject Grade Name DOB',[('1BM14CS001','DBMS','S','Avinash','14/11/1997'),('1BM14CS001','OS','B','Avinash','14/11/1997'),('1BM14CS002','DBMS','A','Balaji','11/03/1998'),('1BM14CS002','OS','C','Balaji','11/03/1998'),('1BM14CS003','DBMS','B','Mohan','21/08/1996')]); assert rejoin(S161,'USN Subject Grade','USN Name DOB').same(S161)
S165=Rel('Project-Num Manager Mgr_City',[('P1','Avinash','Bangalore'),('P2','Avinash','Bangalore'),('P3','Balaji','Chennai'),('P4','Balaji','Chennai'),('P5','Mohan','Mumbai')]); assert rejoin(S165,'Project-Num Manager','Manager Mgr_City').same(S165)
F176=FD('AB>C, C>B'); assert K('ABC',F176)=={'AB','AC'} and highest('ABC',F176)[0]=='3NF' and lossless('ABC',['AC','BC'],F176) and lost_fds(F176,['AC','BC'])==FD('AB>C')
F177=FD('Property_id#>County_name Lot# Area, County_name Lot#>Property_id# Area, Area>County_name',names=True); X,Y={'Property_id#','Area','Lot#'},{'Area','County_name'}
K177=sorted(sorted(k) for k in keys(L1A,F177)); assert K177==[['Area','Lot#'],['County_name','Lot#'],['Property_id#']] and highest(L1A,F177)[0]=='3NF' and lossless(L1A,[X,Y],F177) and hp(X,F177)==hp(Y,F177)=='BCNF'
LOST177=lost_fds(F177,[X,Y]); assert [set(l) for l,r in LOST177]==[{'County_name','Lot#'}]
F179=FD('AB>CD, D>A'); assert K('ABCD',F179)=={'AB','BD'} and C('BC',F179)=='BC' and highest('ABCD',F179)[0]=='3NF' and lossless('ABCD',['AD','BCD'],F179) and hp('BCD',F179)=='BCNF' and lost_fds(F179,['AD','BCD'])==FD('AB>CD')
SM=Rel('StudNo Major Advisor',[(123,'PHYSICS','Eshwar'),(123,'MUSIC','Mohan'),(456,'BIOLOGY','Dinesh'),(789,'PHYSICS','Balaji'),(999,'PHYSICS','Eshwar')]); F181=FD('StudNo Major>Advisor, Advisor>Major',names=True)
assert sorted(map(sorted,keys(SM.head,F181)))==[['Advisor','StudNo'],['Major','StudNo']] and highest(SM.head,F181)[0]=='3NF' and rejoin(SM,'StudNo Advisor','Advisor Major').same(SM) and lossless(SM.head,[{'StudNo','Advisor'},{'Advisor','Major'}],F181) and len(lost_fds(F181,[{'StudNo','Advisor'},{'Advisor','Major'}]))==1
assert breaks(SM,['StudNo'],['Advisor'])==(1,2)
# ---------- 185-216 ----------
SKL=Rel('Name Skill Language',[('Smitha',s,l) for s in ('Cooking','Typing') for l in ('Kannada','Hindi','English')]); assert mvd(SKL,'Name','Skill') and rejoin(SKL,'Name Skill','Name Language').same(SKL) and not instance_fds(Rel('Skill Language',[r[1:] for r in SKL.rows]))
SKL5=Rel(SKL.head,SKL.rows[:-1]); assert not mvd(SKL5,'Name','Skill') and len(rejoin(SKL5,'Name Skill','Name Language').rows)==6
PR=Rel('Name Price Category',[('Gizmo','19.99','Gadget'),('OneClick','24.99','Camera'),('Gizmo','19.99','Camera')]); PRJ=rejoin(PR,'Name Category','Price Category'); assert rejoin(PR,'Name Price','Name Category').same(PR) and len(PRJ.rows)==5 and set(PRJ.diff(PR).rows)=={('OneClick','19.99','Camera'),('Gizmo','24.99','Camera')}
MK=Rel('Student Assignment Group Mark',[('Ann','A1','G1',80),('Ann','A2','G3',60),('Bob','A1','G2',60)]); MKJ=rejoin(MK,'Student Group Mark','Assignment Mark'); assert len(MKJ.rows)==5 and set(MKJ.diff(MK).rows)=={('Ann','A1','G3',60),('Bob','A2','G2',60)}
ACP=Rel('Agent Company Product',[('A1','PQR','Nut'),('A1','PQR','Bolt'),('A1','XYZ','Nut'),('A1','XYZ','Bolt'),('A2','PQR','Nut')]); R1,R2,R3=ACP.proj('Agent Company'),ACP.proj('Agent Product'),ACP.proj('Company Product'); R13=rejoin(ACP,'Agent Company','Company Product')
assert len(R13.rows)==6 and R13.diff(ACP).rows==[('A2','PQR','Bolt')] and rejoin(ACP,'Agent Company','Company Product','Agent Product').same(ACP) and not mvd(ACP,'Company','Agent') and not mvd(ACP,'Product','Agent')
assert mvd(ACP,'Agent','Company') and rejoin(ACP,'Agent Company','Agent Product').same(ACP)   # so on the slide's rows two tables, R1 and R2, are already enough
ACP4=Rel(ACP.head,[r for r in ACP.rows if r!=('A1','XYZ','Bolt')])   # added: one row fewer, and now only the three-way join works
ACP4J={k:rejoin(ACP4,*k).diff(ACP4).rows for k in (('Agent Company','Agent Product'),('Agent Company','Company Product'),('Agent Product','Company Product'))}; assert all(len(v)==1 for v in ACP4J.values()) and rejoin(ACP4,'Agent Company','Company Product','Agent Product').same(ACP4)
ACP6=R13; assert mvd(ACP6,'Company','Agent')   # what the slide's rule would force
SUPP=Rel('Supp Parts Proj',[('S1','P1','r1'),('S1','P2','r2'),('S2','P1','r1'),('S2','P1','r2')]); SJ=rejoin(SUPP,'Supp Parts','Parts Proj'); SJ3=rejoin(SUPP,'Supp Parts','Parts Proj','Supp Proj'); assert len(SJ.rows)==5 and SJ.diff(SUPP).rows==[('S1','P1','r2')]==SJ3.diff(SUPP).rows

# ---------- original practice ----------
Q1=Rel('OrderNo Item Shelf Qty',[(1,'Pen','S1',10),(1,'Book','S2',2),(2,'Pen','S1',10),(3,'Pen','S1',5)]); assert breaks(Q1,['Item'],['Qty'])==(1,4) and breaks(Q1,['OrderNo'],['Item'])==(1,2) and breaks(Q1,['Item'],['Shelf']) is None and breaks(Q1,['OrderNo','Item'],['Qty']) is None
Q2=FD('AB>C, C>D, D>B, C>E'); assert K('ABCDE',Q2)=={'AB','AC','AD'} and highest('ABCDE',Q2)[0]=='1NF' and lossless('ABCDE',['ABCD','CE'],Q2) and not lost_fds(Q2,['ABCD','CE']) and hp('ABCD',Q2)=='3NF' and hp('CE',Q2)=='BCNF'
Q2v=[(names(x),y) for x,y in highest('ABCDE',Q2)[1]['two']]
A3='BookingID SeatNo ShowID MovieName Rating Price SeatType'.split(); Q3=FD('BookingID SeatNo>Price, BookingID>ShowID, ShowID>MovieName, MovieName>Rating, SeatNo>SeatType',names=True)
Q32=[{'BookingID','SeatNo','Price'},{'BookingID','ShowID','MovieName','Rating'},{'SeatNo','SeatType'}]; Q33=[Q32[0],{'BookingID','ShowID'},{'ShowID','MovieName'},{'MovieName','Rating'},Q32[2]]
assert [set(k) for k in keys(A3,Q3)]==[{'BookingID','SeatNo'}] and highest(A3,Q3)[0]=='1NF' and hp(Q32[1],Q3)=='2NF' and all(hp(t,Q3)=='BCNF' for t in Q33) and lossless(A3,Q33,Q3) and not lost_fds(Q3,Q33)
A4='Patient Speciality Doctor'.split(); Q4=FD('Patient Speciality>Doctor, Doctor>Speciality',names=True); R4=Rel('Patient Speciality Doctor',[('Isha','Skin','Rao'),('Isha','Eye','Sen'),('Karan','Skin','Iyer'),('Dev','Skin','Rao')]); assert highest(A4,Q4)[0]=='3NF' and rejoin(R4,'Patient Doctor','Doctor Speciality').same(R4) and len(rejoin(R4,'Patient Speciality','Speciality Doctor').rows)==7 and len(lost_fds(Q4,[{'Patient','Doctor'},{'Doctor','Speciality'}]))==1
assert all(breaks(R4,sorted(l),sorted(r)) is None for l,r in Q4)
R4J=rejoin(R4,'Patient Speciality','Speciality Doctor')
R5=Rel('Trainer Sport Language',[('T1','Yoga','Hindi'),('T1','Yoga','English'),('T1','Boxing','Hindi'),('T1','Boxing','English'),('T2','Yoga','Tamil')]); assert mvd(R5,'Trainer','Sport') and R5.diff(Rel(R5.head,R5.rows[:3]+R5.rows[4:])).rows==[('T1','Boxing','English')] and not mvd(Rel(R5.head,R5.rows[:3]+R5.rows[4:]),'Trainer','Sport')
Q6=FD('A>B, BC>D, D>E'); assert K('ABCDE',Q6)=={'AC'} and highest('ABCDE',Q6)[0]=='1NF' and lossless('ABCDE',['AB','BCD','DE','AC'],Q6) and not lossless('ABCDE',['AB','BCD','DE'],Q6) and not lost_fds(Q6,['AB','BCD','DE','AC']) and all(hp(t,Q6)=='BCNF' for t in ['AB','BCD','DE','AC'])
P2I=Rel('A B C D E',[('a1','b1','c1','d1','e1'),('a2','b1','c2','d2','e2')]); P2J=rejoin(P2I,'A B','B C D','D E'); assert all(breaks(P2I,sorted(l),sorted(r)) is None for l,r in Q6) and len(P2J.rows)==4 and rejoin(P2I,'A B','B C D','D E','A C').same(P2I)
# ---------- more mini-college cases for the theory ----------
RES=Rel('name course grade',[('Asha','DB','A'),('Ravi','DB','B')]); RESJ=rejoin(RES,'name course','course grade'); assert len(RESJ.rows)==4
TUT=Rel('sid course tutor',[(1,'DB','Nila'),(1,'OS','Omar'),(2,'DB','Nila'),(3,'DB','Priya')]); TF=FD('sid course>tutor, tutor>course',names=True); assert highest(TUT.head,TF)[0]=='3NF' and all(breaks(TUT,sorted(l),sorted(r)) is None for l,r in TF) and rejoin(TUT,'sid tutor','tutor course').same(TUT)
HOB=Rel('sid course hobby',[(1,'DB','Chess'),(1,'DB','Music'),(1,'OS','Chess'),(1,'OS','Music'),(2,'DB','Chess')]); assert mvd(HOB,'sid','course') and not mvd(Rel(HOB.head,HOB.rows[:3]+HOB.rows[4:]),'sid','course')
SM2=Rel('StudNo Advisor',SM.proj('StudNo Advisor').rows+[(123,'Balaji')]).nat(SM.proj('Advisor Major')); assert {(123,'Eshwar','PHYSICS'),(123,'Balaji','PHYSICS')}<=set(SM2.rows)
import random; random.seed(3)
for _ in range(1500):   # a relation that is in 3NF but not in BCNF always has two overlapping candidate keys
    F=[(frozenset(random.sample('ABCDE',random.randint(1,2))),frozenset(random.choice('ABCDE'))) for _ in range(random.randint(2,5))]; Kk=keys('ABCDE',F)
    if highest('ABCDE',F)[0]=='3NF': assert any(a!=b and a&b for a in Kk for b in Kk)
if __name__=='__main__':
    print('Unit 3: all keys, normal forms, joins and decompositions computed')
    print('S54',I54); print('S55',I55); print('S154',NT); print('CARJ',CARJ.rows); print('PRJ',PRJ.rows); print('MKJ',MKJ.rows); print('R13',R13.rows); print('ACP4J',ACP4J); print('SJ',SJ.rows); print('Q2',Q2v,[C(x,Q2) for x in 'ABCD']); print('R4J',R4J.rows)
    print('lost177',LOST177, 'Q2dec',[ (p,lossless('ABCDE',p,Q2),lost_fds(Q2,p),[hp(t,Q2) for t in p]) for p in (['ABC','CD','DB','CE'],['ABCD','CE'],['ABC','CDE','BD'])])
