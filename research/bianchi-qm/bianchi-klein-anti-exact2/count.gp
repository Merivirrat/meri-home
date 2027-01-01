{
F=-x^4 + (-2*y - 12*z)*x^3 + (-30*y^2 - 6*z^2)*x^2 + (2*y^3 + 12*z*y^2 + 18*z^2*y)*x + (-16*y^4 - 34*z*y^3 + 6*z^2*y^2 + 8*z^3*y + 3*z^4);
for(k=1,2,p=[5,11][k];N=vector(3);
for(m=1,3,
 aa=ffgen(ffinit(p,m,w));A=vector(p^m,k,sum(j=0,m-1,((k-1)\p^j)%p*aa^j));
 if(#Set(A)!=p^m,error("field enumeration"));
 s=0;for(k=1,#A,xx=A[k];s+=#polrootsmod(substvec(F,[x,z],[xx,1]),aa));
 inf=sum(k=1,#A,substvec(F,[x,y,z],[A[k],1,0])==0)+(substvec(F,[x,y,z],[1,0,0])==0);
 N[m]=s+inf;
);
if(N!=[[6,36,126],[12,122,1536]][k],error("point counts"));a=p+1-N[1];b=p^2+1-N[2];c=p^3+1-N[3];e2=(a*a-b)/2;e3=(a^3-3*a*b+2*c)/6;
JJ=1+p^3-(1+p^2)*a+(1+p)*e2-e3;if(JJ!=[156,1400][k],error("Jacobian order"));
print("PASS exact field-point counts ",N," Jac(F",p,") order ",JJ);
);
}
