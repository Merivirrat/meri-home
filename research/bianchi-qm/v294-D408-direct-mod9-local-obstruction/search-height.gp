P=x^4-2*x^3+9*x^2+128*x+152;z0=Mod(z,z^2+102);K=bnfinit(z^2+102,1);
B=Mod(x,P);V=vector(3,i,B^i-trace(B^i)/4);Q=matrix(3,3,i,j,trace(V[i]*V[j]));
RR=matid(3);RR[,2]-=Q[1,2]/Q[1,1]*RR[,1];RR[,3]-=Q[1,3]/Q[1,1]*RR[,1];MM=RR~*Q*RR;RR[,3]-=MM[2,3]/MM[2,2]*RR[,2];RR[,2]*=5/12;RR[,3]*=7/24;DD=RR~*Q*RR;print(["diag",DD]);
T=rnfisnorminit(z^2+102,x^2-119,1);N=rnfisnorm(T,119/5);if(N[2]!=1,error("norm conic"));hit=[polcoef(lift(N[1]),0),polcoef(lift(N[1]),1),1]~;print(["norm conic",hit]);

Pdisc=poldisc(P);sd=0;if(!issquare(-Pdisc/3,&sd),error("bad disc"));
jfrom(v)={my(sol=RR*v);if(sol~*Q*sol,error("q"));my(alp=sum(i=1,3,V[i]*sol[i]),T=matrix(4,4,i,j,polcoef(lift(alp^(j-1)),i-1)),D=matdet(T),b=-trace(alp^3)/3);if(!D||!b,return([]));my(dd=sd*D,j=1728*(dd+3*b^2)/(dd-3*b^2));[j,1728^2/j,sol]};
hh(v)={my(c=vector(2,i,polcoef(lift(v),i-1)),d=lcm(apply(denominator,c)));vecmax(concat([abs(d)],apply(x->abs(x*d),c)))};
best=10^100;BT=[];for(d=1,8,for(i=-14,14,for(j=-14,14,if(gcd([d,i,j])!=1,next);my(t=(i+j*z0)/d,den=t^2-119,v=[hit[1]*(t^2+119)+238*hit[2]*t,hit[2]*(t^2+119)+2*hit[1]*t,den]~,js=jfrom(v));if(!#js,next);for(k=1,2,my(h=hh(js[k]));if(h<best,best=h;BT=[t,js[k],js[3],h];print(["best",BT]))))));print(["FINAL",BT]);
