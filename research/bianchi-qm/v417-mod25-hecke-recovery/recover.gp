{
read("bianchi-mod25-hecke-recovery/field.gp");
read("bianchi-mod25-hecke-recovery/trace-data.gp");
if(target_cond!=435436,error("wrong input support"));
if(bnf.no!=1 || sunit[5][1]!=1,error("unexpected class group"));
if(ellap(E0,11)!=2 || ellap(E0,19)!=-2,error("unexpected full-image controls"));
if((2^2-4*11)%25==0 || (-2)^2%5!=19%5,error("bad order witnesses"));
\\ comment: p11 projective order5, p19 order3, determinant full over Q.
basis=concat(bnf.fu,sunit[1]);dim=#basis;
if(dim!=18,error("unexpected basis size"));
print("Kummer basis dimension ",dim);
rows=List();rhs=List(); allrows=List(); allrhs=List();rankat=0;firsttests=0;
\\ Degree-one qqs of x-coordinate field F and p=1 mod5.  Use nontrivial
\\ unipotent of sign + (already enough in this control, exact full rank
\\ certified below).  Discriminant v5=1 guarantees non-scalar mod5.
for(kp=1,#TA,
 p=TA[kp][1]; if(p%5!=1 || p==4733 || p==23,next);
 a0=ellap(E0,p); if(a0%5!=2 || (a0*a0-4*p)%25==0,next);
 a1=TA[kp][2]; if((a1-a0)%5,error("family residual trace mismatch"));
 z0=ffgen(ffinit(p,5,'z)); EF=ellinit([0,0,0,-1,1],z0);
 roots=polrootsmod(elldivpol(E0,5),z0);
 if(#roots!=12,error("5torsion not split over degree5"));
 qqs=select(v->v.f==1,idealprimedec(nf,p));
 if(#qqs!=2,error("expected two fixed x-coordinates"));
 for(i=1,#qqs,
  pr=qqs[i];res=nfmodpr(nf,thx,pr);emb=ffembed(res,z0);
  xp=ffmap(emb,res); Ppt=[xp,ellordinate(EF,xp)[1]];
  if(vector(2,i,Ppt[i]^p)!=Ppt || ellmul(EF,Ppt,5)!=[0],error("bad fixed P"));
  Qpt=0;
  for(j=1,#roots,
    if(roots[j]!=Ppt[1] && roots[j]!=ellmul(EF,Ppt,2)[1],Qpt=[roots[j],ellordinate(EF,roots[j])[1]];break)
  );
  if(Qpt==0 || ellmul(EF,Qpt,5)!=[0],error("bad Q"));
  zet=ellweilpairing(EF,Ppt,Qpt,5);if(zet==1 || zet^5!=1 || zet^p!=zet,error("bad Weil pair"));
  qfr=vector(2,j,Qpt[j]^p); aa=-1;
  for(j=0,4,if(elladd(EF,Qpt,ellmul(EF,Ppt,j))==qfr,aa=j));
  if(aa<=0,error("bad unipotent parameter"));
  row=vector(dim,k,my(ur=ffmap(emb,nfmodpr(nf,basis[k],pr))^((p-1)/5),ex=-1);for(j=0,4,if(zet^j==ur,ex=j));if(ex<0,error("5residue invalid"));ex);
  bb=lift(Mod((a1-a0)/5,5)/Mod(aa,5));
  listput(allrows,row);listput(allrhs,bb);
  M0=matrix(#rows+1,dim,i,j,if(i<=#rows,rows[i][j],row[j]));
  if(matrank(Mod(M0,5))>#rows,
    listput(rows,row);listput(rhs,bb);
    print("rank ",#rows," p ",p," xP ",xp," eps+ a ",aa," target trace ",a1," reference ",a0," row ",row," rhs ",bb)
  );
  if(#rows==dim && rankat==0,rankat=p;firsttests=#allrows)
 )
);
if(#rows!=dim,error("failed full rank"));
M=matrix(dim,dim,i,j,rows[i][j]);sol=lift(matsolve(Mod(M,5),Mod(Vec(rhs)~,5)));
for(i=1,#allrows,if((allrows[i]*sol-allrhs[i])%5,error("inconsistent earlier row")));
print("solution ",Vec(sol)," full rank first at p ",rankat," tests ",firsttests," total tests including held-out ",#allrows);
drec=prod(i=1,dim,basis[i]^sol[i]);
write("bianchi-mod25-hecke-recovery/recovered.gp","Fpol=",fldpol,";");
write("bianchi-mod25-hecke-recovery/recovered.gp","drec=",drec,";");
print("BLIND TRACE-ONLY KUMMER RECOVERY PASS");
}
