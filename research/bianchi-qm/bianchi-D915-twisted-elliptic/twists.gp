x;a;K=bnfinit(a^2-a+229,1);b=Mod(a,K.pol);
S=concat(vector(4,i,idealprimedec(K,[2,3,5,61][i])));U=bnfsunit(K,S);if(!bnfcertify(K)||K.no!=8||U[5][1]!=2||U[1]!=[2,3,5,1-2*a],error("class/S-unit certificate"));
Id=[7,5;0,1];if(Id!=U[5][3][1],error("S-class generator"));gam=3*b+29;if(idealhnf(K,gam)!=idealmul(K,idealpow(K,Id,2),S[4]),error("extra class"));
B=[-1,2,3,5,1-2*b,gam];J=idealhnf(K,9);C=List();
for(k=0,63,d=prod(j=1,6,if(bittest(k,j-1),B[j],1));E=ellinit([(-375/61)*d^2,(-250/61)*d^3],K);N=ellglobalred(E)[1];if(N==J,listput(C,[lift(d),E[1..5]]);print("conductor (9) ",lift(d)," model ",liftall(E[1..5]))));
print("TOTAL ",#C);
