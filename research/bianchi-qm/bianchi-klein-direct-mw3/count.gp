{
F=-x^4+7*x^3*z+3*x^2*y^2-3*x^2*z^2-6*x*y*z^2+5*x*z^3+2*y^3*z-3*y^2*z^2+2*y*z^3-4*z^4;
for(k=1,4,p=[3,5,11,17][k];N=vector(3);
 for(m=1,3,
  aa=ffgen(ffinit(p,m,w));A=vector(p^m,k,sum(j=0,m-1,((k-1)\p^j)%p*aa^j));if(#Set(A)!=p^m,error("field enumeration"));
  s=0;for(i=1,#A,xx=A[i];s+=#polrootsmod(substvec(F,[x,z],[xx,1]),aa));
  inf=sum(i=1,#A,substvec(F,[x,y,z],[A[i],1,0])==0)+(substvec(F,[x,y,z],[1,0,0])==0);N[m]=s+inf;
 );
 a=p+1-N[1];b=p^2+1-N[2];c=p^3+1-N[3];e2=(a*a-b)/2;e3=(a^3-3*a*b+2*c)/6;
 JJ=1+p^3-(1+p^2)*a+(1+p)*e2-e3;if(JJ!=[28,156,1400,4914][k],error("Jacobian order"));print("p=",p," point counts ",N," #J=",JJ);
);
print("PASS exact reduction group orders");
}
