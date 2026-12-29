read(getenv("TRACE_INPUT"));
if(#vals!=26||(#acquired!=0&&#acquired!=4),error("wrong trace input"));
bk=bnfinit(y^2-y+442,1);
PP=List();
{forprime(p=2,300,pp=idealprimedec(bk,p);
  for(j=1,#pp,pr=pp[j];id=idealhnf(bk,pr);listput(PP,[p^pr.f,id[1,2],p,pr.e,pr.f,id])))}
PP=vecsort(Vec(PP))[1..26];
tab=vector(26,i,[PP[i][3],PP[i][2],PP[i][5],PP[i][1],vals[i]]);
tab=concat(tab,apply(z->[z[1],z[2],1,z[1],z[3]],acquired));
b=bnfinit(y^4-y^3+148*y^2+147*y+21609,1);nf=b.nf;
if(!bnfcertify(b),error("class certificate"));
S=concat(idealprimedec(b,2),idealprimedec(b,3));su=bnfsunit(b,S);
if(su[5][1]!=1,error("S class"));
U=concat(concat([b.tu[2]],b.fu),su[1]);
wK=nfroots(b,x^2+1767)[1];al=(1+wK)/2;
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
if(um[5][1]!=1,error("M S class"));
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
invol(q0)=subst(lift(q0),x,Mod(-x,bm.pol));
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
if(matsize(K3)[2]!=2,error("kernel not dim2"));
lines=[Col([1,0]),Col([0,1]),Col([1,1]),Col([1,2])];
{for(j=1,#lines,wit=0;
 for(i=1,#nqr,if(lift(Mod((Mat(nqr[i])*K3*lines[j])[1],3))==0,wit=i;break));
 if(!wit,error("line survives ",lines[j]),print("line ",Vec(lines[j])," excluded by ",nqq[wit]," row ",nqr[wit]))
)}
CERT=anti*K3; print("final anti kernel ",lift(CERT));
