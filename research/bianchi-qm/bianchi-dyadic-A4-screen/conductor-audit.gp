{
read("bianchi-dyadic-A4-screen/scope-models.gp");
for(j=1,2,D=[31,59][j];K=bnfinit(a^2-a+(D+1)/4);bb=Mod(a,K.pol);S=if(j==1,S31,S59);
 read(Str("bianchi-dyadic-A4-screen/v",if(j==1,219,217),"-full.gp"));
 Ex=Map();for(k=1,#Labs,mapput(Ex,Labs[k],Jv[k]));
 if(j==1,
  for(i=1,3,read(Str("bianchi-dyadic-A4-screen/v",[213,214,216][i],".gp"));for(k=1,#M,mapput(Ex,M[k][1],M[k][4])));
 ,
  read("bianchi-dyadic-A4-screen/extra59.gp");
  for(k=1,12,mapput(Ex,Xtra[k][1],[32,0;0,32]));
  bH=[[510,240;0,2],[510,240;0,2],[570,480;0,2],[60,0;0,20],[60,0;0,20],[1071,732;0,1],[1071,732;0,1],[357,300;0,3],[357,300;0,3],[381,153;0,3],[136,8;0,8],[578,376;0,2],[34,0;0,34],[34,0;0,34]];
  cH=[[510,268;0,2],[510,268;0,2],[570,88;0,2],[60,40;0,20],[60,40;0,20],[1071,338;0,1],[1071,338;0,1],[357,54;0,3],[357,54;0,3],[381,225;0,3],[136,120;0,8],[578,200;0,2],[34,0;0,34],[34,0;0,34]];
  for(k=1,#bH,mapput(Ex,Xtra[k+12][1],bH[k]);mapput(Ex,Xlab[k],cH[k]));
 );
 if(#Ex!=#S,error("expected level data count"));
 for(k=1,#S,lab=S[k][1];E=ellinit(subst(S[k][2],a,bb),K);N=ellglobalred(E)[1];T=mapget(Ex,lab);
  if(N!=T,error("exact conductor mismatch",[lab,N,T]));
 );
 print("PASS ",D," exact conductor HNF ",#S);
);
}
