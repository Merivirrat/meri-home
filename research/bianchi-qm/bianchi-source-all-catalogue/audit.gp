x;a;read("/tmp/v446-all/fields.gp");
QMAP=Map();
SQ(d,p)={if(!d,return(0));e=valuation(d,p);if(e%2,return(0));u=d/p^e;if(p==2,u%8==1,issquare(Mod(u,p)))};
PT(t,q,m)={my(key=[t,q,m],z,u);if(mapisdefined(QMAP,key,&z),return(z));u=lift(Mod(x,x^2-t*x+q)^m);z=2*polcoef(u,0,x)+t*polcoef(u,1,x);mapput(QMAP,key,z);z};
{
for(i=1,#FIELDS,D=FIELDS[i];B=if(D%4,1,0);K=nfinit(a^2-B*a+if(B,(1+D)/4,D/4));b=Mod(a,K.pol);
 read(Str("/tmp/v446-all/",D,".gp"));S=Vec(R);kill(R);OR=List();none=[0,0];arith=[0,0];level=[0,0];num=[0,0];maxg=[0,0];NO=List();FM=Map();hist=matrix(2,6);sr=[0,0];STNO=List();
 forprime(p=2,3000,P=idealprimedec(K,p);for(j=1,#P,listput(OR,[p^(P[j].f),p,if(#P==2,1,if(P[j].f==2,-1,0))])));OR=vecsort(Vec(OR))[1..300];
 for(j=1,#S,N=S[j][2];bc=S[j][5]+1;num[bc]++;T=S[j][4];g=0;pr=List();
   for(k=1,min(#T,#OR),q=OR[k][1];p=OR[k][2];c=OR[k][3];t=T[k];if(N%p==0,next);if(t*t>4*q,error("Hasse"));
     listput(pr,[q,p,t]);if(c==1,if(k<#T&&k<#OR&&OR[k+1]==OR[k],g=gcd(g,PT(t,q,12)-PT(T[k+1],q,12))),if(c==-1,g=gcd(g,p*(PT(t,q,12)-2*q^6)),g=gcd(g,p*(PT(t,q,24)-2*q^12))));
   );
   if(g,maxg[bc]=max(maxg[bc],g);
    if(!mapisdefined(FM,g,&C),F=factor(g);if(prod(k=1,matsize(F)[1],F[k,1]^F[k,2])!=g||sum(k=1,matsize(F)[1],!isprime(F[k,1])),error("factor"));C=select(p->kronecker(-D,p)!=1,Vec(F[,1]));mapput(FM,g,C));
    left=select(r->sum(l=1,#pr,pr[l][2]!=r&&SQ(pr[l][3]^2-4*pr[l][1],r))==0,C);
    hist[bc,#left+1]++;if(#left==0,arith[bc]++;next);
   ,none[bc]++;left="zero gcd");
   G=subst(S[j][3],a,b);J=idealhnf(K,G[1]);for(k=2,#G,J=idealadd(K,J,idealhnf(K,G[k])));if(idealnorm(K,J)!=N,error("norm",D,j));
   F=idealfactor(K,J);lb=sum(k=1,matsize(F)[1],F[k,2]==1||(F[k,1].p>=5&&F[k,2]!=2))>0;
   st=Set(vector(sum(k=1,matsize(F)[1],F[k,2]==1),z,select(k->F[k,2]==1,vector(matsize(F)[1],k,k))[z]));st=Set(apply(k->F[k,1].p,st));if(#st>=2,new=[],if(#st==1,r=st[1];new=if((type(left)=="t_STR"||setsearch(Set(left),r))&&kronecker(-D,r)!=1&&sum(l=1,#pr,pr[l][2]!=r&&SQ(pr[l][3]^2-4*pr[l][1],r))==0,[r],[]),new=left));if(type(new)!="t_STR"&&#new==0,sr[bc]++,listput(STNO,[S[j][1],new]));
 );
 print("PASS D",D," total ",num," histogram ",hist," zero ",none," Steinberg resolved ",sr," remaining ",Vec(STNO));
 S=0;
);
}
