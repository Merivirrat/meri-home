{
read("field-pre-data.gp");
nf=nfinit(newP); fb=bnfinit(newP,1);
if(nf.disc!=3^12*5^22*73^8,error("discriminant"));
if(nf.sign!=[0,12],error("signature"));
arr=List(); cnt=0;
forprime(p=2,3000,
  Q=idealprimedec(nf,p);
  for(j=1,#Q,
    pr=Q[j]; pn=p^pr.f;
    if(pn>3000,next);
    P=bnfisprincipal(fb,pr,1);
    if(#P[1],error("class not trivial"));
    if(idealhnf(nf,P[2])!=idealhnf(nf,pr),error("nonprincipal certificate"));
    listput(arr,pn);cnt++;
  );
  if(p%100<5,print("progress ",p," ",cnt));
);
arr=vecsort(Vec(arr));if(#arr!=415,error("count discrepancy ",#arr));
write("principal-norms.txt",arr);
print("PASS ",#arr," exact principal ideals");
}
