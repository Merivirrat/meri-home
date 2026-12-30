f=(-19*x^2+18*x-11)*(4*x^4+4*x^3+x^2-2*x+1);
M=msinit(82,2,1);H=msnew(M);S=mssplit(M,H);for(i=1,#S,print([mshecke(M,3,S[i]),mshecke(M,5,S[i]),mseval(M,S[i][1][,1],[0,oo])]));
forprime(p=3,11,if(p==7,next);print(p," ",hyperellcharpoly(f*Mod(1,p))," Jorder ",subst(hyperellcharpoly(f*Mod(1,p)),x,1)));
