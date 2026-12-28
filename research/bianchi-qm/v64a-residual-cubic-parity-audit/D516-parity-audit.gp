read("rays-lib.gp");read("source-data.gp");
K=Kof(data[1][1]);L=bnfinit(x^6-2*x^5+7*x^4+18*x^3+114*x^2+72*x+144,1);ck(bnfcertify(K)&&bnfcertify(L)&&polisirreducible(L.pol),"class cert/field");emb=nfisincl(K.pol,L.pol,1);a=Mod(emb,L.pol);a2=-polcoeff(K.pol,1, y)-a;
autos=nfgaloisconj(L);ck(sum(j=1,#autos,nfgaloisapply(L,autos[j],a)==a)==3,"relative cubic Galois");
Rdisc=abs(L.disc/K.disc^3);print("FIELD ",L.pol," rel disc norm ",Rdisc);
for(k=1,#data,r=data[k];N=nK(K,r[4]);pv=primevec(K,#r[5]);for(s=0,1,ar=if(s,a2,a);ct=0;bad=0;for(i=1,#pv,P=pv[i][5];if(P.p==2||idealval(K,N,P),next);PP=over(K,P,L,ar);ck(#PP==1||#PP==3,"cyclic split");ck(sum(t=1,#PP,PP[t].f/P.f)==3,"relative residue degrees");if((#PP==1)!=r[5][i]%2,bad++;print("MISMATCH ",r[2]," emb ",s," p ",P.p," hnf ",idealhnf(K,P)));ct++);print("PARITY ",r[2]," emb ",s," count ",ct," mismatches ",bad);ck(bad==0,"parity")));
print("AUDIT PASSED");
