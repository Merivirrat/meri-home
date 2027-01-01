{
read("bianchi-projective-quintic/search-candidates.gp");read("bianchi-from-hecke-mod25/source-signed.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
L=List();keep=List();
for(i=1,#cand,v=cand[i];Q=x^5+(v[1]+v[2]*ww)*x+v[3]+v[4]*ww;D=poldisc(Q);
 if(D==0,print("reject singular ",v);next);
 cf=nffactor(K,Q);if(matsize(cf)[1]!=1,print("reject reducible ",v);next);
 rt=nfroots(K,x^2-D/5);if(#rt!=2,print("reject squareclass ",v);next);
 disc=rnfdisc(K,Q)[1];Nd=idealnorm(K,disc);
 sp=Set(concat([5],Vec(factor(Nr)[,1])));faD=factor(Nd);
 if(sum(j=1,matsize(faD)[1],!setsearch(sp,faD[j,1])) || sum(j=1,matsize(faD)[1],faD[j,2]>if(faD[j,1]==5,18,8)),print("reject relative disc support/bound ",v," ",Nd);next);
 bad=0;tested=0;has4=0;has6=0;
 for(j=1,#rowsrc,p=rowsrc[j][1];w=rowsrc[j][2];tr=rowsrc[j][3];R=x^5+Mod(v[1]+v[2]*w,p)*x+Mod(v[3]+v[4]*w,p);
  if(poldegree(gcd(R,deriv(R,x)))>0,next);
  fa=factormod(R,p);dg=vecsort(vector(matsize(fa)[1],k,poldegree(fa[k,1])));
  val=if(dg==[1,1,1,1,1] || dg==[5],4,if(dg==[1,1,3],1,if(dg==[1,2,2],0,if(dg==[1,1,1,2],5,if(dg==[1,4],7,if(dg==[2,3],8,error("type")))))));
  if(val!=lift(Mod(tr^2,5)/Mod(p,5))+if(kronecker(p,5)==-1,5,0),bad=1;break);
  if(dg==[1,4],has4=1);if(dg==[2,3],has6=1);tested++
 );
 if(bad,print("reject held-out ",v);next);
 if(!has4 || !has6,error("not certified S5"));
 R=rnfpolredabs(K,Q,1);if(subst(Q,x,R[2])!=0,error("bad isom"));listput(L,R[1]);listput(keep,Q);
 print("survives ",v," exact tests ",tested," rel disc norm ",Nd," S5 certified; reduced ",R[1]);
);
U=Set(Vec(L));if(#U!=1,error("not unique field"));
print("unique field ",U[1]," matched ",#keep," models");
write("bianchi-projective-quintic/quintic-blind.gp","P5=",U[1],";");
print("PASS blind trace-only box unique reduced field");
}
