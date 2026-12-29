\\ Exact rational map identity, good reduction, known point.
Pg=y^6+2*y^5+y^4-188*y^3-169*y^2+190*y+9311;
nfg=nfinit(Pg);
wg=2*Mod((y^3+y^2+y-89)/(2*y+10),Pg)-1; jg=(-787+168*wg)/1849;
zg=nfroots(nfg,x^3+4*jg*x-4*jg*jg)[1]; mg=nfroots(nfg,x^2+3*zg^2+16*jg)[1];
if(wg^2!=-19||zg^3+4*jg*zg-4*jg*jg||mg^2+3*zg^2+16*jg,error("field relations"));
conic(u,t)=[4*u^2+3*jg*t^2,4*u*(3*u-2*t),4*t*(3*u-2*t)];
v=conic(x,1); bb=v[1];cc=v[2];dd=v[3];
M=[0,0,0,jg;1,0,0,-2*jg;0,1,0,0;0,0,1,0];
F=-matdet(bb*M+cc*M^2+dd*(M^3+3*jg/2*matid(4)));
Npoly= jg*(16*bb^4+48*bb^3*dd*jg-32*bb^2*dd^2*jg-32*bb*cc^3*jg+64*bb*cc^2*dd*jg+72*bb*cc*dd^2*jg^2-32*bb*dd^3*jg^2-16*cc^4*jg-96*cc^3*dd*jg^2+120*cc^2*dd^2*jg^2-64*cc*dd^3*jg^2+3*dd^4*jg^3+16*dd^4*jg^2)/16;
if(F!=Npoly,error("norm polynomial mismatch"));
A=bb+dd*zg/2; B=cc-dd*jg/zg;
D=-2*zg*(A^2+zg*B^2)-16*jg*A*B-2*mg*(A^2-zg*B^2);
N=-4*zg^2*A*B-8*jg*(A^2+zg*B^2);
if(D==0||N==0,error("rational map not defined generically"));
if(64*zg^2*F*D^2+N^4+zg*N^2*D^2+zg^2*D^4!=0,error("quartic map failed"));
\\ Check the other choice of m as well.
D2=-2*zg*(A^2+zg*B^2)-16*jg*A*B+2*mg*(A^2-zg*B^2);
if(D2==0||64*zg^2*F*D2^2+N^4+zg*N^2*D2^2+zg^2*D2^4!=0,error("other m fails"));
\\ Verify the final 2-isogeny identity as identity in the rational X coordinate.
T=(x-zg+zg^2/x);
if(x*(x^2-zg*x+zg^2)*(1-zg^2/x^2)^2!=T*(T^2+2*zg*T-3*zg^2),error("2-isogeny failed"));
print("Exact norm determinant, both quartic maps and final 2-isogeny identities verified");
vr=(12+7*wg)/43;b0=conic(2/3,1)[1];
if(vr^2!=jg || subst(F,x,2/3)!=(b0^2*vr)^2 || b0*vr==0,error("known point"));
print("Both known points exact");
\\ Field embedding at the chosen degree-one place: j integer modulo 83, determinant octic.
p=83; wres=75; if((wres^2+19)%p,error("w residue"));
jp=(-787+168*Mod(wres,p))/1849;
vv=[4*x^2+3*jp,4*x*(3*x-2),4*(3*x-2)];
M=[0,0,0,jp;1,0,0,-2*jp;0,1,0,0;0,0,1,0];
fp=-matdet(vv[1]*M+vv[2]*M^2+vv[3]*(M^3+3*jp/2*matid(4)));
if(poldegree(fp)!=8||poldegree(gcd(fp,deriv(fp)))!=0,error("bad reduction hyperelliptic"));
print("p83 good reduction: octic ascending ",vector(9,i,lift(polcoef(fp,i-1))),", derivative resultant ",lift(polresultant(fp,deriv(fp))),", gcd ",lift(gcd(fp,deriv(fp))));
zr=nfroots(nfinit(Pg),x^3+4*jg*x-4*jg*jg);
for(i=1,3,zz=Mod([36,50,80][i],p);if(zz^3+4*jp*zz-4*jp*jp||zz==0,error("bad z mod83")));
print("All three E models good at p83 (z unit and p not 2 or 3)");
