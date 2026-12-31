default(parisizemax,1000000000);
read("source.gp");
K=bnfinit(x^2+57,1);if(!bnfcertify(K),error("K"));M=bnfinit(z^4+120*z^2+2916,1);if(!bnfcertify(M),error("M"));Z=Mod(z,M.pol);w=(Z-54/Z)/2;a=w;mu=(Z+54/Z)/2;if(a^2+57||mu^2+3,error("embedding"));
print(["M",M.disc,M.cyc]);
S2=idealprimedec(M,2);S3=idealprimedec(M,3);modu=1;for(i=1,#S3,my(P=S3[i]);modu=idealmul(M,modu,idealpow(M,P,1+floor(3*P.e/2))));
R=bnrinit(M,modu,1);C=R.cyc;idx=select(j->C[j]%3==0,[1..#C]);dim=#idx;print(["ray",C,dim,#S2,#S3]);
L=List();forprime(p=2,2000,for(i=1,#idealprimedec(K,p),my(P=idealprimedec(K,p)[i],I=idealhnf(K,P));listput(L,[idealnorm(K,P),I[1,2],p,P.f])));L=vecsort(Vec(L));L=L[1..#AP];
S=S3;B=bnfsunit(M,S);if(B[5][1]!=1,error("Sclass"));G=concat([M.tu[2]],concat(M.fu,B[1]));if(#G!=4,error("dimension"));G=apply(d->Mod(lift(d),M.pol),G);
sgm(d)=subst(lift(d),z,-54/Z);
AT=Mod(y,y^2+57);cv(d)={my(w=lift(Mod(d,M.pol)),c=polcoef(w,0),u=polcoef(w,1),aa=lift(a),v=u/polcoef(aa,1));if(w!=c+v*aa,error("not base",d));c+v*AT};
qbit(d,P)={my(v=idealval(M,d,P));if(v%2,error("odd",P));!issquare(nfmodpr(M,d/nfbasistoalg(M,P[2])^v,P))};
V=List();for(m=0,15,my(d=prod(i=1,4,G[i]^bittest(m,i-1)),e=sgm(d)*d,ok=1);if(m&&nfeltispower(M,d,2),error("dependent",m));for(i=1,#AP,my(r=L[i],p=r[3],q=r[1],tr=AP[i]);if(p==2||p==3,next);my(ps=select(P->r[4]==2||nfmodpr(M,a+r[2],P)==0,Vec(idealprimedec(M,p))));if(q%3==1,if(#ps!=2,error("M good"));if((qbit(d,ps[1])||qbit(d,ps[2]))!=(tr%3==0),ok=0;break),if(#ps!=1,error("M odd"));my(kk=cv(e),KP=select(P->idealhnf(K,P)[1,2]==r[2],Vec(idealprimedec(K,p)))[1],d0=subst(lift(kk),y,Mod(x,K.pol)),vv=idealval(K,d0,KP),qb=!issquare(nfmodpr(K,d0/nfbasistoalg(K,KP[2])^vv,KP)));if(qb!=(tr%3!=0),ok=0;break)) );if(ok,listput(V,[m,d,e])));
print(["Sclass",B[5],"basis",G,"candidates",Vec(V)]);if(#V!=2,error("projective classes"));if(!nfeltispower(M,sgm(V[1][2])*V[2][2],2),error("conjugacy"));
for(i=1,#V,my(d=V[i][2],ds=sgm(d),e=d*ds,s1=cv(e+d+ds),s2=cv(e*d+e*ds+e),n=cv(e),Q=x^4-2*s1*x^2-8*n*x+s1^2-4*s2);print(["quartic input",Q,"reduced",rnfpolredbest(nfinit(y^2+57),Q)]));

