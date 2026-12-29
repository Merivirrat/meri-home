/* Independent exact classical Hecke separation of five surviving fields.
   No explicit QM model, geometric coordinate or point count is used. */
read("extract.gp");
assert(a)=if(!a,error("assertion failed"));
MM=mfinit([549,2,61],0); eform=mfeigenbasis(MM);
good=select(g0->mfcoef(g0,5)^2==15,eform);
assert(#good==1);
g0=good[1];
assert(mfcoef(g0,2)^2==-1);
print("classical orbit exact unique T5²=15, T2²=-1, newspace dim ",mfdim(MM));
getA(p,kdeg)={
 my(a0=lift(mfcoef(g0,p)^2),b0);
 if(type(a0)=="t_POL"&&poldegree(a0)>0,error("nonrational squared coefficient ",p," ",a0));
 a0=polcoef(a0,0);
 if(kdeg==1,
  if(!issquare(abs(a0),&b0),error("not square Bianchi split ",p," ",a0));
  return(b0),
  return(a0-2*kronecker(61,p)*p)
 )
};
{for(i=1,#tab, rr=tab[i]; p=rr[1];if(p==2||p==3||p==61,next);
 a0=getA(p,rr[3]);assert(abs(a0)==abs(rr[5]));
)}
print("absolute coefficient agreement at all stored good unramified classical places");
alive=vector(#sol2,i,i);
used=0;
{forprime(p=5,5000,
 if(#alive==1,break);if(p==61,next);
 fk=if(kronecker(-183,p)==1,1,2);
 pp=idealprimedec(bm,p); have=0;
 for(j=1,#pp,
  if(#alive==1,break);
  pr=pp[j];if(pr.e!=1||pr.f%fk,next);r=pr.f/fk;N=p^pr.f;
  if(N%3!=1,next);
  zz=nfmodpr(nm,zet,pr);if(zz==1,error("zet"));
  ev=vector(#WA,k,my(z0=nfmodpr(nm,WA[k],pr)^((N-1)/3));if(z0==1,0,if(z0==zz,1,if(z0==zz^2,2,error("cube")))));
  pred=vector(#alive,k, lift(Mod(Mat(ev)*K3*sol2[alive[k]],3))==matrix(1,2));
  if(vecmin(pred)==vecmax(pred),next);
  if(!have,a0=getA(p,fk);have=1);
  t0=froba(a0,p^fk,r);
  assert(t0%3!=0);
  aSplit=((1+N-t0)%9==0||(1+N+t0)%9==0);
  before=alive;
  alive=select(k->pred[setsearch(Set(before),k)]==aSplit,before);
  if(!#alive,error("no survivor"));
  used++;
  print("decisive probe p ",p," fK ",fk," fM ",pr.f," classical square ",lift(mfcoef(g0,p)^2)," absBianchi ",abs(a0)," norm ",N," tracepower ",t0," cubic row ",ev," before ",before," predicts ",pred," actual split ",aSplit," after ",alive)
 )
)}
print("exact survivor ",alive," decisive new probes ",used);
if(#alive!=1,error("not unique"));
CERT=anti*K3*sol2[alive[1]];
print("exact field Kummer basis ",lift(CERT));
