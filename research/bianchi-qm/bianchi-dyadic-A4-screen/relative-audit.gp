{
read("bianchi-dyadic-A4-screen/scope-models.gp");
for(j=1,3,D=[31,59,4][j];K=nfinit(if(D==4,y^2+1,y^2-y+(D+1)/4));bb=Mod(y,K.pol);pp=idealprimedec(K,2);
 S=if(j==1,S31,if(j==2,S59,[["Gaussian-control",[0,0,0,-2-a,-1-a]]]));
 for(k=1,#S,E=ellinit(subst(S[k][2],a,bb),K);jv=vector(#pp,i,idealval(K,E.j,pp[i]));cv=vector(#pp,i,elllocalred(E,pp[i])[1]);
  if(!sum(i=1,#pp,cv[i]>0&&jv[i]>=0),print(D,"\t",S[k][1],"\t",[]);next);
  f=elldivpol(E,3);f/=pollead(f,x);F=nffactor(K,f);hit=[];
  if(matsize(F)[1]==1&&poldegree(F[1,1],x)==4,
   f=F[1,1];n=4;DD=lcm(concat(vector(n,h,vector(#nfalgtobasis(K,polcoef(f,h-1,x)),i,denominator(nfalgtobasis(K,polcoef(f,h-1,x))[i])))));
   f=Polrev(vector(n+1,h,DD^(n-h+1)*polcoef(f,h-1,x)),x);
   L=rnfinit(K,f);
   for(i=1,#pp,Q=rnfidealprimedec(L,pp[i]);if(sum(h=1,#Q,Q[h].e==4*pp[i].e),hit=concat(hit,if(#pp==1,0,if(nfmodpr(K,bb,nfmodprinit(K,pp[i]))==0,0,1)))));
  );
  print(D,"\t",S[k][1],"\t",vecsort(hit));
 );
 print("PASS alternative relative ideal decomposition ",D);
);
}
