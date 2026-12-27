read("d915-data.gp");
ck(a,s)=if(!a,error(s));
K=bnfinit(y^2-y+229,1);a=Mod(y,K.pol);N=idealadd(K,idealhnf(K,a+4),idealhnf(K,2*a-75));r=[915,"2.0.915.1-83.1-a","83.1","[4+y,-75+2*y]",targets[1]];
pv=List();forprime(p=2,1000,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..#r[5]];
S=concat(idealprimedec(K,2),idealfactor(K,N)[,1]~);su=bnfsunit(K,S);print("S-unit ",su[1]," val ",matrix(#S,#su[1],i,j,idealval(K,su[1][j],S[i])));
g=71-3*a;ck(idealnorm(K,idealhnf(K,g))==83^2,"norm");
surv(m,sgn,B)={my(L=vector(2*B+1,i,i-B-1),P,F,gg,c,n,z,E,pass,q,ap,fp,ord,allowed);for(i=1,#pv,P=pv[i][5];if(P.p==2||P.p==83,next);F=nfmodprinit(K,P,'t);gg=nfmodpr(K,g,F);ord=fforder(gg);c=nfmodpr(K,sgn*2^m,F);q=pv[i][1];ap=r[5][i];allowed=vector(ord,j,z=4+c*gg^(j-1);if(z==0||z==4,1,E=ellinit([0,z,0,z,0]);(q+1-ellcard(E))^2==ap^2));L=select(n->allowed[(n%ord)+1],L);if(#L<10,print([m,sgn,P.p,pv[i][2],#L,L]));if(!#L,break));L};
for(i=1,2,m=[-4,8][i];for(s=1,2,sgn=[-1,1][s];print("FINAL ",[m,sgn,surv(m,sgn,10000)])));
