read("gens408-full.gp");
p=7;th7=th*(1+O(7^27));de7=-(5*th7^2)+33*th7+27;E7=ellinit([0,-59*de7,0,864*de7^2,0]);pr=idealprimedec(F,7)[1];dmod=nfmodpr(F,de,pr);N=ellcard(ellinit([0,-59*dmod,0,864*dmod^2,0],dmod^0));print(["p",p,"residue order",N]);if(N%7==0,error("p|N"));
f7(w)=subst(lift(w),y,th7);
md(v)=Mod(Col(vector(3,j,lift(Mod(polcoef(lift(v),j-1),7)))),7);
sqrt7(v)={my(vv=nfmodpr(F,v,pr),ref=sqrt(vv),ini=0);for(i=0,342,my(W=(i%7)+th*((i\7)%7)+th^2*(i\49));if(nfmodpr(F,W,pr)==ref,ini=f7(W);break));if(!ini,error("zero init"));my(target=f7(v),z=ini);for(k=1,6,z=(z+target/z)/2);z};
log7(pt)={my(z=ellmul(E7,pt,N));if(#z==1,return(Mod([0,0,0]~,7)));my(tt=-z[1]/z[2]/7);for(k=0,2,my(b=polcoef(lift(tt),k));if(valuation(b,7)<0||padicprec(b,7)<1,error("bad7")));md(tt)};
A=Mat([log7(apply(f7,P)),log7(apply(f7,R))]);print(["A",lift(A)]);if(lift(A)!=[5,0;6,5;6,0]||matrank(A)!=2,error("rank"));
jet7(u)={my(x0=th*u,ff=q(x0)/de,Y=if(u==1,1,sqrt7(ff)),xv=th7*u,J=[de7*(h(xv)/(12*q(xv))+59/3),g(xv)/(24*Y^3)],b=log7(J),dd=md(N*th7/(de7*Y)),C=concat(A,-dd));if(matrank(C)!=3,error("nontransverse",u));my(k=lift(matsolve(C,b)),want=if(u==1,[1,0,0]~,if(u==2,[2,2,4]~,[6,3,2]~)));if(k!=want&&k!=[(7-want[1])%7,(7-want[2])%7,want[3]]~,error("jet",u,k));print(["simple",u,"b d",lift(b),lift(dd),"n,m,w",k])};
us=select(t->issquare(nfmodpr(F,(3*(th*t)^2-2*th*t+3)*(3*th^2-2*th+3),pr)),[0,1,2,3,4,5,6]);if(us!=[1,2,4]||issquare(nfmodpr(F,3*th^2*(3*th^2-2*th+3),pr)),error("all projective disks"));for(i=1,#us,jet7(us[i]));print("PASS three cubic inert-7 disks, all transverse, infinity excluded");
