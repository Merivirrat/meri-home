read("audit-reverse-mod9.gp");
cube(w,P)={my(v=idealval(T,w,P),pi=nfbasistoalg(T,P[2]));v%3==0&&ispower(nfmodpr(T,w/pi^v,P),3)};
for(j=1,3,my(p=[2,3,44017][j],t=[-32*a-32,-24*a-24,Mod(1671647,z^2+102)][j],ps=if(j==3,select(q->nfmodpr(T,aT,q)==ar,Vec(idealprimedec(T,p))),Vec(idealprimedec(T,p))),w=D9*(subst(lift(t),z,aT)-th)/subst(lift(subst(cp,x,t)),z,aT),ok=if(p==3,apply(q->nfislocalpower(T,q,w,3),ps),apply(q->cube(w,q),ps)));print(["verified special",p,lift(t),apply(q->idealval(T,w,q),ps),ok]);if(!vecprod(ok),error("not soluble")));
