\\ Combined unconditional proof: 2-Selmer in the octic is exactly the restricted plus line.
read("two-quartic.gp");
if(#MINUS||#PLUS!=1||!bnfcertify(HB,1)||HB.no!=1||HB.sign!=[2,5],error("quartic/cubic field certificate"));
HHdisc=HB.disc;Dp=PLUS[1];cp0=matsolve(CM,Col(vector(12,i,polcoef(lift(Dp),i-1))));if(sum(i=1,12,cp0[i]*wf^((i-1)%4)*xt^((i-1)\4))!=Dp,error("quartic coefficient field"));
read("two-full-fast.gp");
if(#SGB!=1||HB.sign!=[0,12]||HB.disc!=HHdisc^2||poldegree(HB.pol)!=24,error("relative unramified imaginary extension"));
ev8(t)=subst(lift(t),y,rr0);
ws=rr0+1/rr0;x0=xi/ev8(ks)^2;ns=subst(lift(nu0),z,ws);
if(subst(lift(F.pol),y,rr0)||subst(lift(F0.pol),z,ws)||x0^3+ns^2||ev8(a3)!=ev8(ks)^3*ns,error("wrong octic/quartic cubic embeddings"));
dr=sum(i=1,12,cp0[i]*ws^((i-1)%4)*x0^((i-1)\4));if(nfeltispower(HB,dr,2)||!nfeltispower(HB,dr/SGB[1],2),error("candidate line comparison"));
print(["H24/H12 relative-discriminant norm",HB.disc/HHdisc^2,"two real places complexified, base class number one","octSel2 dimension",#SGB,"direct nontriviality/square equivalence",nfeltispower(HB,dr,2),nfeltispower(HB,dr/SGB[1],2)]);
print("PASS octic Selmer upper line is the actual restriction of the quartic plus generator; ambiguous class formula verifies odd H24 class group without GRH");
