rows=apply(eval,readstr("models.txt"));s=Mod(y,y^2+29);K=nfinit(y^2+29);
qnorm(a,b,c,d)=(d-a)*(b-c)/((d-c)*(b-a));
{for(i=1,#rows,C=rows[i][4];f=Polrev(apply(a->a[1]+a[2]*s,C),x);if(!poldisc(f),error("bad sextic"));if(valuation(rows[i][1],3)!=0,error("not 3-unit"));
print("x=",rows[i][1]," split residual units and norm disc factors ",factor(abs(norm(poldisc(f))),10^5));ok=0;
forprime(p=11,97,if(kronecker(-116,p)!=1,next);r=lift(sqrt(Mod(-29,p)));g=Polrev(apply(a->Mod(a[1]+a[2]*r,p),C),x);if(poldegree(g)!=6||poldegree(gcd(g,deriv(g)))!=0,next);fac=factor(g);d=lcm(vector(matsize(fac)[1],j,poldegree(fac[j,1])));F=ffgen(ffinit(p,d,'z));roots=polrootsmod(g,F);if(#roots!=6,error("six roots"));
V=Set(vector(3,j,qnorm(roots[1],roots[2],roots[3],roots[j+3])));n=0;for(a=1,6,for(b=1,6,if(b==a,next);for(c=1,6,if(c==a||c==b,next);U=Set(apply(h->qnorm(roots[a],roots[b],roots[c],h),select(h->h!=roots[a]&&h!=roots[b]&&h!=roots[c],Vec(roots))));if(U==V,n++))));if(n==1,print("geometric branch stabilizer trivial at ",p," residue sqrt(-29)=",r);ok=1;break));
if(!ok,error("no aut certificate")););}
print("PASS");
