{
read("field-pre-data.gp");
nf=nfinit(newP); fb=bnfinit(newP,1);
if(nf.disc!=2^56*5^18*41^8,error("discriminant"));
if(nf.sign!=[0,12],error("signature"));
arr=List(); cnt=0;
forprime(p=2,60000,
  Q=idealprimedec(nf,p);
  for(j=1,#Q,
    pr=Q[j]; pn=p^pr.f;
    if(pn>60000,next);
    P=bnfisprincipal(fb,pr,1);
    if(#P[1],error("class not trivial"));
    if(idealhnf(nf,P[2])!=idealhnf(nf,pr),error("nonprincipal certificate"));
    listput(arr,pn);cnt++;
  );
  if(p%5000<50,print("progress ",p," ",cnt));
);
arr=vecsort(Vec(arr));if(#arr!=6245,error("count discrepancy ",#arr));
write("principal-norms.txt",arr);
print("PASS ",#arr," exact principal ideals");
}
