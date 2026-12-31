read("audit-reverse-mod9.gp");
disc0=poldisc(cp);baseval(i,P)=if(P.f==1,i,i%P.p+(i\P.p)*a);
Tval(i,P)=if(P.f==1,i,i%P.p+(i\P.p)*aT);
localgood(P,qK)={
 my(rp=P.p,ps=Vec(idealprimedec(T,rp)),side=if(P.f==1,select(i->i==nfmodpr(K,a,P),[0..rp-1])[1],0),qs=if(#idealprimedec(K,rp)==2,select(q->nfmodpr(T,aT,q)==side,ps),ps));
 if(sum(i=1,#qs,qs[i].f/P.f)!=4,error("bad degree",P));
 for(j=1,#qs,if(idealval(T,D9,qs[j])||idealval(T,subst(lift(disc0),z,aT),qs[j])||idealval(T,th,qs[j])<0,error("not good",rp)));
 my(ths=apply(q->nfmodpr(T,th,q),qs),Ds=apply(q->nfmodpr(T,D9,q),qs));
 for(tt=0,qK,my(t=qK-tt,tf=if(t==qK,0,Tval(t,P)),fv=if(t==qK,1,subst(lift(subst(cp,x,baseval(t,P))),z,aT)));
   if(!fv||!nfmodpr(T,fv,qs[1]),next);
   if(vecprod(vector(#qs,i,ispower(Ds[i]*if(t==qK,1,nfmodpr(T,tf,qs[i])-ths[i])/nfmodpr(T,fv,qs[i]),3))),return([side,t,"noncusp"])));
 for(t=0,qK-1,my(tf=Tval(t,P));for(s=1,qK-1,my(sc=Tval(s,P));if(vecprod(vector(#qs,i,my(w=Ds[i]*(nfmodpr(T,tf,qs[i])-ths[i])*nfmodpr(T,sc,qs[i]));!w||ispower(w,3))),return([side,t,s,"smooth cusp"]))));
 return([side,"FAIL"]);
};
n=0;fail=0;{forprime(p=5,499,for(j=1,#idealprimedec(K,p),my(P=idealprimedec(K,p)[j],qK=p^P.f);if(qK>499,next);my(r=localgood(P,qK));print(["good local",p,P.f,P.e,r]);if(r[2]=="FAIL",fail++);n++));}print(["total",n,"fail",fail]);
