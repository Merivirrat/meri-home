K=bnfinit(y^2-y+15,1);a=Mod(y,K.pol);
A=-825*a+4650;B=10160*a+119686;E=ellinit([A,B],K);P=nfroots(K,x^4+2*A*x^2+4*B*x-A^2/3);if(#P!=1,error("wrong lines"));r0=P[1];AA=-9*A-30*r0^2;BB=-27*B-42*A*r0-70*r0^3;
if([AA,BB]!=[9975*a-34230,856880*a-2139242],error("wrong quotient"));A=AA;B=BB;r=15*a-33;d=r^3+A*r+B;
if(3*r^4+6*A*r^2+12*B*r-A^2!=0,error("3-division"));S=nfroots(K,x^2-d);if(#S!=2,error("line nonsquare"));print("rational line ",[r,S[1],d]);
a1=3*r^2+A;a3=2*d^2;z=a1^3-27*a3;u=-101/261;delta=3/29;b=(u^3-delta)/27;
if(!ispower(norm(z)*delta,3),error("norm obstruction"));print("norm ",[a1,a3,z,norm(z),factor(norm(z)),norm(z)*delta,ispower(norm(z)*delta,3,&v),v]);
M=3*261;print("F integral Tate ",[M*u,0,M^3*b,0,0]);if(denominator(M*u)!=1||denominator(M^3*b)!=1,error("not integral"));
Ef=ellinit([u,0,b,0,0]);print("F short ",[-Ef.c4/48,-Ef.c6/864]," line ",u^2/12);
print("PASS");
