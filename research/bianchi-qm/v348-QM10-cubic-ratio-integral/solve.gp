read("forms.gp");
w=Mod(w,w^2-w+1);
R(t)=3*t^2+2*t-24;
F(t)=-2*(51*t^2-2*t+26);
P(t)=t^2+2*t+28;
Q(t)=9*t^2-6*t+28;
ck(t,m)=if(!t,error(m));
ck(polresultant(P(x),Q(x))==2^8*7*31 && polresultant(P(x),R(x))==2^4*19*37,"resultants");
ck(P(x)*Q(x)==R(x)^2-4*F(x),"identity");
cand=List();sol=List();N=0;
{for(i=1,#L,my(f=L[i],mu=f[8]+f[9]*w,g=Pol(f[10..13],x),S=List()); 
if(poldegree(g)==3 && polisirreducible(g),S=List(thue(thueinit(g,1),6)), 
  if(mu!=1&&mu!=2,error("nontrivial reducible",mu,g));
  for(U=-2,2,for(V=-2,2,if(3*f[8]*U*V*(U+V)==6,listput(S,[U,V]))))
);
my(T=List());
for(j=1,#S,my(U=S[j][1],V=S[j][2],al=mu*(U+V*w)^3,t=polcoef(lift(al),0)+2);ck(polcoef(lift(al),1)==6,"bad solution");listput(T,t);listput(cand,t);my(nf=nfinit(y^2-F(t)),s=Mod(y,nf.pol),rr=(R(t)+2*s)/(R(t)-2*s));if(#nfroots(nf,x^3-rr),listput(sol,t));N++);
print([i,mu,Vec(T)]))}
print(["number forms, solutions, candidate t, ratio-cube results",#L,N,Set(Vec(cand)),Set(Vec(sol))]);
