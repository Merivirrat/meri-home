read("fast.gp");
G0=vector(4,i,polcoef(g,4-i));[la,lb,lc,ld]=G0;hes=(lb^2-3*la*lc)*x^2+(lb*lc-9*la*ld)*x+lc^2-3*lb*ld;rh=nfroots(F,hes);if(#rh!=2,error("nonsplit Hessian"));[u,v]=Vec(rh);bb=subst(g,x,u)/(u-v)^3;aa=subst(g,x,v)/(v-u)^3;
if(g!=aa*(x-u)^3+bb*(x-v)^3,error("not diagonal"));dt=u-v;if((108*aa*bb*dt^3)^2!=(a3*sc^3)^2,error("diagonal discriminant"));
cl1=-2*a3;clC=-2*a3*bb;sg=vector(2,j,prod(k=1,n,G[k]^lift(SP[k,j])));
sqbits(d)={for(i=0,2,for(j=0,2,if(nfeltispower(F,d/(sg[1]^i*sg[2]^j),3),return([i,j]))));error("outside Selmer");};
bc=sqbits(clC);bt=sqbits(cl1);print(["binary cubic-cover class, order3 torsion class, dimension",bc,bt,matrank(Mod(Mat([Col(bc),Col(bt)]),3)),"torsion groups E,Ep",elltors(E)[1..2],elltors(Ep)[1..2]]);
