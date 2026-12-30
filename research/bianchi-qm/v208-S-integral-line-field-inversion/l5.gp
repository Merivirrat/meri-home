default(parisizemax,8000000000);
P=x^12-20*x^9-26*x^7+110*x^6+260*x^4-100*x^3+205*x^2-130*x+25;
if(!polisirreducible(P),error("P reducible"));
B=bnfinit(P,1);S=idealprimedec(B,5);U=bnfsunit(B,S);G=concat(U[1],concat(B.fu,[B.tu[2]]));Ksub=nfsubfields(B,2)[1];ii=Mod((2*Ksub[2]+polcoef(Ksub[1],1))/sqrtint(-poldisc(Ksub[1])),P);if(ii^2!=-1,error("K"));
grp=vector(#S,i,idealval(B,ii-2,S[i])>0);print("group ",grp);M=matrix(#S,#G,i,j,idealval(B,G[j],S[i]));if(M!=matrix(4,10,i,j,i==j),error("unit vals"));print("valuations ",M);print("norms ",apply(v->nfeltnorm(B,v),G));
V=List();for(a=0,3,for(b=0,3,for(c=0,3,for(d=0,3,v=[a,b,c,d];if(sum(i=1,4,v[i]*grp[i])==3&&sum(i=1,4,v[i]*(1-grp[i]))==3,listput(V,v))))));V=Vec(V);
p=7;if(poldisc(P)%p==0,error("not squarefree at p"));Pp=P*Mod(1,p);Gp=vector(#G,j,Mod(lift(G[j])*Mod(1,p),Pp));ip=Mod(lift(ii)*Mod(1,p),Pp);k=poldegree(lift(ip));if(k<1,error("K collapsed"));PW=vector(#G,j,vector(5,a,Gp[j]^(a-2)));
W=List();tested=0;for(i=1,#V,for(j=0,3^5-1,m=digits(j,3);m=concat(vector(5-#m),m)-vector(5,k,1);for(c=0,3,v=concat(V[i],concat(m,[c]));tested++;u=prod(r=1,#G,PW[r][v[r]+2]);jj=(u^2+10*u+5)^3/u;bb=polcoef(lift(jj),k)/polcoef(lift(ip),k);if(poldegree(lift(jj-bb*ip))<=0,listput(W,v)))));
W=Vec(W);print("tested ",tested," survivors ",W);if(#W!=1,error("not unique"));h=prod(j=1,#G,G[j]^W[1][j]);jj=(h^2+10*h+5)^3/h;beta=polcoef(lift(jj),poldegree(lift(ii)))/pollead(lift(ii));alpha=lift(jj-beta*ii);if(poldegree(alpha)>0,error("not K"));print("h ",h," norm ",nfeltnorm(B,h)," j ",alpha," + ",beta," i ; minpoly ",minpoly(jj));if(alpha!=-793||abs(beta)!=2826,error("wrong j"));print("PASS");
