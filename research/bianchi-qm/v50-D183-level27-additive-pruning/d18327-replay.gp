/* D183 level27 all four genuine targets. */
read("d18327-basic.gp");
K=Kof(183);a=Mod(y,K.pol);N=nK(K,data[1][4]);ck(N==[9,3;0,3]&&bnfcertify(K),"K & level");
P=x^6-3*x^4-5*x^3+48*x^2+99*x+52;C=bnfinit(P,1);al=Mod(x,P);ac=(-al^5+al^4+2*al^3+al^2-49*al-46)/2;
f=x^3+(a-2)*x+a-3;ck(polisirreducible(P)&&P==lift(f*(x^3-(a+1)*x-a-2))&&ac^2-ac+46==0&&al^3+(ac-2)*al+ac-3==0&&bnfcertify(C)&&C.no==8&&C.disc==-661876596,"Cubic field");
ck(poldisc(f)==(-a-1)*(5*a/2-2)^2&&C.disc/(-183)^3==108,"residual sign and relative discr");
S=concat(concat(idealprimedec(C,2),idealprimedec(C,3)),idealprimedec(C,191));su=bnfsunit(C,S);s=vector(#su[1],i,Mod(su[1][i],P));U=C.fu;
SK=concat(concat(idealprimedec(K,2),idealprimedec(K,3)),idealprimedec(K,191));uk=bnfsunit(K,SK);
ck(su[5].cyc==[]&&uk[5].cyc==[],"S-class trivial");
V=matrix(#S,#s,i,j,idealval(C,s[j],S[i]));ck(V==[8,1,7,2,4,5,3,2,6;0,1,0,0,0,0,0,0,0;0,0,1,0,0,0,0,0,0;0,0,0,1,0,0,0,0,0;0,0,0,0,1,0,0,0,0;0,0,0,0,0,1,0,0,0;0,0,0,0,0,0,1,0,0;0,0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,0,1],"C val matrix");
ck(matrix(#SK,#uk[1],i,j,idealval(K,uk[1][j],SK[i]))==[8,1,4,3,5;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1],"K scaled lattice");
ck(vector(#SK,i,idealval(K,poldisc(f),SK[i]))==[2,0,3,2,0],"index discr vals");
for(i=1,#SK,pr=SK[i];F=nfmodprinit(K,pr,'t);print("base ",[pr.p,nfmodpr(K,a,F),idealval(K,poldisc(f),pr)]));
for(i=1,#S,F=nfmodprinit(C,S[i],'t);print("C local ",[i,S[i].p,S[i].e,S[i].f,nfmodpr(C,ac,F),nfmodpr(C,al,F)]));
/* t=v_S5(gamma) mod3; dyadic+191 conditions reduce to three cosets. */
for(t=0,2,r=if(t==1,0,4);e1=(-5*r-4*t-4)/8;ee=[e1,0,r,-4,t,0,0,0,1];ck(V*ee~==[2*r-6,0,r,-4,t,0,0,0,1]~,"normalized valuation coset");print("additive congruence ",[t,select(D->D%2==1&&((D-3)\2)%3==t,[3,4,5,7,9,10,11]),ee]));
ee=[-3,0,4,-4,0,0,0,0,1];gam=prod(j=1,#s,s[j]^ee[j])*U[1]^(-1)*U[2];
ck(gam==(-7+9*ac+(-9+7*ac)*al)/16,"gamma hit");
u=-7+9*a;v=9-7*a;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[32*a+608,14455*a+55303,1200302*a-9221170],"beta cubic");
E0=ellinit([0,A2,0,A4,A6],K);d=37*a+85;T=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);
E=ellchangecurve(T,[2*a-78,-963*a+2413,39*a+7,-251140*a-161988]);
ck(E[1..5]==[1-a,4*a+3,a-3,-21*a-113,98*a+542]&&ellglobalred(E)[1]==N,"small E");
pr=idealprimedec(K,3)[1];lr=elllocalred(E,pr);ck(lr[1]==3&&lr[2]==-4&&idealval(K,ellchangecurve(E,lr[3]).disc,pr)==9,"predicted IV* D9");
print("MODEL ",E[1..5]," Kodaira ",lr[2]," minDelta ",9);
pv=primevec(K,100);
avec(E)=vector(100,j,ellap(E,pv[j][5]));
ck(avec(E)==data[1][5],"base 100 traces");
for(sigma=0,1,aa=if(sigma,1-a,a);Ec=ellinit([1-aa,4*aa+3,aa-3,-21*aa-113,98*aa+542],K);for(j=1,2,dt=if(j==1,1,15-aa);W=ellinit([0,0,0,-Ec.c4*dt^2/48,-Ec.c6*dt^3/864],K);idx=if(sigma,[3,2][j],[1,4][j]);ck(ellglobalred(W)[1]==N&&avec(W)==data[idx][5],"all4 exact");print("LABEL ",[sigma,dt,data[idx][2]])));
ck(abs(ellap(E,idealprimedec(K,2)[1]))==1&&!issquare(Mod(-7,5)),"CN");
tr=vector(2,j,ellap(E,idealprimedec(K,11)[j]));ck(Set(tr)==[-5,-4]&&Set(vector(2,j,core(tr[j]^2-44)))==[-19,-7],"genuine and split Q2");
print("genuine ",[11,tr]," Q2 square Δ=-28");
 /* exact construction twist */
S0=Set(concat(idealprimedec(K,2),idealfactor(K,E0.disc)[,1]~));G0=Kbasis(K,S0);ck(G0==[-1,y-15,2,-y-1,y-39],"construction twist basis");hits=List();for(m=0,31,dd=prod(j=1,5,Mod(G0[j],K.pol)^bittest(m,j-1));W=ellinit([0,dd*A2,0,dd^2*A4,dd^3*A6],K);if(ellglobalred(W)[1]==N&&avec(W)==data[1][5],listput(hits,[m,dd])));ck(Vec(hits)==[[24,d]],"matching twist");
 /* Two K embeddings of the same absolute cubic: verify parity and rank4 separately. */
compare(emb,ind)={my(fr=if(emb==1,x^3-(a+1)*x-a-2,f),ak=if(emb,1-ac,ac),S=concat(idealprimedec(C,2),idealprimedec(C,3)),su=bnfsunit(C,S),G=concat(C.fu,concat([-1],su[1])),SK=Set(concat(idealprimedec(K,2),idealprimedec(K,3))),HK=Kbasis(K,SK),norms,MN,Q,H,rr=List(),r0=0,pr,p,DD,ar,ar0,F,dd,cnt=0,v,r1,d,hit);
 ck(su[5].cyc==[]&&#G==8&&#HK==4,"Kummer dimensions");
 for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p!=2&&p!=3,DD=idealprimedec(C,p);ar0=-1;if(pr.f==1,F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==k,ar0=k;break)));dd=List();for(j=1,#DD,if(pr.f==2||nfmodpr(C,ak,nfmodprinit(C,DD[j],'t))==ar0,listput(dd,DD[j].f/pr.f)));ck((#dd==1&&dd[1]==3)==data[ind][5][i]%2,"S3 parity");cnt++));ck(cnt==97,"97 parity");
 norms=vector(#G,i,polresultant(fr,lift(G[i]),x));MN=matrix(4,#G);for(i=1,#G,hit=0;for(m=0,15,d=prod(j=1,4,Mod(lift(HK[j]),K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));hit=1;break));ck(hit,"norm class"));
 Q=matker(MN);ck(matrank(MN)==4&&matsize(Q)[2]==4,"norm kernel dim4");print("NORM KERNEL ",[emb,lift(Q)]);
 H=vector(4,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));
 for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p==2||p==3,next);DD=idealprimedec(C,p);ar0=-1;if(pr.f==1,F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==k,ar0=k;break)));for(j=1,#DD,if(DD[j].f==2*pr.f&&(pr.f==2||nfmodpr(C,ak,nfmodprinit(C,DD[j],'t))==ar0),F=nfmodprinit(C,DD[j],'t);v=vector(4,k,Mod(!issquare(nfmodpr(C,H[k],F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[emb,p,ar0,lift(v),r1]);r0=r1))));ck(r0==4,"rank4")};
compare(0,1);compare(1,3);
print("D183 LEVEL27 REPLAY COMPLETE.");
