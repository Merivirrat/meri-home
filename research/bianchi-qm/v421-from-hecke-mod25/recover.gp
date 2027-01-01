rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
read("bianchi-from-hecke-mod25/field-E2-data.gp");
read("bianchi-mod25-hecke-D3/trace-data.gp");
nf=nfinit(newP); bnf=bnfinit(newP,1);
if(bnf.no!=1,error("unexpected class group"));
if(nf.disc!=3^12*5^22*73^8 || nf.sign!=[0,12],error("incorrect field"));
print("Class 5-primary exclusion separately certified by principal.gp and class5-bound.py");
read("bianchi-from-hecke-mod25/reference-data.gp");
Knf=nfinit(y^2-y+1);ii=Mod(y,y^2-y+1);E0=ellinit(ER2,Knf);
if(Mod(iz,newP)^2-Mod(iz,newP)+1!=0,error("incorrect i embedding"));
f=elldivpol(E0,5);fcoeff=vector(13,j,subst(lift(polcoef(f,j-1)),y,Mod(iz,newP)));
if(sum(j=1,13,fcoeff[j]*Mod(thx,newP)^(j-1))!=0,error("incorrect x(P) embedding"));
N0=idealnorm(Knf,ellglobalred(E0)[1]);if(N0!=NR2 || target_cond_norm!=145543303171453 || idealnorm(Knf,target_cond)!=target_cond_norm,error("bad conductor input"));
sp=Vec(Set(concat([5],Vec(factor(N0*target_cond_norm)[,1]))));if(sp!=[5,11,43,73,17599,936259],error("support"));
Ss=concat(vector(#sp,i,idealprimedec(nf,sp[i])));
print("S lengths ",vector(#sp,i,#idealprimedec(nf,sp[i])));
su=bnfsunit(bnf,Ss);if(su[5][1]!=1,error("unexpected S class"));
basis=concat(bnf.fu,su[1]);dim=#basis;print("Kummer basis dimension ",dim," fu#",#bnf.fu," extra#",#su[1]);
if(#bnf.fu!=11 || #su[1]!=#Ss || dim!=11+#Ss,error("wrong dimension"));
for(i=1,#basis,
 fac=idealfactor(nf,basis[i]);
 if(i<=#bnf.fu && matsize(fac)[1]!=0,error("unit verification failed"));
 for(j=1,matsize(fac)[1],if(!setsearch(Set(sp),fac[j,1].p),error("basis element not S-unit")));
);
print("PASS all actual S-units and supports verified by exact ideal factorization");
rows=List();rhs=List();allrows=List();allrhs=List();rankat=0;firsttests=0;
for(kp=1,#TA,
 p=TA[kp][1];rr=TA[kp][2];a1=TA[kp][3];
 qqK=select(v->rc(nfmodpr(Knf,ii,v))==rr,idealprimedec(Knf,p));
 if(#qqK!=1,error("bad K prime label"));if(N0%p==0,next);a0=ellap(E0,qqK[1]);
 if(a0%5!=2 || (a0*a0-4*p)%25==0,next);
 if((a1-a0)%5,error("family residual trace mismatch"));
 gff=ffgen(ffinit(p,5,'wff)); EF=ellinit(vector(5,j,subst(lift(ER2[j]),y,rr)),gff);
 roots=polrootsmod(elldivpol(EF,5),gff);
 if(#roots!=12,error("5torsion not split over degree5"));
 qqs=select(v->v.f==1 && rc(nfmodpr(nf,iz,v))==rr,idealprimedec(nf,p));
 if(#qqs!=2,error("expected two fixed x-coordinates"));
 for(i=1,#qqs,
  pr=qqs[i];res=nfmodpr(nf,thx,pr);emb=ffembed(res,gff);
  xp=ffmap(emb,res); Ppt=[xp,ellordinate(EF,xp)[1]];
  if(vector(2,i,Ppt[i]^p)!=Ppt || ellmul(EF,Ppt,5)!=[0],error("bad fixed P"));
  Qpt=0;
  for(j=1,#roots,
    if(roots[j]!=Ppt[1] && roots[j]!=ellmul(EF,Ppt,2)[1],Qpt=[roots[j],ellordinate(EF,roots[j])[1]];break)
  );
  if(Qpt==0 || ellmul(EF,Qpt,5)!=[0],error("bad Q"));
  zet=ellweilpairing(EF,Ppt,Qpt,5);if(zet==1 || zet^5!=1 || zet^p!=zet,error("bad Weil pair"));
  qfr=vector(2,j,Qpt[j]^p);aa=-1;
  for(j=0,4,if(elladd(EF,Qpt,ellmul(EF,Ppt,j))==qfr,aa=j));
  if(aa<=0,error("bad unipotent parameter"));
  row=vector(dim,k,my(ur=ffmap(emb,nfmodpr(nf,basis[k],pr))^((p-1)/5),ex=-1);for(j=0,4,if(zet^j==ur,ex=j));if(ex<0,error("5residue invalid"));ex);
  bb=lift(Mod((a1-a0)/5,5)/Mod(aa,5));
  listput(allrows,row); listput(allrhs,bb);
  M0=matrix(#rows+1,dim,i,j,if(i<=#rows,rows[i][j],row[j]));
  if(matrank(Mod(M0,5))>#rows,
   listput(rows,row);listput(rhs,bb);
   print("rank ",#rows," p ",p," i ",rr," xP ",xp," aa ",aa," a1,a0 ",a1," ",a0," row ",row," rhs ",bb)
  );
  if(#rows==dim && rankat==0,rankat=p;firsttests=#allrows)
 )
);
if(#rows!=dim,error("failed full rank"));
M=matrix(dim,dim,i,j,rows[i][j]);sol=lift(matsolve(Mod(M,5),Mod(Vec(rhs)~,5)));
for(i=1,#allrows,if((allrows[i]*sol-allrhs[i])%5,error("inconsistent earlier row")));
print("solution ",Vec(sol)," rank first p ",rankat," initial tests ",firsttests," total tests ",#allrows);
drec=prod(i=1,dim,basis[i]^sol[i]);
write("bianchi-from-hecke-mod25/recovered.gp","drec=",drec,";");
print("BLIND TRACE RECOVERY PASS full-dimensional Kummer group");
}
