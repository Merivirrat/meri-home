\\ Cassels pairing on the 3-dimensional quotient of Selmer by rational 2-torsion.
\\ Formula (Shukla–Stoll arXiv:2302.01640 §3.2, Cassels): product over v of Hilbert symbols of tangent forms.
read("selmer.gp");
solnorm(bd,aa)={
 my(T=rnfisnorminit(P,x^2-bd,1),r=rnfisnorm(T,aa),ff,u0,v0);
 if(r[2]!=1,error("norm failed"));ff=lift(r[1]);
 u0=polcoeff(ff,0,x);v0=polcoeff(ff,1,x);
 if(u0^2-bd*v0^2!=aa,error("norm check",r));return([u0,v0]);
};
redalg(xx,id)=nfbasistoalg(nf,nfeltreduce(nf,xx,id));
modpow(a,k,id)={ my(r=1);while(k,if(k%2,r=redalg(r*a,id));k=k\2;if(k,a=redalg(a*a,id)));return(r) };
\\ Local square root approximation, with certified existence and precision: v(r^2-a) >= v(a)+N.
locsqrt(aa,pr,pi,N)={
 my(va=nfeltval(nf,aa,pr),unit,id,bid,lg,r=1,powr,cys,gg);
 if(va%2,error("odd val"));unit=aa/pi^va;id=idealpow(nf,pr,N);bid=idealstar(nf,id,2);lg=ideallog(nf,unit,bid);cys=bid.cyc;
 for(i=1,#lg,
  if(cys[i]%2==0,if(lg[i]%2,error("not square"));powr=lg[i]/2,powr=(lg[i]*(cys[i]+1)/2)%cys[i]);
  gg=if(type(bid.gen[i])=="t_COL",nfbasistoalg(nf,bid.gen[i]),bid.gen[i]);
  r=redalg(r*modpow(gg,powr,id),id);
 );
 r=r*pi^(va/2);
 if(nfeltval(nf,r*r-aa,pr)<va+N,error("root precision"));
 return(r);
};
findpx(bd,pr,pi)={
 my(k=2*nfeltval(nf,2,pr)+1,bid=idealstar(nf,idealpow(nf,pr,k),2,2),bb,xx,unit,rr,expo);
 bb=sig(bd,pr,pi,bid);setrand(43521);
 for(i=1,100000,
  unit=nfbasistoalg(nf,Col(vector(6,i,random(101)-50)));if(unit==0,next);
  expo=random(19)-6;rr=random(3);xx=pi^expo*unit+if(rr==0,0,if(rr==1,eps,-3*eps));
  if(xx==0||xx==eps||xx==-3*eps,next);
  if(sig(xx,pr,pi,bid)==0&&sig(xx-eps,pr,pi,bid)==bb&&sig(xx+3*eps,pr,pi,bid)==bb,return(xx));
 );
 error("no local x");
};
\\ For this simple basis first coefficient=1, second=third=bd.
\\ H2: U1²-bd U3²+3 eps T²=0; H3:U1²-bd U2²-eps T²=0.
tangent_eval(bd,pp,qq,xx,pr,pi)={
 my(e=nfeltval(nf,2,pr),N,r1,r2,r3,F2,F3,B2,B3,safe=0,Nused=0);
 forstep(N=16,48,8,
  r1=locsqrt(xx,pr,pi,N);r2=locsqrt((xx-eps)/bd,pr,pi,N);r3=locsqrt((xx+3*eps)/bd,pr,pi,N);
  F2=pp[1]*r1-bd*pp[2]*r3+3*eps;F3=qq[1]*r1-bd*qq[2]*r2-eps;
  if(F2==0||F3==0,next);
  B2=min(nfeltval(nf,pp[1]*r1,pr),nfeltval(nf,bd*pp[2]*r3,pr))+N-e;
  B3=min(nfeltval(nf,qq[1]*r1,pr),nfeltval(nf,bd*qq[2]*r2,pr))+N-e;
  if(B2>nfeltval(nf,F2,pr)+2*e&&B3>nfeltval(nf,F3,pr)+2*e,safe=1;Nused=N;break);
 );
 if(!safe,error("tangent precision"));
 print("local t precision N=",Nused," valuations F2,F3=",nfeltval(nf,F2,pr),",",nfeltval(nf,F3,pr)," error bounds=",B2,",",B3);
 return([F2,F3,Nused]);
};
pr2=S[1];pi2=nfbasistoalg(nf,pr2[2]);pr3=S[2];
b3=idealstar(nf,pr3,2,2);if(sum(i=1,3,sig(gens[i],pr3,3,b3))!=0,error("p3 unit not square"));
\\ All target second-arguments are global units, local squares at the only prime over 3.
\\ Outside 2,3 the conic points are integral, tangent forms primitive (nonzero unit T coeff);
\\ all conics smooth, so tangent evaluation at a primitive projected local point has even valuation.
mat=matrix(3,3);
do_all()={ for(ib=1,3,
 bd=gens[ib]; pp=solnorm(bd,-3*eps);qq=solnorm(bd,eps);
 for(ii=1,2,for(jj=1,2,ff=idealfactor(nf,if(ii==1,pp[jj],qq[jj]));for(k=1,matsize(ff)[1],if(ff[k,2]<0&&ff[k,1]!=pr2,error("extra pole")))));
 print("b basis ",ib," H2 point=",vector(2,k,nfalgtobasis(nf,pp[k]))," H3 point=",vector(2,k,nfalgtobasis(nf,qq[k])));
 xx=findpx(bd,pr2,pi2);print("x local witness=",nfalgtobasis(nf,xx));FS=tangent_eval(bd,pp,qq,xx,pr2,pi2);
 for(ic=1,3,sg=nfhilbert(nf,FS[1],gens[ic],pr2)*nfhilbert(nf,FS[2],gens[ic],pr2); mat[ib,ic]=(1-sg)/2);
); };
do_all();
print("CASSELS matrix=",mat);
if(mat!=mat~||sum(i=1,3,mat[i,i])!=0,error("pairing not symmetric/alternating"));
print("rank over F2=",matrank(Mod(mat,2)));
