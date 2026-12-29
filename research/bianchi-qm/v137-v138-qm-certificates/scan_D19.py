"""Reproduce the field-19 scan from the pinned JohnCremona/bianchi-data file.
Usage: python scan_D19.py newforms.19.1-15000 > catalog-D19-results.csv
Source: https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.19.1-15000
"""
import sys,pathlib,hashlib,ast,math,csv,sympy as s
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7471bdf4e62a258a012d0d99c18905ea3de1d7f5'
seq=[]
for p in s.primerange(2,2000):
 k=s.kronecker_symbol(-19,p)
 if k==1:seq.extend([(p,p,1),(p,p,1)])
 elif k==0:seq.append((p,p,0))
 else:seq.append((p*p,p,-1))
seq.sort()
def U(a,p):
 x,y=2,a
 for _ in range(2,13):x,y=y,a*y-p*x
 return y
writer=csv.writer(sys.stdout,lineterminator='\n')
writer.writerow(['label','bc','cm','gcd_U12','rad','n_nonzero'])
n=0
for line in raw.decode().splitlines():
 if not line.strip():continue
 v=line.split()
 try:a=ast.literal_eval(v[-1])
 except:continue
 if not isinstance(a,list) or not all(isinstance(x,int)for x in a):continue
 a=a[:100];N=int(v[1].split('.')[0]);G=0;nz=0
 for j,u in enumerate(a):
  norm,p,k=seq[j]
  if N%p:assert u*u<=4*norm
  if j+1<len(a) and k==1 and seq[j+1]==seq[j] and (j==0 or seq[j-1]!=seq[j]) and N%p:
   d=U(u,p)-U(a[j+1],p);G=math.gcd(G,p*d);nz+=d!=0
 rad=math.prod(s.factorint(G))if G else 0
 writer.writerow(['-'.join(v[:3]),v[5],v[6],G,rad,nz]);n+=1
assert n==3983
