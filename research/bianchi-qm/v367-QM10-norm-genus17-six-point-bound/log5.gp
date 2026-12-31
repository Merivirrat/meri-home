p5=5;N=2;fq=ffinit(5,6,'v);GF=ffgen(fq,'v);Y=varhigher("Y",v);hs=polrootsmod(Y^3-3,GF);ks=polrootsmod(Y^3-3*Y-286/81,GF);Kpol=lift(fq);R=Mod(Mod(1,5^N)*v,Mod(1,5^N)*Kpol);
liftf(w)=0*R+subst(eval(Str(w)),'v,R);
invr(w)=(w+0*R)^(5^(N-1)*(5^6-1)-1);
hh=apply(t->my(w=liftf(t));w-(w^3-3)*invr(3*w^2),hs);kk=apply(t->my(w=liftf(t));w-(w^3-3*w-286/81)*invr(3*w^2-3),ks);
params(h,k)={my(q=h^2-k*h+1,a=-27*q,A=2*a*(7-k^2),B=a^2*(k^2-1)^2);[A,B]};
W=Map();
dpn(n)={my(o);if(mapisdefined(W,n,&o),return(o));my(m=n\2,k);if(n%2,k=dpn(m+2)*dpn(m)^3-dpn(m-1)*dpn(m+1)^3,k=dpn(m)*i2y*(dpn(m+2)*dpn(m-1)^2-dpn(m-2)*dpn(m+1)^2));mapput(W,n,k);k};
reduce5(w)=subst(lift(lift(w)),v,GF);
quo5(w)={my(a=lift(lift(w)));for(j=0,5,if(lift(polcoef(a,j))%5,error("not formal")));subst(sum(j=0,5,lift(polcoef(a,j))/5*v^j),v,GF)};
M=1;for(i=1,3,for(j=1,3,co0=params(hs[i],ks[j]);E0=ellinit([0,co0[1],0,co0[2],0],GF);M=lcm(M,ellcard(E0))));print("common multiple ",M);
J=matrix(3,9);L=vector(9);
{for(i=1,3,for(j=1,3,h=hh[i];k=kk[j];q=h^2-k*h+1;a=-27*q;A=2*a*(7-k^2);B=a^2*(k^2-1)^2;u=h+invr(h);x0=a*(k+1)^2*(u+2)*invr(u-2);w=4*(h-invr(h))*invr(h);y0=4*a*(k+1)^2*w*invr((u-2)^2);if(y0^2!=x0^3+A*x0^2+B*x0,error("ell point"));i2y=invr(2*y0);b2=4*A;b4=2*B;b6=0;b8=-B^2;W=Map();mapput(W,0,0*R);mapput(W,1,1+0*R);mapput(W,2,2*y0);mapput(W,3,3*x0^4+b2*x0^3+3*b4*x0^2+b8);mapput(W,4,(2*y0)*(2*x0^6+b2*x0^5+5*b4*x0^4+10*b8*x0^2+b2*b8*x0+b4*b8));
pm=dpn(M);ph=x0*pm^2-dpn(M-1)*dpn(M+1);om=(dpn(M+2)*dpn(M-1)^2-dpn(M-2)*dpn(M+1)^2)*i2y/2;if(reduce5(om)==0,error("nongeneric origin"));L[3*i-3+j]=quo5(-ph*pm*invr(om));h0=hs[i];k0=ks[j];q0=h0^2-k0*h0+1;r1=(2*h0^2-k0*h0)/q0;co1=r1/2;co2=(h0^2/q0-co1^2)/2;J[,3*i-3+j]=Col([1,co1,co2])*(-h0/8);))}
print("orders 0..2 rank ",matrank(J)," with known logarithm ",matrank(matconcat([J;Mat(L)])));print("scaled log ",L);
