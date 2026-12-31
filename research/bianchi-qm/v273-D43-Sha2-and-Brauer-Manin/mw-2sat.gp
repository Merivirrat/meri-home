read("anti-rank-two.gp");read("plus-rank-two.gp");
A3=nfbasistoalg(F,0);if(!nfeltispower(F,B,2,&A3),error("not square"));A3=nfbasistoalg(F,A3);E8=ellinit([0,B],F);if(#nfroots(F,x^3+B),error("unexpected rational 2-torsion"));
G8=concat(vector(4,j,my(q=[Q1,Q3,P2,Q2][j],s=if(j<=2,scaleplus,scaleminus));[s^2*emb4(q[1]),s^3*emb4(q[2])]),[[0,A3]]);if(!vecprod(apply(q->ellisoncurve(E8,q),G8)),error("wrong common model"));
reduc(q,P0)={if(#P0==1||idealval(F,P0[1],q)<0,return([0]));apply(z->nfmodpr(F,z,q),P0)};
cvec(j,M)=vector(5,k,if(k<=4,j\M^(k-1)%M,j\M^4));
mw_sat2()={my(S0=[0..15]);forprime(p=5,1001,if(p==43,next);for(j=1,#idealprimedec(F,p),my(q=idealprimedec(F,p)[j]);if(q.f>2,next);my(ec=ellinit([0,nfmodpr(F,B,q)]),exp=ellgroup(ec)[1],proj=exp/gcd(2,exp),bs=apply(P0->ellmul(ec,reduc(q,P0),proj),G8[1..4]),N=select(m->my(v=vector(4,k,bittest(m,k-1)),z=[0]);for(k=1,4,z=elladd(ec,z,ellmul(ec,bs[k],v[k])));#z==1,S0));if(#N<#S0,print(["mod2 independence",p,j,q.f,#N]);S0=N);if(#S0==1,break(2))));if(S0!=[0],print(["not full 2-basis; kernel",S0]),print("PASS index prime to 2"));};
mw_sat2();
