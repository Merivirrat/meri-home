F0=y^2-286/243*y+1/9;al=Mod(y,F0);be=286/243-al;
rt(A,t,w)={my(u=A*w^2-t^2,v=2*t*(w-t),l=2*w*(w-t),d0=u^2+2*A*v*l,d1=2*u*v+A*l^2,d2=v^2+2*u*l);if(d2!=d1,error("conic"));[d0-A*d2,d0-d1]};
A=rt(al,x,1);B=rt(be,x,1);eq=A[1]*B[2]-A[2]*B[1];eq=liftall(eq);Q=polcoef(eq,1,y);if(Q==0,error("not an equation"));print("rational t ",factor(Q));print("roots ",nfroots(,Q));print("infinity deg ",poldegree(Q));
