
read("full2.gp");
if(#surv!=32,error("Selmer size"));
bd=gens[2];bd2=gens[3];
P2=nfbasistoalg(nf,[-30504,3577,28245/2,-9550,5599/2,2741/2]~);
P3=nfbasistoalg(nf,[8904,-11297,-7883/2,1074,-5411/2,-3313/2]~);
Q1=nfbasistoalg(nf,[270922,-18352277/2,-6440356,2383902,-15936545/2,1982392]~);
Q2=nfbasistoalg(nf,[-48968136,31941159/2,22917626,-17761040,29547645/2,-1826646]~);
if(P2^2-bd*P3^2!=-5*eps||bd*Q1^2-Q2^2!=eps,error("conic points"));
for(i=1,4,Q=([P2,P3,Q1,Q2])[i]; fa=idealfactor(nf,Q); for(j=1,matsize(fa)[1],if(fa[j,2]<0 && fa[j,1].p!=2,error("pole outside S"))));
Xvec=[[-10590,-2044,-3964,-2888,1818,-970]~,[-5913155,30537345,-2582463,-4739291,-6227395,-9089541]~,[-78615142/3389907,8456225/3389907,42029191/3389907,-23625857/3389907,7568600/1129969,9061255/3389907]~,[27560,22260,18674,11760,-3166,9670]~,[-13281250,9375000,10546875,-18750000,14453125,-18750000]~];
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

do_pair()={my(prodsg=1);
for(i=1,#S,
 pr=S[i]; pi=if(pr.e==1,pr.p,nfbasistoalg(nf,pr[2]));if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));
 xx=nfbasistoalg(nf,Xvec[i]);N=16;ev=nfeltval(nf,2,pr);
 U1=locsqrt(xx/bd,pr,pi,N);U2=locsqrt(xx-eps,pr,pi,N);U3=locsqrt((xx+4*eps)/bd,pr,pi,N);
 FF1=P2*U2-bd*P3*U3+5*eps;FF3=bd*Q1*U1-Q2*U2-eps;
 B1=min(nfeltval(nf,P2*U2,pr),nfeltval(nf,bd*P3*U3,pr))+N-ev;
 B3=min(nfeltval(nf,bd*Q1*U1,pr),nfeltval(nf,Q2*U2,pr))+N-ev;
 if(B1<=nfeltval(nf,FF1,pr)+2*ev||B3<=nfeltval(nf,FF3,pr)+2*ev,error("precision"));
 hs1=nfhilbert(nf,FF1,bd2,pr);hs3=nfhilbert(nf,FF3,bd2,pr);prodsg*=hs1*hs3;
 print("p=",pr.p," F vals=",[nfeltval(nf,FF1,pr),nfeltval(nf,FF3,pr)]," errors=",[B1,B3]," Hilbert=",[hs1,hs3]);
);
print("pair product=",prodsg);if(prodsg!=-1,error("nonzero pairing expected"));};
do_pair();
