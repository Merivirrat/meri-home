K=bnfinit(y^2+35,1);ck(t,s)=if(!t,error(s));
ck(bnfcertify(K)&&K.no==2,"class number");ck(kronecker(K.disc,2)!=1&&kronecker(K.disc,5)!=1,"B10 split");
ck(kronecker(K.disc,11)==1&&kronecker(-11,5)==1,"Arai q11");
s=Mod(y,K.pol);A0=(-20-5*s)/9;B0=(-20+10*s)/9;ck(2*A0^2+B0^2==-50,"seed");
u0=25+12*s;
{for(i=1,2,P=idealprimedec(K,79)[i];m=nfmodprinit(K,P);a=nfmodpr(K,A0,m);b=nfmodpr(K,B0,m);u=nfmodpr(K,u0,m);ck(2+u^2!=0&&4*a+2*u*b==0,"tangent residue");t=a^2+27;ck(t!=0&&t!=2&&t!=27,"nonorbifold");f=x^4+30*x^2-16*(108/t-4)*x+225+48*(108/t-4);F=factor(f);ds=vecsort(apply(poldegree,Vec(F[,1])));ck(vecmax(Vec(F[,2]))==1,"separable");print("p79 ",P[2]," t ",t," line factors ",ds);if(i==1,d0=ds,d1=ds));}
ck(Set([d0,d1])==Set([[1,3],[2,2]]),"distinct projective conjugate Frobenius");
print("K class number2, Arai q11 and seed PASS");
E=ellinit([0,754,0,-288463,0]);P=[[-841,13456],[-361,12464]];
for(i=1,2,p=[11,17][i];A=ellinit(E,Mod(1,p));N=ellcard(A);ck(valuation(N,3)==1,"3 component");V=apply(t->ellmul(A,Mod(1,p)*t,N/3),P);ck(V[1]!=[0],"nonzero");r=if(V[2]==[0],0,if(V[2]==V[1],1,if(V[2]==ellneg(A,V[1]),2,error("cyclic"))));print("D14 twist rank two: ",p," ",N," [1,",r,"]");if(i==1,r0=r,r1=r));ck((r1-r0)%3!=0,"independence");
A=ellinit(E,Mod(1,37));ck(valuation(E.disc,37)==0 && ellcard(A)%3!=0,"no rational 3 torsion");print("F37 order ",ellcard(A)," excludes rational 3 torsion");
print("PASS");
