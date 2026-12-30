K=bnfinit(y^2+1);a=Mod(y,K.pol);
for(n=0,15,E=ellinit([0,0,0,-1-7*a,-7-2*a+65*n],K);J=ellglobalred(E)[1];Q5=idealprimedec(K,5);Q13=idealprimedec(K,13);t5=vecsort(apply(Q->ellap(E,Q),Q5));t13=vecsort(apply(Q->ellap(E,Q),Q13));if(t5!=[0,1]||t13!=[0,1],error("local trace"));print([n,J,matdet(J),16*matdet(J),t5,t13]));
print("PASS");
