\\ General exact full2 rank upper on A' for rational j with full S4.
ins(bas,code)={my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas)};
reduce2(bas,code)={my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1)&&bas[i],v=bitxor(v,bas[i])));return(v)};
rk(bas)=sum(i=1,#bas,bas[i]!=0);
sig(xx,pr,pi,bid)={my(v=nfeltval(nf,xx,pr),lg=ideallog(nf,xx/pi^v,bid),res=v%2);for(i=1,#lg,if(lg[i]%2,res+=2^i));return(res)};
pointcode(xx,pr,pi,bid,nB)={my(x2=xx-e2,x3=xx-e3,c1,c2,c3);if(xx==0||x2==0||x3==0,return(-1));c1=sig(xx,pr,pi,bid);c2=sig(x2,pr,pi,bid);c3=sig(x3,pr,pi,bid);if(bitxor(bitxor(c1,c2),c3),return(-1));return(c1+2^nB*c2)};
localimage(pr)={
 my(p=pr.p,deg=pr.e*pr.f,k=2*nfeltval(nf,2,pr)+1,pi,modu,bid,nB,goal,bas,cod,xx,unit,expo,rr,ctr=0,ws=List(),sgs);
 pi=if(pr.e==1,p,nfbasistoalg(nf,pr[2]));if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 modu=idealpow(nf,pr,k);bid=idealstar(nf,modu,2,2);nB=1+#bid.cyc;goal=2+if(p==2,deg,0);if(nB!=goal||sum(i=1,#bid.cyc,bid.cyc[i]!=2),error("local squareclass dimensions"));
 bas=vector(2*nB);
 cod=sig(e2*e3,pr,pi,bid)+2^nB*sig(-e2,pr,pi,bid);bas=ins(bas,cod);
 cod=sig(e2,pr,pi,bid)+2^nB*sig(e2*(e2-e3),pr,pi,bid);bas=ins(bas,cod);
 setrand(123456+p);
 while(rk(bas)<goal&&ctr<20000,ctr++;unit=nfbasistoalg(nf,Col(vector(3,i,random(101)-50)));if(unit==0,next);expo=random(15)-5;rr=random(3);xx=pi^expo*unit+if(rr==0,0,if(rr==1,e2,e3));cod=pointcode(xx,pr,pi,bid,nB);if(cod>=0&&reduce2(bas,cod),bas=ins(bas,cod);listput(ws,[nfalgtobasis(nf,xx),cod])));
 if(rk(bas)!=goal,error("incomplete local image ",p));
 sgs=vector(nG,i,sig(gens[i],pr,pi,bid));
 print("LOCAL p=",p," e=",pr.e," f=",pr.f," basis=",bas," witnesses=",Vec(ws));
 return([nB,bas,sgs]);
};
job(aa,bb)={
 my(t0,fac,L,cols,rows,rr,nB,bas,sgs,Q,E,Ea,ss,Wsq,W,sg,jj=aa/bb);
 t0=-jj^2;P=y^3+bb^2*y^2+(4*aa^2-bb^2)*bb^2*y-bb^6;
 if(!polisirreducible(P)||polgalois(x^4+2*bb*x^3+2*bb^2*x^2-aa^2*bb^2)[1]!=24,print("SKIP group j=",jj);return());
 Delta=core(-(16*aa^4-13*aa^2*bb^2+8*bb^4));bn=bnfinit(P,1);if(!bnfcertify(bn),error("class"));nf=bn.nf;d=Mod(y,P)/bb^2;e2=Delta*d*bb^2;e3=-7*e2;
 fac=factor(abs(14*Delta*bb));S=[];for(i=1,matsize(fac)[1],S=concat(S,idealprimedec(nf,fac[i,1])));
 su=bnfsunit(bn,S);if(su[5][1]%2==0,print("SKIP even S class j=",jj," Delta=",Delta," class=",bn.no," S=",su[5][1]);return());
 gens=concat([bn.tu[2]],concat(bn.fu,su[1]));nG=#gens;for(i=1,3,ff=idealfactor(nf,[e2,e3,e2-e3][i]);for(j=1,matsize(ff)[1],if(!setsearch(Set(S),ff[j,1]),error("bad support"))));
 print("CASE j=",jj," Delta=",Delta," F disc=",nf.disc," Cl=",bn.no," Scl=",su[5][1]," nG=",nG," gens=",apply(z->nfalgtobasis(nf,z),gens));
 L=vector(#S,i,localimage(S[i]));rows=List();
 for(i=1,#L,nB=L[i][1];bas=L[i][2];sgs=L[i][3];
 cols=vector(2*nG,k,reduce2(bas,if(k<=nG,sgs[k],2^nB*sgs[k-nG])));
 for(b=0,2*nB-1,rr=vector(2*nG,k,bittest(cols[k],b));if(vecsum(rr)>0,listput(rows,rr)));
 );
 listput(rows,concat(vector(nG),apply(g->nfeltsign(nf,g)[1]<0,gens)));
 mat=matrix(#rows,2*nG,i,j,rows[i][j]);dim=2*nG-matrank(Mod(mat,2));
 Ea=ellinit([0,-3*e2,0,4*e2^2,0],nf);ss=2*jj/(d+1);Wsq=-e2*(1+ss^2)*(4*ss^4+11*ss^2+8);W=nfroots(nf,x^2-Wsq);
 if(#W!=2,error("seed W"));Q=[-4*e2*(1+ss^2),4*e2*W[1]];if(!ellisoncurve(Ea,Q),error("seed Q"));
 print("RESULT j=",jj," Delta=",Delta," Selmer=",dim," rankUpper=",dim-2," Qord=",ellorder(Ea,Q)," Q=",apply(v->nfalgtobasis(nf,v),Q));
};
{for(bb=2,8,for(aa=1,12,if(gcd(aa,bb)!=1,next);iferr(job(aa,bb),ERR,print("ERROR j=",aa/bb," ",ERR))))}
