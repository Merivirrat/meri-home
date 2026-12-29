P=y^3+y^2+15*y-1;bn=bnfinit(P,1);if(!bnfcertify(bn)||bn.no!=1,error("class"));nf=bn.nf;d=Mod(y,P);q=-53*d;e2=q;e3=-7*q;
S=concat(idealprimedec(nf,2),concat(idealprimedec(nf,7),idealprimedec(nf,53)));
gens=apply(v->nfbasistoalg(nf,Col(v)),[[-1,0,0],[-1,2,0],[1,-1,0],[0,1,0],[-2,0,1],[0,-2,-3],[-1,0,2],[4,2,3]]);
su=bnfsunit(bn,S);if(su[5][1]!=1||gens!=concat([bn.tu[2]],concat(bn.fu,su[1])),error("global gens"));
gs=vector(256,k,prod(i=1,8,if(bittest(k-1,i-1),gens[i],1)));
{for(i=1,3,fa=idealfactor(nf,[e2,e3,e2-e3][i]);for(j=1,matsize(fa)[1],if(!setsearch(Set(S),fa[j,1]),error("support"))));}
Ws=[[[-1477/4,744,7/2],[-271,662,48]],[[-390,839,-7],[-755/2,1473/2,-9]],[[-18153/49,36336/49,-22/49]],[],[],[]];
foldxor(v,i)={my(t=0);for(k=1,#v,if(bittest(i,k-1),t=bitxor(t,v[k])));t};
squaretest(pr,pi,xx)={my(v=nfeltval(nf,xx,pr),dv,p=pr.p,xu); if(v%2,return(0));
 if(p==2,dv=denominator(nfalgtobasis(nf,xx));return(nfislocalpower(nf,pr,xx*dv^2,2)));
 xu=xx/pi^v;
 return(issquare(nfmodpr(nf,xu,pr)))
};
localid(pr,pi,x,V)={for(i=1,#V,if(squaretest(pr,pi,x/V[i]),return(i-1)));return(-1)};
localcert(pr,ws)={my(pi=nfbasistoalg(nf,idealappr(nf,pr)),pairs=[[e2*e3,-e2],[e2,e2*(e2-e3)]],V=[1],x,code,imgs,lg,n);
 if(nfeltval(nf,pi,pr)!=1,error("uniformizer"));
 for(i=1,#ws,
  x=nfbasistoalg(nf,Col(ws[i]));if(!x||x==e2||x==e3,error("bad x"));
  if(!squaretest(pr,pi,x*(x-e2)*(x-e3)),error("not local point"));
  pairs=concat(pairs,[[x,x-e2]]);
 );
 for(i=1,#pairs,for(j=1,2,x=pairs[i][j];if(localid(pr,pi,x,V)==-1,V=concat(V,vector(#V,k,V[k]*x)))));
 for(i=1,#gens,x=gens[i];if(localid(pr,pi,x,V)==-1,V=concat(V,vector(#V,k,V[k]*x))));
 n=#V;code=vector(#pairs,i,localid(pr,pi,pairs[i][1],V)+n*localid(pr,pi,pairs[i][2],V));
 imgs=Set(vector(2^#pairs,i,foldxor(code,i-1)));if(#imgs!=2^(2+if(pr.p==2,pr.e*pr.f,0)),error("local dim"));
 lg=vector(#gs,i,localid(pr,pi,gs[i],V));if(vecmin(lg)<0,error("local class"));
 print("prime=",pr," local classes generated=",n," Kummer images=",#imgs," fixed witness=",ws);
 return([n,imgs,lg])
};
L=vector(#S,i,localcert(S[i],Ws[i]));
sel=List();
{for(i=1,#gs,for(j=1,#gs,
 if(nfeltsign(nf,gs[j])[1]<0,next);
 if(prod(k=1,#L,setsearch(L[k][2],L[k][3][i]+L[k][1]*L[k][3][j])>0),listput(sel,[i-1,j-1]));
))}
want=[[0,0],[0,66],[48,2],[48,64],[65,6],[65,68],[113,4],[113,70]];
if(Vec(sel)!=want,error("Selmer mismatch"));
print("Selmer dimension 3 exact pairs=",Vec(sel));
