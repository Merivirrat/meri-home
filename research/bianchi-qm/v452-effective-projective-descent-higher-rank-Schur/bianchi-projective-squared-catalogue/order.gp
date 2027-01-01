a;read("/tmp/v452-squared-max.gp");
{
for(i=1,#DATA,D=DATA[i][1];n=DATA[i][2];K=nfinit(a^2-if(D%4,a,0)+if(D%4,(D+1)/4,D/4));L=List();
forprime(p=2,200000,
 Q=idealprimedec(K,p);for(j=1,#Q,V=Q[j];H=idealhnf(K,V);listput(L,[p^V.f,H[1,2],p,#Q]));
 if(#L>2*n+100 && #L%20<2,A=vecsort(Vec(L),[1,2]);if(p>A[n][1],break));
);
A=vecsort(Vec(L),[1,2]);if(#A<n,error("ordering count",D));
print([D,vector(n,k,[A[k][1],A[k][3],A[k][4]])]);
);
}
