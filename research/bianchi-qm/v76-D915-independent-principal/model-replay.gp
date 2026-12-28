/* D915 level83 exact candidate arithmetic (global comparison supplied separately).
Source newforms.915.1-100 blob 2c5e6856f79177777ec6e953d1a1f7c7212f7535, lines70--77. */
read("d915-data.gp");
ck(a,s)=if(!a,error(s));
K=bnfinit(y^2-y+229,1);a=Mod(y,K.pol);ck(bnfcertify(K)&&K.no==8,"K class");
N1=idealadd(K,idealhnf(K,a+4),idealhnf(K,2*a-75));N2=idealadd(K,idealhnf(K,a-5),idealhnf(K,-a-78));
ck(N1==[83,4;0,1]&&N2==[83,78;0,1],"levels");
pv=List();forprime(p=2,1000,D=idealprimedec(K,p);for(j=1,#D,bb=0;if(#D==2,F=nfmodprinit(K,D[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^D[j].f,bb,p,j,D[j]])));pv=vecsort(Vec(pv))[1..26];
avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
S=concat(idealprimedec(K,2),idealfactor(K,N1)[,1]~);su=bnfsunit(K,S);g=71-3*a;ck(su[1]==[2,71-3*y]&&matrix(#S,#su[1],i,j,idealval(K,su[1][j],S[i]))==[1,0;0,2],"S-unit exact");
z=4+g/16;ck(z==3*(45-a)/16,"z");
d=121*a+3391;T=ellinit([0,d*z,0,d^2*z,0],K);
T0=ellchangecurve(T,[1/4,0,0,0]);T1=ellchangecurve(T0,[a-45,0,0,0]);
ck(T1[1..5]==[0,165+12*a,0,432*a-2880,0],"small square-completed model");
E=ellchangecurve(T1,[2,0,1,0]);ck(E[1..5]==[1,41+3*a,0,27*a-180,0],"model");
ck(ellglobalred(E)[1]==N1&&avec(E)==targets[1],"conductor/all 26 traces");
ck(E.j==(-3852441*a+49576212)/6889,"j");
print("E ",E[1..5]," N ",ellglobalred(E)[1]," j ",E.j," disc factors ",idealfactor(K,E.disc));
pr=idealprimedec(K,3)[1];ck(ellap(E,pr)==0&&idealval(K,N1,pr)==0&&!issquare(Mod(-12,5)),"CN irreducibility");print("CN ",[3,ellap(E,pr),-12]);
D=idealprimedec(K,43);A=vector(#D,j,ellap(E,D[j]));ck(Set(A)==[-6,10]&&Set(vector(#A,j,core(A[j]^2-4*43)))==[-34,-2],"genuine nonisogeny");print("genuine ",[43,A]);
/* Twist enumeration for the construction: support includes zeros of z. */
Kbasis(K,S)={my(su=bnfsunit(K,S),G=concat([-1],su[1]),C=su[5],M,B,v,J,pr);
 if(#C.cyc,M=Mat(vector(#S,j,bnfisprincipal(K,S[j],0)));for(i=1,#C.cyc,if(C.cyc[i]%2==0,J=idealpow(K,C.gen[i],C.cyc[i]);v=bnfisprincipal(K,J,0);B=matsolvemod(M,K.cyc~,-v);ck(type(B)=="t_COL","S class relation");for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],B[j])));pr=bnfisprincipal(K,J);ck(pr[1]==0*pr[1],"principal relation");G=concat(G,[nfbasistoalg(K,pr[2])] ))));
 ck(#G==1+#S+sum(i=1,#C.cyc,C.cyc[i]%2==0),"K(S,2) dimension");G};
S1=Set(concat(S,idealfactor(K,z)[,1]~));G=Kbasis(K,S1);ck(#G==6,"64 twists");hits=List();for(m=0,2^#G-1,d0=prod(j=1,#G,Mod(lift(G[j]),K.pol)^bittest(m,j-1));T=ellinit([0,d0*z,0,d0^2*z,0],K);if(ellglobalred(T)[1]==N1&&avec(T)==targets[1],listput(hits,[m,d0])));ck(Vec(hits)==[[33,d]],"unique matching twist");print("twist hit ",Vec(hits));
/* Full dimension four per level for GL2 trivial-character new cuspidal space.
Printed external dimension table row is primary input, not independently recomputed. */
ck(#Set(targets[1..4])==4&&#Set(targets[5..8])==4,"four distinct full rows each");
for(s=0,1,aa=if(s,1-a,a);Ec=ellinit([1,41+3*aa,0,27*aa-180,0],K);for(j=1,4,dt=[1,-3,5,-15][j];V=ellinit([0,0,0,-Ec.c4*dt^2/48,-Ec.c6*dt^3/864],K);idx=if(s,[6,8,7,5][j],[1,3,4,2][j]);ck(ellglobalred(V)[1]==if(s,N2,N1)&&avec(V)==targets[idx],"all eight labels");print("label ",[s,dt,idx])));
/* Independently record insufficiency of the stored-prime Livne test. */
G=Kbasis(K,S);rr=List();r0=0;
for(i=1,#pv,pr=pv[i][5];if(pr.p==2||idealval(K,N1,pr)>0,next);F=nfmodprinit(K,pr,'t);v=vector(#G,j,h=Mod(lift(G[j]),K.pol);e=idealval(K,h,pr);if(e,u=nfbasistoalg(K,pr[2]);ck(e%2==0&&idealval(K,u,pr)==1,"uniformizer");h=h/u^e);Mod(!issquare(nfmodpr(K,h,F)),2));w=vector(14,j,0);c=0;for(m=1,15,if(hammingweight(m)<=3,c++;w[c]=prod(k=1,4,if(bittest(m,k-1),v[k],1))));listput(rr,w);r1=matrank(Mat(vector(#rr,j,rr[j]~))~);if(r1>r0,print("Livne independent ",[pr.p,pv[i][2],lift(v),r1]);r0=r1));
ck(r0==11,"stored Livne rank11 not14");print("D915 REPLAY COMPLETE: arithmetic only; now independently identified by raw+projected rank.");

