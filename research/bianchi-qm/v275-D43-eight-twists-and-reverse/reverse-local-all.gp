read("reverse-g1.gp");
K0=nfinit(z^2-z+11);az=Mod(z,K0.pol);F=T;
disc0=poldisc(ff);print(["theta discr norm",factor(abs(norm(disc0))),"D support",apply(q->[q[1].p,q[2]],Vec(idealfactor(F,Drev)~))]);
for(j=1,2,my(p0=[2,3][j],tf=if(j==1,-12-12*aT,-12+9*aT),pr=Vec(idealprimedec(F,p0)),fv=subst(ff,x,tf));if(!fv,error("cusp"));my(tests=apply(q->nfislocalpower(F,q,Drev*(tf-th)/fv,3),pr));if(!vecprod(tests),error("bad local"));print(["wild witness",p0,tf,tests]));
cvK(i,P)=if(P.f==1,i,i%P.p+(i\P.p)*az);
cvF(i,P)=if(P.f==1,i,i%P.p+(i\P.p)*aT);
cube337(v,q)={if(q.e!=1,error("337 ramification"));my(k=idealval(F,v,q));if(k%3,return(0));ispower(nfmodpr(F,v/337^k,q),3)};
localgood(P,qK)={
  my(rp=P.p,ps=Vec(idealprimedec(F,rp)),side=if(P.f==1,select(i->i==nfmodpr(K0,az,P),[0..rp-1])[1],0),qs=if(P.f==1,select(q->nfmodpr(F,aT,q)==side,ps),ps));
  if(sum(i=1,#qs,qs[i].f/P.f)!=4,error("bad residue degree sum",P));
  if(rp==337,
    for(t=0,rp,
      for(j=0,40,
        my(tf=t+rp*j,fv=subst(ff,x,tf));
        if(fv&&vecprod(apply(q->cube337(Drev*(tf-th)/fv,q),qs)),return([side,tf,"exact"]))
      )
    );
    for(j=1,40,
      my(tf=1/(rp*j),fv=subst(ff,x,tf));
      if(fv&&vecprod(apply(q->cube337(Drev*(tf-th)/fv,q),qs)),return([side,tf,"exact"]))
    );
    error("p337 not found",P)
  );
  for(j=1,#qs,if(idealval(F,Drev,qs[j])||idealval(F,disc0,qs[j])||idealval(F,th,qs[j])<0,error("bad reduction",P,qs[j])));
  my(ths=apply(q->nfmodpr(F,th,q),qs),Ds=apply(q->nfmodpr(F,Drev,q),qs));
  for(t=0,qK,
    my(tf=if(t==qK,0,cvF(t,P)),fv=if(t==qK,1,subst(ff,x,tf)));
    if(!fv||!nfmodpr(F,fv,qs[1]),next);
    my(vals=vector(#qs,i,Ds[i]*if(t==qK,1,nfmodpr(F,tf,qs[i])-ths[i])/nfmodpr(F,fv,qs[i])));
    if(vecprod(apply(v->ispower(v,3),vals)),return([side,t,"smooth residue"]))
  );
  error("not found",P)
};

nall=0;{forprime(p0=5,499,for(j=1,#idealprimedec(K0,p0),my(P=idealprimedec(K0,p0)[j],qK=p0^P.f);if(qK>499,next);print(["good local",p0,P.f,P.e,localgood(P,qK)]);nall++));}print(["total",nall]);
