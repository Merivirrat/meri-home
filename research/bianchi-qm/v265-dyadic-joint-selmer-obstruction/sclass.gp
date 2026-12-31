read("field.gp");
Sp=[2,5,101];SF=concat(apply(p->Vec(idealprimedec(BB,p)),Sp));SH=concat(apply(p->Vec(idealprimedec(HB,p)),Sp)); FF=idealfactor(NF,DD);
for(i=1,matsize(FF)[1],if(FF[i,2]%2&&!setsearch(Sp,FF[i,1].p),error("possible outside-S ramification")));
BTU=bnfsunit(BB,SF);BU=concat([BB.tu[2]],concat(BB.fu,BTU[1]));if(BTU[5][1]%2==0,error("base S class"));
sqv(v,pr)={if(pr[1]==2,return(nfislocalpower(NF,pr,v,2)));my(n=idealval(NF,v,pr),u=nfbasistoalg(NF,pr[2]));n%2==0&&issquare(nfmodpr(NF,v/u^n,pr))};
nonsplit=select(pr->!sqv(DD,pr),SF);nm=Mod(matrix(#nonsplit,#BU,i,j,(1-nfhilbert(NF,BU[j],DD,nonsplit[i]))/2),2); Srank=#nonsplit-1-matrank(nm);HS=bnfsunit(HB,SH);print(["ambiguous S-class exact 2-rank",#nonsplit,matrank(nm),Srank,"PARI Scl",HS[5],"h S #",#SH,"HF basis rank",#HB.fu+1+#HS[1]]);

if(HS[5][1]!=1,error("S class group from PARI"));for(i=1,2,my(b=getmodel(i),F=idealfactor(NF,b));for(j=1,matsize(F)[1],if(!setsearch(Sp,F[j,1].p)&&F[j,2]%4,error("bad outside support",i,F[j,1],F[j,2])));print(["PASS good outside S by local scaling",i]));
