default(parisizemax,2000000000);
K=bnfinit(y^2-y+8);a=Mod(y,K.pol);E=ellinit([81648*a-2083104,-70462224*a+1134930960],K);
J=ellglobalred(E)[1];
N=343;
\p 50
pols=vector(N,i,0);
forprime(p=2,N,if(p==31||matdet(J)%p==0,pols[p]=1;next);Q=idealprimedec(K,p);tr=vector(#Q,j,ellap(E,Q[j]));if(#tr==2,A=tr[1];B=tr[2];pols[p]=1-A*B*x+p*(A^2+B^2-2*p)*x^2-p^2*A*B*x^3+p^4*x^4, A=tr[1];pols[p]=(1+A*x+p^2*x^2)*(1-p^2*x^2));if(denominator(p*subst(pols[p],x,x/p))!=1,error("not integral")););
bp=vector(N,i,0);bp[1]=1;
forprime(p=2,N,cf=1/(pols[p]+O(x^(1+logint(N,p))));for(k=1,logint(N,p),bp[p^k]=polcoef(cf,k,x)););
for(n=2,N,fa=factor(n);if(matsize(fa)[1]>1,bp[n]=prod(j=1,matsize(fa)[1],bp[fa[j,1]^fa[j,2]])));
ah(n)=if(n%6==1,my(m=(n-1)/6);(3*m)!/(m!^3),0);
forprime(p=3,13,if(p==5,next);print("prime ",p," target ",bp[p]," H coeff ",ah(p)," mismatch ordinary? ",bp[p]%p!=0&&bp[p]%p!=ah(p)%p));
f=sum(n=1,N,bp[n]/n*x^n)+O(x^(N+1));
g=sum(n=1,N,ah(n)/n*x^n)+O(x^(N+1));
u=subst(serreverse(f),x,g);
forprime(p=3,13,if(p==5||bp[p]%p==0||bp[p]%p==ah(p)%p,next);for(r=1,logint(N,p),v=valuation(polcoef(u,p^r,x),p);expected=-(p^r-1)/(p-1);print([p,r,v,expected]);if(v!=expected,error("mismatch"))));
print("PASS exact coefficient valuations");
{forprime(p=3,19,
 if(bp[p]%p==0||bp[p]%p==ah(p)%p,next);
 for(k=1,p,
  my(n=1+k*(p-1));if(n>N||n>=p^2,next);
  my(mv=vecmin(vector(n,j,valuation(polcoef(u,j,x),p))),bd=if(k==1,-1,1-k));
  print(["prefix",p,k,n,mv,bd]);if(mv!=bd,error("prefix exact",p,k))
 )
)}
print("PASS all sub-p^2 initial-segment lower bounds");
