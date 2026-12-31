read("dual.gp");
st=select(r->r!=s,nfroots(F,pF))[1];if(subst(G3,x,st)!=0,error("second cusp"));Vg=subst(G3,x,x+st);AA=polcoef(Vg,1);BB=polcoef(Vg,2);CC=polcoef(Vg,3);if(polcoef(Vg,0)!=0||16*AA^2*(BB^2-4*AA*CC)!=bJ,error("flex normalization"));dscale=scale0;
cb(h,q)=(!h||q%3==2||h^((q-1)/3)==1);
testim(q,xp,n)={my(one=n^0,h=x^3-9*xp*x^2+4*n^2,Ff=factor(h));for(j=1,matsize(Ff)[1],if(poldegree(Ff[j,1])==1,my(xx=-polcoef(Ff[j,1],0));if(issquare(xx^3+n^2),return(1))));0};
ftsign(q,X,Y,n)={if(!Y||testim(q,X,n),return(0));my(h=x^3-9*X*x^2+4*n^2,z=Mod(x,h),v=27*Y*z^3/(z^3-8*n^2));if(v^2!=z^3+n^2,error("isogeny y lift"));my(a=2*n*(n-v)/z^2,b=2*n*(n+v)/z^2);if(z^q==a,return(1));if(z^q==b,return(2));error("Frobenius sign");};
ctxt(P)={my(T=[s,st,AA,BB,CC,dscale,nu,D9],v=apply(x->nfmodpr(F,x,P),T),Aq=bnrisprincipal(BR,P,0));[idealnorm(F,P),v,lift(Mod(Mat(vector(#ix,i,Aq[ix[i]])),3)*NX)]};
mk(k,inf,T)={my(q=T[1],U=T[2],st=U[2],A=U[3],B=U[4],C=U[5],d=U[6],n=U[7]);if(!inf&&k==st,return(1));my(u=if(inf,0,1/(k-st)),v3=A*u^2+B*u+C,W=0);if(!ispower(v3,3,&W),return(0));my(R=if(!W||q%3==2,[W],my(zz=(-1+sqrt(-3*n^0))/2);[W,W*zz,W*zz^2]),m=0);for(i=1,#R,my(X=4*A*R[i]/d^2,Y=4*A*(2*A*u+B)/d^3);if(Y^2!=X^3-n^2/27,error("bad flex map",k,q));m=bitor(m,2^ftsign(q,X,Y,n)));m};
goodsource(k,inf,CS,p)={for(c=1,p-1,if(prod(j=1,#CS,cb(c*CS[j][2][8]*if(inf,1,k-CS[j][2][1]),CS[j][1])),return(1)));0};
poss=vector(9,i,Col([(i-1)%3,(i-1)\3]));ncheck=0;
onepr(p,P0)={my(r=idealhnf(Kz,P0)[1,2],ps=select(Q->nfmodpr(F,aT+r,Q)==0,Vec(idealprimedec(F,p))));if(!prod(j=1,#ps,prod(i=1,4,idealval(F,[AA,CC,dscale,nu][i],ps[j])==0)),return());my(CS=apply(ctxt,ps),allow=List());for(k=0,p,if(goodsource(k,k==p,CS,p),my(ms=vector(#CS,j,mk(k,k==p,CS[j])));if(vecprod(ms),listput(allow,[k,ms]))));my(old=#poss);poss=select(v->sum(h=1,#allow,prod(j=1,#CS,bittest(allow[h][2][j],(CS[j][3]*v)[1]%3)))>0,poss);ncheck++;if(#poss<old||p==73,print(["sieve",p,r,apply(q->q[1],CS),#allow,old,#poss,poss]));};
forprime(p=5,300,my(PS=idealprimedec(Kz,p));for(i=1,#PS,if(PS[i].f==1,onepr(p,PS[i])));if(!#poss,break));print(["dual final",ncheck,poss]);

