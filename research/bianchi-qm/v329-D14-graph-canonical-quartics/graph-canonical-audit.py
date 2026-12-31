"""Verify plane quartic smoothness and compare rational odd theta characteristics at p=101."""
from pathlib import Path
import subprocess,sys,ast,os
D=Path(__file__).resolve().parent
lines=[];p=101
for e,tag in enumerate(['plus','minus']):
 lg=D/f'graph-canonical-{tag}.log'
 row=next(l for l in lg.read_text().splitlines() if l.startswith('canonical quartic monomials'))
 coeff=ast.literal_eval(row.split(' coeff ')[1].split('~')[0]); mons=ast.literal_eval(row.split(' coeff ')[0].split('monomials ')[1])
 f='+'.join(f'{c}*x^{i}*y^{j}*z^{k}' for c,(i,j,k) in zip(coeff,mons))
 lines.append(f'F=Mod(1,101)*({f});' + r'''f=subst(F,z,1);dx=deriv(f,x);dy=deriv(f,y);rx=polresultant(f,dx,x);ry=polresultant(f,dy,x);C=gcd(rx,ry);print("affine resultant common ",lift(C)); if(poldegree(C,y)>0,error("need separate affine roots"));d1=subst(subst(deriv(F,x),z,0),y,1);d2=subst(subst(deriv(F,y),z,0),y,1);d3=subst(subst(deriv(F,z),z,0),y,1);if(poldegree(gcd(d1,gcd(d2,d3)),x)>0,error("singular at infinity"));if(vector(3,j,subst(subst(subst(deriv(F,[x,y,z][j]),x,1),y,0),z,0))==[0,0,0],error("singular last point"));''')
 r=subprocess.run([sys.executable,str(D/'graph-bitangent-test.py'),str(p),str(e),str(lg)],text=True,capture_output=True)
 assert not r.stderr and r.stdout.split()[4]==str([8,4][e]),r
 print(r.stdout.strip())
lines+=['t=1/4; L=t*(1+16*x^2)*(1+3*x)^4+5*(1-x+17*x^2-13*x^3)^2; d=factormod(L,101);print("t=1/4 sextic degrees ",vector(matsize(d)[1],i,poldegree(d[i,1])));','print("PASS");']
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq'],input='\n'.join(lines),text=True,capture_output=True)
print(r.stdout);assert not r.stderr,r.stderr
