f=y^3+y^2+15*y-1;nf=nfinit(f);d=Mod(y,f);
P=x^4+2*x^3+2*x^2-4;
if(!polisirreducible(P)||polgalois(P)[1]!=24||poldisc(P)!=-13568||!polisirreducible(f),error("field"));
print("quartic Galois ",polgalois(P)," disc=",poldisc(P)," cubic disc=",nf.disc);
if(nf.disc!=-212,error("field disc"));
{for(i=1,2,
 E=ellinit([0,if(i==1,-3*d,5*d),0,if(i==1,4*d^2,8*d^2),0],nf);
 vec=vector(2,k,my(p=[5,11][k],r=[3,6][k],EE=ellinit(apply(a->subst(lift(a),y,Mod(r,p)),E[1..5])));if(subst(f,y,r)%p||EE.disc==0,error("bad place"));ellcard(EE));
 print("untwist ",i," counts at p5,11=",vec);
 if(vec!=if(i==1,[8,8],[2,12]),error("counts"));
 if(i==1,if(#nfroots(nf,x^2-d)||#nfroots(nf,x^2+7*d)||#nfroots(nf,x^2+7),error("A two-primary")));
 print("untwist ",i," torsion via exact checks = C2");
)}
