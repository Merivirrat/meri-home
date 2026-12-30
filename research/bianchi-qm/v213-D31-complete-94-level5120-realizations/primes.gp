K=nfinit(y^2-y+8);P=List();forprime(p=2,1000,Q=idealprimedec(K,p);for(i=1,#Q,pr=Q[i];H=idealhnf(K,pr);listput(P,[idealnorm(K,pr),H[1,2],pr.p,pr.f])));P=vecsort(Vec(P),[1,2]);print(P[1..100]);
