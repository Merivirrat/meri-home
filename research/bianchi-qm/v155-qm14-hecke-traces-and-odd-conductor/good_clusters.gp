models=[[109,-4/9,[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]]],[989,-4/25,[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]]];

red(P0)={my(cv=vector(poldegree(P0,xx)+1,i,nfmodpr(nf,polcoef(P0,i-1,xx),v)));sum(i=1,#cv,cv[i]*xx^(i-1))};
{for(k=1,2,D=models[k][1];b=[3,5][k];co=models[k][3];Q=x^4+2*b*x^3+2*b^2*x^2-4*b^2;P=nfsplitting(Q);print("D=",D," splitting degree=",poldegree(P));nf=nfinit(P);print("field disc=",nf.disc);xx=varhigher("X",variable(P));ww=nfroots(nf,xx^2+D);if(#ww!=2,error("K embed"));w=ww[1];F=sum(i=1,7,(co[i][1]+co[i][2]*w)*xx^(i-1));rr=nfroots(nf,F);if(#rr!=6,error("six roots"));lc=pollead(F);print("root embeddings 6");

 p=if(k==1,5,7);pr=idealprimedec(nf,p);v=select(P0->if(k==1,nfmodpr(nf,w,P0)==1,1),pr)[1];
 V=matrix(6,6,i,j,if(i==j,1000,nfeltval(nf,rr[i]-rr[j],v)));zc=sum(i=1,6,rr[i])/6;

 if(k==1,
  for(i=1,6,ind=select(j->V[i,j]>=4,[1,2,3,4,5,6]);if(#ind==3,break));if(#ind!=3,error("triple"));
  zt=sum(i=1,#ind,rr[ind[i]])/3;
  FR=red(subst(F,xx,zc+p^2*xx)/p^12);a0=nfmodpr(nf,(zt-zc)/p^2,v);
  if(divrem(FR,(xx-a0)^2)[2]!=0,error("outer"));
  fo=divrem(FR,(xx-a0)^2)[1];fi=red(subst(F,xx,zt+p^4*xx)/p^18);
  if(poldegree(fo,xx)!=4||poldegree(fi,xx)!=3||poldisc(fo)==0||poldisc(fi)==0,error("smooth"));
  for(i=1,2,gg=[fo,fi][i];for(j=0,poldegree(gg,xx),c=polcoef(gg,j,xx);if(c^p!=c,error("coeff not Fp")));
   ct=p+sum(a=0,p-1,my(zz=subst(gg,xx,a));if(zz==0,0,if(issquare(zz),1,-1)))+if(poldegree(gg,xx)==4,if(issquare(pollead(gg)),2,0),1);
   print("D109 p5 w=1 component ",i," poly=",gg," #=",ct," trace=",p+1-ct));
 ,
  FR=red(subst(F,xx,zc+p*xx)/p^6);if(poldegree(FR,xx)!=6||poldisc(FR)==0,error("smooth"));
  xi=ffgen(nfmodpr(nf,w,v));ct=p^2;
  for(a=0,p-1,for(bb=0,p-1,zz=subst(FR,xx,a+bb*xi);ct+=if(zz==0,0,if(issquare(zz),1,-1))));
  ct+=if(issquare(pollead(FR)),2,0);
  print("D989 p7 inert poly=",FR," #=",ct," trace=",(p^2+1-ct)/2);
 );
)}