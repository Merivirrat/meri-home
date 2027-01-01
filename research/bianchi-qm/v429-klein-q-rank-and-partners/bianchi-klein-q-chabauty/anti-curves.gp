{
read("bianchi-klein-q-chabauty/anti-jmap-data.gp");
E0=ellinit([0,0,0,-1,1]);
for(i=1,2,pnt=if(i==1,[-1,-1,1],[12,-21,20]);
 jj=1728*substvec(Ja,[x,y,z],pnt)^3/(ka*substvec(Ha,[x,y,z],pnt)^7);
 R=(jj-1728)/jj;if(R<=0,error("unexpected sign"));
 f=factor(R);c4=1;
 for(k=1,matsize(f)[1],v=f[k,2];e=max(0,ceil(-v/3));if((3*e+v)%2,e++);c4*=f[k,1]^e);
 if(!issquare(c4^3*R,&c6),error("c6 square"));
 E=ellminimalmodel(ellinit([0,0,0,-c4/48,-c6/864]));
 if(E.j!=jj,error("initial j"));
 S=concat([-1],Vec(factor(abs(E.disc)*abs(E0.disc)*7)[,1]));
 print("anti point ",pnt," candidate twist prime factors ",S);
 C=vector(2^#S,k,prod(j=1,#S,if(bittest(k-1,j-1),S[j],1)));
 forprime(p=5,5000,
    if(p==7||E.disc%p==0||E0.disc%p==0,next);
    a=ellap(E,p);b=ellap(E0,p);
    if((a*a-b*b)%7,error("projective trace square mismatch"));
    C=select(d->(kronecker(d,p)*a-b)%7==0,C);
    if(#C==1,print("scalar character isolated by p=",p," d=",C[1]);break);
 );
 if(#C!=1,error("twist not isolated"));d=C[1];
 EE=ellminimalmodel(ellinit([0,0,0,-d^2*E.c4/48,-d^3*E.c6/864]));
 if(EE.j!=jj,error("final j"));
 print("curve ",i," ainvs=",Vec(EE)[1..5]," conductor=",ellglobalred(EE)[1]," disc=",EE.disc);
 n=0;forprime(p=5,20000,if(p==7||EE.disc%p==0||E0.disc%p==0,next);if((ellap(EE,p)-ellap(E0,p))%7,error("signed trace mismatch"));n++);
 print("signed mod7 trace checks ",n);
);
print("PASS exact anti-congruent curve reconstruction and scalar character isolation");
}
