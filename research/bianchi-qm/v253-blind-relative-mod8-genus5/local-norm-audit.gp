read("relative.gp");
th0=dw*(th-t0)^2+ref.a2/3;ash=ref.a4-ref.a2^2/3;DD=W8*d0;
v=select(w->nfmodpr(K,A,w)==0,Vec(idealprimedec(K,2)))[1];if(v.e!=1||v.f!=1,error("not split prime"));
Dnorm=norm(DD);
Npoly(chart)={my(Q0=if(chart,9,-ash-2*th0^2),Q1=-6*th0,Q2=if(chart,-ash-2*th0^2,9),mul=matrix(3,3,i,j,sum(h=0,2,my(q=[Q0,Q1,Q2][h+1]);polcoef(lift(q*th^(j-1)),i-1,y)*x^h)));Dnorm*matdet(mul)};
{for(chart=0,1,my(P=Npoly(chart));for(i=0,if(chart,1,3),my(u=if(chart,2*i,i),F=DD*if(chart,9-6*th0*u-(ash+2*th0^2)*u^2,9*u^2-6*th0*u-ash-2*th0^2),R=norm(F),ord=idealval(K,R,v),unit=R/2^ord,mod8=0,V=subst(P,x,u+4*x));if(polcoef(V,0,x)!=R,error("relative determinant norm mismatch"));my(bound=vecmin(vector(6,j,my(c=polcoef(V,j,x));if(c,idealval(K,c,v),10^6))));for(j=1,7,if(idealval(K,unit-j,v)>=3,mod8=j));if(bound<=ord+2||mod8==0||ord%2==0&&mod8==1,error("no constancy/norm obstruction"));print(["certified entire disk norm nonsquare",chart,u,ord,mod8,bound]);));}
print("PASS independent norm-to-Q2 certificate: all six projective disks.");
