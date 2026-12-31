ck(b,s)=if(!b,error(s));
rows=[[21,-7,94,-343,4],[33,-3,-10,-243,4],[46,-1,45,-512,2]];
for(i=1,#rows,v=rows[i];d=v[1];a=v[2];b=v[3];c=v[4];pol=a*x^4+b*x^2+c;ck(poldisc(pol)!=0,"quartic");E=ellinit([0,-2*b,0,b^2-4*a*c,0]);rr=ellrank(E)[1..2];tt=elltors(E);ck(ellglobalred(E)[1]==d && rr==[0,0] && tt[1]==v[5],"Jac rank/torsion");print([d,E.a2,E.a4,rr,tt[2]]);if(d==21||d==33,k=sqrtint(c/a);ck(k^2==c/a,"bad k");forstep(h=-k,k,2*k,ck(subst(pol,x,h/x)==h^2/x^4*pol,"inversion");U=x+h/x;ck(pol/x^2-a*U^2==b-2*a*h,"quotient");print(["reflection",h,b-2*a*h]));));
E=ellinit([0,0,0,-4945/3,-695374/27]);rr=ellrank(E)[1..2];tt=elltors(E);ck(ellglobalred(E)[1]==34 && rr==[0,0]&&tt[1]==2,"D34 rank/torsion");print([34,E.a4,E.a6,rr,tt[2]]);
f34=-3*x^4+26*x^3-53*x^2-26*x-3;ck(subst(f34,x,-1/x)==f34/x^4,"D34 w17");
ck(kronecker(-7,3)==-1 && valuation(192,3)==1 && kronecker(-3,11)==-1 && valuation(44,11)==1,"inert obstructions");
print("D21 positive conic obstruction: p=3 inert, exponent 1; D33 p=11 inert exponent 1");print("PASS");
