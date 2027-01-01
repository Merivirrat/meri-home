x;s;y;
read("bianchi-schur-frobenius-controls/models.gp");
locsquare(D,r)={my(v=valuation(D,r),u);if(v%2,return(0));u=D/r^v;if(r==2,u%8==1,kronecker(u,r)==1)};
{
R=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53];
for(m=1,#MODELS,W=MODELS[m];name=W[1];D=W[2];Q=W[3];C=W[4];F=sum(k=1,7,C[k]*x^(k-1));SP=List();H=vector(#R,k,[]);RIG=List();checks=0;
forprime(l=3,2000,if(kronecker(-D,l)!=1,next);roots=lift(polrootsmod(s^2+D,l));for(j=1,#roots,b=roots[j];f=Mod(1,l)*subst(F,s,b);if(poldegree(f,x)<5||poldisc(f)==0,next);P=hyperellcharpoly(f);a=-polcoef(P,3,x)/2;if(denominator(a)!=1||P!=(x^2-a*x+l)^2,error("QM Euler not square",[name,l,b,P]));if(a%l==0,next);delta=a^2-4*l;checks++;if(delta>=0,error("ordinary discr"));
 for(k=1,#R,if(locsquare(delta,R[k]),if(Q%R[k]==0,error("division prime split",[name,l,b,a,delta,R[k]]));if(#H[k]==0,H[k]=[l,b,a,delta])));
 if(delta%7==0&&issquare(-delta/7,&u),fct=factor(u);if(sum(i=1,matsize(fct)[1],fct[i,1]!=7&&kronecker(fct[i,1],7)!=1)==0,listput(RIG,[l,b,a,u,valuation(delta,7)])));
));
print(name," ordinary good degree1 checks ",checks," split witnesses ",vector(#R,k,[R[k],H[k]]));print("rigid p7 Frobenius traces (l,b,a,fπ,v7D) count ",#RIG," first ",Vec(RIG)[1..min(10,#RIG)]);
write("bianchi-schur-frobenius-controls/data.gp","W",m,"=",H,";\nRIG",m,"=",Vec(RIG),";\n");
);
\\ Q(i) actual elliptic E, use independent finite-field point sum via ellcard.
H=vector(#R,k,[]);checks=0;forprime(l=3,2000,if(l%4!=1||l==41,next);roots=lift(polrootsmod(s^2+1,l));for(j=1,#roots,b=roots[j];E=ellinit([Mod(-2-b,l),Mod(-1-b,l)]);if(E==[],next);a=l+1-ellcard(E);if(a%l==0,next);D=a^2-4*l;checks++;for(k=1,#R,if(locsquare(D,R[k])&&#H[k]==0,H[k]=[l,b,a,D]))));
print("Gaussian E checks ",checks," split witnesses ",vector(#R,k,[R[k],H[k]]));write("bianchi-schur-frobenius-controls/data.gp","W0=",H,";\nR=",R,";");
}
