read("basic.gp");
L=bnfinit(y^4-4*y^2+64,1);t=Mod(y,L.pol);r=(t+8/t)/2;s=(t-8/t)/2;
ck(bnfcertify(L)&&L.disc==225&&L.no==1&&r^2==5&&s^2==-3,"L=Hilbert M=-15");
M=bnfinit(y^2-y+4,1);ck(M.disc==-15&&bnfcertify(M)&&M.no==2,"M class2");
j=(-191025+85995*r)/2;ck(j^2+191025*j-121287375==0&&polclass(-15)==x^2+191025*x-121287375,"CM j polynomial");k=j/(1728-j);E=ellinit([0,0,0,3*k,2*k],L);ck(E.j==j,"j");
N0=ellglobalred(E)[1];S=Set(concat(vector(4,i,idealprimedec(L,[3,5,7,11][i]))));ck(Set(idealfactor(L,N0)[,1]~)==S,"base bad support");
su=bnfsunit(L,S);G=concat(L.fu,concat([L.tu[2]],su[1]));ck(#G==8&&su[5].cyc==[],"squareclass basis");
mf=mfinit([225,2],0);F=mfeigenbasis(mf);f=F[6];ck(mfdim(mf)==7&&#F==6&&mfisCM(f)==-15&&mfparams(f)[4]==y^2-y-1,"known classical orbit");
g=mftwist(f,-3);u0=mftobasis(mf,f);u1=mftobasis(mf,g);ck(mfparams(g)[1]==225&&vector(#u0,i,subst(lift(u0[i]),y,1-Mod(y,y^2-y-1)))~==u1,"exact inner twist in level225 newspace");
B0=mfsturm([225,2]);aa=mfcoefs(f,B0);bb=mfcoefs(g,B0);ck(B0==60&&sum(i=1,#aa,subst(lift(aa[i]),y,1-Mod(y,y^2-y-1))==bb[i])==#aa,"Sturm inner twist");
print("CLASSICAL ",mfparams(f)," CM=",mfisCM(f)," a2=",mfcoef(f,2)," a19=",mfcoef(f,19)," exact inner twist / Sturm ",B0);
tr(p,fdeg)=my(a=mfcoef(f,p),z);z=if(fdeg==1,a,a^2-2*p);z=lift(z);if(type(z)=="t_POL",ck(poldegree(z)<=0,"restriction rational");z=polcoeff(z,0));ck(type(z)=="t_INT","restriction integral trace");z;
eq=List();sig=List();rk=0;
forprime(p=2,101,if(setsearch([3,5,7,11],p),next);for(i=1,#idealprimedec(L,p),P=idealprimedec(L,p)[i];a0=ellap(E,P);a1=tr(p,P.f);ck(a0^2==a1^2,"projective match");if(a0,v=vector(#G,j,Mod(lsq(L,Mod(G[j],L.pol),P),2));listput(eq,v);listput(sig,Mod(a0!=a1,2));rn=matrank(rowmat(Vec(eq),#G));if(rn>rk,print("SIGN ",[p,i,P.f,a0,a1,lift(v),rn]);rk=rn))));
A=rowmat(Vec(eq),#G);b=Col(Vec(sig));sol=matinverseimage(A,b);ck(type(sol)=="t_COL"&&#sol==#G&&matrank(A)==#G,"unique CM twist");d=prod(i=1,#G,Mod(G[i],L.pol)^lift(sol[i]));
print("TWIST BASIS ",G," bits=",lift(sol)," d=",d," norm=",norm(d));
a=(1+s)/2;ck(d==-77*a,"unique compact twist");ck(d/(77)==a^4,"twist equivalent77");
C=ellinit([0,0,0,3*k*d^2,2*k*d^3],L);N=ellglobalred(C)[1];ck(N==idealhnf(L,15),"exact L conductor (15)");print("C cond norm ",idealnorm(L,N)," fac ",idealfactor(L,N));

/* Short model descends to the real quadratic field R. */
C1=ellchangecurve(C,[a^2,0,0,0]);ck(C1[1..5]==[0,0,0,6240*r-3675,320320*r-188650],"real short model");
R=bnfinit(y^2-5,1);rr=Mod(y,R.pol);w=(1+rr)/2;
W0=ellinit([0,0,0,6240*rr-3675,320320*rr-188650],R);
W=ellminimalmodel(W0,&co);ck(W[1..5]==[w-1,w+1,w-1,8*w-1,14*w+2]&&ellglobalred(W)[1]==idealhnf(R,45),"small R model");
Wl=ellinit(vector(5,i,subst(lift(W[i]),y,r)),L);ck(ellglobalred(Wl)[1]==idealhnf(L,15)&&Wl.j==j,"base L");
print("SMALL R ",W[1..5]," model conductor R (45), L (15)");
cnt=0;forprime(p=2,997,if(p==3||p==5,next);for(i=1,#idealprimedec(L,p),P=idealprimedec(L,p)[i];ck(ellap(Wl,P)==tr(p,P.f),"exact classical restriction trace");cnt++));ck(cnt==404,"404 good traces");print("VERIFIED ",cnt," good L traces for rational p<=997");
