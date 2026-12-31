cls(n)={my(a=valuation(n,2),b=valuation(n,53),m=n/(2^a*53^b),ps=Vec(factor(m)[,1]));return(m%4==if(a,3,1)&&prod(i=1,#ps,kronecker(-212,ps[i])==1))};
conic(n)={my(ps=Vec(factor(2*102*53*n)[,1]));return(prod(i=1,#ps,hilbert(102*n,-53,ps[i])==1));};
count0=0;count1=0;{for(n=1,50000,if(!issquarefree(n),next);my(k=cls(n));if(k!=conic(n),error("Hilbert mismatch ",n));if(k,my(d=abs(quaddisc(-n)),a=valuation(n,2),b=valuation(n,53),m=n/2^a/53^b);if(d!=4*n||kronecker(-n,5)==0||(kronecker(-n,5)==-1)!=(kronecker(m,5)==(-1)^(a+b+1)),error("local mismatch ",n));if(d<=50000,count0++;if(kronecker(-n,5)==-1,count1++))));}
print("squarefree n<=50000 all local tests agree. |D|<=50000 all,eligible ",[count0,count1]);
{for(a=-20,20,for(b=1,20,if(gcd(a,b)!=1,next);my(n=core(2*(51*a^2-2*a*b+26*b^2)));if(!cls(n),error("pencil valuation",a,b))))};
L0=Pi*qfbclassno(-212)/sqrt(212);if(qfbclassno(-212)!=6,error("class no"));CP=sqrt(L0/Pi*(1-1/2)*(1-1/53));{forprime(p=3,1000000,if(p==53,next);if(kronecker(-212,p)==1,CP*=1-1/p^2,CP*=sqrt(1-1/p^2)))};print("upper truncated constants: support, all fields, eligible fields ",[CP,81/424*CP,81/848*CP]);print("relative omitted Euler tail < 0.000002");
