a;x;y;K=bnfinit(a^2-a+226,1);b=Mod(a,K.pol);S=concat(vector(3,j,idealprimedec(K,[2,3,7][j])));U=bnfsunit(K,S);
if(!bnfcertify(K)||K.no!=16||U[5][1]!=1||U[1]!=[a+5,2,3,a-11],error("S unit data"));B=concat([-1],subst(U[1],a,b));read("/tmp/v447-D903-source.gp");
OR=List();forprime(p=2,1000,P=idealprimedec(K,p);for(j=1,#P,H=idealhnf(K,P[j]);listput(OR,[p^P[j].f,H[1,2],p,P[j]])));OR=vecsort(Vec(OR),[1,2])[1..26];J=idealhnf(K,9);
{
for(i=1,2,jj=[110592,27][i];kk=jj/(1728-jj);h=0;for(k=0,31,d=prod(j=1,5,if(bittest(k,j-1),B[j],1));E=ellinit([3*kk*d^2,2*kk*d^3],K);N=ellglobalred(E)[1];if(N!=J,next);h++;T=vector(#OR,r,ellap(E,OR[r][4]));M=select(z->TARGET[z][2]==T,vector(#TARGET,i,i));print("j ",jj," twist ",lift(d)," model ",liftall(E[1..5])," match ",apply(z->TARGET[z][1],M)););print("conductor (9) count ",jj," ",h));
}
