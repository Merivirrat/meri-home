count2(p,n)={my(F=ffgen(ffinit(p,n,'z),'z),G=ffprimroot(F),t=0*F,q=p^n,c=1+#polrootsmod(x^2-34,F),Q=-2*(51*x^2-2*x+26),R=3*x^2+2*x-24);for(i=0,q-1,if(i,t=G^(i-1));c+=#polrootsmod(2*t^3+6*Q*t-3*R*t^2-Q*R,F));return(c)};
A=[[12,128,1197],[14,206,2219],[24,554,12573]];
for(i=1,3,p=[11,13,23][i];N=vector(3,n,count2(p,n));if(N!=A[i],error("mismatch",p,N));print(p," independent count ",N));
