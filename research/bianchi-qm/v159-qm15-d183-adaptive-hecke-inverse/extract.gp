read(getenv("TRACE_INPUT"));
if(#vals!=100||(#acquired!=0&&#acquired!=4),error("wrong trace input"));
bk=bnfinit(y^2-y+46,1);
PP=List();
{forprime(p=2,2000,pp=idealprimedec(bk,p);
  for(j=1,#pp,pr=pp[j];id=idealhnf(bk,pr);listput(PP,[p^pr.f,id[1,2],p,pr.e,pr.f,id])))}
PP=vecsort(Vec(PP))[1..#vals];
tab=vector(#vals,i,[PP[i][3],PP[i][2],PP[i][5],PP[i][1],vals[i]]);
tab=concat(tab,apply(z->[z[1],z[2],1,z[1],z[3]],acquired));
b=bnfinit(y^4-y^3+16*y^2+15*y+225,1);nf=b.nf;
if(!bnfcertify(b),error("class certificate"));
S=concat(idealprimedec(b,2),idealprimedec(b,3));su=bnfsunit(b,S);
if(su[5][1]!=1,error("S class"));print("base class ",b.cyc," S class trivial");
U=concat(concat([b.tu[2]],b.fu),su[1]);
wK=nfroots(b,x^2+183)[1];al=(1+wK)/2;
froba(a,q,r)={my(t=2,u=a,v);if(r==0,return(t));for(i=2,r,v=a*u-q*t;t=u;u=v);u};
belongs(pr,aa,p0,h,fk)={if(fk==2,return(1));aa==(-h%p0)};
sg=List();rhs=List();sp=List();
{for(i=1,#tab,rr=tab[i];p=rr[1];if(p==2||p==3,next);h=rr[2];fk=rr[3];q=rr[4];a=rr[5];
  pp=idealprimedec(b,p);
  for(j=1,#pp,pr=pp[j];if(pr.f%fk,error("residue ratio"));aa=nfmodpr(nf,al,pr);if(!belongs(pr,aa,p,h,fk),next);
    r=pr.f/fk;N=q^r;t=froba(a,q,r);if(N!=p^pr.f||N%3!=1,error("norm"));
    ev=vector(#U,k,my(s=nfmodpr(nf,U[k],pr)^((N-1)/2));if(s==1,0,if(s==-1,1,error("leg"))));
    listput(sg,ev);listput(rhs,t%3==0);listput(sp,[p,h,fk,r,t]);
  )
)}
A=Mod(Mat(Vec(sg)~),2);B=Mod(Col(Vec(rhs)),2);
vv=matinverseimage(A,B);
if(type(vv)!="t_COL"||A*vv!=B,error("sign inconsistent"));
print("SOURCE SIGN rank ",matrank(A)," rows ",#sg," solution ",lift(vv));
ind=matindexrank(A)[1];for(j=1,#ind,i=ind[j];print("sign pivot ",sp[i]," ",sg[i]," bit ",rhs[i]));
if(matrank(A)!=#U,error("sign not unique"));
d=prod(i=1,#U,U[i]^lift(vv[i]));print("d ",d);
J=rnfequation(nf,x^2-d,1);R=polredabs(J[1],1);
ym=subst(lift(J[2]),x,R[2]);wM=subst(lift(wK),y,ym);alM=(1+wM)/2;
sM=subst(lift(nfroots(b,x^2+3)[1]),y,ym);zet=(sM-1)/2;
bm=bnfinit(R[1],1);nm=bm.nf;
cert=bnfcertify(bm);if(!cert,error("uncertified M"));print("M ",bm.pol," certified ",cert);
SM=concat(idealprimedec(bm,2),idealprimedec(bm,3));um=bnfsunit(bm,SM);
if(um[5][1]!=1,error("M S class"));print("M class ",bm.cyc," S class trivial");
GM=concat(concat([bm.tu[2]],bm.fu),um[1]);
VM=matrix(#SM,#um[1],i,j,nfeltval(nm,um[1][j],SM[i]));if(!matdet(VM),error("singular valuations"));
coords(q0)={
 my(v0=Col(vector(#SM,i,nfeltval(nm,q0,SM[i]))),ss=VM^-1*v0,unit,co,out);
 if(denominator(ss)!=1,error("nonint S exp"));
 unit=q0/prod(i=1,#ss,um[1][i]^ss[i]);co=bnfisunit(bm,unit);
 if(#co!=#bm.fu+1,error("not unit"));
 out=Col(concat(concat([co[#co]],Vec(co)[1..#bm.fu]),Vec(ss)));
 if(prod(i=1,#GM,GM[i]^out[i])!=q0,error("coord failure"));return(out)
};
autos=nfgaloisconj(bm); 
nontriv=select(a->subst(lift(ym),x,Mod(a,bm.pol))==ym&&a!=x,autos);
if(#nontriv!=1,error("involutions ",nontriv));
invol(q0)=subst(lift(q0),x,Mod(nontriv[1],bm.pol));
if(invol(ym)!=ym,error("involution"));
C=matrix(#GM,#GM,i,j,0);
{for(j=1,#GM,C[,j]=coords(invol(GM[j])))}
if(lift(Mod(C^2-matid(#GM),3))!=matrix(#GM,#GM),error("bad tau"));
anti=matker(Mod(C+matid(#GM),3));print("anti ",matsize(anti)," ",lift(anti));
WA=vector(matsize(anti)[2],j,prod(i=1,#GM,GM[i]^lift(anti[i,j])));
qr=List();nqr=List();qq=List();nqq=List();
{for(i=1,#tab,rr=tab[i];p=rr[1];if(p==2||p==3,next);h=rr[2];fk=rr[3];q=rr[4];a=rr[5];
  pp=idealprimedec(bm,p);
  for(j=1,#pp,pr=pp[j];if(pr.f%fk,error("residue ratio M"));aa=nfmodpr(nm,alM,pr);if(!belongs(pr,aa,p,h,fk),next);
    r=pr.f/fk;N=q^r;t=froba(a,q,r);if(N!=p^pr.f||N%3!=1||t%3==0,error("M norm/sign"));
    zz=nfmodpr(nm,zet,pr);if(zz==1,error("bad zet"));
    ev=vector(#WA,k,my(z=nfmodpr(nm,WA[k],pr)^((N-1)/3));if(z==1,0,if(z==zz,1,if(z==zz^2,2,error("cube")))));
    if((1+N-t)%9==0||(1+N+t)%9==0,
      listput(qr,ev);listput(qq,[p,h,fk,r,t]),
      listput(nqr,ev);listput(nqq,[p,h,fk,r,t])
    )
  )
)}
B=Mod(Mat(Vec(qr)~),3);K3=matker(B);print("SOURCE SPLIT ",#qr," rank ",matrank(B)," kernel ",lift(K3));
print("SOURCE NONSPLIT ",#nqr);
ind=matindexrank(B)[1];for(j=1,#ind,i=ind[j];print("split pivot ",qq[i]," ",qr[i]));
for(i=1,#nqr,if(lift(Mod(Mat(nqr[i])*K3,3))==matrix(1,matsize(K3)[2]),error("nonsplitting contradicted")));
n=matsize(K3)[2];if(n>6,error("kernel too big"));
normline(a)={my(j=1);while(j<=#a&&a[j]==0,j++);if(j>#a,error("zero"));return(lift(a/a[j]))};
L=List();
{forvec(e=vector(n,k,[0,2]),if(vecmax(e)!=0&&normline(Mod(Col(e),3))==Col(e),listput(L,Col(e))))}
NN=Mod(Mat(Vec(nqr)~),3)*K3;
ok(T0)={my(F0=NN*T0);return(sum(i=1,matsize(F0)[1],vecmax(lift(F0[i,]))==0)==0)};
sol1=List();sol2=List();keys=List();allkeys=List();
if(#L!=40,error("projective line count"));
{for(i=1,#L,if(ok(Mat(Mod(L[i],3))),listput(sol1,L[i])))}
{for(i=1,#L,for(j=i+1,#L,
 a0=Mod(L[i],3);b0=Mod(L[j],3);T0=Mat([a0,b0]);
 key=Set([normline(a0),normline(b0),normline(a0+b0),normline(a0-b0)]);
 if(!setsearch(Set(Vec(allkeys)),key),listput(allkeys,key));
 if(!ok(T0),next);
 if(setsearch(Set(Vec(keys)),key),next);
 listput(keys,key);listput(sol2,T0)
))}
if(#allkeys!=130,error("plane count"));print("exhaustive lines ",#L," planes ",#allkeys);
print("candidate lines ",#sol1," planes ",#sol2);
for(i=1,#sol1,print("line ",lift(sol1[i])));
for(i=1,#sol2,print("plane ",lift(sol2[i])));
{if(#sol1+#sol2==1,
 if(#sol1,CERT=anti*K3*Mod(Mat(sol1[1]),3),CERT=anti*K3*sol2[1]);
 print("EXACT W ",lift(CERT)),
 print("NOT YET UNIQUE"))};
