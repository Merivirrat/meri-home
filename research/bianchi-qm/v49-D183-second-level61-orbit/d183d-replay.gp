/* D183 second level61 orbit (d,g). Source restoration is separate. */
read("d183d-basic.gp");
K=Kof(183);a=Mod(y,K.pol);ck(bnfcertify(K)&&K.no==8,"K class");
N=nK(K,data[1][4]);ck(N==[61,30;0,1]&&nK(K,data[2][4])==N,"levels");
P=x^6+10*x^4-26*x^3+25*x^2-130*x+352;C=bnfinit(P,1);al=Mod(x,P);ac=(al^3+5*al)/2-6;
f=x^3+5*x-2*a-12;ck(polisirreducible(P)&&P==lift(f*(x^3+5*x+2*a-14))&&ac^2-ac+46==0&&bnfcertify(C)&&C.no==8&&C.disc==-5981403312,"Cubic field");
ck(poldisc(f)==(a-31)*(2*a+10)^2,"S3 sign squareclass");ck(C.disc/(-183)^3==976,"relative discriminant norm");
S=concat(concat(idealprimedec(C,2),idealprimedec(C,61)),idealprimedec(C,19));su=bnfsunit(C,S);s=vector(#su[1],i,Mod(su[1][i],P));U=C.fu;
SK=concat(concat(idealprimedec(K,2),idealprimedec(K,61)),idealprimedec(K,19));uk=bnfsunit(K,SK);
ck(su[5].cyc==[]&&uk[5].cyc==[],"S-class trivial");
V=matrix(#S,#s,i,j,idealval(C,s[j],S[i]));ck(V==[8,1,1,7,4,4,6,2,4,4;0,1,0,0,0,0,0,0,0,0;0,0,1,0,0,0,0,0,0,0;0,0,0,1,0,0,0,0,0,0;0,0,0,0,1,0,0,0,0,0;0,0,0,0,0,1,0,0,0,0;0,0,0,0,0,0,1,0,0,0;0,0,0,0,0,0,0,1,0,0;0,0,0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,0,0,1],"C valuations");
ck(matrix(#SK,#uk[1],i,j,idealval(K,uk[1][j],SK[i]))==[8,1,4,6,2;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1],"K singleton scaling");
for(i=1,#SK,pr=SK[i];F=nfmodprinit(K,pr,'t);print("base local ",[pr.p,nfmodpr(K,a,F),idealval(K,poldisc(f),pr)]));
ck(vector(#SK,i,idealval(K,poldisc(f),SK[i]))==[10,2,1,0,2],"index valuations");
for(i=1,#S,F=nfmodprinit(C,S[i],'t);print("C local ",[i,S[i].p,S[i].e,S[i].f,nfmodpr(C,ac,F),nfmodpr(C,al,F)]));
/* Local exponent constraints force singleton at a=1 val 4 mod8, k=1 exact hit. */
k=1;ee=[k-3,10,4,0,-2*k,0,0,0,1,0];gam=prod(j=1,#s,s[j]^ee[j])*U[1]^(-2)*U[2]^5;
ck(gam==(31-ac)/61+(171-37*ac)*al/488,"gamma exact");
ck(vector(#S,i,idealval(C,gam,S[i]))==[-6,10,4,0,-2,0,0,0,1,0],"normalized gamma valuations");
u=248-8*a;v=-171+37*a;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);
ck([A2,A4,A6]==[370*a-1710,-559309*a+3314435,-1012502400*a+973727872],"beta cubic");
E0=ellinit([0,A2,0,A4,A6],K);d=-25*a-201;T=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);
T1=ellchangecurve(T,[a-31,0,0,0]);T2=ellchangecurve(T1,[1,-270-3*a,0,0]);
T3=ellchangecurve(T2,[2*a+10,-234*a-79,1-15*a,0]);E=ellchangecurve(T3,[1,0,5,0]);
ck(E[1..5]==[1-a,a-4,0,69-8*a,20*a-74]&&ellglobalred(E)[1]==N,"small model");
pr=idealprimedec(K,61)[1];lr=elllocalred(E,pr);ck(lr[1]==1&&idealval(K,ellchangecurve(E,lr[3]).disc,pr)==3,"predicted local discr exponent3");
pv=primevec(K,100);
avec(E)=vector(100,j,ellap(E,pv[j][5]));
ck(avec(E)==data[1][5],"61.1-d all traces");
dt=15-a;Et=ellinit([0,0,0,-E.c4*dt^2/48,-E.c6*dt^3/864],K);ck(ellglobalred(Et)[1]==N&&avec(Et)==data[2][5],"61.1-g all traces");
print("MODELS ",E[1..5]," twist ",dt);
S0=Set(concat(idealprimedec(K,2),idealfactor(K,E0.disc)[,1]~));G0=Kbasis(K,S0);ck(G0==[-1,y-15,2,-y-5,y-31],"construction twist basis");hits=List();for(m=0,31,dd=prod(j=1,5,Mod(G0[j],K.pol)^bittest(m,j-1));W=ellinit([0,dd*A2,0,dd^2*A4,dd^3*A6],K);if(ellglobalred(W)[1]==N&&avec(W)==data[1][5],listput(hits,[m,dd])));ck(Vec(hits)==[[25,d]],"unique construction matching twist");print("construction d hit ",Vec(hits));
ck(abs(ellap(E,idealprimedec(K,2)[1]))==1&&!issquare(Mod(-7,5)),"CN irreducible");
D=idealprimedec(K,11);tr=vector(2,j,ellap(E,D[j]));ck(Set(tr)==[-4,-2]&&Set(vector(2,j,core(tr[j]^2-44)))==[-10,-7],"genuine and Q2 split witness");
print("genuine ",[11,tr]," Q2 square discriminant -28");
 /* Certify candidate splitting field parity independently. */
cnt=0;for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p!=2&&p!=61,DD=idealprimedec(C,p);ar=0;ar0=-1;if(pr.f==1,F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==k,ar0=k;break)));dd=List();for(j=1,#DD,if(pr.f==2||nfmodpr(C,ac,nfmodprinit(C,DD[j],'t))==ar0,listput(dd,DD[j].f/pr.f)));ck((#dd==1&&dd[1]==3)==data[1][5][i]%2,"S3 parity");cnt++));ck(cnt==97,"97 good parity");
 /* Faltings-Serre norm-square kernel in C(S,2), S=2,61 only. */
S=concat(idealprimedec(C,2),idealprimedec(C,61));su=bnfsunit(C,S);ck(su[5].cyc==[],"C S-class");
G=concat(C.fu,concat([-1],su[1]));SK=Set(concat(idealprimedec(K,2),idealfactor(K,N)[,1]~));HK=Kbasis(K,SK);ck(#G==9&&#HK==4,"Kummer dimensions");
norms=vector(#G,i,polresultant(f,lift(G[i]),x));MN=matrix(4,#G);for(i=1,#G,hit=0;for(m=0,15,d=prod(j=1,4,Mod(lift(HK[j]),K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));hit=1;break));ck(hit,"norm class"));
Q=matker(MN);ck(matrank(MN)==4&&matsize(Q)[2]==5,"norm kernel dimension5");print("NORM KERNEL ",lift(Q));
H=vector(5,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));
rr=List();r0=0;for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p==2||p==61,next);DD=idealprimedec(C,p);ar=if(pr.f==2,0,nfmodpr(K,a,nfmodprinit(K,pr,'t)));ar0=-1;if(pr.f==1,for(k=0,p-1,if(ar==k,ar0=k;break)));for(j=1,#DD,if(DD[j].f==2*pr.f&&(pr.f==2||nfmodpr(C,ac,nfmodprinit(C,DD[j],'t))==ar0),F=nfmodprinit(C,DD[j],'t);v=vector(#H,k,Mod(!issquare(nfmodpr(C,H[k],F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[p,ar0,lift(v),r1]);r0=r1))));ck(r0==5,"full norm-kernel rank");
print("D183 SECOND ORBIT REPLAY COMPLETE.");
