x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");
read("bianchi-local-orientation-pruning/positive31full.gp");read("bianchi-local-orientation-pruning/positive-inert.gp");
{
for(kk=1,3,DD=[31,59,4][kk];K=nfinit(if(DD==4,y^2+1,y^2-y+(DD+1)/4));b=Mod(y,K.pol);p2=idealprimedec(K,2);S=if(DD==31,S31,if(DD==59,S59,[["Gaussian-control",[0,0,0,-2-a,-1-a]]]));WILD=if(DD==31,Set(concat(vector(#AA31,k,AA31[k][1]),vector(#VV31,k,VV31[k][1]))),if(DD==59,setunion(Set(AA59),Set(VV59)),setunion(Set(AA4),Set(VV4))));
 G=List();NEW=List();checks=0;nplaces=0;
 for(j=1,#S,E=ellintegralmodel(ellinit(subst(S[j][2],a,b),K));hits=List();
  for(k=1,#p2,p=p2[k];L=elllocalred(E,p);if(L[1]!=0,next);checks++;
   Em=ellchangecurve(E,L[3]);if(idealval(K,Em.disc,p)!=0,error("not local good model"));
   if(sum(l=1,5,idealval(K,Em[l],p)<0)>0,error("nonintegral local model",[DD,S[j][1],k,L,vector(5,l,Em[l])]));M=nfmodprinit(K,p);v=vector(5,l,nfmodpr(K,Em[l],M));q=2^p.f;bb=nfmodpr(K,b,M);tag=if(#p2==1,0,if(bb==0,0,1));
   if(q==2,T=[bb-bb,bb-bb+1],if(q==4,T=[bb-bb,bb-bb+1,bb,bb+1],error("unexpected residue cardinality")));if(#Set(T)!=q,error("residue elements"));
   n=1+sum(i=1,#T,sum(l=1,#T,my(X=T[i],Y=T[l]);Y^2+v[1]*X*Y+v[3]*Y == X^3+v[2]*X^2+v[4]*X+v[5]));av=q+1-n;if(av!=ellap(E,p),error("independent point count"));
   if((q==2&&abs(av)==1)||(q==4&&abs(av)==3),if(av^2-4*q!=-7,error("discriminant"));listput(hits,[tag,q,av]));
  );
  if(#hits,listput(G,[S[j][1],Vec(hits)]);nplaces+=#hits;if(!setsearch(WILD,S[j][1]),listput(NEW,S[j][1])));
 );
 print("D",DD," good dyadic places checked ",checks," positive labels ",#G," places ",nplaces," additional labels ",#NEW," total with wild ",#setunion(WILD,Set(vector(#G,j,G[j][1]))));
 write("bianchi-local-orientation-good2/good2-data.gp","GOOD",DD,"=",Vec(G),";\nNEW",DD,"=",Vec(NEW),";");
);
}
