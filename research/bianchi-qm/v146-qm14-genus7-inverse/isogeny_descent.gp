\\ Exact local 2-isogeny Selmer upper bounds over cubic resolvent fields for QM14 elliptic Pryms.
ins(bas,code)= { my(v=code,i); forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas) }
contains(bas,code)= { my(v=code,i);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),return(0))));return(v==0) }
rk(bas)=sum(i=1,#bas,bas[i]!=0);
sig(nf,xx,pr,pi,bid)= { my(v=nfeltval(nf,xx,pr),lg=ideallog(nf,xx/pi^v,bid),res=v%2); for(i=1,#lg,if(lg[i]%2,res+=2^i)); return(res) }
\\ For (E,E') 2-isogenous, local alpha image dimension sum equals 2+[Fv:Q2] at dyadic, 2 odd.
localimages(nf,aa,bb,pr,gvals)={
 my(p=pr.p,deg=pr.e*pr.f,k=2*nfeltval(nf,2,pr)+1,pi,modu,bid,nB,goal,bas,bas2,cod,xx,unit,expo,rr,ctr=0,ws=List(),sgs,a2=-2*aa,b2=aa^2-4*bb,ff,idx,av,bv);
 pi=if(pr.e==1,p,nfbasistoalg(nf,pr[2]));if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 modu=idealpow(nf,pr,k);bid=idealstar(nf,modu,2,2);nB=1+#bid.cyc;goal=2+if(p==2,deg,0);
 bas=ins(vector(nB),sig(nf,bb,pr,pi,bid));bas2=ins(vector(nB),sig(nf,b2,pr,pi,bid));
 setrand(512300+p);
 while(rk(bas)+rk(bas2)<goal&&ctr<100000,
  ctr++;idx=random(2);av=if(idx,a2,aa);bv=if(idx,b2,bb);
  unit=nfbasistoalg(nf,Col(vector(3,i,random(81)-40)));if(unit==0,next);
  expo=random(21)-6;rr=random(3);xx=pi^expo*unit+if(rr==0,0,if(rr==1,av,bv));
  if(!xx,next);ff=xx*(xx^2+av*xx+bv);
  if(ff==0||sig(nf,ff,pr,pi,bid)==0,
   cod=sig(nf,xx,pr,pi,bid);
   if(idx,if(!contains(bas2,cod),bas2=ins(bas2,cod);listput(ws,[2,nfalgtobasis(nf,xx),cod])),
          if(!contains(bas,cod),bas=ins(bas,cod);listput(ws,[1,nfalgtobasis(nf,xx),cod])));
  );
 );
 if(rk(bas)+rk(bas2)!=goal,error("incomplete local images",p,rk(bas),rk(bas2),goal));
 print("local p=",p," e=",pr.e," f=",pr.f," dims=",rk(bas),",",rk(bas2)," witnesses=",Vec(ws));
 sgs=vector(#gvals,i,sig(nf,gvals[i],pr,pi,bid));
 return([bas,bas2,sgs]);
};
\\ real local alpha admits negative x iff b<0 OR (b>0,a>0,disc>0).
realpermit(nf,a,b)={my(sa=nfeltsign(nf,a)[1],sb=nfeltsign(nf,b)[1],sd=nfeltsign(nf,a*a-4*b)[1]);return(sb<0||(sb>0&&sa>0&&sd>0))};
run_case(label,pol,dd,kind)={
 my(bn=bnfinit(pol,1),nf=bn.nf,d=Mod(dd,pol),aa,b,primes,S=List(),su,gens,gvals,nG,L,sel=List(),sel2=List(),ok1,ok2,sg,fac);
 if(!bnfcertify(bn),error("bnf"));aa=if(kind=="A",-3*d,5*d);b=if(kind=="A",4*d*d,8*d*d);
 print("CASE ",label," disc=",bn.disc," class=",bn.clgp[1]);
 fac=idealfactor(nf,b*(aa^2-4*b));primes=Set(concat([2,7],vector(matsize(fac)[1],i,fac[i,1].p)));
 for(i=1,#primes,for(j=1,#idealprimedec(nf,primes[i]),listput(S,idealprimedec(nf,primes[i])[j])));
 S=Vec(S);su=bnfsunit(bn,S);if(su[5][1]%2!=1,error("S class even"));
 gens=concat([bn.tu[2]],concat(bn.fu,su[1]));nG=#gens;print("S-class=",su[5][1]," generators=",vector(nG,i,nfalgtobasis(nf,gens[i])));
 gvals=vector(2^nG,k,prod(i=1,nG,if(bittest(k-1,i-1),gens[i],1)));
 L=vector(#S,i,localimages(nf,aa,b,S[i],gvals));
 for(i=1,#gvals,
  sg=nfeltsign(nf,gvals[i])[1];
  ok1=(sg>0||realpermit(nf,aa,b));ok2=(sg>0||realpermit(nf,-2*aa,aa^2-4*b));
  for(j=1,#L,if(!contains(L[j][1],L[j][3][i]),ok1=0);if(!contains(L[j][2],L[j][3][i]),ok2=0));
  if(ok1,listput(sel,i-1));if(ok2,listput(sel2,i-1));
 );
 n1=#sel;n2=#sel2;if(2^valuation(n1,2)!=n1||2^valuation(n2,2)!=n2,error("non-power"));
 print("RESULT ",label," masks ",Vec(sel)," / ",Vec(sel2)," dim ",valuation(n1,2),",",valuation(n2,2)," rank upper ",valuation(n1,2)+valuation(n2,2)-2);
};
P1=y^3+y^2+15*y-1; P2=y^3+y^2+35*y-1;
run_case("D212 A z",P1,y,"A");run_case("D212 A Delta z",P1,-53*y,"A");
run_case("D212 B z",P1,y,"B");run_case("D212 B Delta z",P1,-53*y,"B");
run_case("D1187 A z",P2,y,"A");run_case("D1187 A Delta z",P2,-1187*y,"A");
run_case("D1187 B z",P2,y,"B");run_case("D1187 B Delta z",P2,-1187*y,"B");
