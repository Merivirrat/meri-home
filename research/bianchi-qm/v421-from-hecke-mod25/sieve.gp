rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
read("bianchi-from-hecke-mod25/field-E2-data.gp");
read("bianchi-from-hecke-mod25/family-E2-data.gp");
read("bianchi-from-hecke-mod25/recovered.gp");
nf=nfinit(newP);sp=[5,11,43,73,17599,936259];
L=List();
forprime(p=7,3000,
 if(p%15!=1 || setsearch(Set(sp),p),next);
 qq=select(q->q.f==1,idealprimedec(nf,p));if(!#qq,next);
 for(i=1,#qq,
  pr=qq[i];wr=rc(nfmodpr(nf,iz,pr));
  ok=1;
  for(k=1,2,Q=if(k==1,Q1,Q2);for(j=0,5,c=polcoef(Q,j);if(c!=0 && idealval(nf,c,pr)<0,ok=0)));
  if(!ok || idealval(nf,drec,pr)!=0,next);
  a=Polrev(vector(6,j,Mod(rc(nfmodpr(nf,polcoef(Q1,j-1),pr)),p)),x);
  b=Polrev(vector(6,j,Mod(rc(nfmodpr(nf,polcoef(Q2,j-1),pr)),p)),x);
  d=Mod(rc(nfmodpr(nf,drec,pr)),p);if(d==0,error("d zero"));
  tab=vector(p+1,j,
    aa=if(j==p+1,1,subst(a,x,j-1));bb=if(j==p+1,1,subst(b,x,j-1));
    if(aa==0 || bb==0,3,my(r=aa/bb);(if((r/d)^((p-1)/5)==1,1,0)+2*if((r*d)^((p-1)/5)==1,1,0)))
  );
  listput(L,[p,wr,tab]);
 );
 if(#L>=28,break);
);
if(#L<20,error("too few sieve tests"));
write("bianchi-from-hecke-mod25/sieve.txt",#L);
for(i=1,#L,write("bianchi-from-hecke-mod25/sieve.txt",L[i][1]," ",L[i][2]," ",concat(vector(#L[i][3],j,Str(L[i][3][j])))));
print("PASS ",#L," exact sieve tables through p=",L[#L][1]);
}
