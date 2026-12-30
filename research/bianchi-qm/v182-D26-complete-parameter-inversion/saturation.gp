test(i)={
 my(P,D,F,v,jj,E0,E,Pt,p,prs,mp,rv,RP,ep);
 P=if(i==1,y^3-y^2+y+7,y^3-y^2+11*y-1);D=if(i==1,-89,-1259);F=nfinit(P);v=if(i==1,Mod((y^2-4*y+5)/8,P),Mod((2*y^2+2*y+1)/25,P));jj=if(i==1,2,-5);
 if(jj^2*v*(v+1)^2!=13*v^2+6*v+1,error("resolvent"));E0=[0,6,0,13,0];E=ellinit(E0,F);Pt=[13*v,13*jj*v*(v+1)];if(!ellisoncurve(E,Pt),error("point"));
 print("target ",D," disc ",F.disc," comp ",polredabs(polcompositum(P,y*y-D)[1])," point order ",ellorder(E,Pt));if(!nfisisom(polcompositum(P,y*y-D)[1],if(i==1,y^6-42*y^4+441*y^2+356,y^6+64*y^4+1024*y^2+5036)),error("field"));print("v polynomial ",minpoly(v));
 for(j=1,3,p=if(j==1,7,if(j==2,41,if(i==1,359,167)));print("p ",p," E order ",ellcard(ellinit(E0,p)));prs=idealprimedec(F,p);for(k=1,#prs,if(prs[k].f!=1,next);mp=nfmodprinit(F,prs[k]);rv=nfmodpr(F,v,mp);RP=vector(2,h,nfmodpr(F,Pt[h],mp));ep=ellinit(E0,ffgen(rv));print(" residue ",rv," legv ",issquare(rv)," order point ",ellorder(ep,RP))));
};
test(1);test(2);
