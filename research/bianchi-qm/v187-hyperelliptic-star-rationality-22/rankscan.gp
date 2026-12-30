Ds=[26,35,38,39,51,55,57,58,62,69,74,82,86,87,93,94,95,111,119,134,146,159,194,206];
scan(D)={
 my(M=msinit(D,2,1),H,d,v,W,B,T,qs=List(),Ns=List(),cand=List(),P,N);
 H=msnew(M);d=matsize(H[1])[2];v=vector(d,k,mseval(M,H[1][,k],[0,oo]));W=Mat(v~);
 forprime(p=2,47,if(D%p,T=mshecke(M,p,H);B=W;while(1,W=matimage(concat(W,T~*W));if(matsize(B)[2]==matsize(W)[2],break);B=W)));
 forprime(p=3,31,if(D%p,T=mshecke(M,p,H);N=matdet((p+1)*matid(d)-T);listput(qs,p);listput(Ns,N);for(i=1,matsize(factor(N))[1],listput(cand,factor(N)[i,1]))));
 cand=Set(Vec(cand));N=prod(i=1,#cand, q=cand[i];q^vecmin(vector(#qs,k,if(qs[k]==q,100,valuation(Ns[k],q)))));
 print([D,d,matsize(W)[2],N,Vec(qs),Vec(Ns)]);
};
for(i=1,#Ds,scan(Ds[i]));
