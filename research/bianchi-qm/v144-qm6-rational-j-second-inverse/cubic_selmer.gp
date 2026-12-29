\\ Generic full rational2 torsion Selmer over a cubic field of odd S-class number,
\\ including real-place constraints. Used for known rational-j QM6 controls.
ins(bas,code)= { my(v=code,i); forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas) }
contains(bas,code)= { my(v=code,i);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),return(0))));return(v==0) }
rk(bas)=sum(i=1,#bas,bas[i]!=0);
sig(nf,xx,pr,pi,bid)= { my(v=nfeltval(nf,xx,pr),lg=ideallog(nf,xx/pi^v,bid),res=v%2); for(i=1,#lg,if(lg[i]%2,res+=2^i)); return(res) }
pointcode(nf,dd,xx,pr,pi,bid,nB)= { my(x2=xx-dd,x3=xx+3*dd,c1,c2,c3);if(xx==0||x2==0||x3==0,return(-1)); c1=sig(nf,xx,pr,pi,bid);c2=sig(nf,x2,pr,pi,bid);c3=sig(nf,x3,pr,pi,bid);if(bitxor(bitxor(c1,c2),c3),return(-1));return(c1+2^nB*c2) }
localimage(nf,dd,pr,gvals)={
 my(p=pr.p,deg=pr.e*pr.f,k=2*nfeltval(nf,2,pr)+1,pi,modu,bid,nB,goal,bas,cod,xx,unit,expo,rr,ctr=0,ws=List(),sgs);
 pi=if(pr.e==1,p,nfbasistoalg(nf,pr[2])); if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 modu=idealpow(nf,pr,k);bid=idealstar(nf,modu,2,2);nB=1+#bid.cyc;goal=2+if(p==2,deg,0);
 bas=vector(2*nB);
 cod=sig(nf,-3,pr,pi,bid)+2^nB*sig(nf,-dd,pr,pi,bid);bas=ins(bas,cod);
 cod=sig(nf,dd,pr,pi,bid);bas=ins(bas,cod);
 setrand(123456+p);
 while(rk(bas)<goal&&ctr<30000,
  ctr++;
  unit=nfbasistoalg(nf,Col(vector(3,i,random(41)-20)));
  if(unit==0,next);
  expo=random(17)-5;rr=random(3);
  xx=pi^expo*unit+if(rr==0,0,if(rr==1,dd,-3*dd));
  cod=pointcode(nf,dd,xx,pr,pi,bid,nB);
  if(cod>=0 && !contains(bas,cod),bas=ins(bas,cod);listput(ws,[nfalgtobasis(nf,xx),cod]));
 );
 if(rk(bas)!=goal,error("did not find complete local Kummer image",p));
 print("p=",p," e=",pr.e," f=",pr.f," rank=",rk(bas)," basis=",bas," pi=",nfalgtobasis(nf,pi)," witnesses=",Vec(ws));
 sgs=vector(#gvals,i,sig(nf,gvals[i],pr,pi,bid));
 return([nB,bas,sgs]);
};
realcode(nf,x,y)=((1-nfeltsign(nf,x)[1])/2)+2*((1-nfeltsign(nf,y)[1])/2);
run_case(label,pol,tw)={
 my(bn=bnfinit(pol,1),nf=bn.nf,dd=Mod(tw,pol),fac,ii=matid(3),princ,gen,S=List(),su,gens,nG,gvals,primes,L,sgs,realbas=vector(2),surv=List(),ok,n,E);
 if(!bnfcertify(bn),error("bnf cert"));print("CASE ",label," disc=",bn.disc," cl=",bn.clgp[1]," signature=",nf.sign);
 fac=idealfactor(nf,dd);for(i=1,matsize(fac)[1],ii=idealmul(nf,ii,idealpow(nf,fac[i,1],floor(fac[i,2]/2))));
 princ=bnfisprincipal(bn,ii,1);if(princ[1]==vector(#princ[1],i,0)~,gen=nfbasistoalg(nf,princ[2]);dd=dd/gen^2);
 print("d normalized basis=",nfalgtobasis(nf,dd));
 primes=Set(concat([2,3],vector(matsize(idealfactor(nf,dd))[1],i,idealfactor(nf,dd)[i,1].p)));
 for(i=1,#primes,for(j=1,#idealprimedec(nf,primes[i]),listput(S,idealprimedec(nf,primes[i])[j])));
 S=Vec(S);su=bnfsunit(bn,S);if(su[5][1]%2!=1,error("S class even"));
 gens=concat([bn.tu[2]],concat(bn.fu,su[1]));nG=#gens;print("S dim=",nG," generators=",vector(nG,i,nfalgtobasis(nf,gens[i])));if(nG>10,error("too many classes"));
 gvals=vector(2^nG,k,prod(i=1,nG,if(bittest(k-1,i-1),gens[i],1)));
 L=vector(#S,i,localimage(nf,dd,S[i],gvals));
 realbas=ins(realbas,realcode(nf,-3,-dd));realbas=ins(realbas,realcode(nf,dd,1));if(rk(realbas)!=1,error("real rank"));
 sgs=vector(#gvals,i,(1-nfeltsign(nf,gvals[i])[1])/2);
 for(i=1,#gvals,for(j=1,#gvals,ok=contains(realbas,sgs[i]+2*sgs[j]);if(ok,for(q=1,#L,if(!contains(L[q][2],L[q][3][i]+2^L[q][1]*L[q][3][j]),ok=0;break)));if(ok,listput(surv,[i-1,j-1]))));
 n=#surv;if(2^valuation(n,2)!=n,error("not vector space"));
 print("result ",label," nSel=",n," dimSel=",valuation(n,2)," rank upper=",valuation(n,2)-2," pairs=",Vec(surv)); return([nf,dd,gens,gvals,n]);
};
R91a=run_case("D91 z",y^3+4*y-2,2*y);
R91b=run_case("D91 Dz",y^3+4*y-2,-91*2*y);
R516a=run_case("D516 z",y^3+9*y-8,2*y);
R516b=run_case("D516 Dz",y^3+9*y-8,-129*2*y);
R1731a=run_case("D1731 z",y^3+144*y-100,y);
R1731b=run_case("D1731 Dz",y^3+144*y-100,-1731*y);
