{
read("bianchi-mod5-paley-conic/d3-reduced.gp");
Knf=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
read("bianchi-mod5-paley-conic/d3-conic-data.gp");
u=varhigher("u",y);
for(k=1,2,
 V=if(k==1,Vr1,Vr2);G=if(k==1,Gr1,Gr2);
 P=if(k==1,[-2,0,1]~,[-3,-2,3-2*ww]~);
 if(P~*G*P!=0 || P[3]==0,error("bad conic point"));
 Ddir=[u,1,0]~;
 param=(Ddir~*G*Ddir)*P-2*(P~*G*Ddir)*Ddir;
 if(param~*G*param!=0,error("bad parametrization"));
 fvec=V*param;f=sum(i=1,6,fvec[i]*x^(2*i-1));
 N=polresultant(pk,f,x);if(poldegree(N,u)!=24,error("bad cusp norm degree ",poldegree(N,u)));
 D=N/gcd(N,deriv(N,u));D=D/pollead(D,u);
 if(poldegree(D,u)!=12 || N/pollead(N,u)!=D^2,error("norm not square"));
 H=132*D*deriv(deriv(D,u),u)-121*deriv(D,u)^2;
 J=20*deriv(D,u)*H-12*D*deriv(H,u);
 if(poldegree(H,u)>20 || poldegree(J,u)>30 || H==0 || J==0,error("bad covariants"));
 if(gcd(D,H)!=1 || gcd(D,J)!=1 || gcd(H,J)!=1,error("bad branch"));
 L=matrix(61,2,i,j,polcoef(if(j==1,D^5,J^2),i-1,u));
 rhs=vector(61,i,polcoef(H^3,i-1,u))~;
 cc=matinverseimage(L,rhs);
 if(#cc!=2 || L*cc!=rhs || !cc[1] || !cc[2],error("no Klein identity"));
 if(H^3!=cc[1]*D^5+cc[2]*J^2,error("Klein identity exact"));
 jnum=1728*H^3; jden=cc[1]*D^5;
 print("case ",k," D=",D);
 print("identity coeffs ",Vec(cc)," degrees ",[poldegree(H,u),poldegree(J,u)]);
 print("j(0)=",subst(jnum,u,0)/subst(jden,u,0));
 write("bianchi-mod5-paley-conic/d3-jmap-data.gp","D",k,"=",subst(D,u,x),";");
 write("bianchi-mod5-paley-conic/d3-jmap-data.gp","H",k,"=",subst(H,u,x),";");
 write("bianchi-mod5-paley-conic/d3-jmap-data.gp","c",k,"=",cc[1],";");
);
print("PASS both source-only j maps");
}
