{
F=-x^4 + (-2*y - 12*z)*x^3 + (-30*y^2 - 6*z^2)*x^2 + (2*y^3 + 12*z*y^2 + 18*z^2*y)*x + (-16*y^4 - 34*z*y^3 + 6*z^2*y^2 + 8*z^3*y + 3*z^4);
V=[x,y,z];H=matdet(matrix(3,3,i,j,deriv(deriv(F,V[i]),V[j])));H/=content(H);
if(poldegree(gcd(substvec(F,[y,z],[1,0]),substvec(H,[y,z],[1,0])))>0 || substvec(F,[x,y,z],[1,0,0])==0,error("infinity flex"));
f=subst(F,z,1);h=subst(H,z,1);rel=polresultant(f,h,y);rel/=content(rel);print("flex resultant degree ",poldegree(rel)," irreducibility ",polisirreducible(rel));print(rel);
if(poldegree(rel)!=24 || !polisirreducible(rel),error("flex poly"));
P=subst(rel,x,w);X=Mod(w,P);
sy=gcd(subst(f,x,X),subst(h,x,X));print("gcd y degree ",poldegree(sy,y)," ",poldegree(sy,x));
if(poldegree(sy,y)!=1,error("not linear"));Y=-polcoef(sy,0,y)/polcoef(sy,1,y);
if(substvec(F,V,[X,Y,1])!=0 || substvec(H,V,[X,Y,1])!=0,error("bad flex"));
write("bianchi-klein-q-anti-generators/flex-data.gp","P=",P,";\nY0=",lift(Y),";");
print("PASS exact degree24 flex field");
}
