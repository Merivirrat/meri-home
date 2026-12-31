F=nfinit(y^3-3);th=Mod(y,F.pol);de=-5*th^2+33*th+27;E=ellinit([0,-59*de,0,864*de^2,0],F);
q(xv)=9*xv^4+6*xv^3-5*xv^2+6*xv+9;
h(xv)=4*(117*xv^4-354*xv^3-1001*xv^2-354*xv+117);
g(xv)=5184*(xv-1)*(xv+1)*(xv^2+3*xv+1)*(3*xv^2+4*xv+3);
P=[de*(h(th)/(12*q(th))+59/3),g(th)/24];R=[(468045117*th^2+762926679*th+1050816573)/75625,(-26740213661754*th^2-38511037985598*th-55498107178026)/20796875];T0=[0,0];T1=[27*de,0];Pts=[T0,T1,P,R];print(["P,R",P,R]);if(!ellisoncurve(E,P)||!ellisoncurve(E,R),error("off"));
KC=apply(U->if(U==T0,[864*de^2,-27*de],if(U==T1,[27*de,-135*de^2],[U[1],U[1]-27*de])),Pts);C=Mod(matrix(0,4),2);
forprime(p=7,2000,if(p==17,next);QS=idealprimedec(F,p);for(j=1,#QS,pr=QS[j];if(pr.f!=1,next);rows=Mod(matrix(2,4,k,i,my(a=KC[i][k],n=idealval(F,a,pr));if(n%2,error("odd good"));!issquare(nfmodpr(F,a/nfbasistoalg(F,pr[2])^n,pr))),2);C=matconcat([C;rows]);if(matrank(C)==4,print(["independent mod2",p,pr[2],"all4"]);break(2))));print(["rank",matrank(C),"kernel",lift(matker(C))]);
