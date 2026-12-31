w=Mod(y,y^2+29);K=bnfinit(y^2+29,1);if(!bnfcertify(K),error("class group"));
C=[[-12750385648,752242904],[3549580776,-873176472],[-2680387220,937597360],[-826728980,-308070840],[266808430,96632410],[-183303414,1347108],[913132,-2951961]];
f=Polrev(apply(a->a[1]+a[2]*w,C),x);D=poldisc(f);print("disc ideal ",idealfactor(K,D));
triplecheck(g,P,p,r,d)={my(m=nfmodprinit(K,P),h=subst(g,x,r+p^d*x)/p^(3*d),a=apply(z->nfmodpr(K,z,m),Vecrev(h)),q=Polrev(a,x));if(poldegree(q)!=3||poldegree(gcd(q,deriv(q)))!=0,error("triple check"));print("separable cubic ",p," ",P[2]," d ",d," center ",r," ",q);};
{for(i=1,4,p=[3,5,13,43][i];for(j=1,2,P=idealprimedec(K,p)[j];g=f;m=nfmodprinit(K,P);
 if(p==5||p==13, if(idealval(K,poldisc(g),P)>=30,a=Polrev(apply(z->nfmodpr(K,z,m),Vecrev(g)),x);fac=factor(a);if(matsize(fac)[1]!=1||fac[1,2]!=6,error("sixfold"));r=nfmodprlift(K,-polcoef(fac[1,1],0),m);g=subst(g,x,r+p*x)/p^6;print("removed integral x scale, square y scale ",p," ",P[2])));
 a=Polrev(apply(z->nfmodpr(K,z,m),Vecrev(g)),x);if(poldegree(a)!=6,error("degree"));if(poldegree(gcd(a,deriv(a)))==0,print("good sextic ",p," ",P[2]);next);
 fac=factor(a);if(matsize(fac)[1]!=2||fac[1,2]!=3||fac[2,2]!=3,error("not two triples"));
 if(p==3,triplecheck(g,P,p,6,2);triplecheck(g,P,p,8,2);if(idealval(K,poldisc(g),P)!=24,error("disc24")),for(k=1,2,r=nfmodprlift(K,-polcoef(fac[k,1],0),m);triplecheck(g,P,p,r,1));if(idealval(K,poldisc(g),P)!=12,error("disc12")));
));}
P=idealprimedec(K,7)[1];vv=vector(7,i,idealval(K,polcoef(f,i-1),P));if(3*vv!=[12,12,9,6,6,6,0]||idealval(K,D,P)!=20,error("p7 valuations"));print("p7 depth 2/3, potential good tame e3 ",vv);
gam=161-29*w;F=idealfactor(K,gam);print("gam factors ",F);print("class group ",K.clgp[1..2]," dyadic ideal class ",bnfisprincipal(K,idealprimedec(K,2)[1],0));print("PASS");
