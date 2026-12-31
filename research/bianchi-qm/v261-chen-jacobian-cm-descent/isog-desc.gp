default(parisizemax,2000000000);
setrand(20261231);
T=bnfinit(y^6-2*y^5+y^4+7*y^3+24*y^2+31*y+20,1);
if(!bnfcertify(T)||T.no!=3,error("field"));
r=Mod(y,T.pol);a=4/25*r^5-2/5*r^4+9/25*r^3+11/25*r^2+103/25*r+17/5;tt=(5-3*a)/4;b=-(103*a+133)/16;e=-(r-tt)^2+b/3;A=22/3-21*a;B=(2177*a-22513)/108;Delta=-4*A^3-27*B^2;
D1=(11336*a-40348)*r^2+(-28596*a+62128)*r-33927*a-156344;D2=(((-1403*a-63024)*r^2+(-10368*a+128296)*r-92977*a-25796)/5)*(172-63*a);
C1=324*((25*a-200)/D1)^2*Delta/(3*e^2+A);
C2=324*((285*a+280)*(172-63*a)^3/D2)^2*Delta/(3*e^2+A);
Sprod(C)={my(F=idealfactor(T,2*C),S=Vec(F[,1]));setunion(S,Vec(idealprimedec(T,2)))};
normu(x,Q)={my(v=idealval(T,x,Q),u=nfbasistoalg(T,Q[2]));[v,u]};
hilvec(x,Q,b)=Col(vector(#b,j,(1-nfhilbert(T,x,b[j],Q))/2));
getbasis(Q)={my(n=if(Q.p==2,2+Q.e*Q.f,2),pi=nfbasistoalg(T,Q[2]),L=List([pi,-1]),DD);for(k=1,200,if(k>1,my(v=nfbasistoalg(T,Col(vector(6,j,random(21)-10))));if(v,listput(L,v)));my(x=Vec(L),M=Mod(matrix(#x,#x,i,j,(1-nfhilbert(T,x[i],x[j],Q))/2),2));if(matrank(M)==n,DD=matindexrank(M)[1];return(vector(#DD,i,x[DD[i]]))));error("no basis",Q)};
localsq(g,Q)={if(Q.p==2,return(nfislocalpower(T,Q,g,2)));my(v=idealval(T,g,Q),pi=nfbasistoalg(T,Q[2]));if(v%2,0,issquare(nfmodpr(T,g/pi^v,Q)))};
localbasis(C,E,F,Q)={my(b=getbasis(Q),lE=elllocalred(E,Q),lF=elllocalred(F,Q),delta=1,expect,pi=nfbasistoalg(T,Q[2]),M=matrix(0,0),W=List(),n0=0);
 my(ratio=2*lE[4]/lF[4]*(Q.p^Q.f)^idealval(T,2*lE[3][1]/lF[3][1],Q));if(denominator(ratio)!=1||ratio<1||ratio!=2^valuation(ratio,2),error("bad local ratio",ratio,Q));expect=valuation(ratio,2);
 my(M=matrix(#b,0));if(expect==0,print(["local trivial",Q.p,Q.e,Q.f,"ratio",ratio,"local minimal",lE,lF]);return([b,M,expect]));
 for(i=1,2,my(x=if(i==1,1,C),v=Mod(hilvec(x,Q,b),2),N=concat(M,v));if(matrank(N)>matsize(M)[2],M=N;listput(W,x)));
 if(matsize(M)[2]>expect,error("expected wrong",Q,matsize(M)[2],expect));
 for(i=1,5000,if(matsize(M)[2]==expect,break);my(u=nfbasistoalg(T,Col(vector(6,j,random(81)-40))),v=if(i%4==0,idealval(T,C,Q)/2,random(21)-10));if(!u||idealval(T,u,Q)||denominator(v)!=1,next);my(x=pi^v*u,g=x^3+C*x);if(!g,next);if(!localsq(g,Q),next);my(w=Mod(hilvec(x,Q,b),2),N=concat(M,w));if(matrank(N)>matsize(M)[2],M=N;listput(W,x)));
 print(["local",Q.p,Q.e,Q.f,"dim",matsize(M)[2],"expected",expect]);
 if(matsize(M)[2]!=expect,error("local basis incomplete",Q,expect));print(["local certificate",Q.p,Q.e,Q.f,"ratio",ratio,"basis",b,"witness x",Vec(W),"Hilbert columns",M]);[b,M,expect]};
desc(C)={
 my(E=ellinit([C,0],T),F=ellinit([-4*C,0],T),S=Sprod(C),BS=bnfsunit(T,S),G=concat([T.tu[2]],concat(T.fu,BS[1])),Q,CUR=Mod(matid(#G),2));if(BS[5][1]%2==0||#G!=#S+3,error("squareclass basis"));print(["support",apply(p->[p.p,p.e,p.f],S),"S dims",#G,"C norm",norm(C),"conductors",ellglobalred(E)[1],ellglobalred(F)[1]]);
 for(i=1,#S,my(q=S[i],o=localbasis(C,E,F,q),b=o[1],M=o[2],L=Mod(matrix(#b,#G,j,k,hilvec(G[k],q,b)[j]),2),K=if(matsize(M)[2]==0,matid(#b),matker(M~)~),V=K*L*CUR);if(matsize(CUR)[2]&&V!=0*V,CUR=CUR*matker(V));print(["global Selmer dim",i,matsize(CUR)[2]]));
 matsize(CUR)[2]};
{for(i=1,2,my(C=if(i==1,C1,C2));my(d1=desc(C),d2=desc(-4*C));print(["2-isogeny rank upper",i,d1,d2,d1+d2-2]));}
