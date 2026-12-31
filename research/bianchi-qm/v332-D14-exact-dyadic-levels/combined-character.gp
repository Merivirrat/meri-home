read("three-torsion-cert.gp");
if(!bnfcertify(K),error("class group"));
Q=idealprimedec(K,29)[1];F=Mat([P,5;Q,1]);R=bnrinit(K,idealmul(K,idealpow(K,P,5),Q),1);cy=R.cyc;w=[21,3,0];if(cy!=[168,4,2],error("ray basis"));
M=bnrgaloismatrix(R,-y);ns=vector(#cy,i,idealnorm(K,R.gen[i]));etav=apply(v->kronecker(-8,numerator(v))*kronecker(-8,denominator(v)),ns);if(vector(#cy,j,frac((vector(#cy,i,w[i]/cy[i])*(M-matid(#cy)))[j]))!=apply(v->(1-v)/4,etav),error("ray equation"));
pi=1+s; if(idealval(K,pi,P)!=1||idealval(K,bnrconductor(R,2*w)[1],P)!=0,error("local xi quadratic"));
{for(m=1,5,seen=Set();for(k=0,2^(5-m)-1,t=sum(j=0,4-m,bittest(k,j)*pi^j);u=1+pi^m*t;a=idealchinese(K,F,[u,1]);vc=bnrisprincipal(R,a,0);r=frac(sum(i=1,#cy,w[i]*vc[i]/cy[i]));if(r!=0&&r!=1/2,error("not quadratic on units"));ch=if(r==0,1,-1);hil=nfhilbert(K,z0,u,P);seen=setunion(seen,[ch*hil]));print("U",m," combined signs ",seen);if(seen!=if(m<=3,[-1,1],[1]),error("unit conductor")););}
print("combined conductor exp 4 PASS");print("Bianchi level norm ",2^10*49^2," classical level ",2^6*7^2*29^2);
M0=idealmul(K,idealpow(K,P,5),Q);B=abs(K.disc)*idealnorm(K,M0);QF=bnfinit(z,1);RQ=bnrinit(QF,B,1);MB=idealintersect(K,M0,idealhnf(K,B));RB=bnrinit(K,MB,1);n=#RB.cyc;CQ=RQ.cyc;
NM=Mat(vector(n,i,bnrisprincipal(RQ,idealnorm(K,idealhnf(K,RB.gen[i])),0)));KM=Mat(vector(n,i,bnrisprincipal(R,idealhnf(K,RB.gen[i]),0)));target=vector(n,j,frac(sum(i=1,#cy,2*w[i]*KM[i,j]/cy[i])));Cs=bnrchar(RQ,NM,target);if(#Cs!=1,error("unique even determinant lift"));ch=Cs[1];Nc=bnrconductor(RQ,ch);if(Nc!=[Mat(116),[0]],error("det conductor"));print("even determinant character ",ch," conductor ",Nc);
