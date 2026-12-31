read("reverse-mod9.gp");
ps=Vec(idealprimedec(T,2));print(["local2",apply(q->[q.e,q.f,idealval(T,th,q),idealval(T,D9,q)],ps)]);
cube2(w,P)={my(v=idealval(T,w,P),pi=nfbasistoalg(T,P[2]));v%3==0&&ispower(nfmodpr(T,w/pi^v,P),3)};
found=0;for(i=-32,32,for(j=-32,32,my(t=i+j*a,w=D9*(subst(lift(t),z,aT)-th)/subst(lift(subst(cp,x,t)),z,aT));if(vecprod(apply(q->cube2(w,q),ps)),print(["witness 2",lift(t),apply(q->idealval(T,w,q),ps)]);found=1;break));if(found,break));print(["found",found]);
