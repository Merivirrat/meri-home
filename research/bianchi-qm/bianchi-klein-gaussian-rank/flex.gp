x;y;z;t;w;
{
read("bianchi-klein-gaussian-points/models.gp");F=Fd;
V=[x,y,z];H=matdet(matrix(3,3,i,j,deriv(deriv(F,V[i]),V[j])));
if(poldegree(gcd(substvec(F,[y,z],[1,0]),substvec(H,[y,z],[1,0])))>0 || substvec(F,[x,y,z],[1,0,0])==0,error("infinity flex"));
f=subst(F,z,1);h=subst(H,z,1);rel=polresultant(f,h,y);rel/=pollead(rel,x);
if(poldegree(rel)!=24,error("flex degree"));
K=nfinit(w^2+1);fac=nffactor(K,rel);print("relative flex factor degrees ",vector(matsize(fac)[1],i,[poldegree(fac[i,1]),fac[i,2]]));
if(matsize(fac)[1]!=1||fac[1,2]!=1,error("flex poly"));
\\ Choose a variable t with priority higher than w but lower than y? use x itself then substitute y gcd.
P=subst(rel,x,t);X=Mod(t,P);
sy=gcd(subst(f,x,X),subst(h,x,X));print("gcd y degree ",poldegree(sy,y));
if(poldegree(sy,y)!=1,error("not linear"));Y=-polcoef(sy,0,y)/polcoef(sy,1,y);
if(substvec(F,V,[X,Y,1])!=0 || substvec(H,V,[X,Y,1])!=0,error("bad flex"));
write("bianchi-klein-gaussian-rank/flex-data.gp","P=",liftall(P),";\nY0=",liftall(Y),";");
print("PASS exact relative degree24 flex field");
}
