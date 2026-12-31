read("mod9.gp");
P=select(q->q.e==6,Vec(idealprimedec(T,3)))[1];Q=select(q->q.e==2,Vec(idealprimedec(T,3)))[1];Th=3*th;pf=subst(cp,x,x/3)*81;
pi=nfbasistoalg(T,P[2]);if(idealval(T,pi,P)!=1,error("uniformizer"));G=idealstar(T,idealpow(T,P,10),2);C=G.cyc;ind=select(i->C[i]%3==0,[1..#C]);print(["local cyclic",C,ind]);
cl(v)={my(k=idealval(T,v,P),vv=v/pi^k,h=ideallog(T,vv,G));Col(concat([k%3],vector(#ind,i,h[ind[i]]%3)))};
PK=idealprimedec(K,3)[1];GK=idealstar(K,idealpow(K,PK,4),2);sk=concat([a],apply(g->nfbasistoalg(K,g),GK.gen));print(["K local scalar generators",GK.cyc,sk]);CS=apply(g->cl(subst(lift(g),z,aT)),sk);M=Mod(Mat(CS),3);print(["scalar rank",matrank(M),lift(M)]);
flag(w)=matrank(concat(M,Mod(cl(w),3)))==matrank(M);
rep(n)={my(v=0);for(i=0,4,v+=(n%3)*aT^i;n=n\3);v};
maxv=0;hit=List();for(i=0,242,my(t=rep(i),v=idealval(T,t-Th,P));maxv=max(maxv,v);if(flag(D9*(t-Th)),listput(hit,[i,v])););print(["integral quotient hits",#hit,Vec(hit),"max proximity",maxv]);
hit2=List();for(i=0,80,my(h=aT*rep(i));if(flag(D9*(1-h*Th)),listput(hit2,i)));print(["recip quotient hits",#hit2,Vec(hit2)]);
