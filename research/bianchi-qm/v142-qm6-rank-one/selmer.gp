\\ Exact full-2-descent upper bound on the elliptic Weil-resolvent factor of known D19 QM6 level-two curve.
\\ GP 2.17.2, entirely finite local squareclass operations, no GRH.
P=y^6+2*y^5+y^4-188*y^3-169*y^2+190*y+9311;
bn=bnfinit(P,1); if(!bnfcertify(bn),error("bnf cert")); nf=bn.nf;
a=Mod((y^3+y^2+y-89)/(2*y+10),P); w=2*a-1; j=(-787+168*w)/1849;
if(w*w!=-19,error("w"));
z=nfroots(nf,x^3+4*j*x-4*j*j)[1]; if(z^3+4*j*z-4*j*j!=0,error("resolvent"));
fac=idealfactor(nf,z); ii=matid(6);
for(i=1,matsize(fac)[1],if(fac[i,2]%2,error("odd ideal val"));ii=idealmul(nf,ii,idealpow(nf,fac[i,1],fac[i,2]/2)));
princ=bnfisprincipal(bn,ii,1); if(princ[1]!=[0]~,error("square root ideal nonprincipal"));
gen=nfbasistoalg(nf,princ[2]); eps=z/gen^2; if(idealfactor(nf,eps)!=matrix(0,2),error("not unit"));
print("bnfcertify=1 Cl=",bn.clgp," eps basis=",nfalgtobasis(nf,eps)," eps units=",bnfisunit(bn,eps));
S=concat(idealprimedec(nf,2),idealprimedec(nf,3)); if(#S!=2,error("bad S"));
su=bnfsunit(bn,S); if(su[5][1]%2!=1,error("S class even"));
gens=concat([bn.tu[2]],concat(bn.fu,su[1])); nG=#gens; if(nG!=5,error("unexpected S square dim"));
print("S-class=",su[5][1]," S-squareclasses=",vector(nG,i,nfalgtobasis(nf,gens[i])));
gvals=vector(2^nG,k,prod(i=1,nG,if(bittest(k-1,i-1),gens[i],1)));
\\ Insert GF2 vector encoded as nonnegative integer into echelon list of pivot vectors.
ins(bas,code)= { my(v=code,i); forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas) }
contains(bas,code)= { my(v=code,i);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),return(0))));return(v==0) }
rk(bas)=sum(i=1,#bas,bas[i]!=0);
\\ Local P squareclass signature: valuation parity followed by unit logarithm modulo squares.
sig(xx,pr,pi,bid)= { my(v=nfeltval(nf,xx,pr),lg=ideallog(nf,xx/pi^v,bid),res=v%2); for(i=1,#lg,if(lg[i]%2,res+=2^i)); return(res) }
\\ For affine x != roots, return packed Kummer class only if product is locally square.
pointcode(xx,pr,pi,bid,nB)= { my(x2=xx-eps,x3=xx+3*eps,c1,c2,c3);if(xx==0||x2==0||x3==0,return(-1)); c1=sig(xx,pr,pi,bid);c2=sig(x2,pr,pi,bid);c3=sig(x3,pr,pi,bid);if(bitxor(bitxor(c1,c2),c3),return(-1));return(c1+2^nB*c2) }
\\ Build exact local images from torsion and actual completion points, using random choices merely to find witnesses (full known dimension).
localimage(pr)={
 my(p=pr.p,deg=pr.e*pr.f,k=2*nfeltval(nf,2,pr)+1,pi,modu,bid,nB,goal,bas,cod,xx,unit,expo,rr,ctr=0,ws=List(),sgs);
 pi=if(pr.e==1,p,nfbasistoalg(nf,pr[2])); if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 modu=idealpow(nf,pr,k);bid=idealstar(nf,modu,2,2);nB=1+#bid.cyc;goal=2+if(p==2,deg,0);
 print("local p=",p," e=",pr.e," f=",pr.f," unit quotient=",bid.cyc," dim Kummer=",goal," pi=",nfalgtobasis(nf,pi));
 bas=vector(2*nB);
 cod=sig(-3,pr,pi,bid)+2^nB*sig(-eps,pr,pi,bid);bas=ins(bas,cod);
 cod=sig(eps,pr,pi,bid);bas=ins(bas,cod);
 print("torsion local rank=",rk(bas));
 setrand(123456+p);
 while(rk(bas)<goal && ctr<200000,
  ctr++;
  unit=nfbasistoalg(nf,Col(vector(6,i,random(61)-30)));
  if(unit==0,next);
  expo=random(15)-4;rr=random(3);
  xx=pi^expo*unit+if(rr==0,0,if(rr==1,eps,-3*eps));
  cod=pointcode(xx,pr,pi,bid,nB);
  if(cod>=0 && !contains(bas,cod),bas=ins(bas,cod);listput(ws,[nfalgtobasis(nf,xx),cod]);print("local witness p=",p," rank=",rk(bas)," x=",nfalgtobasis(nf,xx)," code=",cod," tries=",ctr));
 );
 if(rk(bas)!=goal,error("did not find complete local Kummer image"));
 print("local basis p=",p," rank=",rk(bas)," basis=",bas);
 sgs=vector(#gvals,i,sig(gvals[i],pr,pi,bid));
 return([nB,bas,sgs,Vec(ws)]);
};
L=vector(#S,i,localimage(S[i]));
surv=List();
for(i=1,#gvals,for(jj=1,#gvals,ok=1;for(q=1,#L,if(!contains(L[q][2],L[q][3][i]+2^L[q][1]*L[q][3][jj]),ok=0;break));if(ok,listput(surv,[i-1,jj-1]))));
print("surviving squareclass pairs=",Vec(surv));
n=#surv;if(2^valuation(n,2)!=n,error("not a vector-space size"));
print("Selmer dim upper=",valuation(n,2)," rank upper=",valuation(n,2)-2);
