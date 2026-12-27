/* D111 exact inverse and double local exponent pruning.
 JohnCremona/bianchi-data newforms/newforms.111.1-1000
 blob 528b37d988d4994209d994e4f9d3667197de88cf lines223--226. */
ck(a,s)=if(!a,error(s));
targets=[[-2,-1,2,2,-2,3,0,-1,1,-5,-1,10,2,-2,4,-10,3,-3,6,0,10,-13,-13,16,-13],[2,1,2,-2,2,3,0,1,-1,5,1,-10,-2,-2,-4,10,3,-3,6,0,-10,13,13,-16,-13],[-1,-2,2,-2,2,0,3,1,-1,-1,-5,2,10,-2,-10,4,-3,3,0,6,-13,10,16,-13,-13],[1,2,2,2,-2,0,3,-1,1,1,5,-2,-10,-2,10,-4,-3,3,0,6,13,-10,-16,13,-13]];
K=bnfinit(y^2-y+28,1);a=Mod(y,K.pol);N=idealadd(K,idealhnf(K,13+4*a),idealhnf(K,-33+7*a));
ck(bnfcertify(K)&&K.cyc==[8]&&N==[223,59;0,1],"K and level");
E=ellinit([a,6-4*a,1+a,9-3*a,-34-21*a],K);
ck(E.c4==441*a-6044&&E.c6==-62073*a-193868&&ellglobalred(E)[1]==N,"model");
pv=List();forprime(p=2,300,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..25];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[1],"25 signed traces");
print("prime table ",vector(#pv,j,[pv[j][1..4],targets[1][j]]));
for(i=1,2,pr=idealprimedec(K,2)[i];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p2 local ",[nfmodpr(K,a,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]));ck(ellap(E,idealprimedec(K,2)[1])==-1&&ellap(E,idealprimedec(K,2)[2])==-2&&!issquare(Mod(-7,5)),"CN and genuine");
/* residual S3 */
SK=concat(idealprimedec(K,2),idealfactor(K,N)[,1]~);uk=bnfsunit(K,SK);ck(uk[5].cyc==[],"K S-class");
HK=concat([-1],uk[1]);ck(HK==[-1,-3*y-1,2,-y-59],"K S-unit basis");
rr=List();r0=0;for(i=1,#pv,if(pv[i][3]!=2&&targets[1][i]%2,pr=pv[i][5];p=pv[i][3];F=nfmodprinit(K,pr,'t);v=vector(4,j,Mod(!issquare(nfmodpr(K,HK[j],F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("sign ",[p,nfmodpr(K,a,F),lift(v)]);r0=r1)));
Q=Mat(vector(#rr,i,rr[i]~))~;ck(matrank(Q)==3&&lift(matker(Q))==[1;1;0;1],"sign kernel");
delta=25-181*a;ck(delta==-(-3*a-1)*(-a-59),"sign delta");
MP=y^4-y^3+74*y^2+199*y+973;M=bnfinit(MP,1);t=Mod((-3*y^3+97*y^2-1143*y+3237)/205,MP);am=(25-t^2)/181;ck(am^2-am+28==0,"M embedding");ck(bnfcertify(M)&&M.cyc==[8]&&M.disc==10990332,"M class");
SS=idealprimedec(M,2);ck(vector(#SS,i,[SS[i].e,SS[i].f])==[[2,1],[1,2]],"M dyadic");
RM=bnrinit(M,SS[2],1,3);ck(RM.cyc==[3],"unique cubic ray");
P=x^6-2*x^5+10*x^4-12*x^3+51*x^2-180*x+252;
CF=bnrclassfield(RM,0,2);ff=nfsubfields(CF,6);ck(sum(i=1,#ff,polredabs(ff[i][1])==P)>0,"cubic classfield");
f=x^3-x^2+(5-a)*x+3*a-3;fb=x^3-x^2+(4+a)*x-3*a;
ck(polisirreducible(P)&&P==lift(f*fb)&&#nfroots(K,x^2-poldisc(f)/delta)==2,"cubic sign");
b=bnfinit(P,1);al=Mod(x,P);ac=(al^3-al^2+5*al-3)/(al-3);
ck(ac^2-ac+28==0&&bnfcertify(b)&&b.disc==-4879707408&&b.cyc==[8],"C class");
cnt=0;for(i=1,#pv,if(pv[i][3]!=2,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));DD=idealprimedec(b,p);rr=List();for(j=1,#DD,if(pr.f==2||nfmodpr(b,ac,nfmodprinit(b,DD[j],'t))==k0,listput(rr,DD[j].f/pr.f)));ck((#rr==1&&rr[1]==3)==targets[1][i]%2,"parity");cnt++));ck(cnt==23,"23 parity rows");
/* Exact local valuation data at 2 and index prime 3. */
pp=idealprimedec(K,2);print("ordinary alpha NP ",vector(4,i,idealval(K,polcoeff(f,i-1),pp[1])));ck(vector(4,i,idealval(K,polcoeff(f,i-1),pp[1]))==[2,4,0,0],"ordinary alpha NP");
print("SS alpha shifted NP ",vector(4,i,idealval(K,polcoeff(subst(f,x,x+1),i-1),pp[2])));ck(vector(4,i,idealval(K,polcoeff(subst(f,x,x+1),i-1),pp[2]))==[1,1,1,0],"SS shifted NP");
ck(idealval(K,poldisc(f),pp[1])==6&&idealval(K,poldisc(f),pp[2])==2,"dyadic discr");
D3=idealprimedec(b,3);
for(i=1,#D3,F=nfmodprinit(b,D3[i],'t);print("C at 3 ",[D3[i].e,D3[i].f,nfmodpr(b,al,F)]));
ck(D3[1].f==1&&D3[2].f==2&&idealval(K,poldisc(f),idealprimedec(K,3)[1])==6,"odd index");
S=List();for(i=1,2,p=[2,223][i];DD=idealprimedec(b,p);for(j=1,#DD,if(p==2||nfmodpr(b,ac,nfmodprinit(b,DD[j],'t))==164,listput(S,DD[j]))));S=Vec(S);su=bnfsunit(b,S);ck(#S==5&&su[5].cyc==[],"C S-class");
V=matrix(#S,#S,i,j,idealval(b,su[1][j],S[i]));print("S valuation matrix ",V);ck(V==[8,1,1,4,4;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1],"S valuations");
U=Mat(vector(#uk[1],i,bnfissunit(b,su,subst(uk[1][i],y,ac))));print("base scaling ",U);ck(U==[-3,0,-4;-1,0,-2;1,0,0;-3,0,-3;16,2,8;8,1,4;0,0,1;0,0,2],"base scaling");
bg=nfbasistoalg(b,bnfisprincipal(b,idealmul(b,idealpow(b,D3[1],-3),idealpow(b,S[1],4)),1)[2]);
gam=bg*Mod(su[1][2],P)^(-2)*b.fu[1]*b.fu[2]*Mod(su[1][5],P)^(-2);
gam0=(-156-42*ac+(61+25*ac)*al)/8028;ck(gam==gam0,"S-unit hit");
gb=gam*8028;dc=142*ac-1830;uc=(1686-318*ac)/5;
vv(h,p)=vector(#idealprimedec(b,p),i,idealval(b,h,idealprimedec(b,p)[i]));
print("gamma2 stages ",[vv(gam,2),vv(gb,2),vv(dc*gb/uc^2,2)]);ck(vv(gam,2)==[-6,-2,0]&&vv(dc*gb/uc^2,2)==[-3,-4,-1],"dyadic exact valuations");
print("gamma3 stages ",[vv(gam,3),vv(gb,3),vv(dc*gb/uc^2,3)]);ck(vv(gam,3)==[-3,0]&&vv(dc*gb/uc^2,3)==[-3,0],"odd exact valuation");
u=-95-17*a;v=-61-25*a;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[-1854-36*a,-299160-23112*a,1157554746+80835246*a],"beta cubic");
d=142*a-1830;u0=(1686-318*a)/5;E0=ellinit([0,A2,0,A4,A6],K);Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);ck(Et.c4/u0^4==E.c4&&Et.c6/u0^6==E.c6,"twist and scale");
St=idealfactor(K,ellglobalred(E0)[1])[,1]~;sut=bnfsunit(K,St);Ht=concat([-1],sut[1]);hits=List();for(m=0,31,d=prod(j=1,5,Mod(Ht[j],K.pol)^bittest(m,j-1));T=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);if(ellglobalred(T)[1]==N&&avec(T)==targets[1],listput(hits,[m,d])));ck(Vec(hits)==[[15,142*a-1830]],"unique twist");print("twist search ",Vec(hits));
/* S4 discrepancy */
G=concat(b.fu,concat([-1],su[1]));norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);MN=matrix(4,#G);for(i=1,#G,for(m=0,15,d=prod(j=1,4,Mod(HK[j],K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));break)));ck(matrank(MN)==4,"norm rank");Q=matker(MN);ck(lift(Q)==[1,0,0,0;0,1,0,0;0,0,1,1;0,0,0,0;0,0,1,0;0,0,1,0;0,0,0,1;0,0,0,1],"norm kernel");
H=vector(4,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));ps=[3,5,7,29];rr=List();r0=0;for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f,F=nfmodprinit(b,DD[j],'t);r=vector(#H,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[p,nfmodpr(b,ac,F),lift(r),r1]);r0=r1))));ck(r0==4,"S4 rank");
for(s=0,1,aa=if(s==0,a,1-a);Ec=ellinit([aa,6-4*aa,1+aa,9-3*aa,-34-21*aa],K);for(j=1,2,d=[1,-3][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);idx=2*s+j;NN=if(s==0,N,[223,163;0,1]);ck(ellglobalred(T)[1]==NN&&avec(T)==targets[idx],"all labels");print("label ",[s,d,idx,NN])));
print("D111 REPLAY COMPLETE");
