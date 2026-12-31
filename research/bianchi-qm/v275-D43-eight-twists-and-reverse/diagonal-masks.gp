read("diagonal-reverse.gp");
cvp(e,p)={for(i=0,p-1,if(i==e,return(i)));error("not prime field")};
{forprime(p=7,500,if(p%3!=1,next);for(j=1,#idealprimedec(F0,p),my(q=idealprimedec(F0,p)[j]);if(q.f!=1||idealval(F0,Aa,q)<0||idealval(F0,Ba,q)<0,next);my(a1=cvp(nfmodpr(F0,Aa,q),p),b1=cvp(nfmodpr(F0,Ba,q),p),bs=apply(v->cvp(nfmodpr(F0,v,q),p),F0.zk));if(!a1||!b1,next);print("MASK ",p," ",a1," ",b1," ",bs[1]," ",bs[2]," ",bs[3]," ",bs[4])));}
