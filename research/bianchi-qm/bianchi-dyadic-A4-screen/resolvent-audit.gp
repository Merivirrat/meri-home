{
read("bianchi-dyadic-A4-screen/scope-models.gp");
for(j=1,3,D=[31,59,4][j];K=nfinit(if(D==4,y^2+1,y^2-y+(D+1)/4));bb=Mod(y,K.pol);pp=idealprimedec(K,2);
 S=if(j==1,S31,if(j==2,S59,[["Gaussian-control",[0,0,0,-2-a,-1-a]]]));
 for(k=1,#S,E=ellinit(subst(S[k][2],a,bb),K);f=elldivpol(E,3);f/=pollead(f,x);aa=polcoef(f,3,x);b=polcoef(f,2,x);c=polcoef(f,1,x);dd=polcoef(f,0,x);
 R=x^3-b*x^2+(aa*c-4*dd)*x+4*b*dd-aa^2*dd-c^2;
 if(subst(R,x,x+b/3)!=x^3+E.disc/27,error("resolvent identity failure",S[k][1]));
 rr=vector(#pp,i,[if(#pp==1,0,if(nfmodpr(K,bb,nfmodprinit(K,pp[i]))==0,0,1)),idealval(K,E.disc,pp[i])%3]);
 print(D,"\t",S[k][1],"\t",rr);
 );
 print("PASS ",D," resolvent identity and all dyadic discriminant valuations");
);
}
