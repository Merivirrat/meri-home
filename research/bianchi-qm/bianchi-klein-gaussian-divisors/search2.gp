x;y;z;w;
{
read("bianchi-klein-gaussian-points/models.gp");K=nfinit(w^2+1);F=subst(Fd,z,1);
M=concat(vector(11,a,vector(11,b,Mod(a-6+(b-6)*w,w^2+1))));
B=[1,1+ii,2,2+ii,2-ii,3,3+ii,3-ii,2+2*ii,3+2*ii,3-2*ii];cnt=0;hits=[];seen=Map();
for(h=1,#B,bb=B[h];
 for(j=1,#M,for(k=1,#M,
 m=M[j]/bb;n=M[k]/bb;key=[lift(m),lift(n)];if(mapisdefined(seen,key),next);mapput(seen,key,1);
 f=subst(F,y,m*x+n);if(poldegree(f,x)<3,next);
 fs=nffactor(K,f);for(l=1,matsize(fs)[1],if(poldegree(fs[l,1])!=2||fs[l,2]!=1,next);
 cnt++;q=fs[l,1];hits=concat(hits,[[lift(m),lift(n),liftall(q)]]);print("hit ",lift(m)," ",lift(n)," ",liftall(q)," other degree ",poldegree(f,x)-2);
 );
 ));
);
print("exact irreducible quadratic factors hits ",cnt," lines ",#seen);
write("bianchi-klein-gaussian-divisors/hits2.gp","Hits=",hits,";");
}
