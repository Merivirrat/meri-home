{
read("bianchi-klein-gaussian-selmer/field-data.gp");F=nfinit(P);V=List();
forprime(p=2,100000,L=idealprimedec(F,p);for(k=1,#L,n=p^L[k].f;if(n<=100000,listput(V,n))));
write("bianchi-klein-gaussian-selmer/estimate-norms.txt",Vec(V));print("ALL primes count (not certified split) ",#V);
}
