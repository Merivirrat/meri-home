/* D68 exact inverse and dyadic local exponent restriction.
   JohnCremona/bianchi-data newforms/newforms.17.1-1000
   blob 74dd96c80961726a4a589112d578c7adc641b5d5 lines711--714. */
ck(a,s)=if(!a,error(s));
targets=[[-1,0,-3,-1,2,3,-6,4,4,1,-4,-4,-3,-7,-7,-1,3,13,-8,0,-12,-8,-8,-10,-7,7,-14,5,8,-18,6,8,-16,-7,-1,7,16,-24,-9,-20,-8,2,-16,4,22,-12,24,21,6,-6,-18,18,-15,-2,-32,9,-27,20,-16,7,-32,0,-6,-12,9,2,-13,-16,-30,-21,5,-4,-36,-6,5,5,28,-20,40,-14,-36,-15,-16,26,-40,-13,15,-12,22,16,33,21,28,-8,-32,-11,0,-24,-2,10],[-1,0,3,1,-2,-3,6,4,4,1,4,4,-3,7,7,-1,3,-13,8,0,12,-8,-8,-10,-7,-7,14,-5,-8,-18,6,-8,16,-7,-1,7,16,24,9,20,8,-2,16,-4,-22,12,-24,21,6,-6,-18,18,-15,2,32,9,-27,-20,16,-7,32,0,-6,-12,9,2,13,16,-30,-21,-5,4,-36,-6,5,5,-28,20,40,-14,36,15,-16,26,40,13,15,-12,22,16,-33,-21,-28,8,32,11,0,24,-2,10],[-1,-3,0,2,-1,-6,3,4,4,1,-4,-4,-3,-7,-7,3,-1,-8,13,-12,0,-8,-8,-7,-10,-14,7,8,5,6,-18,-16,8,-1,-7,16,7,-9,-24,-8,-20,-16,2,22,4,24,-12,6,21,-18,-6,-15,18,-32,-2,-27,9,-16,20,-32,7,-6,0,9,-12,2,-16,-13,-21,-30,-4,5,-6,-36,5,5,-20,28,-14,40,-15,-36,26,-16,-13,-40,-12,15,16,22,21,33,-8,28,-11,-32,-24,0,10,-2],[-1,3,0,-2,1,6,-3,4,4,1,4,4,-3,7,7,3,-1,8,-13,12,0,-8,-8,-7,-10,14,-7,-8,-5,6,-18,16,-8,-1,-7,16,7,9,24,8,20,16,-2,-22,-4,-24,12,6,21,-18,-6,-15,18,32,2,-27,9,16,-20,32,-7,-6,0,9,-12,2,16,13,-21,-30,4,-5,-6,-36,5,5,20,-28,-14,40,15,36,26,-16,13,40,-12,15,16,22,-21,-33,8,-28,11,32,24,0,10,-2]];
K=bnfinit(y^2+17,1);w=Mod(y,K.pol);N=idealhnf(K,-17+6*w);
ck(bnfcertify(K)&&K.cyc==[4]&&N==[901,748;0,1],"K and level");
E=ellinit([w,2+3*w,w,-4+2*w,-8+2*w],K);
ck(E.c4==-1767-312*w&&E.c6==-76059+12636*w,"invariants");
ck(ellglobalred(E)[1]==N,"conductor");
pv=List();forprime(p=2,1000,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,w,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..100];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
ck(avec(E)==targets[1],"100 signed traces");
ck(ellap(E,idealprimedec(K,2)[1])==-1,"ordinary at2");
for(i=1,2,pr=idealprimedec(K,3)[i];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p3 local ",[nfmodpr(K,w,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]);ck(lr[1]==0,"good p3"));
ck(ellap(E,idealprimedec(K,3)[2])==-3&&!issquare(Mod(-3,5)),"CN mod5");
ck(vecsort(vector(2,j,ellap(E,idealprimedec(K,7)[j])))==[-1,2],"genuine p7");
/* Residual sign and unique cyclic cubic over M. */
SK=concat(idealprimedec(K,2),idealfactor(K,N)[,1]~);uk=bnfsunit(K,SK);ck(uk[5].cyc==[2],"K S-class");
HK=[-1,2,w,w+6,1+w];
for(m=1,31,ck(#nfroots(K,x^2-prod(j=1,5,HK[j]^bittest(m,j-1)))==0,"K squareclass basis"));
rr=List();r0=0;for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0&&targets[1][i]%2,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);v=vector(5,j,Mod(!issquare(nfmodpr(K,HK[j]/p^idealval(K,HK[j],pr),F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("sign ",[p,nfmodpr(K,w,F),lift(v)]);r0=r1)));
Q=Mat(vector(#rr,i,rr[i]~))~;ck(matrank(Q)==4&&lift(matker(Q))==[1;1;1;1;0],"sign kernel");
delta=-2*w*(w+6);ck(delta==34-12*w,"sign delta");
M=bnfinit(y^4-68*y^2+3604,1);t=Mod(y,M.pol);wm=(34-t^2)/12;
ck(wm^2==-17&&bnfcertify(M)&&M.cyc==[24,2,2]&&M.disc==66659584,"sign M");
SS=idealprimedec(M,2);ck(#SS==1&&SS[1].f==1,"M dyadic");
RM=bnrinit(M,matid(4),1,3);ck(RM.cyc==[3],"unique unram cubic");
P=x^6-2*x^5+20*x^4-8*x^3+126*x^2+28*x+468;
CF=bnrclassfield(RM,0,2);ff=nfsubfields(CF,6);ck(sum(i=1,#ff,polredabs(ff[i][1])==P)>0,"cubic classfield extraction");
f=x^3-(w+1)*x^2+(1-w)*x-2*w-20;fbar=x^3+(w-1)*x^2+(w+1)*x+2*w-20;
ck(polisirreducible(P)&&P==lift(f*fbar)&&poldisc(f)==4*delta,"relative cubic");
b=bnfinit(P,1);alpha=Mod(x,P);wc=(alpha^3-alpha^2+alpha-20)/(alpha^2+alpha+2);
ck(wc^2==-17&&bnfcertify(b)&&b.cyc==[4]&&b.disc==-4532851712,"C class");
cnt=0;for(i=1,#pv,if(pv[i][3]!=2&&idealval(K,N,pv[i][5])==0,p=pv[i][3];pr=pv[i][5];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,w,F);k0=-1;for(k=0,p-1,if(ar==k,k0=k;break));DD=idealprimedec(b,p);rr=List();for(j=1,#DD,if(pr.f==2||nfmodpr(b,wc,nfmodprinit(b,DD[j],'t))==k0,listput(rr,DD[j].f/pr.f)));ck((#rr==1&&rr[1]==3)==targets[1][i]%2,"parity");cnt++));ck(cnt==97,"97 parity rows");
/* Explicit local exponent condition and S-unit discovery. */
S=List();for(i=1,3,p=[2,17,53][i];DD=idealprimedec(b,p);for(j=1,#DD,if(p!=53||nfmodpr(b,wc,nfmodprinit(b,DD[j],'t))==47,listput(S,DD[j]))));S=Vec(S);su=bnfsunit(b,S);ck(#S==6&&su[5].cyc==[2],"C S-class");
V=matrix(#S,#S,i,j,idealval(b,su[1][j],S[i]));print("S valuation matrix ",V);
ck(V==[2,1,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0;0,0,0,1,0,0;0,0,0,0,1,0;0,0,0,0,0,1],"S valuation basis");
U=Mat(vector(#uk[1],i,bnfissunit(b,su,subst(uk[1][i],y,wc))));print("K unit embedding ",U);
ck(U==[1,0,1;0,0,1;1,0,1;1,0,0;2,0,0;0,1,0;0,2,0;0,0,1;0,0,2],"base scaling basis");
p2=idealprimedec(K,2)[1];ck(vector(4,i,idealval(K,polcoeff(f,i-1),p2))==[2,1,1,0],"alpha Newton polygon");ck(idealval(K,poldisc(f),p2)==6,"alpha pair index");
ck(S[1].e==4&&S[2].e==2&&S[1].f==1&&S[2].f==1,"C dyadic relative degrees");
gam=Mod(su[1][2],P)^13*b.fu[1]^2*b.fu[2]^(-3)*Mod(su[1][6],P)^(-2);
gam0=(-1064+248*wc+(-224-104*wc)*alpha)/53;
ck(gam==gam0,"relative S-unit hit");gb=gam*53/8;dc=23+5*wc;uc=(46+10*wc)/3;
vv(h)=vector(2,i,idealval(b,h,S[i]));
print("dyadic gamma stages ",[vv(gam),vv(gb),vv(dc*gb),vv(dc*gb/uc^2)]);ck(vv(gam)==[13,13]&&vv(dc*gb/uc^2)==[-9,2],"local dyadic exact ratio");
u=60-10*w;v=28+13*w;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+w*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[1158+72*w,413348+57390*w,43784780+11154416*w],"beta cubic");
E0=ellinit([0,A2,0,A4,A6],K);St=idealfactor(K,ellglobalred(E0)[1])[,1]~;sut=bnfsunit(K,St);Ht=concat([-1],concat(sut[1],[1+w]));hits=List();for(m=0,63,dd=prod(j=1,6,Mod(Ht[j],K.pol)^bittest(m,j-1));T=ellinit([0,dd*A2,0,dd^2*A4,dd^3*A6],K);if(ellglobalred(T)[1]==N&&avec(T)==targets[1],listput(hits,[m,dd])));print("twist search ",Vec(hits));ck(Vec(hits)==[[41,23+5*w]],"twist search");
d=23+5*w;u0=(46+10*w)/3;Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);ck(Et.c4/u0^4==E.c4&&Et.c6/u0^6==E.c6,"twist scale");
/* S4 discrepancy norm kernel and exact rank5. */
g0=su[5].gen[1];JJ=idealmul(b,idealpow(b,g0,2),S[1]);ck(bnfisprincipal(b,JJ,0)==[0]~,"extra S-class generator");g2=nfbasistoalg(b,bnfisprincipal(b,JJ,1)[2]);
G=concat(b.fu,concat([-1],concat(su[1],[g2])));norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);
MN=matrix(5,#G);for(i=1,#G,for(m=0,31,d=prod(j=1,5,HK[j]^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,5,MN[j,i]=Mod(bittest(m,j-1),2));break)));ck(matrank(MN)==5,"norm rank");Q=matker(MN);
ck(lift(Q)==[0,1,1,0,1;1,0,0,0,0;0,1,0,0,0;0,0,1,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,1,0;0,0,0,0,1;0,0,0,0,1;0,0,0,0,0],"norm kernel basis");
H=vector(5,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));
ps=[7,11,13,23];rr=List();r0=0;for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f,F=nfmodprinit(b,DD[j],'t);r=vector(#H,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[p,nfmodpr(b,wc,F),lift(r),r1]);r0=r1))));ck(r0==5,"S4 rank");
/* All labels */
for(s=-1,1,if(s!=0,Ec=ellinit([s*w,2+3*s*w,s*w,-4+2*s*w,-8+2*s*w],K);for(j=1,2,d=[1,-1][j];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);idx=if(s==1,j,j+2);NN=idealhnf(K,-17+6*s*w);ck(ellglobalred(T)[1]==NN&&avec(T)==targets[idx],"all labels");print("label ",[s,d,idx,NN]))));
print("D68 REPLAY COMPLETE");
