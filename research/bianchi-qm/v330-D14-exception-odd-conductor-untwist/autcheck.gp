w=Mod(y,y^2+29);C=[[-12750385648,752242904],[3549580776,-873176472],[-2680387220,937597360],[-826728980,-308070840],[266808430,96632410],[-183303414,1347108],[913132,-2951961]];
qnorm(a,b,c,d)=(d-a)*(b-c)/((d-c)*(b-a));
{forprime(p=11,31,if(kronecker(-116,p)!=1||p==13||p==29,next);ss=lift(sqrt(Mod(-29,p)));g=Polrev(apply(a->Mod(a[1]+a[2]*ss,p),C),x);F=ffgen(ffinit(p,3,'z));roots=polrootsmod(g,F);if(#roots!=6,error("six roots"));
V=Set(vector(3,j,qnorm(roots[1],roots[2],roots[3],roots[j+3])));n=0;
for(i=1,6,for(j=1,6,if(j==i,next);for(k=1,6,if(k==i||k==j,next);U=Set(apply(h->qnorm(roots[i],roots[j],roots[k],h),select(h->h!=roots[i]&&h!=roots[j]&&h!=roots[k],Vec(roots))));if(U==V,n++))));print("p ",p," stabilizer ",n));}
if(n!=1,error("last geometric stabilizer"));print("PASS");
