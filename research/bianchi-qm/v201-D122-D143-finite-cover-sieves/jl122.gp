D=122;M=msinit(D,2,1);S=mssplit(M,msnew(M));P=Vec(factor(D)[,1]);sg=vector(#S,i,vector(#P,j,-msatkinlehner(M,P[j],S[i])[1,1]));dims=vector(#S,i,matsize(S[i][1])[2]);
for(i=1,#S,print([i,dims[i],sg[i],vector(dims[i],j,mseval(M,S[i][1][,j],[0,oo]))]));
for(i=1,3,s=[[-1,1],[-1,-1],[1,-1]][i];idx=select(j->sg[j]==s,[1..#S]);P3=prod(j=1,#idx,T=mshecke(M,3,S[idx[j]]);matdet(x*x*matid(dims[idx[j]])-x*T+3*matid(dims[idx[j]])));print([s,P3]);if(i==1||i==3,Q=select(q->D%q,primes([3,43]));N=vector(#Q,j,prod(k=1,#idx,matdet((Q[j]+1)*matid(dims[idx[k]])-mshecke(M,Q[j],S[idx[k]]))));B=gcd(N);for(j=1,#Q,G=0;for(k=1,#Q,if(k!=j,G=gcd(G,N[k])));B*=Q[j]^(valuation(G,Q[j])-valuation(B,Q[j])));print([Mat([Q~,N~]),B])));
for(i=1,4,d=[-488,-244,-8,-4][i];C=quadclassunit(d);if(kronecker(d,3)==1,q=qfbprimeform(d,3);print([d,C,q,qfbpow(q,3),qfbpow(q,5),qfbpow(q,10)]),print([d,C,"inert"])));
for(i=1,4,d=[-488,-244,-8,-4][i];print([d,kronecker(d,3),qfbclassno(d)]));
