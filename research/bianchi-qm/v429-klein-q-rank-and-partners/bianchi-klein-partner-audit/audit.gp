{
read("bianchi-mod7-axis-quartic/jmap-data.gp");read("bianchi-klein-q-chabauty/anti-transform-data.gp");
Q=[12,-21,20]~;P=Aanti^-1*Q;P*=denominator(P);P/=gcd(Vec(P));
if(substvec(Fa,[x,y,z],Vec(Q))!=0||substvec(F1,[x,y,z],Vec(P))!=0,error("point"));
if(substvec(H1,[x,y,z],Vec(P))==0,error("cusp"));
jj=1728*substvec(J1,[x,y,z],Vec(P))^3/(k1*substvec(H1,[x,y,z],Vec(P))^7);
if(jj==0||jj==1728,error("exceptional j"));print("source coordinate ",P," exact j ",jj);
E=ellinit([0,0,0,-5444825294699072604486991,-5762230698120181942688679676469651930]);
if(E.j!=jj,error("j mismatch"));EE=ellminimalmodel(E);if(Vec(E)[1..5]!=Vec(EE)[1..5],error("model not minimal"));
fd=factor(abs(EE.disc));if(factorback(fd)!=abs(EE.disc)||sum(k=1,matsize(fd)[1],!isprime(fd[k,1]))>0,error("disc factor"));
print("minimal discriminant factorization ",fd);
N0=1;for(k=1,matsize(fd)[1],p=fd[k,1];R=elllocalred(EE,p);N0*=p^R[1];print("local p ",p," conductor exp ",R[1]," type ",R[2]));
if(N0!=686519210084||ellglobalred(EE)[1]!=N0,error("conductor"));print("exact conductor ",N0);
E0=ellinit([0,0,0,-1,1]);S=concat([-1],Vec(factor(abs(E.disc)*abs(E0.disc)*7)[,1]));
C=vector(2^#S,k,prod(j=1,#S,if(bittest(k-1,j-1),S[j],1)));
forprime(p=5,47,if(p==7||E.disc%p==0||E0.disc%p==0,next);a=ellap(EE,p);b=ellap(E0,p);if((a*a-b*b)%7,error("projective mismatch"));C=select(d->(kronecker(d,p)*a-b)%7==0,C);print("p ",p," a,b=",[a,b]," twist candidates ",#C));
if(C!=[1],error("signed twist"));
print("PASS exact v424-source j, minimal conductor, isolated linear lift by anti modular geometry");
}
