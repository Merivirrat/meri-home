ck(c,s)=if(!c,error(s));
mon(q)=q/pollead(q,x);
F5=5*(1+36*x+1024*x^2)*(1+24*x+692*x^2-5488*x^3);
an=(1+8*x)^2*(1+24*x+692*x^2-5488*x^3);ad=12500*x^4;
bn=(1+8*x)*(1+22*x+394*x^2-1372*x^3+10976*x^4);bd=3125000*x^6;
ck((an^3+13*an^2*ad+128*an*ad^2)*bd^2==F5*bn^2*ad^3,"pi map");
reduceDV(U,V)={U=mon(U);V=lift(Mod(V,U));while(poldegree(U,x)>2,U=mon((F5-V^2)/U);V=lift(Mod(-V,U)));[U,V]};
madd(U1,V1,U2,V2)={my(U=U1*U2,V=V1+U1*lift(Mod(V2-V1,U2)/Mod(U1,U2)));reduceDV(U,V)};
U5=mon(an-4*ad);V5=lift(Mod(28*bd,U5)/Mod(bn,U5));A=reduceDV(U5,V5);print("A = ",A);
