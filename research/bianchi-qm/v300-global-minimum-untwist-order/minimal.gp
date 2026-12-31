run(D,d)={
 my(K=bnfinit(z^2+D,1),a=Mod(z,K.pol),Qd=quaddisc(d),dis=rnfdisc(K,x^2-d)[1],pp=Set(concat(Vec(factor(abs(K.disc)*2*abs(Qd))[,1]),Vec(factor(abs(idealnorm(K,dis)))[,1]))),S=concat(apply(p->Vec(idealprimedec(K,p)),pp)),modu=idealhnf(K,1),ee=vector(#S,i,my(v=S[i],r=max(idealval(K,dis,v),v.e\(v.p-1)+1));r+idealval(K,2,v)));
 if(!bnfcertify(K),error("class group"));
 for(i=1,#S,modu=idealmul(K,modu,idealpow(K,S[i],ee[i])));
 my(R=bnrinit(K,modu,1),cy=R.cyc,n=#cy,AA=matrix(n,n),vals=vector(n));
 for(j=1,n,my(J=idealhnf(K,R.gen[j]),JC=matrix(2,2,k,l,nfalgtobasis(K,subst(lift(nfbasistoalg(K,J[,l])),z,-a))[k]),h=bnrisprincipal(R,idealhnf(K,JC),0),N=idealnorm(K,J),chi=kronecker(Qd,numerator(N))*kronecker(Qd,denominator(N)));if(!chi,error("bad η eval"));AA[,j]=h;vals[j]=(1-chi)/4);
 my(DM=AA-matid(n),cs=bnrchar(R,DM,vals));
 if(!#cs,error("finite untwist no solution"));
 for(i=1,n,for(j=1,n,if((AA^2-matid(n))[i,j]%cy[i]||AA[i,j]*cy[j]%cy[i],error("not involution"))));
 for(j=1,n,if(denominator(sum(i=1,n,vals[i]*AA[i,j])-vals[j])!=1,error("eta not invariant")));
 my(cnt=0,min2=10^9);for(k=0,prod(i=1,n,cy[i])-1,my(q=k,w=vector(n,i,my(v=q%cy[i]);q=q\cy[i];v));if(sum(j=1,n,denominator(sum(i=1,n,w[i]*DM[i,j]/cy[i])-vals[j])!=1)==0,cnt++;min2=min(min2,lcm(vector(n,i,denominator(w[i]/cy[i]))))));if(cnt!=#cs,error("brute count"));
 my(ord(c)=lcm(vector(n,i,denominator(c[i]/cy[i]))),omin=vecmin(apply(ord,cs)),chosen=select(c->ord(c)==omin,cs)[1]);
 if(omin!=min2,error("brute minimum"));for(j=1,n,if(denominator(sum(i=1,n,chosen[i]*DM[i,j]/cy[i])-vals[j])!=1,error("not solution")));
 print(["field",D,"eta",d,"ray modulus",apply(i->[S[i].p,S[i].e,S[i].f,ee[i]], [1..#S]),"norm",idealnorm(K,modu),"cyc",cy]);
 print(["sigma",AA,"eta",vals,"solutions",#cs,"minimum here",omin,"chosen",chosen]);
 if(omin>2,my(nh=omin/2,ps=vector(#pp,i,pp[i]),ext=List(),Ns=apply(j->idealnorm(K,idealhnf(K,R.gen[j])),[1..n]));
 for(k=0,2^#ps-1,my(DD=prod(i=1,#ps,if(bittest(k,i-1),ps[i],1)),disc=quaddisc(DD));if(sum(j=1,n,my(v=kronecker(disc,numerator(Ns[j]))*kronecker(disc,denominator(Ns[j])));v!=(-1)^lift(Mod(nh*chosen[j]*2/cy[j],2)))==0,listput(ext,[DD,disc])));
 print(["top even quadratic extensions",Vec(ext),"norms",Ns]);
 if(#ext!=1,error("not unique even extension"));my(exd=rnfdisc(K,x^2-ext[1][1])[1],exf=idealfactor(K,exd));for(i=1,matsize(exf)[1],if(idealval(K,modu,exf[i,1])<exf[i,2],error("extension not ray class"))););
 my(B=abs(K.disc)*idealnorm(K,modu),RQ=bnrinit(bnfinit(w,1),B,1),Mbig=idealintersect(K,modu,idealhnf(K,B)),RB=bnrinit(K,Mbig,1),ng=#RB.cyc,CQ=RQ.cyc);
 my(NM=Mat(vector(ng,i,bnrisprincipal(RQ,idealnorm(K,idealhnf(K,RB.gen[i])),0))),KM=Mat(vector(ng,i,bnrisprincipal(R,idealhnf(K,RB.gen[i]),0))),kmax=valuation(omin,2),first=0);
 print(["common rational modulus",B,"even rational ray",CQ,"K common ray",RB.cyc]);
 for(j=1,kmax,my(nn=2^j,tt=vector(ng,h,frac(sum(i=1,n,nn*chosen[i]*KM[i,h]/cy[i]))),xs=bnrchar(RQ,NM,tt));if(#xs!=1,error("unique extension failed"));my(xi=xs[1],obs=List(),fp=factor(B));
 for(h=1,matsize(fp)[1],my(p0=fp[h,1],b0=fp[h,2],mp=p0^b0,rest=B/mp,rr=if(p0==2,-1,lift(znprimroot(mp))^(p0^(b0-1)*(p0-1)/gcd(nn,p0-1))%mp),xx=if(rest==1,rr%mp,lift(chinese(Mod(rr,mp),Mod(1,rest)))),ev=bnrisprincipal(RQ,max(1,xx),0),v=frac(sum(i=1,#CQ,xi[i]*ev[i]/CQ[i])));if(v,listput(obs,[p0,v])));
 print(["power test",nn,"extension",xi,"obstructions",Vec(obs),"soluble",#obs==0]);if(!#obs&&!first,first=nn));
 if(first!=omin,error("unexpected global minimum",first,omin));

};
run(43,-1);run(57,-3);run(102,-3);run(7,5);
