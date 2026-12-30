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
 setrand(716849+p);
 while(rk(bas)+rk(bas2)<goal&&ctr<100000,
  ctr++;idx=random(2);av=if(idx,a2,aa);bv=if(idx,b2,bb);
  unit=nfbasistoalg(nf,Col(vector(6,i,random(81)-40)));if(unit==0,next);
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

P=y^6-2*y^5-19*y^4+4*y^3+119*y^2+154*y+67;
bn=bnfinit(P,1);if(!bnfcertify(bn),error("bnf cert"));nf=bn.nf;
a=Mod((-y^5+y^4+20*y^3-2*y^2-103*y-59)/36,P);
w=2*a-1;om=a-1;ee=(5-7*a)+(4-2*a)*Mod(y,P)+(a-1)*Mod(y,P)^2;
d=((-5+16*a)/3)+(-2+4*a)*Mod(y,P)+(2-4*a)*Mod(y,P)^2/3;
G=nfgaloisconj(nf);
gi=0;for(i=1,#G,if(Mod(subst(lift(a),y,G[i]),P)==a&&Mod(subst(lift(ee),y,G[i]),P)==om*ee,gi=i;break));
if(!gi,error("orientation"));
siga(u)=Mod(subst(lift(u),y,G[gi]),P);
dt=siga(siga(d));if(d*siga(d)*dt!=1,error("norm d"));
S=concat(idealprimedec(nf,2),concat(idealprimedec(nf,3),idealprimedec(nf,5)));
su=bnfsunit(bn,S);if(su[5][1]!=1,error("S class"));
gens=concat([bn.tu[2]],concat(bn.fu,su[1]));nG=#gens;
print("cert=1 Cl=",bn.clgp[1]," Sclass=",su[5][1]," gens=",vector(nG,i,nfalgtobasis(nf,gens[i])));
print("dt=",nfalgtobasis(nf,dt));
gvals=vector(2^nG,k,prod(i=1,nG,if(bittest(k-1,i-1),gens[i],1)));
getrank(aa,bb)={
 my(L,sel=List(),sel2=List(),ok1,ok2,n1,n2);
 L=vector(#S,i,localimages(nf,aa,bb,S[i],gvals));
 for(i=1,#gvals,ok1=1;ok2=1;
  for(j=1,#L,if(!contains(L[j][1],L[j][3][i]),ok1=0);if(!contains(L[j][2],L[j][3][i]),ok2=0));
  if(ok1,listput(sel,i-1));if(ok2,listput(sel2,i-1)));
 n1=#sel;n2=#sel2;print("Masks ",Vec(sel)," / ",Vec(sel2)," ranks upper ",valuation(n1,2)+valuation(n2,2)-2);
};
print("NORM");getrank(-66,1125);print("PAIR");getrank(9*dt,-36*dt^2);
