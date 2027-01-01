{
x;y;z;w;
read("bianchi-mod7-gaussian/jmap-data.gp");
K=nfinit(w^2+1);a=-2-ii;b=-1-ii;jref=1728*4*a^3/(4*a^3+27*b^2);nall=0;
print("reference j=",jref);
for(k=1,2,F=if(k==1,F1,F2);H=if(k==1,H1,H2);J=if(k==1,J1,J2);cc=if(k==1,k1,k2);
 Q=1728*J^3-jref*cc*H^7;
 L=List(); Fa=subst(F,z,1);Qa=subst(Q,z,1);
 print("orientation ",k," start affine resultant");
 rs=polresultant(Fa,Qa,x);if(rs==0,error("identically zero resultant"));
 print("resultant degree ",poldegree(rs,y)," start rational roots");
 yr=nfroots(K,subst(rs,y,x));
 for(i=1,#yr,ee=yr[i];gx=gcd(subst(Fa,y,ee),subst(Qa,y,ee));if(poldegree(gx)>0,xr=nfroots(K,gx);for(j=1,#xr,pt=[xr[j],ee,1];if(substvec(F,[x,y,z],pt)!=0 || substvec(Q,[x,y,z],pt)!=0 || substvec(H,[x,y,z],pt)==0,error("invalid point"));listput(L,pt))));
 gx=gcd(substvec(F,[y,z],[1,0]),substvec(Q,[y,z],[1,0]));if(poldegree(gx)>0,xr=nfroots(K,gx);for(j=1,#xr,pt=[xr[j],1,0];if(substvec(F,[x,y,z],pt)==0 && substvec(Q,[x,y,z],pt)==0 && substvec(H,[x,y,z],pt)!=0,listput(L,pt))));
 pt=[1,0,0];if(substvec(F,[x,y,z],pt)==0 && substvec(Q,[x,y,z],pt)==0 && substvec(H,[x,y,z],pt)!=0,listput(L,pt));
 V=Set(Vec(L));print("rational target-j fiber points ",k," ",V);
 for(i=1,#V,pt=V[i];if(1728*substvec(J,[x,y,z],pt)^3/(cc*substvec(H,[x,y,z],pt)^7)!=jref,error("j exact")));
 nall+=#V;
);
if(nall!=1,error("expected one paired orientation point by full image"));
print("PASS exact complete rational j-reference fiber (posthoc)");
}
