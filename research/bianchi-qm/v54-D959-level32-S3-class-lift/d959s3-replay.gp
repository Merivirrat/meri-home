read("d959s3-basic.gp");
K=Kof(959);a=Mod(y,K.pol);N=nK(K,data[1][4]);ck(N==[16,0;0,2]&&bnfcertify(K)&&K.no==36,"K level");
P=x^6-2*x^5+2*x^4-30*x^3+269*x^2+1424*x+2368;C=bnfinit(P,1);al=Mod(x,P);ac=(-al^5+5*al^4-17*al^3+29*al^2-304*al-512)/52;f=x^3-x^2+a*x+3*a-16;fb=x^3-x^2+(1-a)*x-3*a-13;
ck(polisirreducible(P)&&P==lift(f*fb)&&ac^2-ac+240==0&&al^3-al^2+ac*al+3*ac-16==0&&bnfcertify(C)&&C.no==36&&C.disc==-56446341056,"C");
delta=-6090208*a+289934304;ck(poldisc(f)==delta*(4975*a/9437184+8591/589824)^2&&C.disc/(-959)^3==64,"sign/relative discr");
S=concat(idealprimedec(C,2),idealprimedec(C,13));su=bnfsunit(C,S);s=vector(#su[1],i,Mod(su[1][i],P));U=C.fu;SK=concat(idealprimedec(K,2),idealprimedec(K,13));uk=bnfsunit(K,SK);ck(su[5].cyc==[]&&uk[5].cyc==[],"enlarged Sclass trivial");
V=matrix(#S,#s,i,j,idealval(C,s[j],S[i]));ck(V==[9,1,1,8,1,1,0,0,1,0;0,1,0,0,0,0,0,0,0,0;0,0,1,0,0,0,0,0,0,0;0,0,0,1,0,0,0,0,0,0;0,0,0,0,4,3,1,1,3,1;0,0,0,0,0,1,0,0,0,0;0,0,0,0,0,0,1,0,0,0;0,0,0,0,0,0,0,1,0,0;0,0,0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,0,0,1],"C lattice");
ck(matrix(#SK,#uk[1],i,j,idealval(K,uk[1][j],SK[i]))==[9,1,1,0;0,1,0,0;0,0,4,1;0,0,0,1],"K scaling");
ck(vector(#SK,i,idealval(K,poldisc(f),SK[i]))==[5,13,4,0],"base discr vals");
for(i=1,#S,F=nfmodprinit(C,S[i],'t);print("base local ",[i,S[i].p,S[i].e,S[i].f,nfmodpr(C,ac,F),nfmodpr(C,al,F)]));
/* J=6,k=2,r=6 exact normalized index-form hit. */
j=6;k=2;r=6;ee=[(j-3*r+2*k+8)/9,2*r-2*k-7,r,0,-1,0,0,2,0,2];ck(ee==[0,1,6,0,-1,0,0,2,0,2],"normalized exp");
gam=prod(i=1,#s,s[i]^ee[i])*U[1]^3;ck(gam==16+ac+9*al,"gamma exact");ck(vector(#S,i,idealval(C,gam,S[i]))==[6,1,6,0,0,0,0,2,0,2],"gamma vals");
u=a+25;v=-9;h=lift(polresultant(f,z-u*x-v*x^2,x));
coef(k)=polcoeff(polcoeff(h,0,y),k,z)+a*polcoeff(polcoeff(h,1,y),k,z);
A2=coef(2);A4=coef(1);A6=coef(0);ck([A2,A4,A6]==[-19*a-16,-905*a-1872,-183637*a-3397456],"beta");
E0=ellinit([0,A2,0,A4,A6],K);d=-2;T=ellinit([0,d*A2,0,d^2*A4,d^3*A6],K);E=ellchangecurve(T,[4,-6*a,-2*a,0]);
ck(E[1..5]==[-a,a+62,0,297-17*a,308*a+5228]&&ellglobalred(E)[1]==N,"small E");
S=idealprimedec(K,2);for(i=1,2,pr=S[i];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);lr=elllocalred(E,pr);dv=idealval(K,ellchangecurve(E,lr[3]).disc,pr);ck(if(ar==1,lr[1]==1&&dv==5,lr[1]==4&&lr[2]==-7&&dv==11&&idealval(K,E.j,pr)==1),"actual local types");print("LOCAL ",[ar,lr[1],lr[2],dv,idealval(K,E.j,pr)]));
pv=primevec(K,25);
avec(E)=vector(25,j,ellap(E,pv[j][5]));
ck(avec(E)==data[2][5],"base b all25");
for(sigma=0,1,aa=if(sigma,1-a,a);Ec=ellinit([-aa,aa+62,0,297-17*aa,308*aa+5228],K);for(j=1,2,dt=if(j==1,1,255*aa-3823);W=ellinit([0,0,0,-Ec.c4*dt^2/48,-Ec.c6*dt^3/864],K);idx=if(sigma,[3,4][j],[2,1][j]);ck(ellglobalred(W)[1]==nK(K,data[idx][4])&&avec(W)==data[idx][5],"all4");print("LABEL ",[sigma,dt,data[idx][2]])));
tr=vector(2,j,ellap(E,idealprimedec(K,5)[j]));ck(Set(tr)==[-1,3]&&Set(vector(2,j,core(tr[j]^2-20)))==[-19,-11],"genuine");
ck(sum(i=1,#pv,pv[i][3]==3&&abs(avec(E)[i])==2)&&!issquare(Mod(-8,5)),"CN");
 /* Explicit nontrivial S-class lift (actual S over2 only). */
S=idealprimedec(C,2);su=bnfsunit(C,S);CC=su[5];ck(C.cyc==[36]&&CC.cyc==[4],"C Sclass C4");
I0=CC.gen[1];ck(I0==[6,5,4,5,4,2;0,1,0,0,0,0;0,0,2,0,0,1;0,0,0,1,0,0;0,0,0,0,2,1;0,0,0,0,0,1],"S-class generator ideal");
ck(Mat(vector(4,j,bnfisprincipal(C,S[j],0)))==Mat([4,32,32,4])&&bnfisprincipal(C,idealpow(C,I0,4),0)==[4]~,"class congruence");
Gamma=Mod(16593/676*x^5-3403/26*x^4+137129/338*x^3-42039/26*x^2+7058317/676*x+1077585/169,P);
ck(idealhnf(C,Gamma)==idealmul(C,idealpow(C,I0,4),idealpow(C,S[4],35)),"principal class lift");print("CLASS LIFT ",Gamma);
HK=[-1,y-17,2,182032*y+5957616];ck(#Kbasis(K,idealprimedec(K,2))==4,"K dimension");
for(m=1,15,d=prod(j=1,4,Mod(HK[j],K.pol)^bittest(m,j-1));ck(#nfroots(K,x^2-d)==0,"K basis independent"));
ng=polresultant(f,lift(Gamma),x);ck(ng==2912512*a-98234368&&ng==(-2*(182032*a+5957616))*(-11377*a/147456+23983/9216)^2,"class lift norm mask13");
G=concat(C.fu,concat([-1],concat(su[1],[Gamma])));ck(#G==8,"C S2 basis dim8");
xx=varhigher("xx",x);for(m=1,255,dd=prod(j=1,8,Mod(G[j],P)^bittest(m,j-1));ck(#nfroots(C,xx^2-dd)==0,"C basis independent"));
/* Strict S3 comparison for both embeddings. Use normalized local square residue
 tests because the S-class lift may have even valuations at primes outside S. */
compare(emb,ind)={my(fr=if(emb,fb,f),ak=if(emb,1-ac,ac),norms,MN,Q,H,rr=List(),r0=0,pr,p,DD,ar,ar0,F,ds,cnt=0,v,r1,d,hit,h0,e0,u0);
 for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p!=2,DD=idealprimedec(C,p);ar0=-1;if(pr.f==1,F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==k,ar0=k;break)));ds=List();for(j=1,#DD,if(pr.f==2||nfmodpr(C,ak,nfmodprinit(C,DD[j],'t))==ar0,listput(ds,DD[j].f/pr.f)));ck((#ds==1&&ds[1]==3)==data[ind][5][i]%2,"S3 parity");cnt++));ck(cnt==23,"23 parity");
 norms=vector(#G,i,polresultant(fr,lift(G[i]),x));MN=matrix(4,#G);for(i=1,#G,hit=0;for(m=0,15,d=prod(j=1,4,Mod(HK[j],K.pol)^bittest(m,j-1));if(#nfroots(K,x^2-norms[i]/d),for(j=1,4,MN[j,i]=Mod(bittest(m,j-1),2));hit=1;break));ck(hit,"norm class"));
 Q=matker(MN);ck(matrank(MN)==4&&matsize(Q)[2]==4,"norm kernel4");print("NORM KERNEL ",[emb,lift(Q)]);
 H=vector(4,i,prod(j=1,#G,Mod(G[j],P)^lift(Q[j,i])));for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p==2,next);DD=idealprimedec(C,p);ar0=-1;if(pr.f==1,F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==k,ar0=k;break)));for(j=1,#DD,if(DD[j].f==2*pr.f&&(pr.f==2||nfmodpr(C,ak,nfmodprinit(C,DD[j],'t))==ar0),F=nfmodprinit(C,DD[j],'t);v=vector(4,k,h0=H[k];e0=idealval(C,h0,DD[j]);if(e0,u0=nfbasistoalg(C,DD[j][2]);ck(e0%2==0&&idealval(C,u0,DD[j])==1,"square residue normalized");h0=h0/u0^e0);Mod(!issquare(nfmodpr(C,h0,F)),2));listput(rr,v);r1=matrank(Mat(vector(#rr,k,rr[k]~))~);if(r1>r0,print("S4 ",[emb,p,ar0,lift(v),r1]);r0=r1))));ck(r0==4,"rank4")};
compare(0,2);compare(1,3);
print("D959 S3 REPLAY COMPLETE.");
