f=-(x*x+7*x+9)*(7*x^4+81*x^3+319*x*x+508*x+268);M=msinit(65,2,1);H=msnew(M);S=mssplit(M,H);for(i=1,#S,print([mshecke(M,3,S[i]),mseval(M,S[i][1][,1],[0,oo])]));
for(i=1,3,p=[3,7,11][i];print([p,hyperellcharpoly(f*Mod(1,p)),subst(hyperellcharpoly(f*Mod(1,p)),x,1)]));
r=genus2red(f);print(r);print(factor((4*r[3][1]+r[3][2]^2)*Mod(1,5)));
