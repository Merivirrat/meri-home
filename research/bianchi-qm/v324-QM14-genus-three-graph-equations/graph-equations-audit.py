"""Independent arithmetic check in finite fields; exact specializations at the ends."""
import os,sys,json,subprocess,hashlib
from pathlib import Path
dd=Path(__file__).resolve().parent
raw=(dd/"graph-equations.json").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="a8480a5fccd8da73aba7db35662af2622fb8f8925fa7474430e55f6fbb6d83da"
P=json.loads(raw)
# Pass actual monic equations to GP. The verifier uses no complex root approximation, no
# integration/interpolation and no use of the root order or parity chosen by generator.
s="data="+json.dumps(P,separators=(",",":"))+";\n"+r"""
ck(c,s)=if(!c,error(s));
poly(s,k)=sum(i=1,61,subst(Polrev(data[s][i],z),z,k)*x^(61-i));
f=(z+8)^2*(z^3+24*z^2+692*z-5488); C=2000000000000; H(t)=16*t^2+13*t+8;
ck(poldisc(f-200000*z*t,z)==-80*C^2*t*H(t)^2,"discriminant");
FEND(s,h)=subst(poly(s,h),x,-680);
for(s=1,2,print("identity at h=0,1/4; parity ",s," : ",[FEND(s,0)==0,FEND(s,1/4)==0]));
ck(FEND(2,0)==0 && FEND(2,1/4)==0,"signed identity");
PP=[97,101,167,211];for(ip=1,#PP,p=PP[ip]; E=ffgen(ffinit(p,12,'v)); ct=0; for(h=42,p-1,st=(1-70*h+392*h^2)*E^0/2;pt=(1+28*h)^2*E^0/16;tt=polrootsmod(z^2-st*z+pt,E);if(#tt!=2,next);Z=vector(2,j,polrootsmod(f-200000*tt[j]*z,E));if(#Z[1]!=5 || #Z[2]!=5,next);W=prod(j=1,2,prod(i=2,5,prod(k=1,i-1,Z[j][i]-Z[j][k])));ww=5*C^2*4*(1+28*h)*H(tt[1])*H(tt[2]);ck(W==ww || W==-ww,"relative orientation");if(!ww,next);F=[1,1];for(n=1,120,vp=numtoperm(5,n-1);idx=if(sign(permsign(vp))*W==ww,1,2);D=sum(i=1,5,Z[1][i]*Z[2][vp[i]]);F[idx]*=(x-D));for(j=1,2,ck(F[j]==E^0*poly(j,h),"finite model"));ct++;print("p ",p," h ",h," both equations exact");if(ct==3,break));ck(ct==3,"three held-out parameters"));
print("PASS");
"""
r=subprocess.run([os.getenv("GP","tools-pari/installed/usr/bin/gp"),"-fq"],input=s,text=True,capture_output=True)
if r.stderr: print(r.stderr); raise SystemExit(1)
print(r.stdout.strip())
assert r.stdout.rstrip().endswith("PASS")
