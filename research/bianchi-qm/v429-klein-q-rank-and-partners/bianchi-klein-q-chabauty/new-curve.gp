{
E0=ellinit([0,0,0,-1,1]);j0=-4039597907968/612012267;c4=2^5*7^2*59;c6=2^4*7*241*1171;
E=ellminimalmodel(ellinit([0,0,0,-4*c4/48,-8*c6/864]));if(E.j!=j0,error("bad j"));
print("reconstructed model ainvs=",Vec(E)[1..5]," conductor=",ellglobalred(E)[1]," disc=",E.disc);
C=vector(32,k,prod(j=1,5,if(bittest(k-1,j-1),[-1,2,3,7,23][j],1)));
forprime(p=5,200,if(p==7||p==23||E.disc%p==0,next);a=ellap(E,p);b=ellap(E0,p);C=select(d->(kronecker(d,p)*a-b)%7==0,C);if(#C==1,print("all scalar twist candidates isolated at p=",p," to ",C);break));if(C!=[1],error("scalar character not isolated"));
n=0;forprime(p=5,20000,if(p==7||p==23||E.disc%p==0,next);a=ellap(E,p);b=ellap(E0,p);if((a-b)%7,error("mod7 signed trace disagreement"));n++);
print("signed mod7 trace checks ",n," at good primes <=20000");
print("PASS reference congruence control, exact j and signed trace validation");
}
