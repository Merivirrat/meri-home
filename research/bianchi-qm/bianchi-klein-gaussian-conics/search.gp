x;y;z;w;
{
read("bianchi-klein-gaussian-points/models.gp");K=nfinit(w^2+1);F=subst(Fd,z,1);
M=concat(vector(5,a,vector(5,b,Mod(a-3+(b-3)*w,w^2+1))));
cnt=0;hits=[];N=0;
for(j=1,#M,m=M[j];if(m==0,next);
 for(k=1,#M,n=M[k];
  for(l=1,#M,c=M[l];
   Y=m*x^2+n*x+c;f=subst(F,y,Y);if(poldegree(f,x)<4,next);N++;
   fs=nffactor(K,f);for(h=1,matsize(fs)[1],dd=poldegree(fs[h,1]);if(dd<2||dd>3||fs[h,2]!=1||dd==poldegree(f,x),next);
    cnt++;hits=concat(hits,[[liftall(Y),liftall(fs[h,1])]]);print("hit deg ",dd," y=",liftall(Y)," factor ",liftall(fs[h,1]));
   );
  );
 );
);
print("tested ",N," exact degree 2 or3 factors ",cnt);
write("bianchi-klein-gaussian-conics/hits.gp","Hits=",hits,";");
}
