"""Disprove torsion for the rational canonical divisor K-4P on C+ by exact local jets modulo 101."""
from pathlib import Path
import sys,os,subprocess,json
D=Path(__file__).resolve().parent;p=101;R=json.loads((D/'graph-equations.json').read_text())
prog=(D/'graph-canonical.py').read_text().split('gp="p="')[1].split('r"""')[1].split('rel(d)')[0]
tail=r'''
s=s0+O(w^18);for(j=1,5,s-=subst(subst(F,z,h0+w),x,s)/subst(subst(Dx,z,h0+w),x,s));ck(valuation(subst(subst(F,z,h0+w),x,s),w)>=16,"Hensel");
U=vector(3,i,subst(subst(Q[i],z,h0+w),x,s)/subst(subst(Dx,z,h0+w),x,s));sm=matrix(5,3,i,j,polcoef(U[j],i-1,w));print("canonical first jet pivots ",matindexrank(sm)[1]);dtest(d,o)={my(v=List(),m);for(i=0,d,for(j=0,d-i,listput(v,U[1]^i*U[2]^j*U[3]^(d-i-j))));v=Vec(v);m=matrix(o,#v,i,j,polcoef(v[j],i-1,w));print("degree ",d," vanishing orders first pivot rows (one-based) ",matindexrank(m)[1]," rank ",matrank(m));return(matrank(m));};
if(e==0,ck(dtest(2,8)==6,"2K not equivalent to 8P"),dtest(2,8);dtest(4,16));print("PASS");
'''
for e in [0,1]:
 v=[[n%p for n in r] for r in R[e]]
 s='p=101;e='+str(e)+';C='+str(v)+';F=Pol(vector(61,i,Mod(1,p)*Polrev(C[i],z)),x);\n'+prog
 s+='h0=Mod('+['25/676','-9/28'][e]+',p);s0=Mod('+['8660/13','2820'][e]+',p);\n'+tail
 u=subprocess.run([os.environ.get('GP','tools-pari/installed/usr/bin/gp'),'-fq','-s','800M'],input=s,text=True,capture_output=True)
 print('sign',['+','-'][e],u.stdout,flush=True);assert not u.stderr,u.stderr
