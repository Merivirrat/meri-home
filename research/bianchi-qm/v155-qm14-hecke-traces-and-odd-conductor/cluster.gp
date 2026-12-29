models=[[109,-4/9,[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]]],[989,-4/25,[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]]];

{for(k=1,2,D=models[k][1];b=[3,5][k];co=models[k][3];Q=x^4+2*b*x^3+2*b^2*x^2-4*b^2;P=nfsplitting(Q);print("D=",D," splitting degree=",poldegree(P));nf=nfinit(P);print("field disc=",nf.disc);xx=varhigher("X",variable(P));ww=nfroots(nf,xx^2+D);if(#ww!=2,error("K embed"));w=ww[1];F=sum(i=1,7,(co[i][1]+co[i][2]*w)*xx^(i-1));rr=nfroots(nf,F);if(#rr!=6,error("six roots"));lc=pollead(F);print("root embeddings 6");
 S=if(k==1,[3,5],[3,5,7]);
 for(i=1,#S,p=S[i];pr=idealprimedec(nf,p);print("p=",p," count M primes=",#pr);
 for(j=1,#pr,v=pr[j];ek=if(D%p==0,2,1);e=v.e/ek;C=nfeltval(nf,lc,v)/ek;V=matrix(6,6,i0,j0,if(i0==j0,1000,nfeltval(nf,rr[i0]-rr[j0],v)/ek/e));C=C/e;print("p=",p," pr",j," K/M e=",e," residue deg abs=",v.f, " w residue=",nfmodpr(nf,w,v)," c val=",C," V=",V)));
 )}