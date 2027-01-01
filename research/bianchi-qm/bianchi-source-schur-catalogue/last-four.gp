x;t;K=nfinit(t^2+2);
read("/tmp/v443-euclidean-8.gp"); LEVELROWS=apply(z->[Strchr(Vec(Vecsmall(z[1]))[9..#Vecsmall(z[1])]),z[4]],select(z->setsearch(["20000.1-d","20000.1-e","20000.1-i","20000.1-j"],z[1]),Vec(R)));
L=List();forprime(p=2,3000,P=idealprimedec(K,p);for(j=1,#P,listput(L,[p^(P[j].f),p,#P==2])));OR=vecsort(Vec(L));
{
for(i=1,#LEVELROWS,z=LEVELROWS[i];if(!setsearch(["d","e","i","j"],z[1]),next);
 for(j=1,2,q=[673,881][j];ix=select(k->OR[k][1]==q&&OR[k][2]==q&&OR[k][3],vector(#OR,k,k));if(#ix!=2,error("split prime positions"));N=20000;if(N%q==0,error("bad prime"));
  T=vector(2,k,z[2][ix[k]]);D=vector(2,k,T[k]^2-4*q);V=vector(2,k,valuation(D[k],2));U=vector(2,k,D[k]/2^V[k]);if(sum(k=1,2,V[k]%2||U[k]%8!=1),error("not squares"));
  print("PASS ",z[1]," q=",q," positions=",ix," traces=",T," discriminants=",D," v2=",V," units=",U);
 );
);
}
