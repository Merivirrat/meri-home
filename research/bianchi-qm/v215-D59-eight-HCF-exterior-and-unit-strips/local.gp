K=bnfinit(y^2-y+15,1);a=Mod(y,K.pol);Q=idealprimedec(K,17);
Models=[[-2349*a-918,-173016*a-286686],[19472*a-89328,3613184*a-7625856],[-769*a-3414,28192*a+47694],[a,2*a+1,a+1,-4*a+3,7]];
for(i=1,4,E=ellinit(Models[i],K);for(j=1,#Q,pr=Q[j];r=elllocalred(E,pr);print([i,idealhnf(K,pr)[1,2],r[1],ellap(E,pr),idealval(K,E.j,pr)])));
