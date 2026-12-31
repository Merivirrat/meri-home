read("mod9.gp");
p=5683;ps=select(q->nfmodpr(T,aT,q)==ar,Vec(idealprimedec(T,p)));
t=645;w=D9*(t-th)/subst(lift(subst(cp,x,t)),z,aT);print(["local witness",t,apply(q->[q.f,idealval(T,w,q),nfislocalpower(T,q,w,3)],ps)]);
