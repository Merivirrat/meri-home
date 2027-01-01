from pathlib import Path
import ast,collections
D=Path(__file__).parent
scope={a:{x.split('\t')[0] for x in (D/f'scope{a}.tsv').read_text().splitlines()[1:] if x} for a in ('31','59')}
def read(name):
 for l in (D/name).read_text().splitlines():
  if l and l[0].isdigit():yield l.split('\t')
R={(d,l):dict(ast.literal_eval(r)) for d,l,r in read('resolvent-audit.log')}
Q={(d,l):set(ast.literal_eval(r)) for d,l,r in read('relative-audit.log')}
S3={(d,l):ast.literal_eval(row[-1]) for row in read('screen3.log') for d,l in [row[:2]]}
C=collections.defaultdict(collections.Counter)
data=[];a2=set();a3=set()
for d,l,pids,cv,jv,O4,O3,A4 in read('screen.log'):
 E4={o[0] for o in ast.literal_eval(O4) if o[1]==4}
 A4=set(ast.literal_eval(A4));V4=E4-A4
 assert Q[d,l]==E4 and A4=={x for x in E4 if R[d,l][x]!=0},(d,l)
 C[d]['curves']+=1;C[d]['A4_curves']+=bool(A4);C[d]['A4_places']+=len(A4)
 C[d]['V4_curves']+=bool(V4);C[d]['V4_places']+=len(V4)
 C[d]['both_curves']+=bool(A4 and V4);C[d]['union_curves']+=bool(E4);C[d]['union_places']+=len(E4)
 if d in scope:
  if E4:a2.add((d,l))
  if S3[d,l]:a3.add((d,l))
  data.append([d,l,','.join(map(str,sorted(A4))),','.join(map(str,sorted(V4))),','.join(map(str,S3[d,l]))])
assert {l for d,l,*_ in data if d=='31'}==scope['31']
assert {l for d,l,*_ in data if d=='59'}==scope['59']
assert len(data)==332
assert (C['31']['A4_curves'],C['31']['V4_curves'],C['31']['both_curves'],C['31']['union_curves'],C['31']['union_places'])==(104,34,12,126,162)
assert (C['59']['A4_curves'],C['59']['V4_curves'],C['59']['union_curves'],C['59']['union_places'])==(2,12,14,14)
assert a3=={('59','1107.2-a'),('59','1107.7-a')}
assert len(a2)==140 and not a2&a3
for d in ('31','59','4'):print(d,dict(C[d]))
print('PASS exact full scope and independent ramification/resolvent checks')
print('2-pruning',len(a2),'3-pruning',len(a3),'union',len(a2|a3))
with (D/'orientation-sieve.tsv').open('w') as f:
 f.write('abs_disc\tlabel\tA4_at_2\tV4_at_2\tS3_at_3\n')
 for row in sorted(data):f.write('\t'.join(row)+'\n')
