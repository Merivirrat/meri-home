read("data.gp");
if(#F.cyc||F.tu[1]%3==0,error("S-unit dimension"));for(j=1,2,my(ee=[E,Ep][j],fac=idealfactor(F,ee.disc));for(k=1,matsize(fac)[1],if(!setsearch([2,3],fac[k,1][1]),error("extra discriminant support"))));
S=concat(Vec(idealprimedec(F,2)),Vec(idealprimedec(F,3)));G=concat(F.fu,vector(#S,j,nfbasistoalg(F,bnfisprincipal(F,S[j],1)[2])));n=#G;
locdim(pr)={my(l=elllocalred(E,pr),k=elllocalred(Ep,pr),c=k[4]/l[4]*(pr[1]^pr[4])^idealval(F,k[3][1]/l[3][1],pr),v=valuation(c,3),mu=nfislocalpower(F,pr,-3,2));if(c!=3^v,error("ratio"));print(["local",pr[1],pr[3],pr[4],l[1..2],k[1..2],l[4],k[4],v,mu+v]);[v,mu+v]};
DD=apply(locdim,S);TAM=-1-F.sign[2]+sum(i=1,#DD,DD[i][1]);print(["Cassels dim phi - dim dual",TAM,"global ambient",n,"phi local dims",apply(v->v[2],DD)]);
