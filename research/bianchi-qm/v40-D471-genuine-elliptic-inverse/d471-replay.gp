/* D471 exact inverse certificate, PARI/GP 2.17.2.
   JohnCremona/bianchi-data newforms/newforms.471.1-100
   Git blob 3a8d10f2cd937c32417182ef5f55c97e6ec5b5b4 lines 7--10.
   Targets order: 39.1 a,b, then 39.2 a,b. */
ck(a,s)=if(!a,error(s));
targets=[[-2,-1,1,1,2,-1,4,0,-6,-1,1,7,8,3,9,6,-6,-1,10,14,-11,2,14,7,-14,4],[2,1,1,-1,-2,-1,4,0,-6,1,-1,-7,-8,3,9,6,-6,1,-10,14,11,-2,-14,-7,-14,4],[-1,-2,1,2,1,4,-1,-6,0,1,-1,8,7,9,3,-6,6,10,-1,14,2,-11,7,14,4,-14],[1,2,1,-2,-1,4,-1,-6,0,-1,1,-8,-7,9,3,-6,6,-10,1,14,-2,11,-7,-14,4,-14]];
K=bnfinit(y^2-y+118,1);a=Mod(y,K.pol);
ck(bnfcertify(K)&&K.cyc==[16],"K class group");
N=idealadd(K,idealhnf(K,a-17),idealhnf(K,-5-2*a));ck(N==[39,22;0,1],"N");
E=ellinit([0,6-a,a,-29-3*a,-13+3*a],K);
ck(E.c4==80-32*a&&E.c6==-784-504*a,"small invariants");ck(ellglobalred(E)[1]==N,"conductor");
/* Standard prime order: norm, then HNF b increasing for (p,b+a);
   bianchi-progs/code/primes.cc Quadprimes_above lines146--210. */
pv=List();forprime(p=2,150,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));
pv=vecsort(Vec(pv))[1..26];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[3],"trace row");print("prime table ",vector(#pv,j,[pv[j][1..4],targets[3][j]]));
for(i=1,2,pr=idealprimedec(K,2)[i];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p2 local ",[nfmodpr(K,a,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]);ck(lr[1]==0,"good p2"));
ck(ellap(E,idealprimedec(K,2)[2])==-1&&!issquare(Mod(-7,5)),"CN irreducible mod5 and ordinary p2");
ck(ellap(E,idealprimedec(K,2)[1])==-2,"SS at p2");
/* Residual squareclass and sign. */
SK=concat(idealprimedec(K,2),vector(matsize(idealfactor(K,N))[1],i,idealfactor(K,N)[i,1]));uk=bnfsunit(K,SK);
ck(uk[5].cyc==[],"K S-class trivial");HK=concat([-1],uk[1]);ck(HK==[-1,17*y+169,2,-y-25,-y-9],"K Sunit basis");
for(m=1,31,ck(#nfroots(K,x^2-prod(j=1,5,Mod(HK[j],K.pol)^bittest(m,j-1)))==0,"K squareclass independence"));
rr=List();for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0&&targets[3][i]%2,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);v=vector(5,k,Mod(!issquare(nfmodpr(K,HK[k],F)),2));listput(rr,v);print("sign ",[p,nfmodpr(K,a,F),lift(v)])));
Q=Mat(vector(#rr,i,rr[i]~))~;ck(matrank(Q)==4&&lift(matker(Q))==[0;1;0;1;1],"sign kernel");
delta=Mod(HK[2]*HK[4]*HK[5],K.pol);ck(delta==8329*a-52127,"sign delta");
/* C3 excluded by semistable inertia and Cl_K prime-to-3;
   S3 cubic over M unramified at bad 3,13, tame only at f=2 over 2. */
MP=y^4-45*y^2+624;M=bnfinit(MP,1);t=Mod((-17*y^3+205*y)/4,MP);am=(t^2+52127)/8329;
ck(am^2-am+118==0&&t^2==8329*am-52127,"M embedding");
ck(bnfcertify(M)&&M.cyc==[32,2]&&M.disc==34607196,"M class");
SS=idealprimedec(M,2);D=select(p->p.f==2,SS)[1];RM=bnrinit(M,D,1,3);ck(RM.cyc==[3],"unique cubic ray");
P=x^6-27*x^4-46*x^3+300*x^2+150*x+1000;
CF=bnrclassfield(RM,0,2);ff=nfsubfields(CF,6);ck(sum(i=1,#ff,polredabs(ff[i][1])==P)>0,"classfield cubic discovery");
f=x^3-(a+13)*x+2*a-24;fbar=x^3-(14-a)*x-2*a-22;
ck(polisirreducible(P)&&P==lift(f*fbar),"absolute cubic");
ck(#nfroots(K,x^2-poldisc(f)/delta)==2,"cubic sign");
/* C parity via maximal-order prime decomposition, including bad index at 5. */
b=bnfinit(P,1);alpha=Mod(x,P);ac=(alpha^3-13*alpha-24)/(alpha-2);ck(ac^2-ac+118==0,"C embedding");
ck(bnfcertify(b)&&b.cyc==[16]&&b.disc==-65199957264,"C class");
for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));D=idealprimedec(b,p);rr=List();for(j=1,#D,if(pr.f==2||nfmodpr(b,ac,nfmodprinit(b,D[j],'t))==k0,listput(rr,D[j].f/pr.f)));ck(#rr==1&&rr[1]==3==targets[3][i]%2 || (! (#rr==1&&rr[1]==3) && targets[3][i]%2==0),"parity");print("parity ",[p,ar,targets[3][i]%2,Vec(rr)])));
/* Exact S-unit index-form discovery. */
S=List();forprime(p=2,13,if(p==2||p==3||p==13,D=idealprimedec(b,p);for(i=1,#D,if(p!=13||nfmodpr(b,ac,nfmodprinit(b,D[i],'t))==4,listput(S,D[i])))));
S=Vec(S);su=bnfsunit(b,S);ck(#S==7&&su[5].cyc==[],"C S-class trivial");
D=idealprimedec(b,5);bg=nfbasistoalg(b,bnfisprincipal(b,idealmul(b,idealpow(b,S[1],6),idealmul(b,idealpow(b,D[2],-1),idealpow(b,D[4],-1))),1)[2]);
gam=bg*Mod(su[1][1],P)^2*b.fu[1]^2*b.fu[2]^(-4)*Mod(su[1][3],P)^(-6)*Mod(su[1][4],P)^(-3)*Mod(su[1][7],P)^(-2);
gam0=(-60-20*ac+(-47-7*ac)*alpha)/7800;
print("same unit normalization ",gam==gam0);
u=-60-20*a;v=47+7*a;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[430-290*a,144275*a-1461925,599816000-64568000*a],"beta cubic");
d=-138311*a-584687;u0=-1025*a-29465;Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);
ck(Et.c4/u0^4==E.c4&&Et.c6/u0^6==E.c6,"twist and scale");
/* S4 discrepancy norm kernel. */
G=concat(b.fu,concat([-1],su[1]));norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);
MN=matrix(5,#G);for(i=1,#G,for(m=0,31,d=prod(j=1,5,Mod(HK[j],K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,5,MN[j,i]=Mod(bittest(m,j-1),2));break)));
ck(matrank(MN)==5,"norm rank");Q=matker(MN);ck(matsize(Q)==[10,5],"norm kernel");
ck(lift(Q)==[0,1,0,0,0;1,0,0,0,0;0,1,0,0,0;0,0,0,0,0;0,0,1,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,1,0;0,0,0,0,1;0,0,0,0,1],"norm kernel basis");
H=vector(5,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));
ps=[5,13,19,23,29,31,37,41,7,53,59,67];rr=List();for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f&&!(p==13&&nfmodpr(b,ac,nfmodprinit(b,DD[j],'t))==4),F=nfmodprinit(b,DD[j],'t);r=vector(5,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);print("S4 ",[p,nfmodpr(b,ac,F),lift(r)]))));
ck(matrank(Mat(vector(#rr,i,rr[i]~))~)==5,"S4 rank");
/* All four labels, conductors and exact signed traces. */
for(s=0,1,ac0=if(s==0,1-a,a);Ec=ellinit([0,6-ac0,ac0,-29-3*ac0,-13+3*ac0],K);for(j=1,2,d=[1,-3][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);idx=2*s+j;NN=if(s==0,idealadd(K,idealhnf(K,16+a),idealhnf(K,-7+2*a)),N);ck(ellglobalred(T)[1]==NN&&avec(T)==targets[idx],"all label checks");print("label ",[s,j,ellglobalred(T)[1]])));
print("D471 REPLAY COMPLETE");
