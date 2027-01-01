x;y;z;w;
{
read("bianchi-klein-gaussian-points/models.gp");K=nfinit(w^2+1);F=subst(Fd,z,1);
M=concat(vector(7,a,vector(7,b,Mod(a-4+(b-4)*w,w^2+1))));cnt=0;hits=[];
for(j=1,#M,for(k=1,#M,
 m=M[j];n=M[k];f=subst(F,y,m*x+n);if(poldegree(f,x)!=4,next);
 fs=nffactor(K,f);if(sum(i=1,matsize(fs)[1],poldegree(fs[i,1])==2&&fs[i,2]==1)!=2,next);
 cnt++;q=fs[1,1];if(poldegree(q)!=2,q=fs[2,1]);hits=concat(hits,[[lift(m),lift(n),liftall(q)]]);print("hit ",lift(m)," ",lift(n)," ",liftall(q));
));
print("exact two irreducible quadratic factors hits ",cnt);
write("bianchi-klein-gaussian-divisors/hits.gp","Hits=",hits,";");
}
