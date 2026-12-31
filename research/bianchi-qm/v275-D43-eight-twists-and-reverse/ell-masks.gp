read("sigma.gp");
EP=ellinit([0,nu0^2],F0);EM=ellinit([0,nu0^2*(-43)^3],F0);MP=ellminimalmodel(EP,&trsP);MM=ellminimalmodel(EM,&trsM);print(["models",MP[1..5],MM[1..5]]);
cvp(v,p)={for(i=0,p-1,if(v==i,return(i)));error("not prime field")};
{forprime(p=5,401,if(p==43,next);for(j=1,#idealprimedec(F0,p),my(q=idealprimedec(F0,p)[j]);if(q.f!=1,next);my(bs=apply(v->cvp(nfmodpr(F0,v,q),p),F0.zk));for(k=1,2,my(ee=if(k==1,MP,MM),cc=vector(5,i,cvp(nfmodpr(F0,ee[i],q),p)));if(idealval(F0,ee.disc,q),next);print("MASK ",k," ",p," ",cc[1]," ",cc[2]," ",cc[3]," ",cc[4]," ",cc[5]," ",bs[1]," ",bs[2]," ",bs[3]," ",bs[4]))));}
