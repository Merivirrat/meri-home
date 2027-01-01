x;y;K=bnfinit(y^2-y+226,1);if(!bnfcertify(K),error("class group"));R=bnrinit(K,idealhnf(K,6),1);print("ray invariants ",R.cyc);idx=select(i->R.cyc[i]%3==0,vector(#R.cyc,i,i));m=#idx;read("/tmp/v447-D903-source.gp");
OR=List();forprime(p=2,200,P=idealprimedec(K,p);for(j=1,#P,listput(OR,[p^(P[j].f),idealhnf(K,P[j])[1,2],p,P[j]])));OR=vecsort(Vec(OR),[1,2])[1..26];
{
for(i=1,#TARGET,T=TARGET[i][2];V=vector(3^m,j,vector(m,k,(j-1)\3^(k-1)%3));for(k=1,26,q=OR[k][1];p=OR[k][3];if(p==2||p==3,next);zz=bnrisprincipal(R,OR[k][4],0);z=vector(m,i,zz[idx[i]]%3);old=#V;V=select(w->(sum(j=1,m,w[j]*z[j])%3!=0)==(T[k]%2!=0),V);if(#V!=old,print(TARGET[i][1]," norm ",q," ray exponents ",z," parity ",T[k]%2," candidates ",old," -> ",#V));if(!#V,break));if(#V,error("C3 survives"));
);
}
