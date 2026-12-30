read("exact.gp");
S=concat(idealprimedec(nf,2),concat(select(pr->nfeltval(nf,155+144*a,pr)>0,idealprimedec(nf,7)),select(pr->nfeltval(nf,155+144*a,pr)>0,idealprimedec(nf,37))));
su=bnfsunit(bn,S); if(su[5][1]!=1,error("S class"));
gens=concat([bn.tu[2]],concat(bn.fu,su[1]));
gvs=vector(2^#gens,k,prod(i=1,#gens,if(bittest(k-1,i-1),gens[i],1)));
anti=List();for(i=1,#gvs,g=gvs[i];if(nfeltissquare(nf,g*siggo(g)*siggo(siggo(g))),listput(anti,i-1)));
print("S primes: ",vector(#S,i,[S[i].p,S[i].e,S[i].f]));print("class ",su[5][1]," units ",vector(#gens,i,nfalgtobasis(nf,gens[i])));print("anti classes ",Vec(anti)); print("d class match ",select(i->nfeltissquare(nf,d/gvs[i+1]),Vec(anti)));
