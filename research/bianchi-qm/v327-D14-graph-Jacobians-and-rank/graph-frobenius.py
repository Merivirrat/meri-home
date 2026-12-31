"""Exact characteristic polynomials, all potential root-of-unity ratios, subfields."""
from pathlib import Path
import os,sys,subprocess
D=Path(__file__).resolve().parent
track={}
for l in (D/'graph-normalize.log').read_text().splitlines():
 a=l.split();p,n,eps,N=int(a[1]),int(a[2]),a[3],int(a[4]);track.setdefault((p,eps),{})[n]=N
out=[]
for (p,e),tab in track.items():
 assert len(tab)==3
 S=[p**i+1-tab[i] for i in range(1,4)];a,b,c=S
 assert (a*a-b)%2==0;d=(a*a-b)//2;assert (a*d-a*b+c)%3==0;f=(a*d-a*b+c)//3
 P=str([p**3,-p*p*a,p*d,-f,d,-a,1])
 out.append(f'P=Polrev({P},x);print("p{p}{e}: ",P,"; #J ",subst(P,x,1));'+r''' if(polisirreducible(P),R=polresultant(P,subst(P,x,x*z),x);for(m=2,1800,if(eulerphi(m)<=30&&gcd(R,polcyclo(m,z))!=1,error("nontrivial root of unity")));G=apply(t->[poldegree(t),nfdisc(t)],nfsubfields(P,,1));print("stable powers, fields ",G));''')
r=subprocess.run([os.getenv("GP","tools-pari/installed/usr/bin/gp"),"-fq"],input='\n'.join(out+['print("PASS")']),text=True,capture_output=True)
assert not r.stderr,r.stderr
print(r.stdout,end='');assert 'PASS' in r.stdout
