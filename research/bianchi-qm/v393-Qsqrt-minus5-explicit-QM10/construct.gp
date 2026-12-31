K=bnfinit(z^2+5,1);s=Mod(z,K.pol);delta=Mod(y,y^2+10);sig(u)=subst(lift(u),y,-delta);
u=[0,1,2]; P=Col([s,2,-1]); M=[-3,0,4;0,-5,0;4,0,3];if(M~*M!=25*matid(3),error("rotation"));P=M*P;
AA=5*(P[2]+P[3])/(P[2]-P[3]);BB=10*P[1]/(P[2]-P[3]);tstar=AA^2+27;j=tstar/8;if(BB^2!=4-2*tstar,error("marked conic"));print(["marked",AA,BB,tstar]);
ss=BB*delta/10;tt=AA^2/5;
f=(tt^3*(ss^2+2*ss-10))*x^6-4*tt^3*(3*ss+4)*x^5+15*tt^2*(3*ss^2+2*ss+2)*x^4-40*tt^2*ss*x^3+15*tt*(-3*ss^2+2*ss-2)*x^2-4*tt*(3*ss-4)*x-(ss^2-2*ss-10);
fbar=sum(i=0,6,sig(polcoef(f,i))*x^i);if(fbar!=-tt^3*sum(i=0,6,polcoef(f,i)*x^(6-i)/tt^i),error("reciprocal identity"));
b=s+delta;if(b*sig(b)!=5,error("norm5"));r=AA/b;c=5*b/AA^3;h=c*r^3;w=-tt^3*c^2;if(h*sig(h)!=1||w*sig(w)!=1||r*sig(r)!=tt||c*sig(c)!=tt^-3,error("norms"));
e=1+1/w;k=1+h;if(!e||!k||sig(e)/e!=w||sig(k)/k!=1/h,error("Hilbert90"));
F=k^2*e/(2*delta)^6*sum(i=0,6,polcoef(f,i)*(delta+x)^i*(delta-x)^(6-i)/r^i);
V=vector(7,i,polcoef(F,i-1));if(sum(i=1,7,sig(V[i])!=V[i]),error("descent not fixed"));G=sum(i=1,7,polcoef(lift(V[i]),0)*x^(i-1));if(poldegree(G)!=6||!poldisc(G),error("singular"));

\\ Scale by a rational square: first clear all denominators; then remove rational square content.
D=lcm(vector(7,i,lcm(vector(2,j,denominator(polcoef(lift(polcoef(G,i-1)),j-1))))));G=G*D^2;c0=0;for(i=0,6,my(v0=lift(polcoef(G,i)));c0=gcd(c0,content(v0)));cq=prod(i=1,matsize(factor(c0))[1],factor(c0)[i,1]^(factor(c0)[i,2]\2));G=G/cq^2;print(["final G",G]);if(sum(i=0,6,sum(j=0,1,denominator(polcoef(lift(polcoef(G,i)),j))!=1)),error("not integral"));print(["disc norm factors",factor(abs(norm(poldisc(G))))]);
count(f,p,n)={my(E=ffgen(ffinit(p,n,'j0)),F=sum(i=0,poldegree(f),polcoef(f,i)*E^0*x^i),q=p^n,N=0);for(k=0,q-1,my(v=sum(i=0,n-1,(k\(p^i)%p)*E^i),w=subst(F,x,v));N+=if(!w,1,if(issquare(w),2,0)));N+if(issquare(pollead(F)),2,0)};
forprime(p=11,223,if(p>43&&p!=223,next);if(kronecker(-5,p)!=1,next);my(roots=polrootsmod(z^2+5,p));for(i=1,#roots,my(s0=roots[i],f=sum(j=0,6,subst(lift(polcoef(G,j)),z,s0)*x^j));if(!poldisc(f),next);my(n1=count(f,p,1),n2=count(f,p,2),aa=(p+1-n1)/2);if(denominator(aa)!=1||n2!=p^2+1-2*(aa^2-2*p),error("not square L",p,s0,n1,n2,aa));print(["verified local",p,lift(s0),n1,n2,aa,aa%3,aa^2])));
