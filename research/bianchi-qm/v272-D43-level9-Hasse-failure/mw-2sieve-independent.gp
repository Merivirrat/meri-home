read("mw-2enlarge.gp");
\\ Exact covariant map, independent of split-Hessian coordinate choice.
g3=polcoef(g,3);g2=polcoef(g,2);g1=polcoef(g,1);g0=polcoef(g,0);
H=(g2^2-3*g3*g1)*x^2+(g2*g1-9*g3*g0)*x+g1^2-3*g2*g0;
J=2*deriv(g)*H-3*g*deriv(H);if(16*J^2-64*H^3!=B*g^2,error("covariant identity"));
orig=[4*subst(H,x,tp)/wp^2,-4*subst(J,x,tp)/wp^3];if(!ellisoncurve(E8,orig),error("origin"));
valpoly(f,t,q)=if(t==q.p,nfmodpr(F,polcoef(f,if(f==g,3,if(f==H,2,3))),q),sum(i=0,poldegree(f),nfmodpr(F,polcoef(f,i),q)*t^i));
Blist(P,q)={if(q.f==1,return(vector(P,i,nfmodpr(F,1,q)*(i-1))));if(q.f!=2,error("degree unsupported"));my(U=ffgen(nfmodpr(F,1,q)));vector(P^2,i,(i-1)%P+((i-1)\P)*U)};
pctx(P,q)={my(Ec=ellinit([0,nfmodpr(F,B,q)]),exp=ellgroup(Ec)[1],factor=exp/gcd(4,exp),Pe=ellmul(Ec,reduc(q,orig),factor),B4=vector(4,i,vector(4,j,ellmul(Ec,reduc(q,Gfree[i]),factor*(j-1)))),els=Blist(P,q),cub=apply(v->v^3,els));if(#Set(els)!=P^q.f,error("finite field enumeration"));[q,Ec,factor,Pe,B4,els,cub]};
wdata(P,t,C)={my(q=C[1],Ec=C[2],fac=C[3],Pe=C[4],els=C[6],cub=C[7],v=valpoly(g,t,q),HH=valpoly(H,t,q),JJ=valpoly(J,t,q),L=List());for(i=1,#els,if(cub[i]!=v,next);my(W=els[i],P0=if(W==0,[0],[4*HH/W^2,-4*JJ/W^3]),Q0=ellsub(Ec,ellmul(Ec,P0,fac),Pe),N=W^((P^q.f-1)/(P-1)));if(!ellisoncurve(Ec,P0),error("bad point"));my(nv=select(k->k==N,[0..P-1]));if(#nv!=1,error("norm not prime field"));listput(L,[Q0,nv[1]]));Vec(L)};
sideinfo(P,A,CX,mode)={my(L=List(),NT=0,nt0=0);for(t=0,P,my(WL=apply(C->wdata(P,t,C),CX));if(!prod(i=1,#WL,#WL[i]),next);nt0++;my(bef=#L,target=if(t==P,-1,-t^4+(18*A+84)*t^2+(144*A+344)*t+279*A+291)%P);forvec(v=vector(#WL,i,[1,#WL[i]]),if(!mode||prod(i=1,#WL,WL[i][v[i]][2])%P==target,my(tup=vector(#WL,i,WL[i][v[i]][1]));if(!sum(j=1,#L,L[j]==tup),listput(L,tup))));if(#L>bef,NT++));[Vec(L),NT,nt0]};
pred(c,CX)={vector(#CX,i,my(Ec=CX[i][2],Q0=[0]);for(j=1,4,Q0=elladd(Ec,Q0,CX[i][5][j][c[j]+1]));Q0)};
run(mode)={my(S0=vector(256,j,vector(4,k,(j-1)\4^(k-1)%4)));for(i=1,3,my(P=[11,23,31][i],ps=Vec(idealprimedec(F,P)),aa=select(j->(j^2-j+11)%P==0,[0..P-1]));for(k=1,#aa,my(qs=select(q->nfmodpr(F,a,q)==aa[k],ps));if(sum(j=1,#qs,qs[j].f)!=4,error("bad partition"));my(CX=apply(q->pctx(P,q),qs),A=sideinfo(P,aa[k],CX,mode),old=#S0);S0=select(c->my(y0=pred(c,CX));sum(j=1,#A[1],A[1][j]==y0)>0,S0);print(["independent",mode,P,aa[k],"tuples",#A[1],"candidate reductions",old,#S0,"pre-normal local t",A[3]]);if(!#S0,return(S0))));S0};
Swithout=run(0);print(["without norm survivors",#Swithout,Swithout]);Swith=run(1);print(["joint norm survivors",#Swith,Swith]);
