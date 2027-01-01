a;x;read("/tmp/v454-qm-gp.gp");
TP(t,Q,m)={my(z=lift(Mod(x,x^2-t*x+Q)^m));2*polcoeff(z,0)+t*polcoeff(z,1)};
sq(z,p)={z!=0&&issquare(z+O(p^(valuation(z,p)+12)))};
{
for(i=1,#ROWS,
 R=ROWS[i];lab=R[1];D=R[2];N=R[3];T=R[4];EX=R[5];K=nfinit(a^2-if(D%4,a,0)+if(D%4,(D+1)/4,D/4));g=0;
 for(j=1,#EX,q=EX[j][1];p=EX[j][2];t=EX[j][3];if(q!=p^2||#idealprimedec(K,p)!=1||idealprimedec(K,p)[1].f!=2,error("not inert"));g=gcd(g,p*(TP(t,q,12)-2*q^6)));
 if(!g,error("gcd zero"));
 C=select(p->#idealprimedec(K,p)==1,Vec(factor(g)[,1]));if(C!=R[6],error("candidate mismatch"));
 P=List();forprime(p=2,3000,Q=idealprimedec(K,p);for(j=1,#Q,V=Q[j];H=idealhnf(K,V);listput(P,[p^(V.f),H[1,2],p])));P=vecsort(Vec(P),[1,2]);
 good=concat(select(z->N%z[2],vector(#T,k,[P[k][1],P[k][3],T[k]])),EX);REM=List();W=List();
 for(j=1,#C,p=C[j];s=select(z->z[2]!=p&&sq(z[3]^2-4*z[1],p),good);if(#s,listput(W,[p,s[1][1],s[1][3]]),listput(REM,p)));
 if(Vec(REM)!=R[7],error("remaining mismatch"));
 print(lab," gcd ",g," C ",C," witnesses ",Vec(W)," remainder ",Vec(REM));
);
print("ALL ",#ROWS," independent GP source gcd/local square tests exact");
}
