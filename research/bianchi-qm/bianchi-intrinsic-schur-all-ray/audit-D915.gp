x;a;B=bnfinit(a^2-a+229,1);if(!bnfcertify(B),error("class group"));K=B.nf;print("Discriminant ",K.disc," class ",B.clgp);
M=idealhnf(K,6);R=bnrinit(B,M,1);print("Ray invariants ",R.cyc," modulus HNF ",M);
if(R.cyc!=[12,6],error("ray basis"));
for(k=1,#R.cyc,if(bnrisprincipal(R,R.gen[k],0)!=Col(vector(#R.cyc,j,j==k)),error("ray generator")));
C=matrix(9,2,i,j,if(j==1,(i-1)\3,(i-1)%3));
print("all char exponents ",C);
read("bianchi-intrinsic-schur-all-ray/input.gp");
RR=select(v->v[2]==915,ROWS);if(#RR!=4,error("label count"));
ORD=List();forprime(q=2,200,F=idealprimedec(K,q);for(j=1,#F,P=F[j];listput(ORD,[q^P.f,q,P])));ORD=vecsort(Vec(ORD),[1,2]);
{
for(i=1,#RR,lab=RR[i][1];T=RR[i][5];F=Vec(C~);N=RR[i][3];k=1;print(lab);
 while(k<=#T&&ORD[k][1]<=19,
   q=ORD[k][1];p=ORD[k][2];h=k;while(h<#T&&ORD[h+1][1]==q,h++);
   if(p==2||N%p==0,k=h+1;next);
   H=vector(h-k+1,j,Vec(bnrisprincipal(R,ORD[k+j-1][3],0))%3);TT=vecsort(T[k..h]%2);old=#F;
   F=select(v->vecsort(vector(#H,j,((sum(k0=1,2,v[k0]*H[j][k0]))%3!=0)))==TT,F);
   print(q," ray exponent coords ",H," actual parity ",TT," survivor count ",old," -> ",#F," chars ",F);
   k=h+1;
 );
 if(#F,error("unexpected survivor"));
);
}
