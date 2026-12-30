f=-(4*x^2-2*x+1)*(3*x+1)*(3*x^3+11*x^2+17*x+1);
M=msinit(57,2,1);H=msnew(M);S=mssplit(M,H);for(i=1,#S,print([mshecke(M,2,S[i]),mshecke(M,5,S[i]),mseval(M,S[i][1][,1],[0,oo])]));
forprime(p=5,11,print(p," ",hyperellcharpoly(f*Mod(1,p))," Jorder ",subst(hyperellcharpoly(f*Mod(1,p)),x,1)));
print(genus2red(f));
w=Mod(y,y^2-3);u=x^2+2*x/3+1/3;v=w*(-2*x+8)/3;P=w*(-13/36+11*x/9+91*x^2/18-x^3/3-13*x^4/4);Q=x+2/3;
print("identities ",[lift(Mod(v*v-f,u)),lift(Mod(P+Q*v,u)),P^2-Q^2*f-(1083/16)*u^4,gcd(u,Q)]);
