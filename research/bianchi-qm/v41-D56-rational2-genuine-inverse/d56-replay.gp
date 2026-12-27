/* D56 exact rational-2 inverse certificate, PARI/GP 2.17.2.
   JohnCremona/bianchi-data newforms/newforms.14.1-1000
   blob e0a637569ed924578d1e6b290abeaa81d63b0286, lines72--75. */
ck(a,s)=if(!a,error(s));
targets=[[1,-2,2,-4,0,0,4,4,2,-6,0,0,-6,6,8,8,8,0,-8,-8,2,6,12,16,14,-2,10,-1,0,-22,10,-6,-6,2,14,-16,-8,12,-20,-24,-4,-4,0,16,-16,-26,14,10,-14,16,-12,18,-6,-16,-8,30,-26,-24,-24,-28,-28,-14,-6,-18,-14,-14,-16,12,2,-26,-18,30,20,16,-8,24,0,-8,22,14,2,18,-8,-8,26,-22,-42,22,32,4,-8,24,38,34,-24,-16,24,16,-6,-14],[1,2,-2,4,0,0,-4,-4,-2,6,0,0,6,-6,-8,-8,8,0,-8,-8,-2,-6,-12,-16,14,-2,10,-1,0,22,-10,-6,-6,-2,-14,-16,-8,-12,20,24,4,4,0,16,-16,-26,14,-10,14,-16,12,18,-6,-16,-8,-30,26,-24,-24,28,28,-14,-6,18,14,-14,16,-12,-2,26,-18,30,-20,-16,-8,24,0,8,22,14,-2,-18,-8,-8,26,-22,-42,22,-32,-4,-8,24,-38,-34,-24,-16,-24,-16,6,14],[1,-2,2,0,4,0,-4,-4,6,-2,0,0,-6,6,-8,-8,0,8,-8,-8,-6,-2,-16,-12,-2,14,10,0,-1,-10,22,-6,-6,-14,-2,-8,-16,20,-12,4,24,0,4,-16,16,14,-26,14,-10,12,-16,-6,18,-8,-16,26,-30,-24,-24,28,28,-6,-14,14,18,-14,-12,16,26,-2,30,-18,-16,-20,24,-8,8,0,14,22,-18,-2,-8,-8,-22,26,22,-42,-4,-32,24,-8,-34,-38,-16,-24,-16,-24,14,6],[1,2,-2,0,-4,0,4,4,-6,2,0,0,6,-6,8,8,0,8,-8,-8,6,2,16,12,-2,14,10,0,-1,10,-22,-6,-6,14,2,-8,-16,-20,12,-4,-24,0,-4,-16,16,14,-26,-14,10,-12,16,-6,18,-8,-16,-26,30,-24,-24,-28,-28,-6,-14,-14,-18,-14,12,-16,-26,2,30,-18,16,20,24,-8,-8,0,14,22,18,2,-8,-8,-22,26,22,-42,4,32,24,-8,34,38,-16,-24,16,24,-14,-6]];
K=bnfinit(y^2+14,1);w=Mod(y,K.pol);pi=3*w-1;N=idealhnf(K,pi);
ck(bnfcertify(K)&&K.cyc==[4]&&N==[127,42;0,1],"K/N");
E=ellinit([1+w,9-w,0,-5+2*w,0],K);
ck(E.c4==713-188*w&&E.c6==7094*w-12551,"small model");
ck(ellglobalred(E)[1]==N,"conductor");
pv=List();forprime(p=2,1000,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,w,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..100];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[1],"a trace");
ck(ellap(E,idealprimedec(K,2)[1])==1,"ordinary at2");
for(i=1,2,pr=idealprimedec(K,3)[i];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p3 local ",[nfmodpr(K,w,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]);ck(lr[1]==0,"good p3"));
ck(ellap(E,idealprimedec(K,3)[1])^2==4&&!issquare(Mod(-8,5)),"CN mod5");
ck(vecsort(vector(2,j,ellap(E,idealprimedec(K,5)[j])))==[-4,0],"genuine at5");
/* Exact algebra behind successful rational-2 parameter and twist. */
z=4+pi^2/16;zc=4+256/pi^2;ck(zc==4*z/(z-4),"2-isogeny parameters");
E0=ellinit([0,z,0,z,0],K);d=16*w-54;u=(w-44)/6;
Et=ellinit([0,d*z,0,d^2*z,0],K);ck(Et.c4/u^4==E.c4&&Et.c6/u^6==E.c6,"twist and scale");
ck(256*(z-3)^3/(z-4)==E.j,"j parameter");
St=concat(idealprimedec(K,2),idealfactor(K,ellglobalred(E0)[1])[,1]~);sut=bnfsunit(K,St);Ht=concat([-1],sut[1]);ck(sut[5].cyc==[]&&Ht==[-1,2,-y-6,3*y-2,3*y-1],"twist basis");
hits=List();for(m=0,31,dd=prod(j=1,5,Mod(Ht[j],K.pol)^bittest(m,j-1));T=ellinit([0,dd*z,0,dd^2*z,0],K);if(ellglobalred(T)[1]==N&&avec(T)==targets[1],listput(hits,[m,dd])));ck(Vec(hits)==[[13,16*w-54]],"unique signed twist");print("twist search ",Vec(hits));
S=concat(idealprimedec(K,2),idealfactor(K,N)[,1]~);su=bnfsunit(K,S);ck(su[5].cyc==[2]&&su[1]==[2,3*y-1],"S units/class");
H=[-1,2,pi,2+w];for(m=1,15,ck(#nfroots(K,x^2-prod(j=1,4,H[j]^bittest(m,j-1)))==0,"K squareclass independence"));
/* Exclude all S3 residual sign fields. Every M has F2 residue fields at
   dyadic places and 2-primary class group; ray C3 rank zero. */
for(m=1,15,d=prod(j=1,4,H[j]^bittest(m,j-1));Q=polresultant(K.pol,x^2-lift(d),y);if(!polisirreducible(Q),Q=polcompositum(x^2+14,x^2-polcoeff(lift(d),0,y))[1]);Q=polredabs(Q);M=bnfinit(subst(Q,x,y),1);ck(bnfcertify(M),"M certification");S2=idealprimedec(M,2);ck(vector(#S2,j,S2[j].f)==vector(#S2,j,1),"M dyadic residue");ck(M.no%3!=0,"M no cubic class");R=bnrinit(M,matid(4),1,3);ck(R.cyc==[],"M cubic ray trivial");print("M ",[m,Q,M.disc,M.cyc,vector(#S2,i,[S2[i].e,S2[i].f]),R.cyc]));
/* Livne noncubic test. */
masks=select(k->hammingweight(k)<=3,[1..15]);
mon(v)=vector(#masks,i,prod(j=1,4,if(bittest(masks[i],j-1),v[j],1)));
rr=List();r0=0;for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);v=vector(4,j,Mod(!issquare(nfmodpr(K,H[j]/p^idealval(K,H[j],pr),F)),2));r=mon(v);listput(rr,r);r1=matrank(Mat(vector(#rr,j,rr[j]~))~);if(r1>r0,print("noncubic ",[i,p,nfmodpr(K,w,F),lift(v),targets[1][i],r1]);r0=r1)));ck(r0==14,"Livne noncubic rank");
/* Four label realizations, same global comparison transported. */
for(s=-1,1,if(s!=0,Ec=ellinit([1+s*w,9-s*w,0,-5+2*s*w,0],K);for(j=1,2,d=[1,2][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);k=if(s==1,j,5-j);NN=if(s==1,N,idealhnf(K,1+3*w));ck(ellglobalred(T)[1]==NN&&avec(T)==targets[k],"all labels");print("label index ",[s,d,k,NN]))));
print("D56 REPLAY COMPLETE");
