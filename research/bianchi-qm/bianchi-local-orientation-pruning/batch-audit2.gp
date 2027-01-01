x;y;a;t;
read("bianchi-dyadic-A4-screen/scope-models.gp");
facdegrees(f,N)={my(A=factorpadic(f,2,N),B=factorpadic(f,2,N+7),a=vecsort(vector(matsize(A)[1],k,[poldegree(A[k,1]),A[k,2]])),b=vecsort(vector(matsize(B)[1],k,[poldegree(B[k,1]),B[k,2]])));if(a!=b,error("unstable p-adic degrees"));a};
{
K=nfinit(y^2-y+8);bb=Mod(y,K.pol);P2=idealprimedec(K,2);outA=List();outV=List();checks=0;VA=0;VV=0;
for(j=1,#S31,E=ellinit(subst(S31[j][2],a,bb),K);fd=elldivpol(E,3);fd/=pollead(fd,x);ds=poldisc(fd);N=2*vecmax(vector(#P2,k,max(0,idealval(K,ds,P2[k]))))+40;rr=polrootspadic(subst(K.pol,y,x),2,N+20);if(#rr!=2,error("split roots"));hitsA=List();hitsV=List();
 for(k=1,#P2,tag=if(nfmodpr(K,bb,nfmodprinit(K,P2[k]))==0,0,1);vdel=idealval(K,E.disc,P2[k]);if(idealval(K,E.j,P2[k])<0||elllocalred(E,P2[k])[1]==0,next);
  rt=select(u->(valuation(u,2)>0)==(tag==0),Vec(rr));if(#rt!=1,error("wrong root"));rt=rt[1];f=subst(liftall(fd),y,rt);d=facdegrees(f,N\2);checks++;
  if(d!=[[4,1]],next);
  if(vdel%3,listput(hitsA,tag);next);
  \\ Test whether the quartic field contains the unramified quadratic.
  for(m=1,5,ff=polresultant(t^2+t+1,subst(fd,x,x-m*t),t);if(poldisc(ff)!=0,break));if(poldegree(ff,x)!=8||poldisc(ff)==0,error("degree8 separator"));
  NN=2*max(0,idealval(K,poldisc(ff),P2[k]))+40;rr2=polrootspadic(subst(K.pol,y,x),2,NN+20);rt=select(u->(valuation(u,2)>0)==(tag==0),Vec(rr2))[1];f8=subst(liftall(ff),y,rt);dd=facdegrees(f8,NN\2);
  if(dd==[[8,1]],listput(hitsV,tag));
 );
 if(#hitsA,VA+=#hitsA;listput(outA,[S31[j][1],vecsort(Vec(hitsA))]));if(#hitsV,VV+=#hitsV;listput(outV,[S31[j][1],vecsort(Vec(hitsV))]));
);
print("D31 independent checks ",checks," A4 ",#outA,"/",VA," V4 ",#outV,"/",VV);
write("bianchi-local-orientation-pruning/positive31full.gp","AA31=",Vec(outA),";\nVV31=",Vec(outV),";");
for(ii=1,2,DD=[59,4][ii];K=nfinit(if(DD==59,y^2-y+15,y^2+1));bb=Mod(y,K.pol);p=idealprimedec(K,2)[1];S=if(DD==59,S59,[["Gaussian-control",[0,0,0,-2-a,-1-a]]]);AA=List();VV=List();checks=0;
 for(j=1,#S,E=ellinit(subst(S[j][2],a,bb),K);if(idealval(K,E.j,p)<0||elllocalred(E,p)[1]==0,next);fd=elldivpol(E,3);fd/=pollead(fd,x);vdel=idealval(K,E.disc,p);
  for(m=1,5,ff=polresultant(K.pol,subst(liftall(fd),x,x-m*y),y);if(poldisc(ff)!=0,break));if(poldegree(ff,x)!=8||poldisc(ff)==0,error("primitive norm polynomial"));
  N=2*max(0,valuation(poldisc(ff),2))+40;d=facdegrees(ff,N\2);checks++;
  if(d!=[[8,1]],next);
  if(!polisirreducible(ff),error("absolute local irreducible but global reducible"));dd=denominator(Vec(ff));fint=Polrev(vector(9,k,dd^(9-k)*polcoef(ff,k-1,x)),x);if(pollead(fint)!=1||denominator(Vec(fint))!=1,error("integral monic norm scale"));F=nfinit(fint);P=idealprimedec(F,2);if(#P!=1,error("factorpadic conflict"));if(P[1].e!=4*p.e,next);
  if(vdel%3,listput(AA,S[j][1]),listput(VV,S[j][1]));
 );
 print("D",DD," independent local/absolute norm checks ",checks," A4 ",#AA," V4 ",#VV," labels ",Vec(AA)," ",Vec(VV));
 write("bianchi-local-orientation-pruning/positive-inert.gp","AA",DD,"=",Vec(AA),";\nVV",DD,"=",Vec(VV),";");
);
}
