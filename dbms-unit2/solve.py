"""Unit 2, every relation from the slides and every answer, computed with set operations and checked against SQLite.
Run: python3 solve.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from dbms import Rel, sql

# ---------- the mini college (added) ----------
STU=Rel('sid name',[(1,'Asha'),(2,'Ravi'),(3,'Meena')])
TOOK=Rel('sid course',[(1,'DB'),(1,'OS'),(2,'DB')])
CORE=Rel('course',[('DB',),('OS',)])
# ---------- slides 13-31, 90-92 ----------
U='1BM14CS001 1BM14CS002 1BM14CS003 1BM14CS004 1BM14IS001'.split()
STUDENT=Rel('usn name dep_num marks',zip(U,'Avinash Balaji Chandan Dinesh Avinash'.split(),(10,10,10,10,20),(100,80,45,60,90)))
STUDENT2=Rel('usn name dep_num marks',[r[:3]+((100,) if r[0]==U[4] else r[3:]) for r in STUDENT.rows])   # slides 23-26: last row has marks 100
STUDENT3=Rel('usn name dep_num marks',[(r[0],'arvind',*r[2:]) if r[0]==U[4] else r for r in STUDENT.rows])   # slides 90-92: last name is arvind
SCHED=Rel('Theater MovieTitle Time',[('PVR','FindingNemo','15:00'),('PVR','FindingNemo','18:00'),('Inox','FindingNemo','12:00'),('Inox','Cars','18:00')])   # added rows
# ---------- slides 33-58 ----------
T1=Rel('ID M',[(1,'a'),(2,'b'),(4,'c')]); T2=Rel('ID N',[(2,'p'),(3,'q'),(5,'r')]); T1n=T1.ren('num M')
EMPD=Rel('Emp_ID D_ID',[(121,2),(240,4)]); DEPT=Rel('D_num D_name',[(1,'Sale'),(2,'Account'),(4,'Marketing')])
SAIL=Rel('Sal_ID SalName Rating Age',[(101,'Avinash',200,19),(102,'Balaji',150,18),(103,'Dinesh',150,18)])
RES=Rel('Sal_ID Boat_ID Rdate',[(101,1,'12-1-2016'),(102,2,'18-2-2016'),(103,2,'25-2-2016')])
BOATS=Rel('Boat_ID BoatName Color',[(1,'Kaveri','Blue'),(2,'Ganga','Red')])
# ---------- slides 59-81, 109 ----------
RR=Rel('c1 c2',[('A',1),('B',2),('D',3),('F',4),('E',5)]); SS=Rel('c1 c2',[('A',1),('C',2),('D',3),('E',4)])
STD=Rel('StudNum StudName',[(554,'Avinash'),(555,'Balaji'),(556,'Chandan'),(557,'Dinesh'),(558,'Harish')])
PROJ=Rel('ProjNum ProjArea',[(56,'Java'),(68,'Database'),(75,'Database'),(81,'Database')])
ASG=Rel('StudNum ProjNum',[(554,56),(555,68),(556,75),(556,81),(557,75)])
DA=Rel('sno pno',[('s1','p1'),('s1','p2'),('s1','p3'),('s1','p4'),('s2','p1'),('s2','p2'),('s3','p2'),('s4','p2'),('s4','p4')])
DB1=Rel('pno',[('p2',),('p4',)]); DB2=Rel('pno',[('p1',),('p2',),('p4',)])
COMP=Rel('Student Task',[('Feroz','Database1'),('Feroz','Database2'),('Feroz','Compiler1'),('Eshwar','Database1'),('Sara','Database1'),('Sara','Database2'),('Eshwar','Compiler1')])
DBP=Rel('Task',[('Database1',),('Database2',)])
COMP2=Rel('Student Task',[('F','D1'),('F','D2'),('F','C1'),('E','D1'),('E','C1')]); DBP2=Rel('Task',[('D1',),('D2',)])
ACC=Rel('cid branch_id acct_no balance',[(1,52,'8103','43101.45'),(3,53,'4826','752.80'),(1,53,'7898','48206.10'),(2,59,'2135','468923.06'),(1,59,'1290','456.50'),(2,54,'0073','1006.28')])
BR=Rel('branch_id branch_city',[(51,'Belgaum'),(52,'Bijapur'),(53,'Bommasandra'),(54,'Hubli'),(55,'Bijapur'),(59,'Bommasandra')])
CUST=Rel('cid c_name',[(1,'Harish'),(2,'Triveni'),(3,'Eshwar')])
# ---------- slides 83-103 ----------
CRED=Rel('CustomerName Limit CreditBalance',[('Avinash',2000,500),('Balaji',700,100),('Chandan',1500,1000)])
SP=Rel('SalesPersonID Name',[(504,'Avinash'),(505,'Balaji'),(506,'Chandan')])
TRIP=Rel('SalesPersonID From To Trip-ID',[(504,'Chennai','Delhi',10),(504,'Bangalore','Bombay',11),(505,'Bangalore','Srinagar',12)])
EXP=Rel('Trip-ID Amount',[(10,10000),(11,8000),(12,15000)])
# added rows for schema-only questions
PROJECT=Rel('Pname Pnumber Plocation Dnum',[('Metro',10,'Surat',5),('Canal',20,'Surat',4),('Port',30,'Pune',5)])
DEPARTMENT=Rel('Dname Dnumber Mgr_ssn',[('Research',5,'333'),('Admin',4,'987')])
EMPLOYEE=Rel('Lname Ssn Bdate Address',[('Wong','333','1955-12-08','Houston'),('Wallace','987','1941-06-20','Bellaire'),('Smith','123','1965-01-09','Houston')])
EMPR=Rel('EMP-ID Salary Deduction Years-of-Service',[('E1',40000,3000,4),('E2',60000,5000,10)])
SEE=Rel('Spectator Title',[('Anu','Dangal'),('Bala','Dangal'),('Bala','Cars')]); LIKED=Rel('Spectator Title',[('Anu','Dangal'),('Anu','Lagaan'),('Bala','Cars')])
MOV=Rel('Title Director Actor',[('Dangal','D1','A1'),('Lagaan','D2','A2'),('Cars','D3','A3')]); PRODUCED=Rel('Producer Title',[('Kiran','Dangal'),('Kiran','Lagaan'),('Latha','Cars')])
SCHED2=Rel('Theater Title Time',[('PVR','Dangal',18),('Inox','Cars',15)])
# ---------- slides 104-106 ----------
SUP=Rel('SSN1 SSN2',[('123456789','333445555'),('333445555','888665555'),('999887777','987654321'),('987654321','888665555'),('666884444','333445555'),('453453453','333445555'),('987987987','987654321')])
BORG=Rel('SSN',[('888665555',)])

def agree(r,q,**t):
    """RA result equals SQL result as a set"""
    s=sql(q,**t); assert set(s.rows)==set(r.rows),(q,s.rows,r.rows); return r
A={}
# selection, projection, composition
A['S13']=agree(STUDENT.sel(lambda r:r['marks']>60),'select * from Student where marks > 60',Student=STUDENT)
A['S15']=agree(STUDENT.sel(lambda r:r['name']=='Avinash'),"select * from Student where name='Avinash'",Student=STUDENT)
A['S17']=agree(STUDENT.proj('dep_num'),'select distinct dep_num from Student',Student=STUDENT)
A['S18']=agree(STUDENT.proj('name dep_num'),'select distinct name, dep_num from Student',Student=STUDENT)
A['S19']=agree(A['S13'].proj('name marks'),'select distinct name, marks from Student where marks > 60',Student=STUDENT)
A['S21']=STUDENT.proj('name marks').sel(lambda r:r['marks']>60); assert A['S21']==A['S19']
A['S23']=agree(STUDENT2.sel(lambda r:r['marks']>60).proj('name marks'),'select distinct name, marks from Student where marks > 60',Student=STUDENT2)
assert len(A['S23'].rows)==2 and len(sql('select name, marks from Student where marks > 60',Student=STUDENT2).raw)==3
A['S25']=agree(STUDENT2.sel(lambda r:r['marks']>60).proj('usn name marks'),'select distinct usn, name, marks from Student where marks > 60',Student=STUDENT2); assert len(A['S25'].rows)==3
nemo=lambda f:SCHED.sel(lambda r:r['MovieTitle']=='FindingNemo' and f(r['Time'])).proj('Theater Time')
A['S27']=agree(nemo(lambda t:t>'15:00'),"select Theater, Time from Schedule where MovieTitle='FindingNemo' and Time > '15:00'",Schedule=SCHED); A['S27i']=nemo(lambda t:t>='15:00')
assert A['S27'].rows==[('PVR','18:00')] and len(A['S27i'].rows)==2
# joins
A['X']=agree(T1.x(T2),'select * from table1, table2',table1=T1,table2=T2); assert len(A['X'].rows)==9
A['theta']=T1.x(T2,lambda a,b:a[0]<b[0]); assert len(A['theta'].rows)==6
A['S39']=agree(T1n.eq(T2,'num','ID'),'select * from table1, table2 where num=ID',table1=T1n,table2=T2)
A['S41']=T1n.x(T2).sel(lambda r:r['num']==r['ID']); assert A['S41']==A['S39']
A['S43']=agree(T1.nat(T2),'select * from table1 natural join table2',table1=T1,table2=T2)
A['S43t']=T1.x(T2,lambda a,b:a[0]==b[0]); assert Rel('ID M N',[(r[0],r[1],r[3]) for r in A['S43t'].rows])==A['S43']
A['S36']=EMPD.eq(DEPT,'D_ID','D_num')
for k,f in dict(left=T1.left,right=T1.right,full=T1.full).items(): A[k]=agree(f(T2,'ID','ID'),f'select * from table1 {k} join table2 on table1.ID=table2.ID',table1=T1,table2=T2)
A['i1']=RES.sel(lambda r:r['Boat_ID']==2); A['i2']=A['i1'].proj('Sal_ID'); A['i3']=SAIL.nat(A['i2']); A['i']=agree(A['i3'].proj('SalName'),'select distinct SalName from SAILORS, RESERVES where Boat_ID=2 and SAILORS.Sal_ID=RESERVES.Sal_ID',SAILORS=SAIL,RESERVES=RES)
A['ii1']=BOATS.sel(lambda r:r['Color']=='Red').proj('Boat_ID'); A['ii2']=RES.nat(A['ii1']).proj('Sal_ID'); A['ii']=agree(SAIL.nat(A['ii2']).proj('SalName'),"select distinct SalName from SAILORS natural join RESERVES natural join BOATS where Color='Red'",SAILORS=SAIL,RESERVES=RES,BOATS=BOATS)
A['iii1']=SAIL.sel(lambda r:r['SalName']=='Avinash').proj('Sal_ID'); A['iii2']=RES.nat(A['iii1']).proj('Boat_ID'); A['iii']=agree(BOATS.nat(A['iii2']).proj('Color'),"select distinct Color from SAILORS natural join RESERVES natural join BOATS where SalName='Avinash'",SAILORS=SAIL,RESERVES=RES,BOATS=BOATS)
assert A['i'].rows==A['ii'].rows==[('Balaji',),('Dinesh',)] and A['iii'].rows==[('Blue',)]
# sets
A['un'],A['in'],A['r-s'],A['s-r']=RR.union(SS),RR.inter(SS),RR.diff(SS),SS.diff(RR); assert [len(A[k].rows) for k in ('un','in','r-s','s-r')]==[7,2,3,2]
n=lambda k:ASG.sel(lambda r:r['ProjNum']==k).proj('StudNum')
A['p75'],A['p81'],A['p68']=n(75),n(81),n(68); A['both']=n(75).inter(n(81))
A['S63i']=agree(STD.nat(A['both']),'select StudNum,StudName from STUDENT where StudNum in (select StudNum from A where ProjNum=75) and StudNum in (select StudNum from A where ProjNum=81)',STUDENT=STD,A=ASG)
assert not ASG.sel(lambda r:r['ProjNum']==75 and r['ProjNum']==81).rows and ASG.div(Rel('ProjNum',[(75,),(81,)]))==A['both']
A['not68']=STD.proj('StudNum').diff(n(68)); A['S63ii']=agree(STD.nat(A['not68']),'select * from STUDENT where StudNum not in (select StudNum from A where ProjNum=68)',STUDENT=STD,A=ASG); assert [r[0] for r in A['S63ii'].rows]==[554,556,557,558]
A['wrong68']=ASG.sel(lambda r:r['ProjNum']!=68).proj('StudNum'); assert (558,) not in A['wrong68'].rows
A['dbp']=PROJ.sel(lambda r:r['ProjArea']=='Database').proj('ProjNum'); A['dbs']=ASG.nat(A['dbp']).proj('StudNum'); A['S63iii']=agree(STD.nat(A['dbs']),"select distinct StudNum,StudName from STUDENT natural join A natural join P where ProjArea='Database'",STUDENT=STD,A=ASG,P=PROJ)
A['atleast']=ASG.proj('StudNum'); A['but554']=A['atleast'].diff(Rel('StudNum',[(554,)])); A['S109']=agree(STD.nat(A['but554']),'select distinct StudNum,StudName from STUDENT natural join A where StudNum<>554',STUDENT=STD,A=ASG)
assert A['S63iii'].rows==A['S109'].rows and len(A['S109'].rows)==3
# division
A['d1'],A['d2']=DA.div(DB1),DA.div(DB2); assert A['d1'].rows==[('s1',),('s4',)] and A['d2'].rows==[('s1',)]
DIV='''select distinct {x} from {r} a where not exists (select * from {s} b where not exists (select * from {r} c where c.{x}=a.{x} and c.{y}=b.{y}))'''
A['S74']=agree(COMP.div(DBP),DIV.format(x='Student',y='Task',r='C',s='D'),C=COMP,D=DBP); assert A['S74'].rows==[('Feroz',),('Sara',)]
def five(r,s,x):
    a=r.proj(x); b=a.x(s); c=b.diff(r.proj(x+' '+' '.join(s.head))); d=c.proj(x); return a,b,c,d,a.diff(d)
A['S76']=five(COMP2,DBP2,'Student'); assert A['S76'][4]==COMP2.div(DBP2) and A['S76'][4].rows==[('F',)]
import random
rnd=random.Random(7)
for _ in range(3000):   # the five steps equal division on random small relations too
    r=Rel('x y',[(rnd.randrange(4),rnd.randrange(4)) for _ in range(rnd.randrange(9))]); s=Rel('y',[(rnd.randrange(4),) for _ in range(rnd.randrange(1,4))]); assert five(r,s,'x')[4].same(r.div(s))
A['BommB']=BR.sel(lambda r:r['branch_city']=='Bommasandra').proj('branch_id'); A['CB']=CUST.nat(ACC).proj('c_name branch_id'); A['CBid']=ACC.proj('cid branch_id')
A['S77']=A['CB'].div(A['BommB']); assert A['S77'].rows==[('Harish',)] and CUST.nat(A['CBid'].div(A['BommB'])).proj('c_name')==A['S77']
C2=Rel('cid c_name',CUST.rows+[(4,'Triveni')]); AC2=Rel(ACC.head,ACC.rows+[(4,53,'9001','10.00')])   # two customers with one name
assert ('Triveni',) in C2.nat(AC2).proj('c_name branch_id').div(A['BommB']).rows and AC2.proj('cid branch_id').div(A['BommB']).rows==[(1,)]
assert not RES.proj('Sal_ID Boat_ID').div(BOATS.proj('Boat_ID')).rows
# Surat
A['t1']=PROJECT.sel(lambda r:r['Plocation']=='Surat'); A['t2']=A['t1'].eq(DEPARTMENT,'Dnum','Dnumber'); A['t3']=A['t2'].eq(EMPLOYEE,'Mgr_ssn','Ssn'); A['t4']=A['t3'].proj('Pnumber Dnum Lname Address Bdate')
agree(A['t4'],"select Pnumber,Dnum,Lname,Address,Bdate from PROJECT,DEPARTMENT,EMPLOYEE where Plocation='Surat' and Dnum=Dnumber and Mgr_ssn=Ssn",PROJECT=PROJECT,DEPARTMENT=DEPARTMENT,EMPLOYEE=EMPLOYEE)
A['S87']=Rel('CustomerName Limit−CreditBalance',[(c,l-b) for c,l,b in CRED.rows]); assert [r[1] for r in A['S87'].rows]==[1500,600,500]
A['S89']=Rel('EMP-ID Net_salary Bonus Tax',[(e,s-d,2000*y,s*25//100) for e,s,d,y in EMPR.rows])
avg=lambda k:(lambda g:sum(r[k] for r in g)/len(g))
A['agg']=STUDENT3.group('','COUNT_usn AVERAGE_marks',len,avg('marks')); A['grp']=STUDENT3.group('dep_num','dep_num COUNT_usn AVERAGE_marks',len,avg('marks'))
assert A['agg'].rows==[(5,75.0)] and A['grp'].rows==[(10,4,71.25),(20,1,90.0)]==sql('select dep_num,count(usn),avg(marks) from S group by dep_num',S=STUDENT3).rows
A['mini']=TOOK.group('sid','sid COUNT_course',len)
A['e1']=TRIP.sel(lambda r:r['SalesPersonID']==504); A['e2']=A['e1'].proj('Trip-ID'); A['e3']=EXP.nat(A['e2']); A['e']=Rel('SUM_Amount',[(sum(r[1] for r in A['e3'].rows),)]); assert A['e'].rows==[(18000,)]==sql('select sum(Amount) from EXPENSE natural join TRIP where SalesPersonID=504',EXPENSE=EXP,TRIP=TRIP).rows
A['g1']=EXP.sel(lambda r:r['Amount']>10000); A['g']=agree(TRIP.nat(A['g1']),'select TRIP.*,Amount from TRIP natural join EXPENSE where Amount>10000',TRIP=TRIP,EXPENSE=EXP); A['ge']=TRIP.nat(EXP.sel(lambda r:r['Amount']>=10000)); assert len(A['g'].rows)==1 and len(A['ge'].rows)==2
A['h1']=TRIP.sel(lambda r:r['To']=='Delhi'); A['h2']=A['h1'].proj('SalesPersonID'); A['h']=agree(SP.nat(A['h2']),"select distinct SalesPersonID,Name from SP natural join TRIP where \"To\"='Delhi'",SP=SP,TRIP=TRIP); assert A['h'].rows==[(504,'Avinash')]
A['likes']=LIKED.diff(SEE); A['S101a']=agree(A['likes'].proj('Spectator'),'select Spectator from (select Spectator,Title from Liked except select Spectator,Title from See)',Liked=LIKED,See=SEE); A['likew']=LIKED.proj('Spectator').diff(SEE.proj('Spectator')); assert A['S101a'].rows==[('Anu',)] and not A['likew'].rows
A['nott']=MOV.proj('Title').diff(SCHED2.proj('Title')); A['S101b']=agree(PRODUCED.nat(A['nott']).proj('Producer'),'select distinct Producer from Produced where Title in (select Title from Movies except select Title from Schedule)',Produced=PRODUCED,Movies=MOV,Schedule=SCHED2); assert A['S101b'].rows==[('Kiran',)]
P2=Rel('Producer Title',PRODUCED.rows+[('Latha','Barfi')]); assert ('Latha',) not in P2.nat(A['nott']).proj('Producer').rows and ('Latha',) in P2.diff(P2.nat(SCHED2.proj('Title'))).proj('Producer').rows   # a produced film that is not in Movies
A['R1']=SUP.eq(BORG,'SSN2','SSN').proj('SSN1'); A['R2']=SUP.eq(A['R1'].ren('SSN'),'SSN2','SSN').proj('SSN1'); A['R']=A['R1'].union(A['R2']); assert [len(A[k].rows) for k in ('R1','R2','R')]==[2,5,7]

# ---------- original practice ----------
P={}
P['H']=Rel('RoomNo Block',[(101,'A'),(102,'A'),(201,'B')]); P['O']=Rel('RoomNo StudentName',[(101,'Isha'),(101,'Karan'),(201,'Dev')])
P['1n']=P['H'].nat(P['O']); P['1l']=P['H'].left(P['O'],'RoomNo','RoomNo'); agree(P['1l'],'select * from H left join O on H.RoomNo=O.RoomNo',H=P['H'],O=P['O'])
P['T1']=Rel('P Q',[(10,'a'),(10,'b'),(20,'a'),(30,'c')]); P['T2']=Rel('P Q',[(10,'a'),(20,'b'),(30,'c')])
P['2a']=P['T1'].diff(P['T2']); P['2b']=P['2a'].proj('P'); P['2c']=P['T1'].proj('P').diff(P['T2'].proj('P')); P['2d']=P['T1'].nat(P['T2']); P['2e']=P['T1'].x(P['T2'],lambda a,b:a[1]==b[1] and a[0]<b[0])
P['MEM']=Rel('Mid Mname',[('M1','Isha'),('M2','Karan'),('M3','Dev')]); P['BOOK']=Rel('Bid Subject',[('B1','AI'),('B2','Maths'),('B3','AI')]); P['BOR']=Rel('Mid Bid',[('M1','B1'),('M1','B2'),('M2','B1'),('M2','B3'),('M3','B2')])
s=lambda x:P['BOR'].nat(P['BOOK'].sel(lambda r:r['Subject']==x)).proj('Mid'); P['3x'],P['3y']=s('AI'),s('Maths'); P['3b']=P['3x'].inter(P['3y']); P['3']=agree(P['MEM'].nat(P['3b']).proj('Mname'),"select Mname from MEM where Mid in (select Mid from BOR natural join BOOK where Subject='AI') and Mid in (select Mid from BOR natural join BOOK where Subject='Maths')",**{k:P[k] for k in ('MEM','BOOK','BOR')}); assert P['3'].rows==[('Isha',)]
P['DOC']=Rel('Did Dname',[('D1','Rao'),('D2','Sen'),('D3','Iyer')]); P['VIS']=Rel('Vid Did Fee',[('V1','D1',500),('V2','D1',700),('V3','D2',400)])
P['4a']=P['VIS'].group('Did','Did COUNT_Vid SUM_Fee',len,lambda g:sum(r['Fee'] for r in g)); agree(P['4a'],'select Did,count(Vid),sum(Fee) from VIS group by Did',VIS=P['VIS']); P['4b']=P['DOC'].proj('Did').diff(P['VIS'].proj('Did')); P['4c']=P['DOC'].nat(P['4b']).proj('Dname'); assert P['4c'].rows==[('Iyer',)]
P['EMP']=Rel('Eid Ename',[('E1','Tara'),('E2','Umar'),('E3','Vani')]); P['CERT']=Rel('Eid Skill',[('E1','Python'),('E1','SQL'),('E1','Git'),('E2','SQL'),('E3','Python'),('E3','SQL')]); P['NEED']=Rel('Role Skill',[('Analyst','Python'),('Analyst','SQL'),('Tester','Git')])
P['5n']=P['NEED'].sel(lambda r:r['Role']=='Analyst').proj('Skill'); P['5q']=P['CERT'].div(P['5n']); P['5']=P['EMP'].nat(P['5q']).proj('Ename'); P['5s']=five(P['CERT'],P['5n'],'Eid'); assert P['5'].rows==[('Tara',),('Vani',)] and P['5s'][4]==P['5q']
SQ5="select Ename from EMP where not exists (select * from NEED where Role='Analyst' and not exists (select * from CERT where CERT.Eid=EMP.Eid and CERT.Skill=NEED.Skill))"; agree(P['5'],SQ5,EMP=P['EMP'],CERT=P['CERT'],NEED=P['NEED'])
P['REST']=Rel('Rid Rname Area',[('R1','Udupi','Jayanagar'),('R2','Truffles','Koramangala'),('R3','Meghana','Jayanagar')]); P['ORD']=Rel('Oid Cust Rid Amount',[('O1','Isha','R1',300),('O2','Karan','R2',900),('O3','Isha','R3',600),('O4','Karan','R1',200)])
o,r=P['ORD'],P['REST']; jay=r.sel(lambda x:x['Area']=='Jayanagar').proj('Rid'); P['6i']=o.sel(lambda x:x['Amount']>300).proj('Oid Cust'); P['6ii']=o.nat(jay).proj('Cust'); P['6iii']=o.group('Cust','Cust SUM_Amount',lambda g:sum(x['Amount'] for x in g)); P['6ivj']=jay; P['6iv']=o.proj('Cust Rid').div(jay); P['6v']=o.proj('Cust').diff(o.nat(r.sel(lambda x:x['Area']=='Koramangala').proj('Rid')).proj('Cust'))
assert P['6iv'].rows==[('Isha',)]==P['6v'].rows and P['6i'].rows==[('O2','Karan'),('O3','Isha')]
if __name__=='__main__':
    print('Unit 2: all relational results computed, SQL agrees'); [print(k,v.rows if isinstance(v,Rel) else [x.rows for x in v]) for k,v in {**A,**{'P'+a:b for a,b in P.items() if a[0].isdigit()}}.items() if len(str(k))<9 and k!='X']
