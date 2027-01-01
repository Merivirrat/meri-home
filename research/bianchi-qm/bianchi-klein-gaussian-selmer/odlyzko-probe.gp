{
read("bianchi-klein-gaussian-selmer/field-data.gp");B=nfinit(P);
C=[6,8,10,12,15,20,25,30,40,50,60,80,100];sumv=vector(#C);n=0;
forprime(p=2,200000,pr=idealprimedec(B,p);for(j=1,#pr,q=idealnorm(B,pr[j]);if(q>200000,next);n++;l=log(q);for(k=1,#C,c=C[k];sumv[k]+=4/28*sum(m=1,8,l*exp(-(m*l/c)^2)/(q^m+1)))));
print("ideal count ",n);print("rd log ",log(abs(B.disc))/28);
for(k=1,#C,c=C[k];print(c," prime term ",sumv[k]," optimistic margin ",Euler+log(4*Pi)-4.3/c^2+sumv[k]-2*c*sqrt(Pi)/56-log(abs(B.disc))/28));
}
