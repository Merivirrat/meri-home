w=Mod(w,w^2-w+1);
P(t)=t^2+2*t+28;
Q(t)=9*t^2-6*t+28;
if(polresultant(P(x),Q(x))!=2^8*7*31,error("resultant"));
V=List();TT=List();D=C=0;
{for(k=0,1,for(a=0,1,for(b=0,1,for(j=0,2,
my(mu=2^k*(3*w-1)^a*(6*w-1)^b*w^j, g=sum(l=0,3,binomial(3,l)*polcoef(lift(mu*w^l),1)*x^(3-l)),L=List());
if(poldegree(g)==3,L=List(thue(thueinit(g,1),6)),if(mu!=2^k,error("degree drop",mu));for(u=-2,2,for(v=-2,2,if(3*2^k*u*v*(u+v)==6,listput(L,[u,v])))));
my(T=List());for(i=1,#L,my(U=L[i][1],W=L[i][2],al=mu*(U+W*w)^3,t=polcoef(lift(al),0)+2);if(polcoef(lift(al),1)!=6,error("not solution"));listput(T,t);listput(TT,t);if(ispower(P(t)/Q(t),3),listput(V,t)));print([k,a,b,j,g,Vec(T)]);D++;C+=#L))))}
print(["number forms, solutions, candidate t, exact integral result",D,C,Set(Vec(TT)),Set(Vec(V))]);
