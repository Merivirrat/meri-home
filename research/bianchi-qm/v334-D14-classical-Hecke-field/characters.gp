K=bnfinit(y^2+29,1);P=idealprimedec(K,2)[1];Q=idealprimedec(K,29)[1];M0=idealmul(K,idealpow(K,P,5),Q);R=bnrinit(K,M0,1);cy=R.cyc;w=[21,3,0];
B=abs(K.disc)*idealnorm(K,M0);QF=bnfinit(z,1);RQ=bnrinit(QF,B,1);CQ=RQ.cyc;ch=[3248,1];
{forprime(p=11,300,if(p==13||p==29||p==43,next);m=bnrisprincipal(RQ,p,0);o=4*frac(sum(i=1,#CQ,ch[i]*m[i]/CQ[i]));for(j=1,#idealprimedec(K,p),v=idealprimedec(K,p)[j];m=bnrisprincipal(R,v,0);k=8*frac(sum(i=1,#cy,w[i]*m[i]/cy[i]));print([p,v.f,if(v.f==1,-v[2][1]/v[2][2]%p,0),k,o])));}
