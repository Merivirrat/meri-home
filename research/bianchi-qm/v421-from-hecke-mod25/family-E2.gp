{
read("bianchi-from-hecke-mod25/reference-data.gp");read("bianchi-from-hecke-mod25/field-E2-data.gp");
K=nfinit(y^2-y+1);nf=nfinit(newP);wf=Mod(iz,newP);
E=ellinit(ER2,K);a=-E.c4/48;b=-E.c6/864;
D=x^12+22*a*x^10+220*b*x^9-165*a^2*x^8-528*a*b*x^7-220*(a^3+12*b^2)*x^6+264*a^2*b*x^5-165*a*(5*a^3+32*b^2)*x^4-880*b*(3*a^3+20*b^2)*x^3+22*a^2*(25*a^3+168*b^2)*x^2+20*(19*a^4*b+128*a*b^3)*x+(125*a^6+1792*a^3*b^2+6400*b^4);
A=(132*D*deriv(deriv(D,x),x)-121*deriv(D,x)^2)/5808;
B=(20*deriv(D,x)*A-12*D*deriv(A,x))/360;
if(poldegree(A)!=20 || poldegree(B)!=30 || pollead(A)!=a || pollead(B)!=b,error("bad reference normalization"));
if(4*A^3+27*B^2!=(4*a^3+27*b^2)*D^5,error("Fisher syzygy"));
DF=Polrev(vector(13,j,subst(lift(polcoef(D,j-1)),y,wf)),x);
cf=nffactor(nf,DF);deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
if(deg!=[2,5,5],error("factor pattern"));
Q5=select(q->poldegree(q)==5,Vec(cf[,1]));Q1=Q5[1];Q2=Q5[2];
if(pollead(Q1)!=1 || pollead(Q2)!=1,error("monic quintic error"));
write("bianchi-from-hecke-mod25/family-E2-data.gp","D=",D,";");
write("bianchi-from-hecke-mod25/family-E2-data.gp","A=",A,";");
write("bianchi-from-hecke-mod25/family-E2-data.gp","B=",B,";");
write("bianchi-from-hecke-mod25/family-E2-data.gp","Q1=",Q1,";");
write("bianchi-from-hecke-mod25/family-E2-data.gp","Q2=",Q2,";");
print("PASS source-only direct family E2 syzygy and cusp factors [2,5,5]");
print("E2 short coefficients ",a,", ",b);
}
