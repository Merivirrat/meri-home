K=bnfinit(z^2+29,1);s=Mod(z,K.pol);C=[[768127920,497967400],[-2701067376,-28178136],[812011340,-189342860],[121596440,76531140],[-81729550,-5287100],[9868950,-1271970],[194716,152111]];f=Polrev(apply(a->a[1]+a[2]*s,C),x);
ck(t,m)=if(!t,error(m));
ck(bnfcertify(K)&&K.no==6,"class number");
trpow(a,q,n)={my(L=2,M=a,R);for(i=2,n,R=a*M-q*L;L=M;M=R);M};
sigres(a,p,al,m,n)={my(B=al^m*Mod(subst(lift(al),z,-z),K.pol)^n,L=trpow(a,p,144),N=p^144,M=trace(B),D=p^(6*(m+n)));(L-M)^2*N+(L-M)*(D-N)*L+(D-N)^2};
leg(u,p)=if(u==0,0,if(u^((p-1)/2)==1,1,-1));
gs=matrix(5,5);W=[0,8,12,16,24];data=List();
{forprime(p=13,53,if(kronecker(K.disc,p)!=1,next);for(j=1,2,P=idealprimedec(K,p)[j];if(idealval(K,poldisc(f),P)!=0,next);pr=nfmodprinit(K,P);g=Polrev(apply(a->nfmodpr(K,a[1]+a[2]*s,pr),C),x);ck(poldegree(g)==6,"leading");a=-(sum(k=0,p-1,leg(subst(g,x,k),p))+leg(polcoef(g,6),p))/2;ck(denominator(a)==1,"Morita");Id=idealpow(K,P,6);al=nfbasistoalg(K,bnfisprincipal(K,Id)[2]);ck(idealhnf(K,al)==Id,"principal square");listput(data,[p,P[2],a,al]);for(m=1,5,for(n=1,5,gs[m,n]=gcd(gs[m,n],sigres(a,p,al,W[m],W[n]))));));}
print("places ",#data);print(Vec(data));print("signature gcds ",gs);S=Set();for(i=1,5,for(j=1,5,ck(gs[i,j]!=0,"zero gcd");S=setunion(S,Vec(factor(abs(gs[i,j]))[,1]))));print("union ",S);
S=setunion(S,[3,29]);S=setunion(S,Set(apply(v->v[1],Vec(data))));for(i=1,#S,p=S[i];if(p==2||p==7,next);v=select(t->t[1]!=p&&kronecker(t[3]^2-4*t[1],p)==-1,Vec(data));if(#v,print("excluded ",p," by ",v[1]),error("remaining auxiliary prime",p)));

print("PASS all auxiliary primes");
