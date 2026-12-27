\\ Exact D260 Bianchi inverse certificate, PARI/GP 2.17.2.
\\ Source JohnCremona/bianchi-data newforms/newforms.65.1-100 blob 2ddc43ea49b318e629c11f26f8681f275a0fb709 lines 53--60.
ck(a,s)=if(!a,error(s));
targets=[[-1,-1,1,2,-5,-1,0,-6,-6,-3,9,6,-6,3,-3,-3,-3,-6,6,-1,8,4,3,-15,8,4],[-1,-1,1,2,1,5,0,6,6,-9,3,-6,6,3,-3,-3,-3,-6,6,-1,-4,-8,-15,3,-4,-8],[-1,1,-1,2,-1,-5,0,-6,-6,9,-3,-6,6,-3,3,-3,-3,6,-6,-1,4,8,-15,3,4,8],[-1,1,-1,2,5,1,0,6,6,3,-9,6,-6,-3,3,-3,-3,6,-6,-1,-8,-4,3,-15,-8,-4],[1,-1,1,-2,-1,-5,0,-6,-6,-9,3,-6,6,-3,3,3,3,-6,6,-1,4,8,-15,3,4,8],[1,-1,1,-2,5,1,0,6,6,-3,9,6,-6,-3,3,3,3,-6,6,-1,-8,-4,3,-15,-8,-4],[1,1,-1,-2,-5,-1,0,-6,-6,3,-9,6,-6,3,-3,3,3,6,-6,-1,8,4,3,-15,8,4],[1,1,-1,-2,1,5,0,6,6,9,-3,-6,6,3,-3,3,3,6,-6,-1,-4,-8,-15,3,-4,-8]];
K=bnfinit(y^2+65,1); w=Mod(y,y^2+65);
ck(bnfcertify(K),"K class certification");
E=ellinit([1,-3-2*w,1,40-12*w,129-9*w],K);
ck(E.c4==752*w-5983 && E.c6==-36424*w-728977,"invariants");
ck(ellglobalred(E)[1]==[7,0;0,7],"conductor");
pv=List();forprime(p=2,100,dd=idealprimedec(K,p);for(j=1,#dd,listput(pv,[p^dd[j].f,p,j,dd[j]])));
pv=vecsort(Vec(pv))[1..26];
avec(E)=vector(#pv,j,ellap(E,pv[j][4]));
ck(avec(E)==targets[1],"a trace");
print("trace table ",vector(#pv,i,[pv[i][1..3],targets[1][i]]));
\\ p=3 nonminimal chart: elllocalred computes local minimal change of variables.
for(j=1,2,pr=idealprimedec(K,3)[j];lr=elllocalred(E,pr);F=nfmodprinit(K,pr,'t);El=ellchangecurve(E,lr[3]);print("p3 local ",[nfmodpr(K,w,F),lr[1],lr[3],vector(5,k,nfmodpr(K,El[k],F)),ellap(E,pr)]);ck(lr[1]==0,"good p3"));
\\ Explicit modularity and genuine witness.
pr=idealprimedec(K,11)[2];ck(ellap(E,pr)==-1 && !issquare(Mod(1-44,5)),"CN mod5");
print("p11 traces ",vector(2,j,ellap(E,idealprimedec(K,11)[j])));
print("p23 traces ",vector(2,j,ellap(E,idealprimedec(K,23)[j])));
\\ Class group/2-torsion residual arithmetic.
SK=concat(idealprimedec(K,2),idealprimedec(K,7));uk=bnfsunit(K,SK);
ck(K.cyc==[4,2] && uk[5].cyc==[4],"K class groups");
HK=[-1,2,7,4-w];
for(m=1,15,ck(#nfroots(K,x^2-prod(j=1,4,HK[j]^bittest(m,j-1)))==0,"K squareclass independence"));
for(i=1,#HK,for(j=1,matsize(idealfactor(K,HK[i]))[1],pr=idealfactor(K,HK[i])[j,1];if(pr.p!=2&&pr.p!=7,ck(idealval(K,HK[i],pr)%2==0,"K support"))));
rr=List();for(i=1,#pv,if(pv[i][2]!=2&&pv[i][2]!=7&&targets[1][i]%2,p=pv[i][2];pr=pv[i][4];F=nfmodprinit(K,pr,'t);v=vector(4,k,Mod(!issquare(nfmodpr(K,HK[k]/p^idealval(K,HK[k],pr),F)),2));listput(rr,v);print("sign row ",[p,nfmodpr(K,w,F),lift(v)])));
Q=Mat(vector(#rr,i,rr[i]~))~;
ck(matrank(Q)==3 && lift(matker(Q))==[1;0;1;1],"sign kernel");
RK=bnrinit(K,idealhnf(K,7),1);ck(RK.cyc==[48,2,2],"K ray");
ck(lift(Mod(bnrisprincipal(RK,idealprimedec(K,5)[1],0)[1],3))!=0 && targets[1][4]%2==0,"exclude C3");
delta=-7*(4-w);
M=bnfinit(x^4+56*x^2+3969,1); t=Mod(x,M.pol); wm=(t^2+28)/7;
ck(bnfcertify(M) && M.disc==52998400 && M.cyc==[24,2,2],"M class");
SM=concat(idealprimedec(M,2),idealprimedec(M,7));
ck(vector(#SM,i,[SM[i].p,SM[i].e,SM[i].f])==[[2,4,1],[7,2,2]],"M S");
RM=bnrinit(M,idealmul(M,SM[1],SM[2]),1,3);ck(RM.cyc==[3,3],"M cubic ray");
c5=lift(Mod(bnrisprincipal(RM,idealprimedec(M,5)[1],0),3));ck(c5==[0,1]~,"M p5");
c3=vector(4,j,lift(Mod(bnrisprincipal(RM,idealprimedec(M,3)[j],0),3)));print("M ray rows p5 ",c5," p3 ",c3);
ck(setsearch(Set(c3),[1,0]~)>0 && setsearch(Set(c3),[2,2]~)>0,"M p3");
\\ Candidate cubic and exact S-unit index-form construction.
f=x^3-w*x^2+(w-20)*x+53;
ck(poldisc(f)==delta*((206+2*w)/9)^2,"cubic sign");
P=x^6+25*x^4-24*x^3+465*x^2-2120*x+2809;
ck(polisirreducible(P) && P==lift(f*(x^3+w*x^2+(-w-20)*x+53)),"absolute cubic");
b=bnfinit(P,1);alpha=Mod(x,P);wc=(alpha^3-20*alpha+53)/(alpha^2-alpha);
ck(wc^2==-65,"w in C");
S=concat(idealprimedec(b,2),idealprimedec(b,7));su=bnfsunit(b,S);
ck(bnfcertify(b)&&b.disc==-13779584000&&b.cyc==[4,2,2]&&su[5].cyc==[4],"C class");
D=idealprimedec(b,593);J=idealadd(b,idealhnf(b,3),idealhnf(b,2+wc));
bg=nfbasistoalg(b,bnfisprincipal(b,idealmul(b,idealmul(b,idealpow(b,D[1],-1),idealpow(b,J,2)),S[2]),1)[2]);
gam=bg*b.fu[1]*b.fu[2]*Mod(su[1][2],P)^(-7)*Mod(su[1][3],P)^(-2);
gamma0=(-18817+1219*wc+(-943-509*wc)*alpha)/66416;
\\ Unit normalizations can vary by version. The exact gamma0 is portable.
print("S-unit construction replay same unit normalization: ",gam==gamma0);
u=14268+276*w;v=943+509*w;
h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+w*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[343*w-24655,-69403462*w-3760431524,2414364772006*w+127785806443598],"beta polynomial");
d=1186*(w-4);Et=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);u0=4*593*(4-w)/3;
ck(Et.c4/u0^4==E.c4 && Et.c6/u0^6==E.c6,"same twist/scale");
\\ S4 discrepancy norm kernel. Extra squareclass from S-class 2-torsion.
g0=su[5].gen[1];g4=nfbasistoalg(b,bnfisprincipal(b,idealpow(b,g0,4),1)[2]);
G=concat(b.fu,concat([-1],concat(su[1],[g4])));
norms=vector(#G,i,polresultant(f,lift(G[i]),x));print("norms ",norms);
N=matrix(4,#G);for(i=1,#G,for(m=0,15,d=prod(j=1,4,HK[j]^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,N[j,i]=Mod(bittest(m,j-1),2));break)));
ck(matrank(N)==4,"norm rank");Q=matker(N);ck(matsize(Q)==[8,4],"norm kernel dimension");
H=[b.fu[2],-b.fu[1],b.fu[1]*Mod(su[1][1]*su[1][2],P),Mod(su[1][3]*su[1][4],P)];
ck(lift(Q)==[0,1,1,0;1,0,0,0;0,1,0,0;0,0,1,0;0,0,1,0;0,0,0,1;0,0,0,1;0,0,0,0],"norm kernel basis");
rr=List();ps=[5,13,19,29,43,59,71];
for(i=1,#ps,p=ps[i];dk=idealprimedec(K,p);DD=idealprimedec(b,p);for(j=1,#DD,if(DD[j].f==2*dk[1].f,F=nfmodprinit(b,DD[j],'t);r=vector(4,k,Mod(!issquare(nfmodpr(b,H[k],F)),2));listput(rr,r);print("S4 row ",[p,nfmodpr(b,wc,F),lift(r)]))));
ck(matrank(Mat(vector(#rr,i,rr[i]~))~)==4,"S4 rank");
\\ Unramified twists/conjugates: labels in exact order.
for(s=-1,1,if(s!=0,Ec=ellinit([1,-3-2*s*w,1,40-12*s*w,129-9*s*w],K);for(i=1,4,d=[1,-1,5,-5][i];T=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);k=if(s==1,[1,4,7,6][i],[3,2,5,8][i]);ck(ellglobalred(T)[1]==[7,0;0,7]&&avec(T)==targets[k],"twist/conjugate");print("label ",Strchr(96+k),": ",[s,d]))));
print("D260 REPLAY COMPLETE");
