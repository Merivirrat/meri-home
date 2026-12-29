P=y^2+1;bn=bnfinit(P,1);nf=bn.nf;ii=Mod(y,P);
if(!bnfcertify(bn)||bn.no!=1,error("class"));
S=concat(idealprimedec(nf,2),concat(idealprimedec(nf,5),idealprimedec(nf,17)));
gens=[ii,1+ii,2+ii,2-ii,4+ii,4-ii];
if(abs(matdet(matrix(5,5,j,k,nfeltval(nf,gens[k+1],S[j]))))!=1,error("S valuations"));
gs=vector(64,k,prod(i=1,6,if(bittest(k-1,i-1),gens[i],1)));
e2=102-34*ii;e3=170-510*ii;
E=ellinit([0,-e2-e3,0,e2*e3,0],nf);
{for(i=1,3,fa=idealfactor(nf,[e2,e3,e2-e3][i]);for(j=1,matsize(fa)[1],if(!setsearch(Set(S),fa[j,1]),error("bad support"))));}
lsp(pr,x)={my(d=denominator(lift(x)),p=pr.p,v,r,rp,tt);if(p==2,return(nfislocalpower(nf,pr,x*d^2,2)));v=nfeltval(nf,x,pr);if(v%2,return(0));r=lift(sqrt(Mod(-1,p)));if(nfeltval(nf,ii-r,pr)==0,r=-r);rp=sqrt(-1+O(p^50));if(lift(Mod(rp,p))!=r%p,rp=-rp);tt=subst(lift(x),y,rp)/p^v;if(valuation(tt,p)!=0,error("unit valuation"));return(kronecker(lift(Mod(tt,p)),p)==1)};
localbasis(pr)={my(V=List([1]),x,ok,w);
 for(i=1,#gs,x=gs[i];ok=1;for(j=1,#V,if(lsp(pr,x/V[j]),ok=0;break));
 if(ok,w=Vec(V);for(j=1,#w,listput(V,w[j]*x))));
 if(#V!=if(pr.p==2,16,4),error("local classes"));
 return(Vec(V))
};
loc(xx,pr,V)={for(j=1,#V,if(lsp(pr,xx/V[j]),return(j-1)));error("class missing")};
ins(bas,code)= {my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas)};
has(bas,code)= {my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),return(0))));return(v==0)};
rk(bas)=sum(i=1,#bas,bas[i]!=0);
LI=List();
code(x,y)=loc(x,pr,V)+2^nb*loc(y,pr,V);
{for(j=1,#S,
 pr=S[j];V=localbasis(pr);nb=valuation(#V,2);bas=vector(2*nb);
 bas=ins(bas,code(e2*e3,-e2));
 bas=ins(bas,code(e2,e2*(e2-e3)));
 Ws=List();
 for(h=-4,8,if(rk(bas)==2+if(pr.p==2,2,0),break);
  for(a=-12,12,if(rk(bas)==2+if(pr.p==2,2,0),break);
   for(b=-12,12,if(rk(bas)==2+if(pr.p==2,2,0),break);
    for(c=1,3,if(rk(bas)==2+if(pr.p==2,2,0),break);
     xx=[0,e2,e3][c]+(a+b*ii)*if(pr.p==2,1+ii,pr.p)^h;
     if(!xx||xx==e2||xx==e3,next);
     if(lsp(pr,xx*(xx-e2)*(xx-e3)),
       cc=code(xx,xx-e2);if(!has(bas,cc),bas=ins(bas,cc);listput(Ws,[lift(xx),cc]));
    ))
   )
  )
 );
 if(rk(bas)!=2+if(pr.p==2,2,0),error("local rank"));
 print("prime ",pr," representatives=",apply(lift,V)," Kummer basis=",bas," witness=",Vec(Ws));
 listput(LI,[nb,bas,vector(64,k,loc(gs[k],pr,V))]);
)}
Sels=List();
{for(a=1,64,for(b=1,64,if(prod(j=1,#LI,has(LI[j][2],LI[j][3][a]+2^LI[j][1]*LI[j][3][b])),listput(Sels,[a-1,b-1]))))}
print("Selmer size=",#Sels);if(#Sels<=8,print(Vec(Sels)));
if(#Sels!=8||Vec(Sels)!=[[0,0],[0,54],[15,23],[15,33],[54,4],[54,50],[57,19],[57,37]],error("bound not one"));
Q=[230+70*ii,-1640-4520*ii];
if(!ellisoncurve(E,Q),error("point"));
{for(p=13,37,if(!isprime(p)||p%4!=1||p==17,next);rs=lift(sqrt(Mod(-1,p)));forstep(s=-1,1,2,i0=Mod(s*rs,p);EE=ellinit(apply(t->subst(lift(t),y,i0),E[1..5]));QQ=apply(t->subst(lift(t),y,i0),Q);if(EE.disc==0,error("bad"));print("reduction p=",p," i=",i0," #E=",ellcard(EE)," orderQ=",ellorder(EE,QQ))))}
