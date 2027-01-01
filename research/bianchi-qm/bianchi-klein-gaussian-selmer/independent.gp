{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-klein-gaussian-selmer/units-data.gp");B=nfinit(P);S=concat(vector(3,k,idealprimedec(B,[2,7,41][k])));E=vector(#U,k,Mod(U[k],P));
if(#E!=B.sign[1]+B.sign[2]+#S,error("rank"));
for(k=1,#E,ff=idealfactor(B,E[k]);for(j=1,matsize(ff)[1],if(!setsearch(Set(S),ff[j,1]),error("outside S"))));
M=matrix(0,#E);forprime(p=3,1000,
 if(p==7||p==41,next);
 PP=idealprimedec(B,p);for(k=1,#PP,
  pr=PP[k];mp=nfmodprinit(B,pr);Q=p^pr.f;
  v=vector(#E,j,u=nfmodpr(B,E[j],mp);if(u==0,error("zero residue"));if(u^((Q-1)/2)==1,0,1));
  old=matrank(Mod(M,2));T=matconcat([M;Mat(v)]);if(matrank(Mod(T,2))>old,M=T;print("independent row ",p," f=",pr.f," mask=",v));
 );if(matsize(M)[1]==#E,break);
);
if(matrank(Mod(M,2))!=#E,error("not independent"));
print("PASS actual S-units independent modulo squares, rank ",#E);
}
