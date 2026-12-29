"""Independently tie compact Kummer evaluations to previously exact source-target Frobenius tests."""
import json,pathlib
here=pathlib.Path(__file__).resolve().parent
U={}
for line in (here/'unique_factors.log').read_text().splitlines():
 a=line.split()
 if len(a)<9 or not a[0].isdigit():continue
 p,b,t,x,y=map(int,[a[0],a[1],a[2],a[5],a[6]])
 assert abs(t)==x*y
 e2=int(a[8]);assert e2==p*(x*x+y*y)-2*p*p
 U[p,b]=sorted([x,y])
D=json.loads((here/'even_relation_tests.json').read_text())
C1=C2=0
for q in D['tests']:
 p,b,w=q['p'],q['b'],q['w'];a,c=q['traces']
 assert U[p,b]==sorted([abs(a),abs(c)])
 if a==c:C1+=1
 elif (a-c)%9:C2+=1
print('even rows exactly linked to unique full factors',len(D['tests']),'equal trace rows',C1,'valuation1 rows',C2)
V={}
for line in (here/'inert_prime_scan.log').read_text().splitlines():
 q=line.split()
 if not line.endswith('PASS'):continue
 p,b,a,s,t=int(q[0]),int(q[1]),int(q[3]),int(q[5]),int(q[8])
 assert a==t;V[p,b]=a
D=json.loads((here/'norm_test_rows.json').read_text())
for q in D['rows']:
 p,b,a=q['p'],q['b'],q['a'];assert V[p,b]==a
 t=a*pow(p,-1,9)%9
 if t%3==1:t=-t%9
 assert (t-2)%3==0 and (t-2)//3==q['norm']
print('odd rows exactly linked to inert source/target traces',len(D['rows']))
