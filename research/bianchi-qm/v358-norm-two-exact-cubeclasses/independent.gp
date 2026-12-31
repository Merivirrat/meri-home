K=nfinit(y^2-y+1);w=Mod(y,K.pol);s=2*w-1;L=[-3+2*w,-6+w];g=apply(a->a/conj(a),L);
lab=[[2,0,0,0,0,0],[2,2,0,0,2,2],[1,2,1,2,0,0],[1,1,1,2,2,2]];
VS=apply(z->[w^z[1]*g[1]^z[3]*g[2]^z[5],w^z[2]*g[1]^z[4]*g[2]^z[6]],lab);
doit(p,n)={my(C=vector(4),B=vector(4),pr=idealprimedec(K,p)[1],e=pr.e,KK=if(p==3,2*e+1,1));for(inv=0,1,forstep(t=0,p^n-1,if(inv,p,1),my(b=if(inv,1,t),d=if(inv,t,1),a=b+d+3*s*d,h=3*b-d+3*s*d,P=norm(a),Q=norm(h));if(e*n-idealval(K,a,pr)<KK||e*n-idealval(K,h,pr)<KK||n-valuation(P,p)<if(p==3,2,1)||n-valuation(Q,p)<if(p==3,2,1),error("precision"));if(!ispower(Mod(P/p^valuation(P,p),p^if(p==3,2,1))/Mod(Q/p^valuation(Q,p),p^if(p==3,2,1)),3)||(valuation(P,p)-valuation(Q,p))%3,next);for(i=1,4,if(nfislocalpower(K,pr,a/conj(a)/VS[i][1],3)&&nfislocalpower(K,pr,h/conj(h)/VS[i][2],3),C[i]++;B[i]=[b,d]))));print(p," local upper ",C," witnesses ",B)};
doit(2,6);doit(3,7);
