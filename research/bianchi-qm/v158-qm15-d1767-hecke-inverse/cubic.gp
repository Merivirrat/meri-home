read("sign.gp");
J=rnfequation(nf,x^2-d,1);R=polredabs(J[1],1);
ym=subst(lift(J[2]),x,R[2]);
dm=subst(lift(d),y,ym);beta=R[2]-J[3]*ym;
if(subst(b.pol,y,ym)!=0||beta^2!=dm||poldegree(R[1])!=8||!polisirreducible(R[1]),error("wrong quadratic extension"));
wM=subst(lift(wK),y,ym);
sM=subst(lift(nfroots(b,x^2+3)[1]),y,ym);
print("M polynomial ",R[1]," emb y ",ym," w ",wM," zet ",sM);
bm=bnfinit(R[1],1);nm=bm.nf;
cert=bnfcertify(bm);if(!cert,error("uncertified M"));
print("M class ",bm.cyc," disc ",bm.disc," certification ",cert);
SM=concat(idealprimedec(bm,2),idealprimedec(bm,3));um=bnfsunit(bm,SM);
print("SM ",apply(pr->[pr.p,pr.e,pr.f],SM)," S class ",um[5]);
if(um[5][1]!=1||wM^2!=-1767||sM^2!=-3,error("bad Sclass or field embedding"));
print("unit rank ",#bm.fu," S rank ",#um[1]," torsion ",bm.tu);
GM=concat(concat([bm.tu[2]],bm.fu),um[1]);print("basis ",apply(lift,GM));
VM=matrix(#SM,#um[1],i,j,nfeltval(nm,um[1][j],SM[i]));if(!matdet(VM),error("singular valuations"));
coords(q)={
 my(vv=Col(vector(#SM,i,nfeltval(nm,q,SM[i]))),ss=VM^-1*vv,unit,co);
 if(denominator(ss)!=1,error("nonint S exp"));
 unit=q/prod(i=1,#ss,um[1][i]^ss[i]);co=bnfisunit(bm,unit);
 if(#co!=#bm.fu+1,error("not unit"));
 my(out=Col(concat(concat([co[#co]],Vec(co)[1..#bm.fu]),Vec(ss))));
 if(prod(i=1,#GM,GM[i]^out[i])!=q,error("coordinates failed"));return(out)
};
invol(q)=subst(lift(q),x,Mod(-x,bm.pol));
if(invol(ym)!=ym||invol(beta)!=-beta,error("not relative involution"));
C=matrix(#GM,#GM,i,j,0);
{for(j=1,#GM,C[,j]=coords(invol(GM[j])))}
print("tau action ",C);
if(lift(Mod(C^2-matid(#GM),3))!=matrix(#GM,#GM),error("bad tau"));
anti=matker(Mod(C+matid(#GM),3));
if(#GM!=10||matsize(anti)!=[10,4],error("unexpected anti dimension"));
print("anti dimension ",matsize(anti)," basis ",lift(anti));
WA=vector(matsize(anti)[2],j,prod(i=1,#GM,GM[i]^lift(anti[i,j])));
print("anti generators ",apply(lift,WA));
zet=(sM-1)/2;
if(zet^2+zet+1!=0,error("zet"));
qr=List();nqr=List();qq=List();nqq=List();
{forprime(p=5,1800,
 if(p%3!=1||kronecker(-1767,p)!=1,next);
 ppM=idealprimedec(bm,p);
 for(j=1,#ppM,pr=ppM[j];if(pr.f!=1||pr.e!=1,next);
  wk=polcoef(nfmodpr(nm,wM,pr).pol,0);tr=traces(p,wk);if(!#tr,next);
  if(tr[1]%3==0,error("M degree-one but nontrivial sign"));
  zz=nfmodpr(nm,zet,pr);if(zz==1,error("bad zet"));
  r=vector(#WA,i,my(q=nfmodpr(nm,WA[i],pr)^((p-1)/3));if(q==1,0,if(q==zz,1,if(q==zz^2,2,error("cube")))));
  if((1+p-tr[1])%9==0||(1+p+tr[1])%9==0,
   listput(qr,r);listput(qq,[p,wk,tr[1]]),
   listput(nqr,r);listput(nqq,[p,wk,tr[1]])
  )
 )
)}
B=Mod(Mat(Vec(qr)~),3);K3=matker(B);
print("splitting probes ",#qr," rank ",matrank(B)," kernel ",lift(K3));
print("nonsplitting probes ",#nqr);
for(i=1,#nqr,if(lift(Mod(Mat(nqr[i])*K3,3))==matrix(1,matsize(K3)[2]),error("nonsplitting contradicted")));
print("all nonsplitting pass");
CERT=anti*K3;print("final basis coefficient columns ",lift(CERT));
rad=vector(matsize(CERT)[2],j,prod(i=1,#GM,GM[i]^lift(CERT[i,j])));print("final radicands ",apply(lift,rad));
for(i=1,#qr,print("split ",qq[i]," ",qr[i]));
for(i=1,#nqr,print("nonsp ",nqq[i]," ",nqr[i]));
if(matsize(K3)[2]!=2,error("not dim2"));
lines=[Col([1,0]),Col([0,1]),Col([1,1]),Col([1,2])];
{for(j=1,#lines,wit=0;
 for(i=1,#nqr,if(lift(Mod((Mat(nqr[i])*K3*lines[j])[1],3))==0,wit=i;break));
 if(!wit,error("line survives",lines[j]));
 print("line ",Vec(lines[j])," excluded by ",nqq[wit]," row ",nqr[wit])
)}
print("EXACT C3^2 SUBSPACE recovered without geometry");
