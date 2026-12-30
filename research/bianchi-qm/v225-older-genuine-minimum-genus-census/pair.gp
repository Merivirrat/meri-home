default(parisizemax,2000000000);
read("pair-data.gp");
short(E)=[-E.c4/48,-E.c6/864];
cc(z,K)=Mod(subst(lift(z),y,1-y),K.pol);
iso(E,F,K)={my(A=short(E),B=short(F),u);if(E.j!=F.j||A[1]*A[2]*B[1]*B[2]==0,return(0));u=B[2]*A[1]/(A[2]*B[1]);if(u^2!=B[1]/A[1]||u^3!=B[2]/A[2],return(0));#nfroots(K,x^2-u)>0};
primelist(K)={my(A=List(),P,H);forprime(p=2,1000,P=idealprimedec(K,p);for(i=1,#P,H=idealhnf(K,P[i]);listput(A,[p^P[i].f,H[1,2],p,P[i].f,P[i]])));vecsort(Vec(A),[1,2])[1..100]};
for(i=1,#MD,D=MD[i][1];K=bnfinit(y^2-y+(D+1)/4);E=ellinit(MD[i][3],K);Ec=ellinit(apply(z->cc(z,K),MD[i][3]),K);L=List();for(j=1,#MD,if(MD[j][1]!=D,next);F=ellinit(MD[j][3],K);if(iso(Ec,F,K),listput(L,MD[j][2])));print([D,MD[i][2],Vec(L)]));
print("PASS");
