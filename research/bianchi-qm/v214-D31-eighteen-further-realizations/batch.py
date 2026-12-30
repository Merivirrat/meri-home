from pathlib import Path
import json,ast,itertools
rows={}
for l in Path('targets.txt').read_text().splitlines():
 t=l.split();rows[t[1]+'-'+t[2]]=json.loads(t[-1])
P=ast.literal_eval(Path('primes.txt').read_text())
levels={}
for l in Path('levels.log').read_text().splitlines():
 lev=l.split()[0];s=ast.literal_eval(l.split(' S ')[1].split(' G ')[0]);g=ast.literal_eval(l.split(' G ')[1].split(' M ')[0]);m=ast.literal_eval(l.split(' M ')[1].replace(';','],[').replace('[','[[',1)[:-1]+']]')
 levels[lev]=(s,g,m)
Cache={}
def table(p):
 if p in Cache:return Cache[p]
 chars=[0]*p
 for x in range(1,p):chars[x]=1 if pow(x,(p-1)//2,p)==1 else -1
 out=[None]*p
 for h in range(1,p):
  j=pow(h+16,3,p)*pow(h,-1,p)%p
  if j in(0,1728%p) or (h+64)%p==0:continue
  out[h]=abs(sum(chars[(x*x*x+(h+64)*x*x+16*(h+64)*x)%p] for x in range(p)))
 Cache[p]=out;return out
for lev,(S,G,M) in levels.items():
 labs=[l for l in rows if l.split('-')[0]==lev];full=(1<<len(labs))-1;n=len(S);support={(p,b) for p,b,f,e in S};probes=[]
 for i,(q,b,p,f) in enumerate(P):
  if p==2 or f!=1 or (p,b) in support:continue
  a=(-b)%p;gg=[(u+v*a)%p for u,v in G]
  if not all(gg):continue
  mask=[0]*p
  for h,T in enumerate(table(p)):
   if h:mask[h]=full if T is None else sum((abs(rows[l][i])==T)<<r for r,l in enumerate(labs))
  powers=[{e:pow(g,e,p) for e in range(-100,101)} for g in gg]
  probes.append((sum(bool(x) for x in mask)/p,p,mask,powers,i))
 probes.sort(key=lambda v:(v[0],v[1],v[4]))
 domains=[]
 for p,b,f,e in S:
  if p==2:domains.append(range(-20,0) if e==1 else range(0,13))
  else:domains.append([v for v in range(-12,13) if v or e>1])
 counts=[0]*len(probes);raw=0;matches=[]
 for V in itertools.product(*domains):
  rest=V[1:];z=V[0]-sum(x*y for x,y in zip(M[0][1:],rest))
  if z%3:continue
  for s in [0,1]:
   e=(z//3,*rest,s);raw+=1;bits=full
   for k,(_,p,mask,powers,i) in enumerate(probes):
    h=1
    for j in range(n+1):h=h*powers[j][e[j]]%p
    bits &= mask[h]
    if not bits:break
    counts[k]+=1
   if bits:
    labs1=[l for j,l in enumerate(labs) if bits>>j&1];matches.append((e,labs1))
 print(lev,'raw',raw,'counts',counts[:12],'matches',len(matches),flush=True)
 for e,l in matches:print('hit',lev,list(e),l,flush=True)
