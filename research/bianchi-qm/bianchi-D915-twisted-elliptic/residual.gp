x;y;K=bnfinit(y^2-y+229,1);a=Mod(y,K.pol);
{
PM=rnfequation(K,x^2+5,1);red=polredabs(PM[1],1);al=subst(lift(PM[2]),x,red[2]);C=bnfinit(red[1],1);if(!bnfcertify(C)||al^2-al+229!=0,error("sign field cert"));print("sign field ",C.pol," K embedding ",al," class ",C.cyc);
S2=idealprimedec(C,2);S3=idealprimedec(C,3);M=idealhnf(C,1);for(j=1,#S2,M=idealmul(C,M,S2[j]));for(j=1,#S3,e=S3[j].e;M=idealmul(C,M,idealpow(C,S3[j],e+e\2+1)));
R=bnrinit(C,M,1);cy=R.cyc;idx=select(k->cy[k]%3==0,vector(#cy,k,k));m=#idx;print("ray modulus norm ",idealnorm(C,M)," ray cyc ",cy," rank3 ",m);
V=List();for(j=1,3^m-1,w=vector(m,k,j\3^(k-1)%3);if(w[1+sum(k=1,m,if(sum(l=1,k,w[l])==0,1,0))]==1,listput(V,w)));V=Vec(V);print("candidate order3 lines ",#V);
P=List();forprime(p=2,1000,Q=idealprimedec(K,p);for(i=1,#Q,pr=Q[i];H=idealhnf(K,pr);listput(P,[idealnorm(K,pr),H[1,2],pr.p,pr.f,pr])));P=vecsort(Vec(P),[1,2])[1..26];
read("/tmp/v445-D915-source.gp");T=TARGET[1][2];if(sum(i=1,#TARGET,vector(#T,j,TARGET[i][2][j]%2)!=vector(#T,j,T[j]%2)),error("parity mismatch"));
for(r=1,#P,pr=P[r][5];p=pr.p;if(p==2||p==3,next);QQ=idealprimedec(C,p);b=P[r][2];QQ=select(q->#idealprimedec(K,p)==1||idealval(C,al+b,q)>0,QQ);sz=vector(#QQ,j,QQ[j].f/pr.f);if(vecsum(sz)!=2,error("sign split type"));if(#QQ==1&&T[r]%2,error("odd trace inert sign"));
 for(j=1,#QQ,q=QQ[j];vv=bnrisprincipal(R,q,0);z=vector(m,i,vv[idx[i]]);old=#V;V=select(w->(sum(k=1,m,w[k]*z[k])%3!=0)==(T[r]%2!=0),V);print("norm ",P[r][1]," HNF ",b," rel ",q.f/pr.f," odd ",T[r]%2," lines ",old," -> ",#V));
);
print("Final lines ",V);if(#V!=1,error("not unique"));
}
