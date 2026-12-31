read("reverse9.gp");
s=3*th/2;sp=subst(thpol,x,2*x/3)*81/16;ND=norm4(D9);
emb(c)=subst(lift(c),z,aT);
ispw(h,P)={if(P.p==3,return(nfislocalpower(TT,P,h,3)));my(v=idealval(TT,h,P));if(v%3,return(0));my(q=P.p^P.f,g=gcd(3,q-1));if(g==1,return(1));my(t=nfbasistoalg(TT,P[2]),u=h/t^v);nfmodpr(TT,u,P)^((q-1)/3)==1};
lc(k,ps,inv=0)={my(l=if(inv,1-emb(k)*s,emb(k)-s),nn=norm4(l));if(!nn,error("global cusp in T"));my(h=D9*l/emb(nn*ND));for(i=1,#ps,if(!ispw(h,ps[i]),return(0)));1};
places=List();missing=List();
{forprime(p=2,499,my(KP=Vec(idealprimedec(Kz,p)),TP=Vec(idealprimedec(TT,p)));for(i=1,#KP,my(P=KP[i],q=idealnorm(Kz,P),koff=idealhnf(Kz,P)[1,2]);if(q>=500,next);my(ps=select(R->P.f==2||nfmodpr(TT,aT+koff,R)==0,TP));if(sum(j=1,#ps,ps[j].e*ps[j].f)!=4*P.e*P.f,error("place match",p));my(sol=if(lc(0,ps,1),[1,0],[]));if(!#sol,for(i0=0,min(p-1,30),for(j0=0,if(P.f==2,min(p-1,30),0),my(k=i0+j0*A);if(lc(k,ps),sol=[0,k];break(2)))));if(!#sol,for(i0=-8,8,for(j0=-8,8,for(h=0,2,my(k=(i0+j0*A)/p^h);if(lc(k,ps),sol=[0,k];break(3))))));if(#sol,listput(places,[p,koff,q,sol]),listput(missing,[p,koff,q]))))};
print(["local exact witnesses",#places,"missing",Vec(missing)]);print(["finite witnesses",Vec(places)]);

