dlist=[14,15,21,33,34,46];
co=[[1,0,1,-36,-70],[1,1,1,-10,-10],[1,0,0,-49,-136],[1,1,0,-11,0],[1,0,0,-103,-411],[1,-1,0,-170,-812]];
E=vector(#co,i,ellinit(co[i]));
for(i=1,#E,ck=ellrank(E[i]);print("JAC ",dlist[i]," ",ellglobalred(E[i])[1]," ",ck);if(ck[2]!=0,error("base rank")));
ok(D,X)=sum(j=1,matsize(factor(D))[1],kronecker(X,factor(D)[j,1])==1)==0;
for(i=15,2000,X=-i;if(!isfundamental(X),next);h=qfbclassno(X);if(h<=1,next);if(sum(j=1,3,ok([6,10,22][j],X)),next);LL=select(j->ok(dlist[j],X),[1..6]);if(!#LL,next);R=vector(#LL,j,ellrank(elltwist(E[LL[j]],X)));if(vecmax(vector(#R,j,R[j][2]))==0,print("SUCCESS ",X," h=",h," lowgenus=",vecextract(dlist,LL)," rank=",R)));
