{
read("bianchi-from-hecke-mod25/source-signed.gp");
V=select(v->v[1]<=127,rowsrc);L=Set(vector(#V,i,V[i][1]));
write("bianchi-projective-quintic/trace-tables.txt",#L," ",#V);
for(i=1,#L,p=L[i];
 T=vector(p*p,k,
  a=(k-1)\p;b=(k-1)%p;F=x^5+Mod(a,p)*x+Mod(b,p);
  if(poldegree(gcd(F,deriv(F,x)))>0,10,
   fac=factormod(F,p);deg=vecsort(vector(matsize(fac)[1],j,poldegree(fac[j,1])));
   if(deg==[1,1,1,1,1] || deg==[5],4,
    if(deg==[1,1,3],1,
     if(deg==[1,2,2],0,
      if(deg==[1,1,1,2],5,
       if(deg==[1,4],7,
        if(deg==[2,3],8,error("unknown degree type ",deg)))))))
  )
 );
 write("bianchi-projective-quintic/trace-tables.txt",p," ",concat(vector(#T,k,if(T[k]==10,"X",Str(T[k])))));
);
for(i=1,#V,p=V[i][1];w=V[i][2];tr=V[i][3];val=lift(Mod(tr^2,5)/Mod(p,5))+if(kronecker(p,5)==-1,5,0);
 write("bianchi-projective-quintic/trace-tables.txt",p," ",w," ",val)
);
print("PASS ",#V," signed-projective source tests, ",#L," degree-five factor tables");
}
