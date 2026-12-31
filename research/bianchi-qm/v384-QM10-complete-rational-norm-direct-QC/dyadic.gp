Em=ellminimalmodel(E,&tr);v=idealprimedec(F,2)[2];if(v.f!=2||v.e!=1,error("place"));
D=(h*x-1)^2;NN=31/3*h*x-20*D;AA=NN^4-Em.b4*NN^2*D^2-2*Em.b6*NN*D^3-Em.b8*D^4;BB=(31/3)^2*normcurve(x)*D;
empty=0;good=0;bad=0;
dyt(a,n)={my(f=normcurve(a),vf=valuation(f,2),vd=min(n,idealval(F,subst(BB,x,a),v)),vs=min(n,idealval(F,subst(AA-BB,x,a),v)));if(vf+3<=n&&lift(Mod(f/2^vf,8))!=1,empty++;return());if(vf+1<=n&&vf%2,empty++;return());if(vs<n&&vs<=vd,good++;return());if(n>=18,print("unresolved ",a,n,vs,vd);bad++;return());dyt(a,n+1);dyt(a+2^n,n+1);};
dyt(1,1);print("dyadic good/empty/unresolved ",[good,empty,bad]);
