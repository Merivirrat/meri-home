{
read("bianchi-klein-gaussian-points/models.gp");F=Fd;
forprime(p=5,37,
 if(p%4!=1,next);
 rr=lift(polrootsmod(w^2+1,p));for(k=1,#rr,r=rr[k];
 FF=subst(lift(F),w,r);G=vector(3,j,deriv(FF,[x,y,z][j]));
 N=vector(3);
 for(m=1,3,
 aa=ffgen(ffinit(p,m,v));A=vector(p^m,j,sum(l=0,m-1,((j-1)\p^l)%p*aa^l));
 s=0;for(j=1,#A,xx=A[j];s+=#polrootsmod(substvec(FF,[x,z],[xx,1]),aa));
 inf=sum(j=1,#A,substvec(FF,[x,y,z],[A[j],1,0])==0)+(Mod(substvec(FF,[x,y,z],[1,0,0]),p)==0);
 N[m]=s+inf;
 );
 a=p+1-N[1];b=p^2+1-N[2];c=p^3+1-N[3];e2=(a*a-b)/2;e3=(a^3-3*a*b+2*c)/6;nn=1+p^3-(1+p^2)*a+(1+p)*e2-e3;
 print(p," i=",r," N=",N," #J=",nn," factors=",factor(nn));
 );
);
}
