\\ Full rational two-torsion descent in cubic resolvent fields; exact local images.
\\ PARI/GP 2.17.2
ins(bas,code)= { my(vv=code,ii); forstep(ii=#bas,1,-1,if(bittest(vv,ii-1),if(bas[ii],vv=bitxor(vv,bas[ii]),bas[ii]=vv;return(bas))));return(bas) }
contains(bas,code)= { my(vv=code,ii);forstep(ii=#bas,1,-1,if(bittest(vv,ii-1),if(bas[ii],vv=bitxor(vv,bas[ii]),return(0))));return(vv==0) }
rk(bas)=sum(ii=1,#bas,bas[ii]!=0);
sig(xx,pr,pi,bid)= { my(vv=nfeltval(nf,xx,pr),lg=ideallog(nf,xx/pi^vv,bid),res=vv%2); for(ii=1,#lg,if(lg[ii]%2,res+=2^ii)); return(res) }
pointcode(xx,pr,pi,bid,nB)= { my(x2=xx-ep,x3=xx+3*ep,c1,c2,c3);if(xx==0||x2==0||x3==0,return(-1)); c1=sig(xx,pr,pi,bid);c2=sig(x2,pr,pi,bid);c3=sig(x3,pr,pi,bid);if(bitxor(bitxor(c1,c2),c3),return(-1));return(c1+2^nB*c2) }
localimage(pr)={
 my(p=pr.p,deg=pr.e*pr.f,k=2*nfeltval(nf,2,pr)+1,pi,modu,bid,nB,goal,bas,cod,xx,unit,expo,rr,ctr=0,ws=List(),sgs);
 pi=if(pr.e==1,p,nfbasistoalg(nf,pr[2])); if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 modu=idealpow(nf,pr,k);bid=idealstar(nf,modu,2,2);nB=1+#bid.cyc;goal=2+if(p==2,deg,0);
 if(nB!=goal,error("local squareclass dimension"));
 bas=vector(2*nB);
 cod=sig(-3,pr,pi,bid)+2^nB*sig(-ep,pr,pi,bid);bas=ins(bas,cod);
 cod=sig(ep,pr,pi,bid);bas=ins(bas,cod);
 print("local ",[p,pr.e,pr.f,nfalgtobasis(nf,pi)]," torsion rank ",rk(bas)," goal ",goal);
 setrand(123456+p);
 while(rk(bas)<goal && ctr<200000,
  ctr++;
  unit=nfbasistoalg(nf,Col(vector(3,i,random(61)-30)));
  if(unit==0,next);
  expo=random(15)-4;rr=random(3);
  xx=pi^expo*unit+if(rr==0,0,if(rr==1,ep,-3*ep));
  cod=pointcode(xx,pr,pi,bid,nB);
  if(cod>=0 && !contains(bas,cod),if(!nfislocalpower(nf,pr,xx*(xx-ep)*(xx+3*ep),2),error("bad local point"));bas=ins(bas,cod);listput(ws,nfalgtobasis(nf,xx));print("local witness ",nfalgtobasis(nf,xx)," code ",cod," rank ",rk(bas)," tries ",ctr));
 );
 if(rk(bas)!=goal,error("did not find complete local Kummer image"));
 sgs=vector(#gvals,i,sig(gvals[i],pr,pi,bid));
 return([nB,bas,sgs,Vec(ws)]);
};
normalize(q)={
 my(fa=idealfactor(nf,q),ii=matid(3),gg,aa);
 for(k=1,matsize(fa)[1],ii=idealmul(nf,ii,idealpow(nf,fa[k,1],fa[k,2]\2)));
 gg=nfbasistoalg(nf,bnfisprincipal(bn,ii,1)[2]);aa=q/gg^2;
 print("Normalization: g ",nfalgtobasis(nf,gg)," d ",nfalgtobasis(nf,aa));
 return(aa);
};
go(ind,tw)={
 my(Ps=[y^3+4*y-2,y^3+9*y-8],Ds=[-91,-129],P=Ps[ind],S0,fa,cl,L,sv=List(),nG,su,x,yv,ok,rsigns,rallow);
 bn=bnfinit(P,1); if(!bnfcertify(bn),error("bnf cert")); nf=bn.nf;
 if(#bn.clgp.cyc,error("nontrivial class group"));
 print("CASE ",ind," tw ",tw," cubic ",P," discr ",nf.disc," Cl trivial");
 ep=normalize(2*Mod(y,P)*if(tw,Ds[ind],1));
 S0=concat(idealprimedec(nf,2),idealprimedec(nf,3));fa=idealfactor(nf,ep);
 S=Vec(Set(concat(S0,vector(matsize(fa)[1],i,fa[i,1]))));
 su=bnfsunit(bn,S); if(su[5][1]!=1,error("S class nontrivial"));
 gens=concat([bn.tu[2]],concat(bn.fu,su[1])); nG=#gens;
 print("S-square generators ",vector(nG,i,nfalgtobasis(nf,gens[i])));
 gvals=vector(2^nG,k,prod(i=1,nG,if(bittest(k-1,i-1),gens[i],1)));
 L=vector(#S,i,localimage(S[i]));
 rsigns=vector(#gvals,i,(nfeltsign(nf,gvals[i])[1]<0));
 rallow=1+2*(nfeltsign(nf,-ep)[1]<0);
 for(i=1,#gvals,for(jj=1,#gvals,
  rr=rsigns[i]+2*rsigns[jj];if(rr!=0 && rr!=rallow,next);
  ok=1;for(k=1,#L,if(!contains(L[k][2],L[k][3][i]+2^L[k][1]*L[k][3][jj]),ok=0;break));
  if(ok,listput(sv,[i-1,jj-1]));
 ));
 if(2^valuation(#sv,2)!=#sv,error("not power of two"));
 print("Selmer pairs ",Vec(sv));
 print("CASE RESULT ",[ind,tw]," Selmer dim ",valuation(#sv,2)," rank upper ",valuation(#sv,2)-2);
 return([ep,gens,Vec(sv)]);
};
R11=go(1,0);
R12=go(1,1);
R21=go(2,0);
R22=go(2,1);
