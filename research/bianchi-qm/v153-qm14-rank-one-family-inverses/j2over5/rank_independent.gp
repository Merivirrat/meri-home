P=y^3+25*y^2-225*y-15625;bn=bnfinit(P,1);if(!bnfcertify(bn)||bn.no!=1,error("class"));nf=bn.nf;d=Mod(y,P);q=-989*d;e2=q;e3=-7*q;
if(nf.disc!=-3956||polgalois(x^4+10*x^3+50*x^2-100)[1]!=24,error("field"));
S=[];for(i=1,5,S=concat(S,idealprimedec(nf,[2,5,7,23,43][i])));
gens=apply(v->nfbasistoalg(nf,Col(v)),[[-1,0,0],[-5616,1251,625],[486,209,58],[42,18,5],[28,11,-15],[22,-7,-1],[-4,3,-1],[25,2,-8],[1307,562,156],[19,-16,6],[-26,-11,-3],[3,-4,2],[6,3,1]]);
su=bnfsunit(bn,S);if(su[5][1]!=1||gens!=concat([bn.tu[2]],concat(bn.fu,su[1])),error("global gens"));
if(#S!=11||#gens!=13,error("global dim"));
{for(i=1,3,fa=idealfactor(nf,[e2,e3,e2-e3][i]);for(j=1,matsize(fa)[1],if(!setsearch(Set(S),fa[j,1]),error("support"))));}
Ws=[[[3389623/686,-6784987/686,60/343],[-1594/49,236/49,33/49]],[[4893,-9848,-56],[-138439/4,69220,6]],[],[],[],[],[[-34664,69475,56]],[],[[-18095,92542,6152]],[],[[-138911,98542,14388]]];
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
 lg=vector(#gens,i,localid(pr,pi,gens[i],V));if(vecmin(lg)<0,error("local class"));
 print("prime=",pr," local classes generated=",n," Kummer images=",#imgs," fixed witness=",ws);
 return([n,imgs,lg])
};
L=vector(#S,i,localcert(S[i],Ws[i]));
ins(bas,code)= {my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas)};
red(bas,code)= {my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1)&&bas[i],v=bitxor(v,bas[i])));return(v)};
rk(bas)=sum(i=1,#bas,bas[i]!=0);
nG=#gens;B=vector(2*nG);
{for(k=1,#L,
 n=L[k][1];nb=valuation(n,2);bas=vector(2*nb);
 for(i=1,#L[k][2],bas=ins(bas,L[k][2][i]));
 cols=concat(apply(z->red(bas,z),L[k][3]),apply(z->red(bas,n*z),L[k][3]));
 for(j=1,2*nb,row=sum(i=1,2*nG,bittest(cols[i],j-1)*2^(i-1));B=ins(B,row));
 print("constraint rank after place ",k," = ",rk(B));
)}
if(nfeltsign(nf,q)[1]>=0,error("real sign"));
B=ins(B,sum(i=1,nG,(nfeltsign(nf,gens[i])[1]<0)*2^(i+nG-1)));
print("global GF2 rank with real place ",rk(B)," Selmer dimension ",2*nG-rk(B));
if(rk(B)!=23,error("rank mismatch"));
print("Rank upper1; seed nonzero logarithm proves equality.");
