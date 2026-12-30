default(parisizemax,2000000000);
for(ii=1,2,D=if(ii==1,31,59);K=bnfinit(y^2-y+(D+1)/4);a=Mod(y,K.pol);if(ii==1,E=ellinit([-3645*a+3861,48114*a+457758],K);F=ellinit([-219,0,-546939,0,0]),E=ellinit([9975*a-34230,856880*a-2139242],K);F=ellinit([-303,0,-2869568,0,0]));JE=ellglobalred(E)[1];JF=ellglobalred(F)[1];forprime(p=5,199,if(D%p==0||matdet(JE)%p==0||JF%p==0,next);Q=idealprimedec(K,p);t=vector(#Q,i,ellap(E,Q[i]));P=if(#t==2,(1-t[1]*x+p*x^2)*(1-t[2]*x+p*x^2),1-t[1]*x^2+p^2*x^4);P*=1-ellap(F,p)*x+p*x^2;print([D,p,Vecrev(P)])););
print("PASS");
