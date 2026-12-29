\\ Rational-point-only sieve via the anti-trace map C(Q) -> E_d(F).
\\ At each rational prime with a degree-one cubic-resolvent place, compute
\\ its exact rational functions over the residue field, even if w nonsquare.
Delta=-129; jg=256/729;Pg=y^3+9*y-8;nfg=nfinit(Pg);
bg(v)=nfbasistoalg(nfg,Col(v));
zg=32*Mod(y,Pg)/81;
m0g=nfroots(nfg,x^2-(-3*zg^2-16*jg)/Delta)[1];
d1g=bg([-25,0,8]);g1g=bg([13,3,8])*4/9;
pts=[[bg([-33,-6,15]),bg([288,-126,0])],[bg([-9/2,1/2,5/4]),bg([393/4,13/4,-271/8])],[0,0],[d1g,0]];
ev(a,b)=subst(lift(a),y,b);
normneg(j,b,c,d)=j*(16*b^4+48*b^3*d*j-32*b^2*d^2*j-32*b*c^3*j+64*b*c^2*d*j+72*b*c*d^2*j^2-32*b*d^3*j^2-16*c^4*j-96*c^3*d*j^2+120*c^2*d^2*j^2-64*c*d^3*j^2+3*d^4*j^3+16*d^4*j^2)/16;
phifun(j,z,m,b,c,d)={
 my(A=b+d*z/2,B=c-d*j/z,D,U,Vcoef,X,Ycoef,X1,Y1);
 D=-2*z*(A^2+z*B^2)-16*j*A*B-2*m*(A^2-z*B^2);U=(-4*z^2*A*B-8*j*(A^2+z*B^2))/D;Vcoef=8*z/D;
 X=-U^2;Ycoef=-U*Vcoef;X1=X-z+z^2/X;Y1=Ycoef*(1-z^2/X^2);[X1,Y1]
};
evalpt(F,xx,yy,t,vv)={
 my(dn=denominator(xx),dy=denominator(yy),X,Y);
 if(subst(dn,x,t)==0,return([0]));
 if(subst(dy,x,t)==0,error("Y pole with finite X"));
 X=subst(xx,x,t);Y=subst(yy,x,t)*vv;[X,Y]
};
toint(t,p)={
 my(a=lift(t));
 if(type(a)=="t_FFELT",for(i=0,p-1,if(a==i,return(i)));error("not base field"));
 if(type(a)=="t_POL",if(poldegree(a)>0,error("not basefield"));a=polcoef(a,0));
 lift(Mod(a,p))
};
keypt(P,p)=if(#P==1,[0],[toint(P[1],p),toint(P[2],p)]);
place(p,h)={
 my(j=Mod(jg,p),z=ev(zg,Mod(h,p)),m0=ev(m0g,Mod(h,p)),d1=ev(d1g,Mod(h,p)),g1=ev(g1g,Mod(h,p)),w,m,g,F,b,c,d,Qp,Qm,S,X,Y,Xinf,Yinf,fp,k,Es,card,gens,rows=List(),vv,pt,ext,tt);
 if(z*d1*g1*m0==0,return(0));
 if(issquare(Mod(Delta,p)),w=sqrt(Mod(Delta,p)),ext=ffgen(ffinit(p,2,'t));w=sqrt(Delta+0*ext));
 m=w*m0;g=g1/w;
 b=4*x^2+3*j;c=4*x*(3*x-2);d=4*(3*x-2);F=normneg(j,b,c,d);
 if(poldegree(F)!=8||poldegree(gcd(F,deriv(F)))!=0,return(0));
 Qp=phifun(j,z,m,b,c,d);Qm=phifun(j,z,-m,b,c,d);
 if(Qm[1]!=Qp[1]||Qm[2]!=-Qp[2],error("m descent identity"));
 X=Qp[1]/g^2; Y=Qp[2]/g^3;
 if(F*Y^2!=X*(X-d1)*(X+3*d1),error("anti-trace rational map"));
 Xinf=subst(X,x,1/x);Yinf=subst(Y,x,1/x)/x^4;
 Es=ellinit([0,2*d1,0,-3*d1^2,0]);card=ellcard(Es,p);
 if(valuation(card,2)<3,return(0));
 gens=vector(4,k,keypt([ev(pts[k][1],Mod(h,p)),ev(pts[k][2],Mod(h,p))],p));
 for(t=0,p-1,tt=Mod(t,p);if(issquare(subst(F,x,tt),&vv),
  pt=evalpt(F,X,Y,t,lift(vv));listput(rows,keypt(pt,p));
  if(vv!=0,pt=evalpt(F,X,Y,t,-lift(vv));listput(rows,keypt(pt,p)));
 ));
 if(issquare(polcoef(F,8),&vv),pt=evalpt(F,Xinf,Yinf,0,lift(vv));listput(rows,keypt(pt,p));if(vv!=0,pt=evalpt(F,Xinf,Yinf,0,-lift(vv));listput(rows,keypt(pt,p))));
 print("PLACE ",[p,h,toint(d1,p),card,gens,Set(Vec(rows))]);
 return(1);
};
for(ip=1,3,p=[31,71,743][ip];hs=polrootsmod(Pg,p);if(#hs!=1,error("bad prime type"));if(!place(p,lift(hs[1])),error("bad place")));
