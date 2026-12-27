/* D183 level61.1-a genuine inverse; split-dyadic placement pruning.
 newforms.183.1-100 blob 8dc1233924182a35514c085d99fd8fa619f8307f lines43--52. */
ck(a,s)=if(!a,error(s));
targets=[[-2,-1,2,-2,-1,0,0,-1,4,0,3,-7,4,-1,1,8,-4,-5,-4,14,4,-1,-7,10,-2,-11,-14,-4,-3,-3,14,10,0,6,16,-20,15,3,3,3,-4,13,-25,22,-7,11,-4,-14,-21,-21,11,-2,18,24,-2,-13,-20,-20,16,-19,32,-4,-11,2,-4,-11,24,-36,11,11,-14,-7,31,-16,37,38,-8,38,-19,-28,36,-15,-11,-28,-2,34,17,-8,14,31,46,-28,0,-36,-11,-22,14,10,-28,40],[-1,-2,2,-1,-2,0,0,4,-1,3,0,4,-7,-1,8,1,-4,-4,-5,4,14,-1,10,-7,-11,-2,-4,-14,-3,-3,10,14,6,0,-20,16,3,15,3,3,13,-4,22,-25,11,-7,-14,-4,-21,-21,-2,11,24,18,-13,-2,-20,-20,-19,16,-4,32,2,-11,-11,-4,-36,24,11,11,-7,-14,-16,31,38,37,38,-8,-28,-19,-15,36,-28,-11,34,-2,-8,17,31,14,-28,46,-36,0,-22,-11,10,14,40,-28],[-1,-1,-2,-5,-5,1,1,4,4,-4,-4,-9,-9,-1,-6,-6,-13,6,6,9,9,-1,-8,-8,-11,-11,-4,-4,-14,-14,0,0,4,4,-17,-17,6,6,18,18,10,10,3,3,6,6,21,21,9,9,-14,-14,-3,-3,-12,-12,14,14,0,0,6,6,-15,-15,12,12,14,14,-14,-14,5,5,-14,-14,16,16,4,4,0,0,-4,-4,11,11,-12,-12,28,28,-20,-20,-28,-28,38,38,32,32,-6,-6,-35,-35],[-1,1,-1,-4,-2,-6,6,7,-4,0,6,-2,5,-1,2,10,-4,5,-14,1,-4,-1,-8,-7,-2,-11,5,-14,-18,-3,7,2,-12,15,-2,16,12,6,-12,-12,4,11,-8,-16,2,20,16,-13,9,-3,19,8,12,-18,-1,4,7,-20,32,-11,5,23,8,-11,13,-10,9,3,2,20,35,10,29,10,-34,16,14,-35,-28,26,-6,-6,-28,7,16,7,34,-4,-14,23,29,34,15,-33,-28,-47,-41,20,7,-10],[-1,1,-1,2,4,6,-6,4,-7,6,0,-5,2,-1,-10,-2,-4,14,-5,4,-1,-1,7,8,-11,-2,14,-5,-3,-18,-2,-7,15,-12,16,-2,6,12,-12,-12,-11,-4,16,8,20,2,13,-16,-3,9,-8,-19,-18,12,-4,1,-20,7,11,-32,23,5,11,-8,10,-13,3,9,20,2,-10,-35,-10,-29,-16,34,35,-14,26,-28,-6,-6,-7,28,7,16,4,-34,-23,14,-34,-29,-33,15,47,28,-20,41,10,-7],[1,-1,-1,-2,-4,6,-6,-4,7,6,0,5,-2,-1,10,2,-4,-14,5,-4,1,-1,-7,-8,-11,-2,-14,5,-3,-18,2,7,15,-12,16,-2,6,12,-12,-12,11,4,-16,-8,20,2,-13,16,-3,9,8,19,-18,12,4,-1,-20,7,-11,32,23,5,-11,8,-10,13,3,9,20,2,10,35,10,29,16,-34,-35,14,26,-28,-6,-6,7,-28,7,16,-4,34,23,-14,34,29,-33,15,-47,-28,20,-41,-10,7],[1,-1,-1,4,2,-6,6,-7,4,0,6,2,-5,-1,-2,-10,-4,-5,14,-1,4,-1,8,7,-2,-11,-5,14,-18,-3,-7,-2,-12,15,-2,16,12,6,-12,-12,-4,-11,8,16,2,20,-16,13,9,-3,-19,-8,12,-18,1,-4,7,-20,-32,11,5,23,-8,11,-13,10,9,3,2,20,-35,-10,-29,-10,34,-16,-14,35,-28,26,-6,-6,28,-7,16,7,-34,4,14,-23,-29,-34,15,-33,28,47,41,-20,-7,10],[1,1,-2,5,5,1,1,-4,-4,-4,-4,9,9,-1,6,6,-13,-6,-6,-9,-9,-1,8,8,-11,-11,4,4,-14,-14,0,0,4,4,-17,-17,6,6,18,18,-10,-10,-3,-3,6,6,-21,-21,9,9,14,14,-3,-3,12,12,14,14,0,0,6,6,15,15,-12,-12,14,14,-14,-14,-5,-5,14,14,-16,-16,-4,-4,0,0,-4,-4,-11,-11,-12,-12,-28,-28,20,20,28,28,38,38,-32,-32,6,6,35,35],[1,2,2,1,2,0,0,-4,1,3,0,-4,7,-1,-8,-1,-4,4,5,-4,-14,-1,-10,7,-11,-2,4,14,-3,-3,-10,-14,6,0,-20,16,3,15,3,3,-13,4,-22,25,11,-7,14,4,-21,-21,2,-11,24,18,13,2,-20,-20,19,-16,-4,32,-2,11,11,4,-36,24,11,11,7,14,16,-31,-38,-37,-38,8,-28,-19,-15,36,28,11,34,-2,8,-17,-31,-14,28,-46,-36,0,22,11,-10,-14,-40,28],[2,1,2,2,1,0,0,1,-4,0,3,7,-4,-1,-1,-8,-4,5,4,-14,-4,-1,7,-10,-2,-11,14,4,-3,-3,-14,-10,0,6,16,-20,15,3,3,3,4,-13,25,-22,-7,11,4,14,-21,-21,-11,2,18,24,2,13,-20,-20,-16,19,32,-4,11,-2,4,11,24,-36,11,11,14,7,-31,16,-37,-38,8,-38,-19,-28,36,-15,11,28,-2,34,-17,8,-14,-31,-46,28,0,-36,11,22,-14,-10,28,-40]];
K=bnfinit(y^2-y+46,1);a=Mod(y,K.pol);N=idealadd(K,idealhnf(K,-1+2*a),idealhnf(K,a-31));ck(bnfcertify(K)&&K.cyc==[8]&&N==[61,30;0,1],"K/N");
E=ellinit([0,1-a,1+a,-16-a,-4],K);ck(E.c4==48+32*a&&E.c6==1144+1080*a&&ellglobalred(E)[1]==N,"model");
pv=List();forprime(p=2,1000,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..100];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[1],"100 signed traces");
for(i=1,2,pr=idealprimedec(K,2)[i];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p2 ",[nfmodpr(K,a,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]));
ck(ellap(E,idealprimedec(K,2)[1])==-1&&ellap(E,idealprimedec(K,2)[2])==-2&&ellap(E,idealprimedec(K,3)[1])==2&&!issquare(Mod(-8,5)),"CN and genuine");
pr=idealprimedec(K,61)[1];lr=elllocalred(E,pr);El=ellchangecurve(E,lr[3]);ck(lr[1]==1&&idealval(K,El.disc,pr)==3,"predicted discr61");
/* S3 residual */
SK=concat(idealprimedec(K,2),idealfactor(K,N)[,1]~);uk=bnfsunit(K,SK);ck(uk[5].cyc==[],"K S-class");HK=concat([-1],uk[1]);ck(HK==[-1,y-15,2,y-31],"S-unit basis");
rr=List();r0=0;for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0&&targets[1][i]%2,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);v=vector(4,j,Mod(!issquare(nfmodpr(K,HK[j],F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("sign ",[p,nfmodpr(K,a,F),lift(v)]);r0=r1)));
ck(lift(matker(Mat(vector(#rr,i,rr[i]~))~))==[1;0;0;1],"sign");
delta=31-a;MP=y^4-y^3+8*y^2+19*y+361;M=bnfinit(MP,1);t=Mod((-y^3+y^2+11*y)/19-1,MP);am=31-t^2;
ck(am^2-am+46==0&&bnfcertify(M)&&M.cyc==[8]&&M.disc==2042829,"M class/embedding");
SS=idealprimedec(M,2);ck(vector(#SS,i,[SS[i].e,SS[i].f])==[[1,1],[1,1],[1,2]],"M dyadic");RM=bnrinit(M,SS[3],1,3);ck(RM.cyc==[3],"unique cubic ray");
P=x^6-2*x^5+4*x^4-14*x^3+59*x^2-108*x+76;CF=bnrclassfield(RM,0,2);ff=nfsubfields(CF,6);ck(sum(i=1,#ff,polredabs(ff[i][1])==P)>0,"cubic extraction");
f=x^3-x^2+(a+1)*x-a-5;fb=x^3-x^2+(2-a)*x+a-6;
ck(polisirreducible(P)&&P==lift(f*fb)&&poldisc(f)==16*delta,"f sign");
b=bnfinit(P,1);al=Mod(x,P);ac=(-al^3+al^2-al+5)/(al-1);ck(ac^2-ac+46==0&&bnfcertify(b)&&b.cyc==[8]&&b.disc==-1495350828,"C class");
cnt=0;for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));DD=idealprimedec(b,p);rr=List();for(j=1,#DD,if(pr.f==2||nfmodpr(b,ac,nfmodprinit(b,DD[j],'t))==k0,listput(rr,DD[j].f/pr.f)));ck((#rr==1&&rr[1]==3)==targets[1][i]%2,"parity");cnt++));ck(cnt==97,"97 parity");
/* split dyadic placement and multiplicative pruning */
S=concat(idealprimedec(b,2),idealprimedec(b,61));su=bnfsunit(b,S);ck(#S==6&&su[5].cyc==[],"C S-class");
V=matrix(6,6,i,j,idealval(b,su[1][j],S[i]));print("S valuation ",V);ck(V==[8,7,7,1,4,4;0,1,0,0,0,0;0,0,1,0,0,0;0,0,0,1,0,0;0,0,0,0,1,0;0,0,0,0,0,1],"S valuation matrix");
U=Mat(vector(#uk[1],i,bnfissunit(b,su,subst(uk[1][i],y,ac))));print("K scaling ",U);ck(U==[-3,1,-2;-6,0,-4;1,0,1;-13,-2,-8;8,1,4;8,1,4;0,3,0;0,0,1;0,0,2],"K scaling");
for(i=1,2,p=[2,61][i];DD=idealprimedec(b,p);for(j=1,#DD,F=nfmodprinit(b,DD[j],'t);print("C splitting ",[p,DD[j].e,DD[j].f,nfmodpr(b,ac,F),nfmodpr(b,al,F)])));
gam=Mod(su[1][1],P)*Mod(su[1][3],P)^(-4)*Mod(su[1][4],P)^32*Mod(su[1][6],P)^(-2)*b.fu[1]^15*b.fu[2]^10;
gam0=(-7132+478*ac+(7306+211*ac)*al)/976;ck(gam==gam0,"S-unit exact hit");gb=gam*976;dc=ac-31;uc=16*(ac+30);vv(h,p)=vector(#idealprimedec(b,p),i,idealval(b,h,idealprimedec(b,p)[i]));
print("gamma2 ",[vv(gam,2),vv(gb,2),vv(dc*gb/uc^2,2)]);print("gamma61 ",[vv(gam,61),vv(gb,61),vv(dc*gb/uc^2,61)]);ck(vv(gam,2)==[4,0,-4,32]&&vv(dc*gb/uc^2,2)==[4,0,-4,-4]&&vv(dc*gb/uc^2,61)==[1,0],"local gamma");
u=174+689*a;v=-7306-211*a;h=lift(polresultant(f,z-u*x-v*x^2,x));coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[11932-15934*a,-3577369400-65319044*a,-17452713239344+5324668835928*a],"beta cubic");
d=a-31;u0=16*(a+30);E0=ellinit([0,A2,0,A4,A6],K);Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);ck(Et.c4/u0^4==E.c4&&Et.c6/u0^6==E.c6,"twist scale");
/* Track an actual 2-division root through twist, global translation and local minimal chart. */
tr=(d*A2/u0^2-E.b2/4)/3;ck(tr==2+7*a/8,"root translation");
xs=(ac-31)*((174+689*ac)*al+(-7306-211*ac)*al^2)/(16*(ac+30))^2+subst(lift(tr),y,ac);
ck(xs^3+subst(lift(E.b2/4),y,ac)*xs^2+subst(lift(E.b4/2),y,ac)*xs+subst(lift(E.b6/4),y,ac)==0,"root on small model");
lc=elllocalred(E,idealprimedec(K,2)[1])[3];xm=(xs-subst(lift(lc[2]),y,ac))/subst(lift(lc[1]),y,ac)^2;
ck(vector(3,i,idealval(b,xm,S[i]))==[-2,0,0],"ordinary P1 placement");print("ordinary minimal root valuations ",vector(3,i,idealval(b,xm,S[i])));
hits=List();for(m=0,15,d=prod(j=1,4,Mod(HK[j],K.pol)^bittest(m,j-1));T=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);if(ellglobalred(T)[1]==N&&avec(T)==targets[1],listput(hits,[m,d])));ck(Vec(hits)==[[8,a-31]],"unique twist");
/* norm square kernel */
G=concat(b.fu,concat([-1],su[1]));norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);MN=matrix(4,#G);for(i=1,#G,for(m=0,15,d=prod(j=1,4,Mod(HK[j],K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));break)));ck(matrank(MN)==4,"norm rank");Q=matker(MN);ck(lift(Q)==[1,1,0,0,1;1,0,0,0,0;0,1,0,0,0;0,0,1,1,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,0;0,0,0,0,1;0,0,0,0,1],"norm kernel");
H=vector(5,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));ps=[3,7,11,13];rr=List();r0=0;for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f,F=nfmodprinit(b,DD[j],'t);r=vector(#H,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[p,nfmodpr(b,ac,F),lift(r),r1]);r0=r1))));ck(r0==5,"S4 rank");
/* 61.1-a,j,b,i */
for(s=0,1,aa=if(s==0,a,1-a);Ec=ellinit([0,1-aa,1+aa,-16-aa,-4],K);for(j=1,2,d=[1,-3][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);idx=if(s==0,[1,10][j],[2,9][j]);ck(ellglobalred(T)[1]==N&&avec(T)==targets[idx],"all labels");print("label ",[s,d,idx])));
print("D183a REPLAY COMPLETE");
