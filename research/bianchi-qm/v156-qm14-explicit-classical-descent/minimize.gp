conjideal(nf,I)={my(H=idealhnf(nf,I),V=matrix(2,2));for(j=1,2,V[,j]=nfalgtobasis(nf,subst(lift(nfbasistoalg(nf,H[,j])),y,-y)));return(idealhnf(nf,V))};
job(D,pR)={
 my(bn=bnfinit(y^2+D,1),nf=bn.nf,m,pr,br,gen,cyc,C,N,M,b,sol,chi,cc,co,v,valid=0,best=[],bestN=0,bestOrder=0,Nc,oc,Vg,xx,s1);
 if(!bnfcertify(bn),error("class field"));
 m=idealmul(nf,idealhnf(nf,40),idealprimedec(nf,pR)[1]);
 br=bnrinit(bn,m,1);cyc=br.cyc;gen=br.gen;N=lcm(concat([2],cyc));v=#cyc;
 C=matrix(v,v,i,j,bnrisprincipal(br,conjideal(nf,gen[j]),0)[i]);
 if(!prod(i=1,v,prod(j=1,v,(C[i,j]*cyc[j])%cyc[i]==0)),error("action orders"));
 if(!prod(i=1,v,prod(j=1,v,((C*C)[i,j]-(i==j))%cyc[i]==0)),error("action involution"));
 M=matrix(v,v,i,j,(C[j,i]-(i==j))*N/cyc[j]);
 b=Col(vector(v,i,my(n=idealnorm(nf,gen[i]),kk=kronecker(-40,n));if(!kk,error("bad gen norm"));if(kk==-1,N/2,0)));
 cc=vector(v,i,b[i]*cyc[i]/N);if(denominator(cc)!=1,error("quadratic character"));
 print("D=",D," cyc=",cyc," modulus ",m," action ",C," gen norm ",apply(I->idealnorm(nf,I),gen)," chi_delta=",cc);
 print("delta conductor ",bnrconductor(br,cc)," factors ",idealfactor(nf,bnrconductor(br,cc)[1]));
 sol=matsolvemod(M,Col(vector(v,i,N)),b);if(type(sol)!="t_COL",error("no solution"));
 Vg=vector(v,j,[0,cyc[j]-1]);
 forvec(xx=Vg,
  if(!vecsum(apply(t->lift(Mod(t,N)),M*Col(xx)-b)),
    valid++;
    chi=Vec(xx);
    co=bnrconductor(br,chi);Nc=idealnorm(nf,co[1]);oc=lcm(vector(v,i,cyc[i]/gcd(cyc[i],chi[i])));
    if(!#best||Nc<bestN||(Nc==bestN&&oc<bestOrder),best=chi;bestN=Nc;bestOrder=oc;print("MIN update valid=",valid," chi=",best," norm=",Nc," order=",oc))
  )
 );
 if(!#best,error("none"));
 co=bnrconductor(br,best);
 print("FINAL D=",D," total valid=",valid," chi=",best," conductor=",co," factors=",idealfactor(nf,co[1])," norm=",bestN," order=",bestOrder);
 print("generators ",apply(I->idealhnf(nf,I),gen));
 print("verify ratio exponents ",apply(t->lift(Mod(t,N)),M*Col(best))," rhs ",b);
 return([br,best,C,cc,co])
};
J1=job(109,109);J2=job(989,43);
evaleta(br,chi,I)={my(v=bnrisprincipal(br,I,0),o=lcm(vector(#chi,k,br.cyc[k]/gcd(br.cyc[k],chi[k]))),e=sum(k=1,#chi,chi[k]*v[k]/br.cyc[k]));return([o,lift(Mod(o*e,o))])};
evals(D,J)={my(br=J[1],chi=J[2],nf=br.bnf.nf,res=List(),pR=if(D==109,109,43),pr,pp,id,k,n,m,wroot,ev,evc,kd);
 forprime(p=3,1300,
  if(p==5||p==pR,next);pp=idealprimedec(nf,p);
  for(j=1,#pp,pr=pp[j];n=p^pr.f;id=idealhnf(nf,pr);ev=evaleta(br,chi,id);evc=evaleta(br,chi,conjideal(nf,id));
   kd=kronecker(-40,n);if(lift(Mod(evc[2]-ev[2],ev[1]))!=if(kd==-1,ev[1]/2,0),error("prime char check"));
   wroot=if(pr.f==1,lift(nfmodpr(nf,Mod(y,y^2+D),pr)),-1);
   listput(res,[p,n,pr.e,pr.f,wroot,ev[1],ev[2],evc[2],kd]);
  )
 );
 print("TABLE D=",D," columns p,N,e,f,w_root(-1 inert; root p-1 otherwise), order, eta exponent, conjugate exponent, chi_delta");
 for(i=1,#res,print(res[i]));
 return(Vec(res))
};
TT1=evals(109,J1);TT2=evals(989,J2);
{for(i=1,2,J=[J1,J2][i];br=J[1];chi=J[2];print("eta square D=",[109,989][i]," conductor factors ",idealfactor(br.bnf.nf,bnrconductor(br,2*chi)[1])))}
{br=J1[1];chi=J1[2];cyc=br.cyc;nn=apply(I->idealnorm(br.bnf.nf,I),br.gen);g=znprimroot(109);print("109 primitive root ",lift(g));
 want=vector(#cyc,k,lift(Mod(4*2*chi[k]/cyc[k],4))); logs=apply(n->znlog(Mod(n,109),g)%4,nn);
 print("eta2 quartic exponents ",want," norm discrete log mod4 ",logs);
 if(want==logs,print("eta^2=psi_109(N) for psi_109(g)=i"),if(want==apply(t->(-t)%4,logs),print("eta^2=psi_109(N)^-1 for psi_109(g)=i"),print("need another extension")));
 br=J2[1];chi=J2[2];cyc=br.cyc;nn=apply(I->idealnorm(br.bnf.nf,I),br.gen);want=vector(#cyc,k,lift(Mod(2*2*chi[k]/cyc[k],2)));
 for(i=1,6,dd=[-4,-23,-43,92,172,989][i];test=apply(n->if(kronecker(dd,n)==-1,1,0),nn);if(test==want,print("eta^2 = chi_",dd,"(N)")))
}
