import json,hashlib,re,math,collections
from pathlib import Path
full=json.loads(Path('full.json').read_text());
# Independent sieve: count norms in increasing order, p one/two times for
# ramification/splitting, p² once for inertia. The order among split primes
# is immaterial for the inert test, where only one ideal has that norm.
from sympy import primerange, kronecker_symbol
pr=list(map(int,primerange(2,500000)))
cache={}
def indices(D,m):
 key=(D,m)
 if key not in cache:
  if m==0:return {}
  out=[];ranks=collections.Counter();c=0;waiting=[]
  import heapq
  for p in pr:
   while waiting and waiting[0]<=p:heapq.heappop(waiting);c+=1
   typ=int(kronecker_symbol(-D,p))
   if typ==0:ranks[p]+=1;c+=1
   elif typ==1:ranks[p]+=2;c+=2
   else:ranks[p*p]+=1;out.append(p);heapq.heappush(waiting,p*p)
   if c>=m:break
  assert c>=m,(D,m,p)
  cursor=0;ri={};out=set(out)
  for q,k in sorted(ranks.items()):
   if cursor+k>m:break
   root=math.isqrt(q)
   if root*root==q and root in out:ri[cursor]=root
   cursor+=k
  cache[key]=ri
 return cache[key]
A=collections.Counter();bad=[];hasse=[];labels=set();pat=re.compile(r'\s+x\s+\[([^\]]*)\]\s*$')
for e in full:
 raw=(Path('cache')/Path(e['path']).name).read_bytes();assert len(raw)==e['size'] and hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==e['sha']
 if not Path(e['path']).name.startswith('newforms.'):continue
 for idx,line in enumerate(raw.decode().splitlines(),1):
  match=pat.search(line)
  if not match:continue
  vals=match.group(1).strip();a=[int(x.strip()) for x in vals.split(',')] if vals else []
  w=line[:match.start()].split();assert w[4]=='2',line[:80];D=int(w[0].split('.')[2]);norm=int(w[1].split('.')[0]);label='-'.join(w[:3]);assert label not in labels,label;labels.add(label)
  A['rows']+=1; good=w[5:7]==['0','0'];A['genuine']+=good
  for i,p in indices(D,len(a)).items():
   if p==2 or norm%p==0:continue
   t=a[i];A['good_inert_tests']+=1;A['genuine_good_inert_tests']+=good
   if abs(t)>2*p:hasse.append((label,p,t));continue
   if (t==0 and p%4==1) or (abs(t)==p and p%3==1):bad.append((label,w[5],w[6],p,p*p,t,i+1,idx,e['sha']))
ref=[tuple(v) for e in json.loads(Path('result-520.json').read_text()) for v in e['bad']]
assert sorted(bad)==sorted(ref),(len(bad),len(ref),sorted(set(bad)-set(ref))[:5]);assert A['rows']==sum(e['rows'] for e in json.loads(Path('result-520.json').read_text()));assert A['genuine']==sum(e['genuine'] for e in json.loads(Path('result-520.json').read_text()))
print('PASS 519 pinned data blobs plus schema; independent integer parser and norm indexing; distinct labels',len(labels));print(dict(A));print('Hasse failures',len(hasse));print('Waterhouse forbidden',len(bad),collections.Counter((x[1],x[2],x[3],x[5]) for x in bad));assert not hasse
