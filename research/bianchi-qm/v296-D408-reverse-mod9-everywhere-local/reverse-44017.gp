read("reverse-mod9.gp");
p=44017;ps=select(q->nfmodpr(T,aT,q)==ar,Vec(idealprimedec(T,p)));if(#ps!=4||sum(i=1,4,ps[i].f)!=4,error("not split"));
vr=apply(q->idealval(T,D9,q),ps);tri=select(q->nfmodpr(T,th,q)==43018,ps);smp=select(q->nfmodpr(T,th,q)==2997,ps)[1];if(#tri!=3,error("not triple"));
rr=apply(q->nfmodpr(T,(th-43018)/p,q),tri);ds=apply(q->nfmodpr(T,D9/p^idealval(T,D9,q),q),tri);ds4=nfmodpr(T,D9/p^idealval(T,D9,smp),smp)*(43018-2997);m4=ds4^((p-1)/3);
print(["triple roots second digits",rr,"normalized unit values",ds,"simple norm residue",ds4]);if(#Set(rr)!=3,error("not separated"));
hits=List();for(k=0,p-1,if(sum(i=1,3,ds[i]*(k-rr[i])==0),next);if(sum(i=1,3,(ds[i]*(k-rr[i]))^((p-1)/3)==m4)==3,listput(hits,k)));print(["regular triple disks",#hits,"first",hits[1]]);
cubic(w,q)={my(v=idealval(T,w,q));v%3==0&&ispower(nfmodpr(T,w/p^v,q),3)};
t=43018+p*hits[1];w=D9*(t-th)/subst(lift(subst(cp,x,t)),z,aT);print(["local witness",t,apply(q->[q.f,idealval(T,w,q),cubic(w,q)],ps)]);if(!vecprod(apply(q->cubic(w,q),ps)),error("not local"));
