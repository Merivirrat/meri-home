/* D299 genuine inverse, multiplicative local restriction.
 JohnCremona/bianchi-data newforms/newforms.299.1-100
 blob 8831e5615aed43a91c87bf3210d997181042e4ab lines17--22. */
ck(a,s)=if(!a,error(s));
targets=[[-2,1,-1,-4,-2,3,3,4,-1,6,-4,-2,1,-8,-2,-8,5,0,9,9,15,6,18,-1,16],[-2,1,-1,4,2,-3,-3,-4,1,6,4,2,1,-8,-2,8,-5,0,-9,-9,-15,-6,-18,1,-16],[0,0,1,-4,-4,4,4,-2,-2,-2,2,2,1,2,2,4,4,10,10,-14,-14,6,6,-6,-6],[0,0,1,4,4,-4,-4,2,2,-2,-2,-2,1,2,2,-4,-4,-10,-10,14,14,-6,-6,6,6],[1,-2,-1,-2,-4,3,3,-1,4,6,-2,-4,1,-2,-8,5,-8,9,0,15,9,18,6,16,-1],[1,-2,-1,2,4,-3,-3,1,-4,6,2,4,1,-2,-8,-5,8,-9,0,-15,-9,-18,-6,-16,1]];
K=bnfinit(y^2-y+75,1);a=Mod(y,K.pol);N=idealadd(K,idealhnf(K,22+2*a),idealhnf(K,-24+2*a));
ck(bnfcertify(K)&&K.cyc==[8]&&N==[46,22;0,2],"K and N");
E=ellinit([1+a,36+3*a,a,-187-15*a,465+a],K);
ck(E.c4==2997*a-1199&&E.c6==3070835-347220*a&&ellglobalred(E)[1]==N,"model");
pv=List();forprime(p=2,300,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..25];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[1],"25 signed traces");
for(i=1,2,p=[2,23][i];pr=idealprimedec(K,p)[1];lr=elllocalred(E,pr);El=ellchangecurve(E,lr[3]);vD=idealval(K,El.disc,pr);print("local mult ",[p,lr[1..2],vD,ellap(E,pr)]);ck(lr[1]==1&&vD==[4,1][i],"predicted minimal discr"));
ck(vecsort(vector(2,j,ellap(E,idealprimedec(K,3)[j])))==[-2,1]&&!issquare(Mod(-8,5)),"CN and genuine");
/* Residual sign and cubic over M. */
SK=idealfactor(K,N)[,1]~;uk=bnfsunit(K,SK);ck(uk[5].cyc==[4],"K S-class");
g0=uk[5].gen[1];gk=nfbasistoalg(K,bnfisprincipal(K,idealmul(K,idealpow(K,g0,4),SK[2]),1)[2]);ck(gk==-7*a-100,"K extra squareclass");
HK=[-1,2,23,gk];rr=List();r0=0;for(i=1,#pv,if(idealval(K,N,pv[i][5])==0&&targets[1][i]%2,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);v=vector(4,j,Mod(!issquare(nfmodpr(K,HK[j]/p^idealval(K,HK[j],pr),F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("sign ",[p,nfmodpr(K,a,F),lift(v)]);r0=r1)));
Q=Mat(vector(#rr,i,rr[i]~))~;ck(matrank(Q)==3&&lift(matker(Q))==[1;0;1;1],"sign kernel");
delta=161*a+2300;ck(delta==-23*gk,"sign delta");
RK=bnrinit(K,idealhnf(K,2),1,3);ck(RK.cyc==[3],"K cubic ray");ck(vector(2,i,bnrisprincipal(RK,idealprimedec(K,3)[i],0))==[[1]~,[2]~],"C3 excluded by even p3");
MP=y^4+23*y^2+207;M=bnfinit(MP,1);t=Mod((-4*y^3-23*y)/3,MP);am=(t^2-2300)/161;ck(am^2-am+75==0&&bnfcertify(M)&&M.cyc==[24,2]&&M.disc==32899568,"M class");
SS=idealprimedec(M,2);ck(#SS==1&&SS[1].f==2&&SS[1].e==2,"M dyadic");
RM=bnrinit(M,SS[1],1,3);ck(RM.cyc==[3,3],"M cubic ray");
cand=List();for(i=0,2,for(j=0,2,if(i||j,listput(cand,[i,j]))));cand=Vec(cand);
for(i=1,#pv,if(idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));DD=idealprimedec(M,p);rr=List();for(j=1,#DD,if(pr.f==2||nfmodpr(M,am,nfmodprinit(M,DD[j],'t))==k0,listput(rr,bnrisprincipal(RM,DD[j],0))));for(j=1,#rr,v=rr[j];cand=select(c->((c*v)%3!=0)==targets[1][i]%2,cand))));
ck(cand==[[1,0],[2,0]],"unique residual cubic kernel");
P=x^6-2*x^5+14*x^4-6*x^3+110*x^2-104*x+87;
CF=bnrclassfield(RM,[3,0;0,1],2);ff=nfsubfields(CF,6);ck(sum(i=1,#ff,polredabs(ff[i][1])==P)>0,"cubic classfield");
f=x^3-x^2+(7-a)*x+a+3;fb=x^3-x^2+(6+a)*x-a+4;
ck(polisirreducible(P)&&P==lift(f*fb)&&#nfroots(K,x^2-poldisc(f)/delta)==2,"relative cubic sign");
b=bnfinit(P,1);al=Mod(x,P);ac=(al^3-al^2+7*al+3)/(al-1);ck(ac^2-ac+75==0&&bnfcertify(b)&&b.cyc==[8]&&b.disc==-9836970832,"C class");
cnt=0;for(i=1,#pv,if(idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));DD=idealprimedec(b,p);rr=List();for(j=1,#DD,if(pr.f==2||nfmodpr(b,ac,nfmodprinit(b,DD[j],'t))==k0,listput(rr,DD[j].f/pr.f)));ck((#rr==1&&rr[1]==3)==targets[1][i]%2,"parity");cnt++));ck(cnt==23,"parity rows");
/* exact local restrictions and discovery */
S=concat(idealprimedec(b,2),idealprimedec(b,23));su=bnfsunit(b,S);ck(#S==4&&su[5].cyc==[4],"C S-class");
V=matrix(#S,#S,i,j,idealval(b,su[1][j],S[i]));print("S valuation ",V);ck(V==[1,0,0,0;0,1,0,0;0,0,2,1;0,0,0,1],"S valuations");
U=Mat(vector(#uk[1],i,bnfissunit(b,su,subst(uk[1][i],y,ac))));print("base unit ",U);ck(U==[-1,1;1,-1;0,0;2,0;1,0;0,1;0,2],"base scaling");
for(i=1,3,p=[2,3,23][i];DD=idealprimedec(b,p);for(j=1,#DD,F=nfmodprinit(b,DD[j],'t);print("C splitting ",[p,DD[j].e,DD[j].f,nfmodpr(b,ac,F),nfmodpr(b,al,F)])));
D3=idealprimedec(b,3);J=idealadd(b,idealhnf(b,3),idealhnf(b,ac));bg=nfbasistoalg(b,bnfisprincipal(b,idealmul(b,idealpow(b,D3[1],-5),idealmul(b,J,S[3])),1)[2]);
gam=bg*b.fu[1]^8*b.fu[2]^(-5)*Mod(su[1][1],P)^(-10)*Mod(su[1][4],P);gam0=(2029-79*ac+(-113+65*ac)*al)/2592;ck(gam==gam0,"Sunit hit");
gb=gam*2592;dc=53*ac-1050;uc=(4590-72*ac)/7;
vv(h,p)=vector(#idealprimedec(b,p),i,idealval(b,h,idealprimedec(b,p)[i]));
for(i=1,3,p=[2,3,23][i];print("gamma stages ",[p,vv(gam,p),vv(gb,p),vv(dc*gb/uc^2,p)]));
ck(vv(gam,2)==[-10,0]&&vv(dc*gb/uc^2,2)==[-4,3]&&vv(dc*gb/uc^2,3)==[-5,0,0]&&vv(dc*gb/uc^2,23)==[0,0],"local exact gamma");
u=1916-14*a;v=113-65*a;h=lift(polresultant(f,z-u*x-v*x^2,x));coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[-10197-927*a,40188015-2264787*a,1795806558+3933971037*a],"beta polynomial");
d=53*a-1050;u0=(4590-72*a)/7;E0=ellinit([0,A2,0,A4,A6],K);Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);ck(Et.c4/u0^4==E.c4&&Et.c6/u0^6==E.c6,"twist and scale");
Ht=[-1,2,a-3,a-12,a];hits=List();for(m=0,31,dd=prod(j=1,5,Ht[j]^bittest(m,j-1));T=ellinit([0,dd*A2,0,dd^2*A4,dd^3*A6],K);if(ellglobalred(T)[1]==N&&avec(T)==targets[1],listput(hits,[m,dd])));ck(Vec(hits)==[[29,53*a-1050]],"unique twist");print("twist search ",Vec(hits));
/* S4 norm kernel */
g0=su[5].gen[1];JJ=idealmul(b,idealpow(b,g0,4),S[3]);ck(bnfisprincipal(b,JJ,0)==[0]~,"extra S class");gg=nfbasistoalg(b,bnfisprincipal(b,JJ,1)[2]);G=concat(b.fu,concat([-1],concat(su[1],[gg])));
norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);MN=matrix(4,#G);for(i=1,#G,for(m=0,15,d=prod(j=1,4,HK[j]^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));break)));ck(matrank(MN)==4,"norm rank");Q=matker(MN);ck(lift(Q)==[0,1,1,0;1,0,0,0;0,1,0,0;0,0,1,0;0,0,1,0;0,0,0,1;0,0,0,1;0,0,0,0],"norm kernel");
H=vector(4,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));ps=[3,5,13,19];rr=List();r0=0;for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f,F=nfmodprinit(b,DD[j],'t);r=vector(#H,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[p,nfmodpr(b,ac,F),lift(r),r1]);r0=r1))));ck(r0==4,"S4 rank");
/* all genuine labels a,b,e,f (c,d are bc). */
for(s=0,1,aa=if(s==0,a,1-a);Ec=ellinit([1+aa,36+3*aa,aa,-187-15*aa,465+aa],K);for(j=1,2,d=[1,13][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);idx=4*s+j;ck(ellglobalred(T)[1]==N&&avec(T)==targets[idx],"all labels");print("label ",[s,d,idx,N])));
print("D299 REPLAY COMPLETE");
